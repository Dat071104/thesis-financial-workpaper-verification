"""Logged DEV tuning admission; a fourth condition edit is a hard stop."""
from pathlib import Path
import json
from d4.common import StopError,sha256,write_json

CONDITIONS={'M','M_R','B2-LV','B2-LV-BLIND','MERGE-AGENT','B5','B4E'}

def record_edit(journal,condition,reason,artifact,diff,cost,build_root):
    if condition not in CONDITIONS:
        raise StopError('CONDITION_NOT_TUNABLE')
    root=Path(build_root).resolve()
    path=Path(artifact).resolve(strict=True)
    if not path.is_relative_to(root):
        raise StopError('TUNING_REASON_OUTSIDE_BUILD')
    if any(p.upper().startswith(('EVAL','SEALED_FINAL','HUMAN','VERIFY')) for p in path.relative_to(root).parts):
        raise StopError('TUNING_REASON_FIREWALL')
    journal=Path(journal)
    rows=json.loads(journal.read_text()) if journal.exists() else []
    count=sum(r['condition']==condition for r in rows)
    if count>=3:
        raise StopError('FOURTH_TUNING_EDIT_REQUIRED')
    rows.append({'condition':condition,'edit':count+1,'reason':reason,
                 'artifact':path.relative_to(root).as_posix(),'artifact_sha256':sha256(path),
                 'diff':diff,'cost_usd':str(cost),'split':'DEV'})
    write_json(journal,rows)
    return rows[-1]
