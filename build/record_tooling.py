"""Capture owner-authorized tooling provenance without reading environment files."""
from pathlib import Path
import csv
import datetime
import importlib.metadata
import json
import platform
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.common import write_json,sha256
from d4.workbook import Recalculator

root=Path(__file__).resolve().parents[1]
runtime=root/'build/tooling/lo747/LibreOffice/program/soffice.com'
packages={name:importlib.metadata.version(name) for name in ('pytest','PyYAML','numpy','scipy','openpyxl','pypdf','reportlab')}
proof={'python':platform.python_version(),'executable':sys.executable,'packages':packages,
       'libreoffice':Recalculator(runtime).version(),'archive_url':'https://downloadarchive.documentfoundation.org/libreoffice/old/7.4.7.2/win/x86_64/',
       'archive_sha256':sha256(root/'build/tooling/LibreOffice_7.4.7.2_Win_x64.msi'),
       'signature':'Authenticode valid, The Document Foundation','install_method':'Read-only MSI database/cabinet extraction; MSI administrative installation failed with exit1601',
       'python_choice':'Only 3.14 and3.13 were listed by py; owner28a permits3.14.'}
write_json(root/'build/TOOLING_PROVENANCE.json',proof)
with (root/'build/ACCESS_LOG.csv').open('a',encoding='utf-8',newline='') as handle:
    writer=csv.writer(handle)
    for path,purpose,what in [
        ('tooling/PyPI','Owner28a package installation',json.dumps(packages,sort_keys=True)),
        (str(runtime),'Owner28a exact-version recalculation runtime',proof['libreoffice']),
        ('tooling/Windows Installer','Diagnose MSI extraction',proof['install_method']),
        ('tooling/Python','Virtual environment creation','3.14.4; ensurepip failed; global pip --python installed into venv; workspace TEMP/TMP required'),
        (str(root/'pytest.ini'),'Builder-authored test configuration','Full file; exclusively builder-authored tests, not upstream FAB tests'),
        ('owner/rulings/28a-28b','Apply directly supplied owner rulings','28a resolvedB0-001 and required worktree;28b defined W0 and provenance-based export scan')]:
        writer.writerow([datetime.datetime.now(datetime.timezone.utc).isoformat(),path,purpose,what])
print(json.dumps(proof,indent=2))
