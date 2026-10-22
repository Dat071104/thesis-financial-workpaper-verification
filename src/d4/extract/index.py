"""Address-preserving binder extraction; every failure remains visible."""
from dataclasses import dataclass, asdict
from pathlib import Path
import csv

from d4.common import write_json
from .normalize import text

@dataclass(frozen=True)
class Record:
    file: str
    page_or_sheet: str
    cell_or_line: str
    value: str
    row_context: str = ''
    column_header: str = ''
    title_block: str = ''
    kind: str = 'xlsx'

class EvidencePayload(list):
    """The complete immutable-in-use D payload, with one cached content fingerprint."""
    @property
    def sha256(self):
        from d4.common import digest
        if not hasattr(self,'_sha256'):
            self._sha256=digest(self)
        return self._sha256

class EvidenceIndex:
    def __init__(self, records=(), failures=()):
        self.records = tuple(records)
        self.failures = tuple(failures)
        self._payload=None

    @property
    def payload(self):
        if self._payload is None:
            self._payload=EvidencePayload(asdict(r) for r in self.records)
        return self._payload

    def at(self, file, page_or_sheet, cell_or_line):
        return [r for r in self.records if (r.file, r.page_or_sheet, r.cell_or_line) ==
                (file, str(page_or_sheet), str(cell_or_line))]

    def lookup(self, quote):
        query = text(quote)
        return [asdict(r) for r in self.records if query and query in text(r.value)]

    def save(self, path):
        write_json(path, {'records': self.records, 'failures': self.failures})

def _xlsx(path, file_id, header_row=None):
    from openpyxl import load_workbook
    wb = load_workbook(path, data_only=True, read_only=True)
    header_hint=header_row
    try:
        for sheet in wb:
            rows = list(sheet.iter_rows())
            header_row=header_hint
            if header_row is None:
                from d4.common import load_params
                limit=load_params()['alignment']['header_search_rows']
                candidates=list(enumerate(rows[:limit],1))
                header_row=min(candidates,key=lambda pair:(-sum(isinstance(c.value,str) for c in pair[1] if c.value is not None),pair[0]))[0] if candidates else 1
            titles = ' '.join(str(c.value) for row in rows[:header_row-1] for c in row if c.value is not None)
            headers = {c.column: str(c.value or '') for c in rows[header_row-1] if c.value is not None} if len(rows) >= header_row else {}
            for row in rows:
                context = ' '.join(str(c.value) for c in row if c.value is not None)
                for cell in row:
                    if cell.value is not None:
                        yield Record(file_id, sheet.title, cell.coordinate, str(cell.value),
                                     context, headers.get(cell.column, ''), titles)
    finally:
        wb.close()

def extract_files(files, root, headers=None):
    """Only explicit caller-admitted D files are read, never a task-root search."""
    root = Path(root).resolve()
    records, failures = [], []
    for path in sorted(map(Path, files), key=lambda p: p.as_posix()):
        file_id=path.name
        try:
            resolved = path.resolve(strict=True)
            if not resolved.is_relative_to(root) or path.is_symlink():
                raise ValueError('Evidence path escapes admitted binder root')
            file_id = resolved.relative_to(root).as_posix()
            suffix = path.suffix.lower()
            if suffix == '.xlsx':
                records.extend(_xlsx(path, file_id, (headers or {}).get(file_id)))
            elif suffix == '.pdf':
                from pypdf import PdfReader
                reader = PdfReader(path)
                for page_no, page in enumerate(reader.pages, 1):
                    value = page.extract_text() or ''
                    if not value.strip():
                        failures.append({'file': file_id, 'page': page_no, 'reason': 'NO_EXTRACTABLE_TEXT'})
                    for line_no, line in enumerate(value.splitlines(), 1):
                        if line.strip():
                            records.append(Record(file_id, str(page_no), str(line_no), line, kind='pdf'))
            elif suffix in ('.txt', '.md', '.csv'):
                for line_no, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
                    if line.strip():
                        records.append(Record(file_id, '1', str(line_no), line, kind='text'))
            elif suffix == '.docx':
                import zipfile
                import xml.etree.ElementTree as ET
                ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
                with zipfile.ZipFile(path) as archive:
                    document=ET.fromstring(archive.read('word/document.xml'))
                for line_no,paragraph in enumerate(document.findall('.//w:p',ns),1):
                    line=''.join(t.text or '' for t in paragraph.findall('.//w:t',ns))
                    if line.strip(): records.append(Record(file_id,'1',str(line_no),line,kind='text'))
            else:
                failures.append({'file': file_id, 'reason': 'UNSUPPORTED_FORMAT'})
        except Exception as exc:
            failures.append({'file': file_id, 'reason': type(exc).__name__})
    return EvidenceIndex(records, failures)
