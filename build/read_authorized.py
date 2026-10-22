"""Read approved governance documents and log exactly what enters build context."""
from pathlib import Path
import csv
import datetime
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parents[1]

def log(path, purpose, what):
    target = ROOT / 'build' / 'ACCESS_LOG.csv'
    exists = target.exists() and target.stat().st_size > 0
    with target.open('a', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['ts', 'path', 'purpose', 'what_was_read'])
        if not exists:
            writer.writeheader()
        writer.writerow(dict(ts=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                             path=str(path), purpose=purpose, what_was_read=what))

def read(relative, start=None, end=None):
    normalized = relative.replace('\\', '/')
    allowed = normalized.startswith(('docs/plan/', 'docs/rulings/')) or normalized in ('PATH_MAP.md', 'README.md') or normalized.startswith(('deliverables/partner/22d_', 'deliverables/partner/22c_'))
    if not allowed or '..' in Path(normalized).parts:
        raise PermissionError('Outside builder governance allowlist')
    path = ROOT / normalized
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    lower, upper = int(start or 1), int(end or len(lines))
    log(path, 'Phase B0 governing specification', f'Lines {lower}-{upper}')
    print('\n'.join(f'{i}: {line}' for i, line in enumerate(lines, 1) if lower <= i <= upper))

if __name__ == '__main__':
    read(*sys.argv[1:])
