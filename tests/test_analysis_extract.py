import pytest
import numpy as np
from openpyxl import Workbook
from reportlab.pdfgen import canvas
from d4.extract import extract_files
from d4.workbook import save
from d4.analysis import sign_flip,inversion_ci,cluster_bootstrap,holm,e4_label,metrics,omp
from d4.analysis.simulation import coverage_simulation

def test_extraction_addresses_pdf_and_xlsx(tmp_path):
    workbook=Workbook()
    workbook.active.title='Evidence'
    workbook.active.append(['2024'])
    workbook.active.append(['Account','Amount'])
    workbook.active.append(['Cash',15])
    save(workbook,tmp_path/'source.xlsx')
    pdf=canvas.Canvas(str(tmp_path/'source.pdf'))
    pdf.drawString(40,750,'Cash 2024 amount 15')
    pdf.save()
    (tmp_path/'unsupported.bin').write_bytes(b'not a source format')
    index=extract_files([tmp_path/'source.xlsx',tmp_path/'source.pdf',tmp_path/'unsupported.bin'],tmp_path,{'source.xlsx':2})
    assert index.at('source.xlsx','Evidence','B3')[0].column_header=='Amount'
    assert index.at('source.xlsx','Evidence','B3')[0].title_block=='2024'
    assert index.lookup('Cash 2024')[0]['page_or_sheet']=='1'
    assert index.failures==({'file':'unsupported.bin','reason':'UNSUPPORTED_FORMAT'},)

@pytest.mark.synthetic
def test_hand_calculation_and_ci_inversion():
    d=[1,1,1]; e=[2,2,2]
    assert sign_flip(d,e)['p']==.125
    assert sign_flip(d,e)['estimate']==.5
    assert inversion_ci(d,e)['lower']==-1 and inversion_ci(d,e)['upper']==1
    d=[1,0,-1,2,1,2,0,1];e=[2]*8
    ci=inversion_ci(d,e)
    for delta in np.linspace(-.9,.9,31):
        accepted=sign_flip(d,e,delta,'two-sided')['p']>.05
        assert accepted==(ci['lower']<=delta<=ci['upper'])
    assert cluster_bootstrap(d,e)==cluster_bootstrap(d,e)

def test_zero_errors_holm_and_metrics():
    assert sign_flip([0,0],[0,0])['status']=='ZERO_DENOMINATOR'
    assert inversion_ci([0],[0])['lower'] is None
    with pytest.raises(ValueError): sign_flip([1],[0])
    adjusted=holm({'a':.01,'b':.04,'c':.2},alpha=.05)
    assert adjusted['a']['reject'] and not adjusted['b']['reject']
    assert metrics([0,0,1],[0,1,0],[1,0,1],[1,1,1])['FSRM_count']==1
    assert omp([0,1,0],[1,0,0])==[1,1,0]

@pytest.mark.parametrize('cr,kr,severe,label',[
 ((.025,.01,.04),(0,-.02,0),0,'NEGATIVE-NO-MEANINGFUL-GAIN'),
 ((.10,.01,.2),(0,-.02,.08),0,'INCONCLUSIVE'),
 ((.10,.01,.2),(0,-.02,.01),0,'POSITIVE'),
 ((.10,.01,.2),(.03,.01,.05),0,'NEGATIVE-HARM')])
def test_e4_examples(cr,kr,severe,label):
    def interval(value): return dict(zip(('estimate','lower','upper'),value),status='OK')
    assert e4_label(interval(cr),interval(kr),severe)['label']==label

@pytest.mark.synthetic
def test_ci_coverage_only_synthetic():
    result=coverage_simulation(2000)
    assert result['coverage_pass'] and result['coverage']>=.93
