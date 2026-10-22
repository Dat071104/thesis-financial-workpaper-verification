"""Deterministic serialization and explicit fail-closed errors."""
from dataclasses import asdict, is_dataclass
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import os
import tempfile

class InfraError(RuntimeError):
    pass

class StopError(RuntimeError):
    pass

def _default(value):
    if is_dataclass(value):
        return asdict(value)
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, Path):
        return value.as_posix()
    raise TypeError(type(value).__name__)

def canonical(value):
    return json.dumps(value, default=_default, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode('utf-8') + b'\n'

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def sha256(path):
    with Path(path).open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()

def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        handle.write(canonical(value))
        tmp = handle.name
    os.replace(tmp, path)

def load_params(path=None):
    import yaml
    with Path(path or Path(__file__).with_name('params.yaml')).open(encoding='utf-8') as handle:
        return yaml.safe_load(handle)
