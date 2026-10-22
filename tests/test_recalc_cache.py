import pytest
from openpyxl import Workbook
from d4.workbook import read,save
from d4.common import InfraError,sha256

@pytest.mark.recalc
def test_empty_string_formula_is_valid_cached_result(tmp_path,recalc):
    wb=Workbook()
    wb.active['A1']='=IF(1=1,"",123)'
    save(wb,tmp_path/'input.xlsx')
    with pytest.raises(InfraError,match='MISSING_FORMULA_CACHE'):
        read(tmp_path/'input.xlsx')
    view=recalc.recalc(tmp_path/'input.xlsx',tmp_path/'calculated.xlsx')
    assert view.cell('Sheet','A1').value==''
    recalc.recalc(tmp_path/'input.xlsx',tmp_path/'repeated.xlsx')
    assert sha256(tmp_path/'calculated.xlsx')==sha256(tmp_path/'repeated.xlsx')
