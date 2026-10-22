import pytest
from d4.common import sha256,StopError
from d4.baselines import run_b5,run_b2,run_merge,run_passthrough
from d4.llm.mock import MockLLM
from d4.llm.tuning import record_edit
from d4.extract import EvidenceIndex

class MissingWorkbook(MockLLM):
    def review(self,*args): return {'status':'claimed success','cost':'0'}

@pytest.mark.recalc
def test_missing_baseline_workbook_falls_back(pair,tmp_path):
    template,base,fresh=pair
    for condition,run in [('chain',lambda out:run_b5('manufacturing_v1_01_cash',base,out,MissingWorkbook())),
                          ('merge',lambda out:run_merge('manufacturing_v1_01_cash',base,fresh,out,MissingWorkbook(),EvidenceIndex())),
                          ('review',lambda out:run_passthrough('manufacturing_v1_01_cash','B1-NEW',base,out,MissingWorkbook()))]:
        out=tmp_path/condition
        report=run(out)
        assert report['status']=='INFRA_FAIL' and sha256(out/'workbook.xlsx')==sha256(base)

def test_fourth_edit_stops_and_b1_is_untunable(tmp_path):
    artifact=tmp_path/'alignment-failure.txt';artifact.write_text('Synthetic alignment failure')
    journal=tmp_path/'tuning.json'
    for i in range(3):
        assert record_edit(journal,'M','alignment failure',artifact,'synthetic diff',0,tmp_path)['edit']==i+1
    with pytest.raises(StopError,match='FOURTH'):
        record_edit(journal,'M','another edit',artifact,'diff',0,tmp_path)
    with pytest.raises(StopError,match='NOT_TUNABLE'):
        record_edit(journal,'B1-NEW','edit',artifact,'diff',0,tmp_path)
