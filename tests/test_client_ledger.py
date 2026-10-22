from concurrent.futures import ThreadPoolExecutor
import json
import pytest
from d4.common import StopError
from d4.llm.client import Client,HTTPResponse
from d4.llm.ledger import SpendLedger

def ledger(tmp_path): return SpendLedger(tmp_path/'spend.sqlite','build-writer')
def response(content='{}',generation='gen1',cost=.01,provider='OpenAI'):
    return HTTPResponse(200,json.dumps({'id':generation,'provider':provider,'usage':{'cost':cost,'prompt_tokens':3,'completion_tokens':2},
        'choices':[{'message':{'content':content},'finish_reason':'stop'}]}).encode())

def test_b0_default_has_no_network(tmp_path):
    with pytest.raises(StopError,match='B0_NETWORK_DISABLED'): Client(ledger(tmp_path)).call([],'.10')

def test_pin_usage_and_parse_retry(tmp_path):
    seen,receipts=[],[]
    def transport(payload,key,timeout):
        seen.append(payload)
        assert key is None
        return response('{' if len(seen)==1 else '{"ok":true}',f'gen{len(seen)}')
    client=Client(ledger(tmp_path),transport=transport,receipt_sink=receipts.append)
    assert client.call([],'.10')=={'ok':True}
    assert len(receipts)==2 and all(r['usage']['cost']==.01 for r in receipts)
    assert all(p['provider']=={'order':['OpenAI'],'allow_fallbacks':False} for p in seen)
    assert client.ledger.snapshot()['settled']=='0.02'

@pytest.mark.parametrize('status',[400,401,402,403,404])
def test_fatal_http_stops_once(tmp_path,status):
    calls=[]
    def transport(*args):
        calls.append(1)
        return HTTPResponse(status,b'')
    with pytest.raises(StopError,match='FATAL_HTTP'):
        Client(ledger(tmp_path),transport=transport).call([],'.1')
    assert len(calls)==1

@pytest.mark.parametrize('status',[429,500,503])
def test_retry_ceiling(tmp_path,status):
    calls=[]
    def transport(*args): calls.append(1); return HTTPResponse(status,b'')
    with pytest.raises(ValueError,match='INFRA'):
        Client(ledger(tmp_path),transport=transport).call([],'.1')
    assert len(calls)==2

def test_missing_cost_is_unknown_not_zero(tmp_path):
    led=ledger(tmp_path)
    with pytest.raises(StopError,match='COST_MISSING'):
        Client(led,transport=lambda *a:response(cost=None)).call([],'.1')
    assert led.snapshot()['reserved']=='0.1' and led.snapshot()['settled']=='0'

def test_single_writer_and_atomic_admission(tmp_path):
    led=ledger(tmp_path)
    with pytest.raises(StopError): SpendLedger(tmp_path/'spend.sqlite','other-writer')
    def reserve(i):
        try: led.reserve(str(i),'1'); return 1
        except StopError: return 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        assert sum(pool.map(reserve,range(32)))==16
    assert led.snapshot()['reserved']=='16'

def test_hold_and_generation_reconciliation(tmp_path):
    led=ledger(tmp_path)
    led.hold('phase','3')
    led.reserve('r','2','phase')
    led.receipt('r','gen',{'cost':'.5'})
    with pytest.raises(StopError): led.settle('r','.5','wrong')
    led.settle('r','.5','gen')
    led.settle('r','.5','gen')
    assert led.snapshot()['settled']=='0.5' and led.snapshot()['holds']=='2.5'
    led.close_phase('phase')
    assert led.snapshot()['holds']=='0'

def test_resumed_clients_have_distinct_atomic_reservations(tmp_path):
    led=ledger(tmp_path)
    counter=[]
    def transport(*args):
        counter.append(1)
        return response(generation='gen'+str(len(counter)))
    first=Client(led,transport=transport)
    first.call([],'.1')
    assert first.receipts[0]['generation_id']=='gen1' and first.receipts[0]['provider']=='OpenAI'
    Client(led,transport=transport).call([],'.1')
    rows=led.snapshot()['requests']
    assert len(rows)==2 and len({r['id'] for r in rows})==2
