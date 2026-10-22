"""Static boundary proof for the delivered Python source; not a read-history proof."""
from pathlib import Path
import ast
import json
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.common import write_json

root=Path(__file__).resolve().parents[1]
findings=[]
network=[]
environment=[]
for path in sorted((root/'src').rglob('*.py')):
    relative=path.relative_to(root).as_posix()
    text=path.read_text(encoding='utf-8')
    tree=ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node,(ast.Import,ast.ImportFrom)):
            names=[x.name for x in node.names] if isinstance(node,ast.Import) else [node.module or '']
            if any(n.split('.')[0] in ('urllib','requests','httpx','aiohttp','socket') for n in names):
                network.append({'path':relative,'line':node.lineno,'imports':names})
                if relative!='src/d4/llm/client.py': findings.append('NETWORK_IMPORT_OUTSIDE_CLIENT:'+relative)
            if any('dotenv' in n for n in names): findings.append('DOTENV_IMPORT:'+relative)
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr in ('open','read_text','read_bytes'):
            if any(isinstance(a,ast.Constant) and isinstance(a.value,str) and a.value.lower().endswith('.env') for a in node.args):
                findings.append('ENV_FILE_READ:'+relative)
    for i,line in enumerate(text.splitlines(),1):
        if 'os.environ' in line:
            environment.append({'path':relative,'line':i,'kind':'environment variable access'})
            if relative!='src/d4/llm/client.py': findings.append('ENV_READ_OUTSIDE_CLIENT:'+relative)
    if re.search(r'sk-or-v1-[A-Za-z0-9]{20,}',text): findings.append('CREDENTIAL_LITERAL:'+relative)
result={'status':'PASS' if not findings else 'FAIL','findings':findings,'network_boundary':network,
        'environment_access':environment,'actual_key_values_read_by_builder':False,
        'scope':'Delivered src only; source artifacts read exclusively through the certified DEV receipt. This static check does not prove runtime access history.',
        'B0_network_policy':'Client defaults to disabled network; full DEV suite uses MockLLM; transport tests use injected in-memory responses.'}
write_json(root/'build/GREP_PROOF_B0.json',result)
print(json.dumps(result,indent=2))
if findings: raise SystemExit(1)
