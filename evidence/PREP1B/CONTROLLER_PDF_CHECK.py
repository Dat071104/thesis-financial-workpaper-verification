"""Independent controller pypdf re-extraction of five seeded sampled D PDFs.
Writes only metadata to PREP1B root; no source text is saved.
"""
from pathlib import Path
import csv,json,random,re,hashlib
from datetime import datetime,timezone,timedelta
from pypdf import PdfReader
ROOT=Path(r'D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\PREP1B')
D=Path(r'D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\inputs')
PATTERNS={
 'comma_decimal_candidates':r'(?<![\w])[-+]?\d+(?:\.\d{3})*,\d{1,2}(?![\w.,\d])',
 'comma_grouped_number_candidates':r'(?<![\w])[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w.,\d])',
 'decimal_point_candidates':r'(?<![\w,.])[-+]?\d+\.\d+(?![\w,.])',
 'parenthesized_negative_candidates':r'\(\s*\d[\d.,\s]*\d?\s*\)',
 'percent_candidates':r'(?<![\w])[-+]?\d[\d., ]*\s*%'
}
def main():
    with (ROOT/'EVID/evid_sample.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=[r for r in csv.DictReader(f) if r['kind']=='pdf']
    chosen=random.Random(20261009).sample(rows,5);checks=[]
    for row in chosen:
        p=D/row['relative_path']; reader=PdfReader(str(p),strict=False)
        pages=[page.extract_text() or '' for page in reader.pages]; text='\n'.join(pages)
        stats={'pages':len(pages),'nonempty_pages':sum(bool(t.strip()) for t in pages),'characters':len(text)}
        stats.update({k:len(re.findall(pattern,text)) for k,pattern in PATTERNS.items()})
        stats['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
        mismatch={k:{'observed':v,'expected':row[k]} for k,v in stats.items() if str(v)!=row[k]}
        garble=len(re.findall(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',text))+text.count('\ufffd')
        markers=sum(text.count(s) for s in ('\ufffd','Ã','Â','â€','ï»¿'))
        checks.append({'file':row['relative_path'],'result':'PASS' if not mismatch else 'FAIL','metadata':stats,'mismatches':mismatch,'garble_control_replacement':garble,'mojibake_markers':markers,'worker_table_status':row['table_row_status_manual'],'text_layout_scope':'Text layer re-extracted; no rendering/OCR; no claim of lossless PDF fidelity'})
        lines=[s.strip() for s in text.splitlines() if s.strip()]
        print(json.dumps({'file':row['relative_path'],'result':checks[-1]['result'],'pages':stats['pages'],'nonempty_pages':stats['nonempty_pages'],'table_status':row['table_row_status_manual']}))
        print('Bounded extraction layout review (not saved):')
        for s in lines[:8]:print(s[:180])
    rec={'generated_at':datetime.now(timezone(timedelta(hours=7))).isoformat(),'task':'T9','label':'V-pdf','seed':20261009,'sample_count':5,'implementation':'controller standalone pypdf read; worker measurement regex definitions replicated; worker extractor not imported','checks':checks,'status':'PASS' if all(r['result']=='PASS' for r in checks) else 'FAIL'}
    (ROOT/'CONTROLLER_PDF_CHECK.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Overall',rec['status'])
if __name__=='__main__':main()
