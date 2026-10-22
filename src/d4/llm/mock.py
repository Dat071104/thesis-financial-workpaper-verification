"""Deterministic LLM sessions including adversarial malformed responses."""
import json
from d4.common import digest

class MockLLM:
    owns_retries = False
    def __init__(self, mode='abstain', answers=None):
        self.mode, self.answers, self.calls = mode, list(answers or []), []

    def _record(self, kind, payload):
        def compact(value):
            if isinstance(value,dict):
                return {k:({'record_count':len(v),'sha256':getattr(v,'sha256',None) or digest(v)} if k=='D' and isinstance(v,list) else compact(v)) for k,v in value.items()}
            if isinstance(value,list): return [compact(v) for v in value]
            return value
        payload=compact(payload)
        self.calls.append({'id':'mock-'+digest([kind,payload,len(self.calls)])[:16], 'session':kind,
            'time':'2000-01-01T00:00:00Z','tokens_in':0,'tokens_out':0,'cost':'0',
            'latency_s':0,'finish_reason':'stop', 'payload':payload})

    def adjudicate(self, blocks_text, task_context):
        self._record('adjudication', {'blocks':blocks_text,'context':task_context})
        if self.answers:
            return self.answers.pop(0)
        if self.mode == 'invalid_json': return '{'
        decisions = []
        for block in blocks_text:
            row = {'block_id':block['block_id'],'forced_choice':'A','verdict':'CANNOT_DETERMINE',
                   'evidence_level':'NONE','self_confidence':'LOW','evidence_type':'VALUE','citations':[]}
            if self.mode == 'missing_choice': row.pop('forced_choice')
            if self.mode in ('wrong_file','missing_citation'):
                row.update(verdict='A_SUPPORTED', evidence_level='STRONG',self_confidence='HIGH')
                if self.mode == 'wrong_file':
                    row['citations']=[{'file':'not-in-D.pdf','page_or_sheet':'1','cell_or_line':'1','quote':'fabricated'}]
            decisions.append(row)
        return decisions

    def text_support(self, quote, optionA, optionB):
        self._record('text_support', {'quote':quote,'A':optionA,'B':optionB})
        return 'undecided'

    def blind_check(self, blocks_text):
        self._record('blind_check',blocks_text)
        return [{'block_id':b['block_id'],'fresh_guess':'A'} for b in blocks_text]

    def review(self, workbook_path, output_path, context):
        import shutil
        self._record('review', {'input_hash':__import__('d4.common',fromlist=['sha256']).sha256(workbook_path),'context':context})
        shutil.copyfile(workbook_path, output_path)
        return {'status':'MOCK_NO_CHANGE','cost':'0'}

    def triage(self, units, context, limit):
        self._record('triage',{'units':units,'context':context,'limit':limit})
        return [u['block_id'] for u in units[:limit]]

    def verify_local(self, units, context):
        self._record('local_verification',{'units':units,'context':context})
        return [{'unit_id':u['block_id'],'verdict':'CANNOT_DETERMINE','evidence_level':'NONE',
                 'self_confidence':'LOW','evidence_type':'VALUE','citations':[]} for u in units]
