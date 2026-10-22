"""Extract an official, signed MSI without the unavailable Windows Installer service."""
from pathlib import Path
import ctypes as C
from ctypes import wintypes as W
import subprocess

root = Path(__file__).resolve().parent / 'tooling'
source = root / 'LibreOffice_7.4.7.2_Win_x64.msi'
output = root / 'lo747'
output.mkdir(exist_ok=True)
msi = C.WinDLL('msi')
handle = W.UINT()
code = msi.MsiOpenDatabaseW(str(source), None, C.byref(handle))
if code:
    raise RuntimeError(f'MsiOpenDatabase:{code}')

def string(record, field):
    size = W.DWORD(0)
    msi.MsiRecordGetStringW(record, field, None, C.byref(size))
    size.value += 1
    buffer = C.create_unicode_buffer(size.value)
    code = msi.MsiRecordGetStringW(record, field, buffer, C.byref(size))
    if code:
        raise RuntimeError(f'MsiRecordGetString:{code}')
    return buffer.value

def query(sql, stream=False):
    view = W.UINT()
    code = msi.MsiDatabaseOpenViewW(handle, sql, C.byref(view))
    if code: raise RuntimeError(f'MsiDatabaseOpenView:{code}')
    try:
        if msi.MsiViewExecute(view, 0): raise RuntimeError('MsiViewExecute')
        while True:
            record = W.UINT()
            code = msi.MsiViewFetch(view,C.byref(record))
            if code == 259: break
            if code: raise RuntimeError(f'MsiViewFetch:{code}')
            try:
                if stream:
                    name = string(record,1)
                    if name.lower().endswith('.cab'):
                        target = root / Path(name).name
                        with target.open('wb') as f:
                            while True:
                                buffer = C.create_string_buffer(1024*1024)
                                size = W.DWORD(len(buffer))
                                code = msi.MsiRecordReadStream(record,2,buffer,C.byref(size))
                                if code: raise RuntimeError(f'MsiRecordReadStream:{code}')
                                if not size.value: break
                                f.write(buffer.raw[:size.value])
                        yield target
                else:
                    count = msi.MsiRecordGetFieldCount(record)
                    yield tuple(string(record,i) for i in range(1,count+1))
            finally:
                msi.MsiCloseHandle(record)
    finally:
        msi.MsiViewClose(view)
        msi.MsiCloseHandle(view)

try:
    directories = {r[0]:r[1:] for r in query('SELECT `Directory`,`Directory_Parent`,`DefaultDir` FROM `Directory`')}
    components = dict(query('SELECT `Component`,`Directory_` FROM `Component`'))
    files = list(query('SELECT `File`,`Component_`,`FileName` FROM `File`'))
    cabinets = list(query('SELECT `Name`,`Data` FROM `_Streams`',True))
    expanded = root / 'cab-expanded'
    expanded.mkdir(exist_ok=True)
    for cabinet in cabinets:
        result = subprocess.run(['expand.exe','-F:*',str(cabinet),str(expanded)],capture_output=True,
                                creationflags=subprocess.CREATE_NO_WINDOW)
        if result.returncode: raise RuntimeError(f'Cabinet expansion:{result.returncode}')
    def directory(key):
        parent, name = directories[key]
        part = name.split(':')[0].split('|')[-1]
        prefix = directory(parent) if parent else Path()
        return prefix / part if part not in ('.','SourceDir','TARGETDIR') else prefix
    imported = 0
    for file_id,component,filename in files:
        incoming = expanded / file_id
        if incoming.is_file():
            target = output / directory(components[component]) / filename.split('|')[-1]
            if not target.resolve().is_relative_to(output.resolve()): raise RuntimeError('Extraction boundary')
            target.parent.mkdir(parents=True,exist_ok=True)
            incoming.replace(target)
            imported += 1
    print(f'Extracted {imported} files from {len(cabinets)} signed-MSI cabinets',flush=True)
    for path in output.rglob('soffice.exe'):
        print(path,flush=True)
finally:
    msi.MsiCloseHandle(handle)
