from pathlib import Path
import pytest
from openpyxl import Workbook
from d4.workbook import Recalculator, save

ROOT = Path(__file__).resolve().parents[1]
LO = ROOT/'build/tooling/lo747/LibreOffice/program/soffice.com'

@pytest.fixture
def recalc():
    if not LO.is_file():
        pytest.skip('Recorded LibreOffice runtime unavailable')
    return Recalculator(LO, cache_dir=ROOT/'build/recalc_test_cache')

@pytest.fixture
def pair(tmp_path,recalc):
    template = Workbook()
    sheet = template.active
    sheet.title = 'Work'
    sheet.append(['Account','Amount','Other'])
    sheet.append(['Cash',None,None])
    sheet.append(['Debt',None,None])
    sheet.append(['Total','=SUM(B2:B3)',None])
    save(template,tmp_path/'template-raw.xlsx')
    template['Work']['B2'] = 10
    template['Work']['B3'] = 20
    save(template,tmp_path/'base-raw.xlsx')
    template['Work']['B2'] = 15
    save(template,tmp_path/'fresh-raw.xlsx')
    paths = []
    for name in ('template','base','fresh'):
        target = tmp_path/(name+'.xlsx')
        recalc.recalc(tmp_path/(name+'-raw.xlsx'),target)
        paths.append(target)
    return paths
