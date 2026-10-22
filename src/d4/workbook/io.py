"""LibreOffice recalculation, immutable views, and deterministic XLSX packaging."""
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import zipfile

from d4.common import InfraError, sha256, digest, write_json

@dataclass(frozen=True)
class Cell:
    sheet: str
    coordinate: str
    row: int
    column: int
    value: object
    formula: str | None = None
    number_format: str = 'General'

@dataclass
class WorkbookView:
    sheets: tuple
    cells: dict
    dimensions: dict

    def cell(self, sheet, coordinate):
        return self.cells.get((sheet, coordinate))

def read(path, require_cache=True):
    from openpyxl import load_workbook
    # Non-streaming readers close their ZIP handles before returning. Streaming
    # paired generators otherwise retain a Windows lock on the last XML member.
    formulas = load_workbook(path, data_only=False, read_only=False)
    values = load_workbook(path, data_only=True, read_only=False)
    cells, dimensions = {}, {}
    empty_formula_results = None
    try:
        for sheet in formulas:
            dimensions[sheet.title] = (sheet.max_row, sheet.max_column)
            value_rows = values[sheet.title].iter_rows()
            for row, cached in zip(sheet.iter_rows(), value_rows):
                for source, calculated in zip(row, cached):
                    if source.value is None:
                        continue
                    formula = source.value if source.data_type == 'f' else None
                    value = calculated.value if formula else source.value
                    if formula and value is None:
                        if empty_formula_results is None:
                            empty_formula_results = _empty_string_caches(path)
                        if (sheet.title,source.coordinate) in empty_formula_results:
                            value = ''
                        elif require_cache:
                            raise InfraError(f'MISSING_FORMULA_CACHE:{sheet.title}!{source.coordinate}')
                    cells[(sheet.title, source.coordinate)] = Cell(sheet.title, source.coordinate,
                        source.row, source.column, value, formula, source.number_format)
        return WorkbookView(tuple(formulas.sheetnames), cells, dimensions)
    finally:
        formulas.close()
        values.close()

def _empty_string_caches(path):
    """Distinguish a calculated empty string from an absent numeric formula cache."""
    import xml.etree.ElementTree as ET
    import posixpath
    ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    relation_ns='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
    result=set()
    with zipfile.ZipFile(path) as archive:
        relations={r.attrib['Id']:r.attrib['Target'] for r in ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))}
        for sheet in ET.fromstring(archive.read('xl/workbook.xml')).findall('m:sheets/m:sheet',ns):
            target=relations[sheet.attrib[relation_ns]]
            target=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target)
            for cell in ET.fromstring(archive.read(target)).findall('.//m:c',ns):
                if cell.get('t')=='str' and cell.find('m:f',ns) is not None and cell.find('m:v',ns) is not None:
                    value=cell.find('m:v',ns)
                    if not value.text:
                        result.add((sheet.attrib['name'],cell.attrib['r']))
    return result

