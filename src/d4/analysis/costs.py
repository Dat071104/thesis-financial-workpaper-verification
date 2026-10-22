"""Cost accounting keeps shared cash draws separate from each scientific condition."""
from decimal import Decimal
from statistics import median
from d4.common import load_params

def full_costs(costs):
    required=('fresh','b1','m_adjudication','mr_adjudication','merge')
    if any(costs.get(k) is None for k in required):
        raise ValueError('MISSING_COST_IS_NOT_ZERO')
    c={k:Decimal(str(v)) for k,v in costs.items()}
    return {'M':c['fresh']+c['m_adjudication'],'M_R':c['b1']+c['fresh']+c['mr_adjudication'],
            'FRESH':c['fresh'],'MERGE-AGENT':c['fresh']+c['merge'],
            'incremental_cash':sum(c.values(),Decimal(0))}

def choose_b5_level(arm_costs,round2_costs,round3_costs):
    target=median(arm_costs)
    candidates={2:median(round2_costs),3:median(round3_costs)}
    return min(candidates,key=lambda r:(abs(candidates[r]-target),r))

def b2_budget_count(arm_median,triage_cost,batch_cost,available_batches,params=None):
    maximum=Decimal(str((params or load_params())['b2_lv']['cost_ratio_max']))*Decimal(str(arm_median))
    if Decimal(str(batch_cost))<=0: raise ValueError('REAL_BATCH_COST_REQUIRED')
    return max(0,min(available_batches,int((maximum-Decimal(str(triage_cost)))//Decimal(str(batch_cost)))))
