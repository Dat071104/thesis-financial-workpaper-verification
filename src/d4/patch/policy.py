"""Preservation policy and pure offline counterfactual policies."""

def decide(decision, fresh_label, evidence_after, swap_agreed=True, ambiguous=False):
    if ambiguous:
        return 'UNRESOLVED'
    if decision['forced_choice'] != fresh_label:
        return 'ACCEPT'
    if swap_agreed and decision['verdict'] == fresh_label + '_SUPPORTED' and evidence_after == 'STRONG':
        return 'REPAIR'
    return 'UNRESOLVED'

def workbook_label(decisions):
    values = list(decisions)
    if 'UNRESOLVED' in values:
        return 'ESCALATE'
    return 'REPAIR' if 'REPAIR' in values else 'ACCEPT_SCOPED'

def offline_ablation(logs, condition):
    """Return decisions only; input logs are never mutated or re-adjudicated."""
    rules = {'ABL-NOGATE','ABL-NOCHECK','ABL-SELFCONF','NAIVE-MERGE'}
    if condition not in rules:
        raise ValueError('UNKNOWN_ABLATION')
    output = []
    for row in logs:
        if condition == 'NAIVE-MERGE' and row.get('condition') != 'B4E':
            raise ValueError('NAIVE_MERGE_REQUIRES_B4E_LOG')
        choice, fresh = row.get('forced_choice'), row.get('fresh_label')
        if choice not in ('A','B') or row.get('ambiguous'):
            outcome = 'UNRESOLVED'
        elif choice != fresh:
            outcome = 'ACCEPT'
        else:
            admitted = condition in ('ABL-NOGATE','NAIVE-MERGE') or (
                condition == 'ABL-NOCHECK' and row.get('evidence_before') == 'STRONG' and row.get('verdict') == choice + '_SUPPORTED') or (
                condition == 'ABL-SELFCONF' and row.get('self_confidence') == 'HIGH')
            outcome = 'REPAIR' if admitted else 'UNRESOLVED'
        output.append({'block_id': row['block_id'], 'decision': outcome, 'condition': condition})
    return output
