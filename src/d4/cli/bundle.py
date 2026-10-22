"""Receipt-bound DEV export admission; no direct access to original task roots."""
from pathlib import Path
import csv
import datetime
import json
import re
import zipfile

from d4.common import StopError, sha256, write_json

DEV_NAMES = tuple('manufacturing_v1_01_'+area for area in
    ('accounts_payable','accounts_receivable','cash','debt','fixed_assets','je_completeness','je_risk_testing','revenue'))
FORBIDDEN = ('rubric','tests/','solution','gold','expected','verdict','score')

def scan_file(path):
    """Counts only. Never return matched lines or surrounding text."""
    path = Path(path)
    if path.suffix.lower() in ('.xlsx','.docx','.pptx'):
        with zipfile.ZipFile(path) as archive:
            payloads = [archive.read(n).decode('utf-8','replace') for n in archive.namelist() if n.endswith(('.xml','.rels'))]
    elif path.suffix.lower() == '.pdf':
        from pypdf import PdfReader
        payloads = [page.extract_text() or '' for page in PdfReader(path).pages]
        if not any(p.strip() for p in payloads):
            raise StopError('UNSCANNABLE_EXPORT_PDF')
    else:
        payloads = [path.read_text(encoding='utf-8-sig')]
    return {term:sum(p.casefold().count(term) for p in payloads) for term in FORBIDDEN}

class Bundle:
    def __init__(self, receipt, certificate=None):
        self.receipt_path = Path(receipt).resolve()
        self.receipt = json.loads(self.receipt_path.read_text(encoding='utf-8-sig'))
        policy_28b = '28b' in str(self.receipt.get('ruling',''))
        self.root = Path(self.receipt.get('export_root') or self.receipt['promotion']['final_share_root']).resolve()
        if self.root != (self.receipt_path.parent/'SHARE_TO_BUILD').resolve():
            raise StopError('EXPORT_ROOT_OUTSIDE_APPROVED_SHARE')
        self.paths = []
        verdict = self.receipt['audit_verdict']
        if verdict not in ('PASS','PASS_WITH_QUARANTINES','PASS_WITH_INFO_OPERATIONAL_SCOPE_DEVIATION'):
            raise StopError('EXPORT_NOT_PASSED')
        if policy_28b:
            if {t['task_id'] for t in self.receipt['tasks']} != set(DEV_NAMES) or self.receipt['counts']['W0_workbook_count']!=len(DEV_NAMES):
                raise StopError('EXPORT_SPLIT_MISMATCH')
            self.rows = self.receipt['export_files']
        else:
            names = self.receipt['exact_dev_directory_names']
            if set(names['P03/tasks']) != set(DEV_NAMES) or set(names['P03/review_tasks']) != {n+'_review' for n in DEV_NAMES}:
                raise StopError('EXPORT_SPLIT_MISMATCH')
            self.rows = self.receipt['exported_files']
        checks = []
        scanned_hashes = {}
        for row in self.rows:
            if policy_28b:
                source=Path(row['source_path'])
                p03=Path(self.receipt['p03_source_root'])
                if not source.is_relative_to(p03):
                    raise StopError('EXPORT_SOURCE_OUTSIDE_P03')
                parts=source.relative_to(p03).parts
                task=row['task']
                area=task.removeprefix('manufacturing_v1_01_')
                allowed=(parts[:2]==('tasks',task) and (parts[2:]==('instruction.md',) or parts[2:3]==('environment',))) or (
                    parts==('review_tasks',task+'_review','instruction.md') or
                    parts==('review_tasks',task+'_review','environment','workspace',area+'_workpaper.xlsx')) or (
                    parts[:2]==('inputs','manufacturing_v1_01'))
                if not allowed:
                    raise StopError('EXPORT_SOURCE_NOT_ALLOWLISTED')
            path = Path(row['export_path'])
            if path.is_symlink() or not path.resolve(strict=True).is_relative_to(self.root):
                raise StopError('EXPORT_PATH_ESCAPE')
            relative = path.resolve().relative_to(self.root)
            if relative.parts[0] not in set(DEV_NAMES) | {n+'_review' for n in DEV_NAMES}:
                raise StopError('NON_DEV_EXPORT')
            if any(re.search(r'^(tests?|rubric|solution|gold|expected|\.env|keys?)(?:\b|[_\.])',p,re.I) for p in relative.parts):
                raise StopError('FORBIDDEN_EXPORT_NAME')
            if relative.suffix.lower() == '.parquet' or relative.name == 'task.toml':
                raise StopError('FORBIDDEN_EXPORT_TYPE')
            forbidden_content = ('rubric','tests/') if policy_28b else FORBIDDEN
            counts_from_receipt = row.get('scan_counts',row.get('keyword_counts',row.get('counts',{})))
            if counts_from_receipt.get('tests_path',0) or counts_from_receipt.get('blocked',0):
                raise StopError('EXPORT_BLOCKED_CONTENT')
            if sha256(path) != row['sha256'] or any(counts_from_receipt.get(term,0) for term in forbidden_content):
                raise StopError('EXPORT_HASH_OR_SCAN_MISMATCH')
            counts = scanned_hashes.get(row['sha256'])
            if counts is None:
                counts = scan_file(path)
                scanned_hashes[row['sha256']] = counts
            if any(counts.get(term,0) for term in forbidden_content):
                raise StopError('EXPORT_RESCAN_HIT')
            self.paths.append(path)
            checks.append({'path':relative.as_posix(),'sha256':row['sha256'],'counts':counts})
        self.certificate = {'status':'CERTIFIED_CLEAN_ALLOWLIST','receipt_sha256':sha256(self.receipt_path),
                            'checks':checks,'files':len(checks),
                            'policy':'28b' if policy_28b else '28 original',
                            'limitations':'Only listed, hash-verified clean paths are admitted; historical/quarantined paths remain excluded.'}
        if certificate:
            write_json(certificate,self.certificate)

    def files(self, task_id, suffix=None):
        if task_id not in DEV_NAMES and task_id not in {n+'_review' for n in DEV_NAMES}:
            raise StopError('DEV_ONLY')
        return [p for p in self.paths if p.relative_to(self.root).parts[0] == task_id and (suffix is None or p.suffix == suffix)]
