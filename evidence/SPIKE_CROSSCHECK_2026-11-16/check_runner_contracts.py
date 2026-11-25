"""Execute the frozen pure scorer and transport parser with synthetic inputs.

AST extraction avoids upstream imports. HTTP and environment are replaced
entirely with in-memory fakes; no real environment or credential is read.
"""
import ast
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
from types import SimpleNamespace

PHASE=Path(__file__).resolve().parent
SRC=PHASE/'inputs/spike_1576a8c/src/d4s2'

def load_function(file, name, namespace):
    tree=ast.parse((SRC/file).read_text(encoding='utf-8'))
    node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(SRC/file),'exec'),namespace)
    return namespace[name]

class Response:
    def __init__(self,body): self.body=body
    def __enter__(self): return self
    def __exit__(self,*args): return False
    def read(self): return json.dumps(self.body).encode()

body_box={}
ns={'json':json,
    'os':SimpleNamespace(environ={'DUMMY_ENDPOINT':'https://example.invalid','DUMMY_KEY':'mock-only'}),
    'Request':lambda *args,**kwargs: object(),
    'urlopen':lambda *args,**kwargs: Response(body_box['body'])}
transport=load_function('part_e_runner.py','_live_call',ns)
model={'endpoint_env':'DUMMY_ENDPOINT','endpoint_url':'https://example.invalid',
       'api_key_env':'DUMMY_KEY','model_id':'offline-test'}
out={'method':'Frozen function AST; mocked HTTP/environment; synthetic responses only',
     'provider_content':{},'scorer':{}}
for label,body in [
    ('empty_string',{'choices':[{'message':{'content':''}}],'usage':{'completion_tokens':256}}),
    ('null',{'choices':[{'message':{'content':None}}],'usage':{'completion_tokens':256}}),
    ('missing',{'choices':[{'message':{}}],'usage':{'completion_tokens':256}})]:
    body_box['body']=body
    try:
        content,usage=transport([],model,{'max_output_tokens':256})
        out['provider_content'][label]={'raised':False,'content_length':len(content),'usage_returned':usage}
    except Exception as error:
        out['provider_content'][label]={'raised':True,'exception':type(error).__name__}

classify=load_function('part_e_scorer.py','classify',
                       {'json':json,'Decimal':Decimal,'InvalidOperation':InvalidOperation})
good={'status':'ANSWER','value':'12.5','cited_records':['r1']}
numeric={**good,'value':12.5}
for label,value in [('decimal_string',json.dumps(good)),('numeric_json',json.dumps(numeric)),
                    ('markdown_fence','```json\n'+json.dumps(good)+'\n```'),('empty_string','')]:
    out['scorer'][label]=classify(value,{'gold_value':'12.5','required_records':['r1']},{'r1'})
assert not out['provider_content']['empty_string']['raised']
assert out['provider_content']['null']['exception']=='TypeError'
assert out['scorer']['decimal_string']=='CORRECT_VALUE_AND_CITATION'
(PHASE/'RUNNER_CONTRACT_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
