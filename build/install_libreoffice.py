"""Fetch the requested official LibreOffice archive; no method-design access."""
from pathlib import Path
import csv
import datetime
import hashlib
import urllib.request

root = Path(__file__).resolve().parents[1]
out = root / 'build' / 'tooling'
out.mkdir(exist_ok=True)
base = 'https://downloadarchive.documentfoundation.org/libreoffice/old/7.4.7.2/win/x86_64/'
name = 'LibreOffice_7.4.7.2_Win_x64.msi'
with (root / 'build' / 'ACCESS_LOG.csv').open('a', encoding='utf-8', newline='') as f:
    csv.writer(f).writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(), base + name,
                           'Owner-authorized tooling download, ruling 28a', 'MSI binary; no method-design content'])
try:
    with urllib.request.urlopen(base + name, timeout=30) as response, (out / (name + '.part')).open('wb') as f:
        total = 0
        while chunk := response.read(1024 * 1024):
            f.write(chunk)
            total += len(chunk)
            if total % (32 * 1024 * 1024) == 0:
                print(f'Downloaded {total // (1024*1024)} MiB', flush=True)
    (out / (name + '.part')).replace(out / name)
    print(name, hashlib.file_digest((out / name).open('rb'), 'sha256').hexdigest(), flush=True)
except Exception as exc:
    print(type(exc).__name__, str(exc), flush=True)
    raise
