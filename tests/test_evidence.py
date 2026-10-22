import pytest
from d4.align import Block,Change
from d4.extract import EvidenceIndex,Record
from d4.evidence import check,validate_decision,safe_expression

def setup(kind='VALUE'):
    citation = {'file':'binder.xlsx','page_or_sheet':'Evidence','cell_or_line':'B2','quote':'Cash 2024 10 20'}
    decision = {'forced_choice':'B','verdict':'B_SUPPORTED','evidence_level':'STRONG','self_confidence':'HIGH',
                'evidence_type':kind,'citations':[citation]}
    block = Block('x',[Change('Work','B2','B2',1,30,None,None,'0.00','row')],('Cash',),('2024',))
    index = EvidenceIndex([Record('binder.xlsx','Evidence','B2','Cash 2024 10 20','Cash','2024','')])
    payload = {'A':[{'value':1}],'B':[{'value':30}]}
    if kind=='VALUE':
        payload['B'][0]['value']=10
    if kind=='COMPUTED':
        decision.update(operands=[{**citation,'value':10},{**citation,'value':20}],expression='SUM(o0,o1)')
    return decision,block,index,payload

@pytest.mark.parametrize('kind',['VALUE','COMPUTED','TEXT'])
@pytest.mark.parametrize('case',range(10))
def test_typed_contract_good_and_bad(kind,case):
    decision,block,index,payload = setup(kind)
    support = lambda quote,a,b:'B'
    if case in (0,1,2,3,4):
        if case==1:
            # Citation matching must normalize case and whitespace.
            for citation in decision['citations']+decision.get('operands',[]):
                citation['quote']='  CASH   2024  10   20  '
        elif case==2:
            # Entity and period can be in different allowed XLSX context scopes.
            for citation in decision['citations']+decision.get('operands',[]):
                citation['quote']='10 20'
            index=EvidenceIndex([Record('binder.xlsx','Evidence','B2','10 20','Cash','','2024')])
        elif case==3:
            # A PDF label and period may be on the same page outside the cited line.
            for citation in decision['citations']+decision.get('operands',[]):
                citation.update(file='binder.pdf',page_or_sheet='2',cell_or_line='7',quote='10 20')
            index=EvidenceIndex([Record('binder.pdf','2','1','Cash 2024',kind='pdf'),
                                 Record('binder.pdf','2','7','10 20',kind='pdf')])
        elif case==4 and kind=='COMPUTED':
            decision['expression']='ROUND(ABS(o0-o1)/3,2)'
            payload['B'][0]['value']='3.33'
        elif case==4 and kind=='VALUE':
            decision['citations'][0]['quote']='Cash 2024 (1,234)'
            index=EvidenceIndex([Record('binder.xlsx','Evidence','B2','Cash 2024 (1,234)')])
            payload['B'][0]['value']=-1234
        if kind=='TEXT':
            payload['B'][0]['value']='No exceptions' if case==4 else 'Conclusion supported'
            if case==4:
                decision['citations'][0]['quote']='Cash 2024 no exceptions'
                index=EvidenceIndex([Record('binder.xlsx','Evidence','B2','Cash 2024 no exceptions')])
        result = check(decision,block,index,payload,support)
        assert result.passed and result.after=='STRONG'
    else:
        if case==5: decision['citations'][0]['file']='wrong.xlsx'
        if case==6: decision['citations'][0]['quote']='absent quotation'
        if case==7: block.labels=('Different entity',)
        if case==8: block.periods=('2023',)
        if case==9:
            if kind=='TEXT': support=lambda *a:'A'
            elif kind=='COMPUTED': decision['expression']='__import__("os")'
            else: payload['B'][0]['value']=999
        result = check(decision,block,index,payload,support)
        assert not result.passed and result.before=='STRONG' and result.after=='WEAK'

@pytest.mark.parametrize('expression',['o0**2','o0[0]','o0.real','__import__("os")','MIN(o0,1)','[o0]','o0//2','lambda:1'])
def test_forbidden_expression(expression):
    with pytest.raises((ValueError,SyntaxError)): safe_expression(expression,[10])

def test_computed_derived_not_literal():
    decision,block,index,payload=setup('COMPUTED')
    assert check(decision,block,index,payload).passed
    assert safe_expression('ROUND(ABS(o0-o1)/3,2)',[10,20])==__import__('decimal').Decimal('3.33')

def test_context_header_and_title_scope():
    decision,block,index,payload=setup()
    decision['citations'][0]['quote']='10'
    index=EvidenceIndex([Record('binder.xlsx','Evidence','B2','10','','Cash','2024')])
    result=check(decision,block,index,payload)
    assert result.passed and 'column_header' in result.scopes[0] and 'title_block' in result.scopes[0]

def test_required_forced_choice_even_abstaining():
    decision,*_=setup()
    decision.pop('forced_choice')
    with pytest.raises(ValueError): validate_decision(decision)

def test_text_failure_is_a_block_failure_not_an_unhandled_exception():
    decision,block,index,payload=setup('TEXT')
    def unavailable(*args): raise ValueError('mock transport parse failure')
    result=check(decision,block,index,payload,unavailable)
    assert not result.passed and result.after=='WEAK' and 'TEXT_SESSION_INFRA' in result.reasons
