from datetime import date,datetime
from decimal import Decimal
import pytest
from d4.extract.normalize import number,text,equivalent,normalize_date,declared_scale

@pytest.mark.parametrize('a,b',[
 ('5%',Decimal('.05')),('0.05',Decimal('.05')),('(1,234)',-1234),('1,234.50',Decimal('1234.50')),
 ('$ 25',25),(' 3 ',3),('-2',-2),('+3',3),('.5',Decimal('.5')),('1e3',1000),
 ('0',0),('1,000,000',1000000),('(12.5)',Decimal('-12.5')),('50%',Decimal('.5')),
 ('100%',1),('0%',0),('NaN',None),('inf',None),('a3',None),('',None),
 (None,None),(True,None),(False,None),('one',None),('1/2',None),('1 2',None),
 ('2024-01-01',None),('  -1,000.01 ',Decimal('-1000.01')),('1E-2',Decimal('.01')),('($ 2)',-2),
])
def test_numeric_cases(a,b): assert number(a)==b

@pytest.mark.parametrize('a,b,fmt,expected',[(.05,'5%','0.00%',True),
 ('(1,234)',-1234,'0.00',True),(1,1.004,'0.00',True),(1,1.006,'0.00',False),
 (' A  B ','a b','General',True),('abc','abd','General',False),
 (date(2024,1,2),'2024-01-02','General',True),(datetime(2024,1,2),'01/02/2024','General',True)])
def test_comparisons(a,b,fmt,expected): assert equivalent(a,b,fmt)==expected

def test_scale_requires_declaration():
    assert declared_scale('Amount')==1
    assert declared_scale('Amount in thousands')==1000
    assert equivalent(2,2000,scale_a=1000)
