"""Sole experiment network module; disabled unless a caller explicitly enables B1."""
from dataclasses import dataclass
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

from d4.common import StopError, load_params, canonical

@dataclass(frozen=True)
class HTTPResponse:
    status: int
    body: bytes

def _http(payload, key, timeout):
    request = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',
        data=canonical(payload), headers={'Authorization': 'Bearer '+key, 'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return HTTPResponse(response.status, response.read())
    except urllib.error.HTTPError as exc:
        return HTTPResponse(exc.code, exc.read())

class Client:
    owns_retries = True
    def __init__(self, ledger, transport=None, enable_network=False, receipt_sink=None, params=None):
        self.params = params or load_params()
        self.ledger = ledger
        self.transport = transport
        self.enable_network = enable_network
        self.receipts=[]
        self.external_receipt_sink=receipt_sink
        self.receipt_sink=self._record_receipt
        self.sequence = 0
        self.model_calls = 0

    def _record_receipt(self,row):
        self.receipts.append(row)
        if self.external_receipt_sink:
            self.external_receipt_sink(row)

    def call(self, messages, ceiling, parse=json.loads, phase='build'):
        config = self.params['llm']
        if self.transport is None and not self.enable_network:
            raise StopError('B0_NETWORK_DISABLED')
        key = os.environ.get('OPENROUTER_API_KEY') if self.enable_network else None
        if self.transport is None and not key:
            raise StopError('OPENROUTER_API_KEY_NOT_IN_ENVIRONMENT')
        payload = {'model':config['model'], 'messages':messages, 'max_tokens':config['max_tokens'],
                   'reasoning':{'effort':config['effort']},
                   'provider':{'order':[config['provider']], 'allow_fallbacks':False}}
        last_error = 'NO_RESPONSE'
        for attempt in range(config['attempts']):
            if self.model_calls >= self.params['adjudication']['max_model_calls_per_run']:
                raise ValueError('INFRA:MODEL_CALL_BUDGET')
            self.model_calls += 1
            self.sequence += 1
            reservation = self.ledger.reserve(None, ceiling, phase)
            started = time.monotonic()
            try:
                response = (self.transport or _http)(payload, key, 120)
            except (TimeoutError, OSError):
                # Unknown charges remain reserved; they are never silently treated as zero.
                self.receipt_sink({'reservation_id':reservation,'attempt':attempt+1,'status':'TRANSPORT_UNKNOWN_COST'})
                last_error = 'TRANSPORT_ERROR'
                continue
            if response.status != 200:
                self.receipt_sink({'reservation_id':reservation,'attempt':attempt+1,'status':response.status,
                                   'latency_s':time.monotonic()-started,'cost':None})
                if response.status != 429 and not 500 <= response.status < 600:
                    raise StopError(f'FATAL_HTTP_{response.status}')
                last_error = f'HTTP_{response.status}'
                continue
            try:
                result = json.loads(response.body)
                if not isinstance(result,dict):
                    raise ValueError('ENVELOPE_NOT_OBJECT')
            except (ValueError, TypeError):
                self.receipt_sink({'reservation_id':reservation,'status':'MALFORMED_ENVELOPE','cost':None})
                last_error = 'MALFORMED_ENVELOPE'
                continue
            generation = result.get('id')
            usage = result.get('usage') or {}
            first = (result.get('choices') or [{}])[0] if isinstance(result.get('choices'),list) else {}
            first = first if isinstance(first,dict) else {}
            row = {'reservation_id':reservation,'generation_id':generation,'provider':result.get('provider'),
                   'usage':usage,'latency_s':time.monotonic()-started,'attempt':attempt+1,
                   'finish_reason':first.get('finish_reason'),
                   'max_tokens':config['max_tokens'], 'model':config['model'], 'effort':config['effort']}
            self.ledger.receipt(reservation, generation, usage)
            self.receipt_sink(row)
            if not generation or usage.get('cost') is None:
                raise StopError('GENERATION_OR_USAGE_COST_MISSING')
            self.ledger.settle(reservation, usage['cost'], generation)
            if str(result.get('provider','')).casefold() != config['provider'].casefold():
                raise StopError('PINNED_PROVIDER_MISMATCH')
            try:
                return parse(result['choices'][0]['message']['content'])
            except (ValueError, TypeError, KeyError, IndexError):
                last_error = 'ANSWER_PARSE_FAILED'
        raise ValueError('INFRA:' + last_error)

    def reconcile(self, request_id, generation_id, cost):
        """A generation receipt can settle only its original reservation."""
        self.ledger.settle(request_id, cost, generation_id)

class SessionAdapter:
    """Fresh message lists per call; exactly one retry layer in Client.call.

    Request ceilings must be supplied from measured token/pricing estimates in B1.
    No price or free-cost assumption is embedded in this module.
    """
    owns_retries=True
    def __init__(self,client,request_ceiling):
        self.client,self.request_ceiling=client,request_ceiling

    def _session(self,kind,payload,parse=json.loads):
        prompt=Path(__file__).with_name('prompts').joinpath(kind+'.md').read_text(encoding='utf-8')
        messages=[{'role':'system','content':prompt},{'role':'user','content':canonical(payload).decode('utf-8')}]
        return self.client.call(messages,self.request_ceiling,parse=parse,phase=kind)

    def adjudicate(self,blocks_text,task_context):
        from d4.evidence import validate_decision
        def parse(content):
            rows=json.loads(content)
            if not isinstance(rows,list) or len(rows)!=len(blocks_text): raise ValueError('BATCH_SCHEMA')
            for row in rows: validate_decision(row)
            if {r.get('block_id') for r in rows}!={r['block_id'] for r in blocks_text}: raise ValueError('BATCH_IDS')
            return rows
        return self._session('adjudication' if 'D' in task_context else 'b4e',
                             {'blocks':blocks_text,'context':task_context},parse)

    def text_support(self,quote,optionA,optionB):
        def parse(content):
            row=json.loads(content)
            if not isinstance(row,dict) or row.get('choice') not in ('A','B','undecided'): raise ValueError('TEXT_SCHEMA')
            return row['choice']
        return self._session('text_check',{'quote':quote,'A':optionA,'B':optionB},parse)

    def blind_check(self,blocks_text):
        def parse(content):
            rows=json.loads(content)
            if not isinstance(rows,list) or len(rows)!=len(blocks_text) or any(not isinstance(r,dict) or r.get('fresh_guess') not in ('A','B') for r in rows):
                raise ValueError('BLIND_SCHEMA')
            if {r.get('block_id') for r in rows}!={r['block_id'] for r in blocks_text}: raise ValueError('BLIND_IDS')
            return rows
        return self._session('blind_check',blocks_text,parse)

    def triage(self,units,context,limit):
        def parse(content):
            ids=json.loads(content)
            if not isinstance(ids,list) or len(ids)>limit or len(set(ids))!=len(ids) or not set(ids)<={u['block_id'] for u in units}: raise ValueError('TRIAGE_SCHEMA')
            return ids
        return self._session('triage',{'units':units,'context':context,'limit':limit},parse)

    def verify_local(self,units,context):
        def parse(content):
            rows=json.loads(content)
            if not isinstance(rows,list) or len(rows)!=len(units) or any(not isinstance(r,dict) or r.get('verdict') not in ('SUPPORTED','CONTRADICTED','CANNOT_DETERMINE') for r in rows):
                raise ValueError('LOCAL_SCHEMA')
            if {r.get('unit_id') for r in rows}!={u['block_id'] for u in units}: raise ValueError('LOCAL_IDS')
            return rows
        return self._session('local_verification',{'units':units,'context':context},parse)