def canonical_zip(source, destination):
    """Stable ZIP timestamps/order; preserve XML and formula caches verbatim."""
    with zipfile.ZipFile(source) as incoming:
        members = {name: incoming.read(name) for name in incoming.namelist()}
    import re
    if 'docProps/core.xml' in members:
        members['docProps/core.xml'] = re.sub(rb'(<dcterms:(?:created|modified)[^>]*>)[^<]*(</dcterms:(?:created|modified)>)',
            rb'\g<1>2000-01-01T00:00:00Z\g<2>', members['docProps/core.xml'])
    with zipfile.ZipFile(destination, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as outgoing:
        for name in sorted(members):
            item = zipfile.ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.external_attr = 0o600 << 16
            outgoing.writestr(item, members[name])

def save(workbook, destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    workbook.properties.created = datetime(2000, 1, 1)
    workbook.properties.modified = datetime(2000, 1, 1)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        raw = Path(tmp) / 'raw.xlsx'
        workbook.save(raw)
        canonical_zip(raw, destination)

def metadata_normalize(source, destination):
    """I-05: equalize docProps without touching worksheet content or caches."""
    import xml.etree.ElementTree as ET
    with tempfile.TemporaryDirectory() as tmp:
        intermediate = Path(tmp) / 'normalized.xlsx'
        with zipfile.ZipFile(source) as incoming, zipfile.ZipFile(intermediate, 'w') as outgoing:
            for name in incoming.namelist():
                data = incoming.read(name)
                if name.startswith('docProps/'):
                    if name.endswith('core.xml'):
                        data = b'<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"/>'
                    elif name.endswith('app.xml'):
                        data = b'<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"/>'
                    else:
                        tree = ET.fromstring(data)
                        for child in list(tree):
                            tree.remove(child)
                        data = ET.tostring(tree)
                outgoing.writestr(name, data)
        canonical_zip(intermediate, destination)

class Recalculator:
    def __init__(self, executable=None, timeout=180, cache_dir=None):
        self.executable = str(executable or shutil.which('soffice') or '')
        self.timeout = timeout
        self.cache_dir = Path(cache_dir) if cache_dir else None
        self._version = None
        self._profile = None
        if not self.executable or not Path(self.executable).is_file():
            raise InfraError('LIBREOFFICE_UNAVAILABLE')

    def version(self):
        if self._version is None:
            self._version = self._run([self.executable, '--version']).stdout.strip()
        return self._version

    def _run(self, args):
        result = subprocess.run(args, capture_output=True, text=True, timeout=self.timeout,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        if result.returncode:
            raise InfraError(f'RECALC_EXIT_{result.returncode}')
        return result

    def recalc(self, source, destination):
        source, destination = Path(source).resolve(), Path(destination).resolve()
        if source == destination:
            raise InfraError('RECALC_REQUIRES_DISTINCT_OUTPUT')
        destination.parent.mkdir(parents=True, exist_ok=True)
        # LibreOffice's extension registry may outlive the launcher briefly on Windows.
        # Keep its profile outside the transaction temp tree rather than deleting live files.
        if self._profile is None:
            profile_parent = self.cache_dir or destination.parent
            profile_parent.mkdir(parents=True,exist_ok=True)
            self._profile = Path(tempfile.mkdtemp(prefix='lo-profile-',dir=profile_parent))
        cache_key = digest([sha256(source),self.version()]) if self.cache_dir else None
        if self.cache_dir:
            import json
            self.cache_dir.mkdir(parents=True,exist_ok=True)
            cached = self.cache_dir/(cache_key+'.xlsx')
            receipt = self.cache_dir/(cache_key+'.json')
            if cached.is_file() and receipt.is_file():
                proof = json.loads(receipt.read_text(encoding='utf-8'))
                if proof['output_sha256'] != sha256(cached):
                    raise InfraError('RECALC_CACHE_HASH_MISMATCH')
                shutil.copyfile(cached,destination)
                return read(destination)
        with tempfile.TemporaryDirectory(dir=destination.parent) as temporary:
            temporary = Path(temporary)
            incoming, outgoing = temporary / 'in', temporary / 'out'
            incoming.mkdir()
            outgoing.mkdir()
            shutil.copyfile(source, incoming / 'workbook.xlsx')
            profile = self._profile.resolve().as_uri()
            self._run([self.executable, f'-env:UserInstallation={profile}', '--headless',
                       '--nologo','--nodefault','--norestore','--nofirststartwizard',
                       '--convert-to', 'xlsx', '--outdir', str(outgoing), str(incoming / 'workbook.xlsx')])
            calculated = outgoing / 'workbook.xlsx'
            if not calculated.is_file():
                raise InfraError('RECALC_NO_WORKBOOK')
            # Validate before publishing. Stable core properties remove LO wall-clock metadata.
            read(calculated)
            with zipfile.ZipFile(calculated) as incoming_zip:
                members = {name: incoming_zip.read(name) for name in incoming_zip.namelist()}
            import re
            if 'docProps/core.xml' in members:
                members['docProps/core.xml'] = re.sub(rb'(<dcterms:(?:created|modified)[^>]*>)[^<]*(</dcterms:(?:created|modified)>)',
                    rb'\g<1>2000-01-01T00:00:00Z\g<2>', members['docProps/core.xml'])
            stable = temporary / 'stable.xlsx'
            with zipfile.ZipFile(stable, 'w') as target:
                for name, payload in members.items():
                    target.writestr(name, payload)
            canonical_zip(stable, destination)
        if self.cache_dir:
            with tempfile.NamedTemporaryFile(dir=self.cache_dir,delete=False) as temporary_cache:
                temporary_cache.write(destination.read_bytes())
                temporary_name = temporary_cache.name
            os.replace(temporary_name,cached)
            write_json(receipt,{'input_sha256':sha256(source),'output_sha256':sha256(destination),'runtime':self.version()})
        return read(destination)
