"""Run the preregistered synthetic checks; never load real criterion outcomes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.common import write_json,load_params,sha256
from d4.analysis.simulation import coverage_simulation,g_power

root=Path(__file__).resolve().parents[1]
output=root/'build/synthetic'
output.mkdir(exist_ok=True)
params=load_params()
coverage=coverage_simulation(params['analysis']['power_repetitions'],params)
write_json(output/'CI_COVERAGE.json',coverage)
print('Coverage:',coverage,flush=True)
config={'baseline_cr':.3,'baseline_kr':.01,'target_effect':params['analysis']['target_effect'],
        'task_sd':.03,'repeat_correlation':.5,'human_error':0.,'route_m_go':True,'route_mr_go':True,
        'instances':1,'criteria_per_task':12,'error_fraction':.15,'method_cost':.1,
        'competitor_cost':.11,'cost_ratio_max':1.2,'severe_harm_lower':0.,'synthetic_only':True}
write_json(output/'POWER_CONFIG.json',config)
result=g_power(config,params)
raw=result.pop('raw')
write_json(output/'POWER_RAW.json',raw)
write_json(output/'POWER_RESULT.json',result)
write_json(output/'PROVENANCE.json',{'params_sha256':sha256(root/'src/d4/params.yaml'),
    'config_sha256':sha256(output/'POWER_CONFIG.json'),'synthetic_only':True,'repetitions':params['analysis']['power_repetitions']})
print('Power:',result,flush=True)
