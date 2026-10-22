"""M/M_R and B4E session orchestration with no workbook-source disclosure."""
from dataclasses import asdict
from pathlib import Path
import json
import shutil
import tempfile

from d4.align import align, blind
from d4.common import InfraError, StopError, load_params, write_json, sha256
from d4.evidence import validate_decision, check
from d4.patch import decide, workbook_label, apply_blocks

def _parse_batch(raw, ids):
    raw = json.loads(raw) if isinstance(raw, str) else raw
    if not isinstance(raw, list) or len(raw) != len(ids):
        raise ValueError('BATCH_SIZE_MISMATCH')
    output = {}
    for row in raw:
        validate_decision(row)
        if row.get('block_id') not in ids or row['block_id'] in output:
            raise ValueError('BLOCK_ID_MISMATCH')
        output[row['block_id']] = row
    return output

def _batch(llm, payloads, context, attempts):
    for _ in range(1 if getattr(llm, 'owns_retries', False) else attempts):
        try:
            return _parse_batch(llm.adjudicate(payloads, context), {b['block_id'] for b in payloads})
        except StopError:
            raise
        except (ValueError, TypeError, KeyError, IndexError):
            pass
    return None

def run_eir(task_id, template_path, w0_path, fresh_path, index, llm, recalculator,
            output_dir, condition='M', b1_path=None, procedure='', params=None):
    from d4.workbook import read
    params = params or load_params()
    if condition not in ('M','M_R','B4E'):
        raise ValueError('UNKNOWN_ARM')
    if not task_id.startswith('manufacturing_v1_01_'):
        raise StopError('DEV_ONLY')
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    base_path = Path(b1_path if condition == 'M_R' else w0_path) if (condition != 'M_R' or b1_path) else None
    if base_path is None:
        raise InfraError('M_R_REQUIRES_SHARED_B1')
    output = output_dir / 'workbook.xlsx'
    try:
        with tempfile.TemporaryDirectory(dir=output_dir) as tmp:
            tmp = Path(tmp)
            base_calculated, fresh_calculated, template_calculated = (tmp / n for n in ('base.xlsx','fresh.xlsx','template.xlsx'))
            base = recalculator.recalc(base_path, base_calculated)
            fresh = recalculator.recalc(fresh_path, fresh_calculated)
            template = recalculator.recalc(template_path, template_calculated)
            comparison = align(template, base, fresh, params=params)
            logs, outcomes, blind_results = [], {}, []
            config = params['adjudication']
            admissible = [b for b in comparison.blocks if not b.ambiguous]
            capacity = config['blocks_per_batch'] * config['max_batches']
            admitted_ids = {b.id for b in admissible[:capacity]}
            context = {'procedure':procedure}
            if condition != 'B4E':
                context['D'] = [asdict(r) for r in index.records]
            for start in range(0, min(len(admissible),capacity), config['blocks_per_batch']):
                batch = admissible[start:start+config['blocks_per_batch']]
                originals = [blind(b, task_id, params=params)[0] for b in batch]
                swapped = [blind(b, task_id, True, params)[0] for b in batch]
                first = _batch(llm, originals, context, config['attempts'])
                second = _batch(llm, swapped, context, config['attempts']) if condition != 'B4E' else first
                # BLIND-CHECK is an independent session and sees only normalized blocks.
                try:
                    guesses = llm.blind_check(originals)
                    if isinstance(guesses, list):
                        blind_results.extend(guesses)
                except StopError:
                    raise
                except Exception:
                    blind_results.append({'status':'INFRA'})
                for block, payload in zip(batch, originals):
                    _, fresh_label = blind(block, task_id, params=params)
                    if first is None or second is None:
                        logs.append({'block_id':block.id,'condition':condition,'decision':'UNRESOLVED','reason':'INFRA',
                                     'fresh_label':fresh_label,'ambiguous':False})
                        outcomes[block.id] = 'UNRESOLVED'
                        continue
                    decision, other = first[block.id], second[block.id]
                    # Swapping reverses label names, so equal underlying source means different letters.
                    agreed = decision['forced_choice'] != other['forced_choice'] if condition != 'B4E' else True
                    result = None
                    if condition == 'B4E':
                        outcome = ('ACCEPT' if decision['forced_choice'] != fresh_label else
                                   'REPAIR' if decision['self_confidence'] == 'HIGH' else 'UNRESOLVED')
                    else:
                        result = check(decision, block, index, payload, llm.text_support)
                        second_payload = blind(block, task_id, True, params)[0]
                        other_result = check(other, block, index, second_payload, llm.text_support)
                        supported_twice = other['verdict'] == other['forced_choice']+'_SUPPORTED' and other_result.after == 'STRONG'
                        outcome = decide(decision, fresh_label, result.after, agreed and supported_twice)
                        if 'QUOTE_OR_ADDRESS_NOT_FOUND' in result.reasons or 'QUOTE_OR_ADDRESS_NOT_FOUND' in other_result.reasons:
                            outcome = 'UNRESOLVED'
                    outcomes[block.id] = outcome
                    logs.append({'block_id':block.id,'condition':condition, **decision,
                                 'fresh_label':fresh_label,'swap_agreed':agreed,
                                 'swapped_decision':other,'decision':outcome,'ambiguous':False,
                                 'evidence_before':decision['evidence_level'],
                                 'evidence_after':result.after if result else None,
                                 'evidence_check':asdict(result) if result else None,
                                 'locations':[f'{c.sheet}!{c.base_cell or c.fresh_cell}' for c in block.changes],
                                 'before':[c.base_value for c in block.changes],
                                 'after':[c.fresh_value for c in block.changes] if outcome=='REPAIR' else [c.base_value for c in block.changes]})
            for block in comparison.blocks:
                if block.id not in admitted_ids:
                    outcomes[block.id] = 'UNRESOLVED'
                    logs.append({'block_id':block.id,'condition':condition,'decision':'UNRESOLVED',
                                 'ambiguous':block.ambiguous,'reason':block.reason or 'BUDGET_LIMIT'})
            patched, failures = apply_blocks(base_calculated, fresh_calculated, comparison.blocks, outcomes, output, recalculator)
            for row in logs:
                row['decision'] = patched[row['block_id']]
                if row['block_id'] in failures:
                    row['reason'] = failures[row['block_id']]
                    row['after'] = row.get('before', [])
            if all(v != 'REPAIR' for v in patched.values()):
                # No proposed edits means preserve the submitted base bytes, not its recalc repackaging.
                shutil.copyfile(base_path, output)
            report = {'task_id':task_id,'split':'DEV','condition':condition,'status':'OK',
                      'label':workbook_label(patched.values()),'decisions':sorted(logs,key=lambda r:r['block_id']),
                      'blocks':comparison.blocks,'latent':comparison.latent,'assumptions':comparison.assumptions,
                      'blind_check':blind_results,'metric_reference_hash':sha256(w0_path),
                      'base_hash':sha256(base_path),'fresh_hash':sha256(fresh_path),'output_hash':sha256(output),
                      'cost':{'incremental':'0','full':None,'mock':True}}
    except StopError:
        raise
    except Exception as exc:
        shutil.copyfile(base_path, output)
        report = {'task_id':task_id,'condition':condition,'status':'INFRA_FAIL','label':'ESCALATE',
                  'reason':str(exc) if isinstance(exc, InfraError) else type(exc).__name__, 'decisions':[],
                  'metric_reference_hash':sha256(w0_path),'output_hash':sha256(output),'mock':True}
    write_json(output_dir / 'decisions.json', report)
    return report
