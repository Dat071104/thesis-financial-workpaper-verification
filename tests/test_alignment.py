import pytest
from d4.workbook import Cell,WorkbookView
from d4.align import align,blind,SheetSchema
from d4.align.core import references
from d4.common import canonical

def view(rows,formulas=None,formats=None):
    from openpyxl.utils import get_column_letter
    cells = {}
    for r,row in enumerate(rows,1):
        for c,value in enumerate(row,1):
            if value is not None:
                coord = f'{get_column_letter(c)}{r}'
                cells['S',coord] = Cell('S',coord,r,c,value,(formulas or {}).get(coord),(formats or {}).get(coord,'General'))
    return WorkbookView(('S',),cells,{'S':(len(rows),max(map(len,rows)))})

def test_formula_transitive_and_same_row():
    template = view([['Account','Amount'],['Cash'],['Intermediate'],['Total']])
    base = view([['Account','Amount'],['Cash',1],['Intermediate',2],['Total',3]],{'B3':'=B2*2','B4':'=B3+1'})
    fresh = view([['Account','Amount'],['Cash',2],['Intermediate',2],['Total',5]],{'B3':'=B2*2','B4':'=B3+1'})
    result = align(template,base,fresh,{'S':SheetSchema(1,(1,),(1,2,3,4))})
    assert len(result.blocks)==1
    assert {c.base_cell for c in result.blocks[0].changes}=={'B2','B4'}
    assert canonical(result)==canonical(align(template,base,fresh,{'S':SheetSchema(1,(1,),(1,2,3,4))}))

def test_duplicate_order_ambiguous():
    template = view([['Account','Amount']])
    base = view([['Account','Amount'],['X',1],['X',2]])
    fresh = view([['Account','Amount'],['X',2],['X',1]])
    result = align(template,base,fresh,{'S':SheetSchema(1,(1,),(1,))})
    assert len(result.blocks)==2 and all(b.ambiguous for b in result.blocks)

def test_added_missing_latent_and_normalization():
    template = view([['Account','Amount']])
    base = view([['Account','Amount'],['A',.05],['B',-1234],['D',3]],{'B4':'=1+2'},{'B2':'0.00%'})
    fresh = view([['Account','Amount'],['A','5%'],['B','(1,234)'],['C',4],['D',3]],{'B5':'=3'},{'B2':'0.00%'})
    result = align(template,base,fresh,{'S':SheetSchema(1,(1,),(1,))})
    assert any(c.kind=='ROW_ADDED' for b in result.blocks for c in b.changes)
    assert any(c['base_formula']=='=1+2' for c in result.latent)
    assert not any(c.base_cell=='B2' for b in result.blocks for c in b.changes)
    inverse = align(template,fresh,base,{'S':SheetSchema(1,(1,),(1,))})
    assert any(c.kind=='ROW_MISSING' for b in inverse.blocks for c in b.changes)

def test_blind_stable_and_swap():
    template = view([['Account','Amount'],['Cash']])
    result = align(template,view([['Account','Amount'],['Cash',1]]),view([['Account','Amount'],['Cash',2]]))
    block = result.blocks[0]
    first,label = blind(block,'manufacturing_v1_01_cash')
    second,other = blind(block,'manufacturing_v1_01_cash',True)
    assert label != other and first['A']==second['B'] and first['B']==second['A']
    assert first==blind(block,'manufacturing_v1_01_cash')[0]
    assert 'base' not in first and 'fresh' not in first

def test_cross_sheet_reference_and_unsupported():
    refs,unsupported = references("=SUM('Detail sheet'!$A$1:$A$3)",'S')
    assert refs==[('Detail sheet','A1'),('Detail sheet','A2'),('Detail sheet','A3')] and not unsupported
    assert references('=SUM(Table1[Amount])','S')[1]
