"""Two independent, uncached LibreOffice recalculations on a synthetic fixture."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.workbook import Recalculator
from d4.common import sha256,write_json
root=Path(__file__).resolve().parents[1]
folder=root/'build/native_determinism'
folder.mkdir(exist_ok=True)
source=root/'tests/fixtures/pairs/base.xlsx'
runtime=root/'build/tooling/lo747/LibreOffice/program/soffice.com'
for number in (1,2):
    recalculator=Recalculator(runtime)
    recalculator.recalc(source,folder/f'uncached-{number}.xlsx')
hashes=[sha256(folder/f'uncached-{i}.xlsx') for i in (1,2)]
result={'status':'PASS' if hashes[0]==hashes[1] else 'FAIL','cached':False,
        'independent_profiles':True,'synthetic_input':True,'input_sha256':sha256(source),'outputs':hashes,
        'runtime':Recalculator(runtime).version()}
write_json(root/'build/NATIVE_DETERMINISM_B0.json',result)
print(result)
if result['status']!='PASS': raise SystemExit(1)
