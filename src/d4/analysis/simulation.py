"""Synthetic-only validation and configurable G-POWER planning engine."""
from collections import Counter
import numpy as np
from d4.common import load_params
from .inference import sign_flip, inversion_ci, e4_label

def coverage_simulation(repetitions=2000,params=None):
    params = params or load_params()
    rng = np.random.default_rng(params['seeds']['power'])
    covered,null_rejected = 0,0
    truth = params['analysis']['target_effect']
    for _ in range(repetitions):
        denominators = rng.integers(1,6,size=8).astype(float)
        # Independent symmetric bounded errors satisfy the declared sign-flip null.
        noise = rng.uniform(-.25,.25,size=8)*denominators
        d = truth*denominators+noise
        interval = inversion_ci(d,denominators,params=params)
        covered += interval['lower']<=truth<=interval['upper']
        null_rejected += sign_flip(noise,denominators,params=params)['p']<=params['analysis']['alpha_one_sided']
    return {'synthetic_only':True,'repetitions':repetitions,'nominal':params['analysis']['confidence'],
            'coverage':covered/repetitions,'coverage_pass':covered/repetitions>=params['analysis']['coverage_min'],
            'null_size_one_sided':null_rejected/repetitions,
            'assumptions':'Independent symmetric task errors; fixed tasks; no claim outside this generator.'}

def g_power(config,params=None):
    """Final-design dimensions are explicit; no PILOT/FINAL file is opened.

    The analyst supplies rates, task variance, repetition correlation, human
    error assumptions, route eligibility, augmentation, and cost ceilings.
    B0 runs only a synthetic config. Missing final-design inputs are rejected.
    """
    params = params or load_params()
    required = {'baseline_cr','baseline_kr','target_effect','task_sd','repeat_correlation',
                'human_error','route_m_go','route_mr_go','instances','criteria_per_task','error_fraction',
                'method_cost','competitor_cost','cost_ratio_max','severe_harm_lower','synthetic_only'}
    if required-set(config):
        raise ValueError('POWER_CONFIG_INCOMPLETE:'+','.join(sorted(required-set(config))))
    if not config['route_m_go'] and not config['route_mr_go']:
        return {'status':'NO_ELIGIBLE_ARM','synthetic_only':config['synthetic_only']}
    cfg = params['analysis']
    rng = np.random.default_rng(params['seeds']['power'])
    labels,correction_rejections,raw = Counter(),0,[]
    selected = 'M' if config['route_m_go'] else 'M_R'
    for i in range(cfg['power_repetitions']):
        n,r = cfg['final_tasks'],cfg['repetitions_per_task']
        total = config['criteria_per_task']*config['instances']
        e = rng.binomial(total,config['error_fraction'],size=n).astype(float)
        c = total-e
        task_effect = rng.normal(0,config['task_sd'],size=n)
        cr = np.clip(config['baseline_cr']+task_effect,0,1)
        method_cr = np.clip(cr+config['target_effect'],0,1)
        # Shared uniforms create positive within-task repetition dependence.
        shared = rng.random((n,total))
        d = np.zeros(n)
        k = np.zeros(n)
        for _ in range(r):
            independent = rng.random((n,total))
            use_shared = rng.random((n,total))<config['repeat_correlation']
            u = np.where(use_shared,shared,independent)
            for t in range(n):
                observed_x = (u[t,:int(e[t])]<method_cr[t]).astype(int)
                observed_b = (u[t,:int(e[t])]<cr[t]).astype(int)
                # Explicit synthetic human error model; labels remain clustered by task.
                flip = rng.random(len(observed_x))<config['human_error']
                observed_x[flip] = 1-observed_x[flip]
                d[t] += (observed_x-observed_b).sum()/r
                kb = rng.binomial(int(c[t]),config['baseline_kr'])
                kx = rng.binomial(int(c[t]),config['baseline_kr'])
                k[t] += (kx-kb)/r
        p = sign_flip(d,e,params=params)
        ci_cr,ci_kr = inversion_ci(d,e,params=params),inversion_ci(k,c,params=params)
        result = e4_label(ci_cr,ci_kr,config['severe_harm_lower'],params=params)
        labels[result['label']] += 1
        correction_rejections += p['p'] is not None and p['p']<=cfg['alpha_one_sided']
        raw.append({'rep':i,'d':d.tolist(),'errors':e.tolist(),'k':k.tolist(),'correct':c.tolist(),
                    'label':result['label'],'p':p['p']})
    return {'status':'OK','synthetic_only':config['synthetic_only'],'selected_arm':selected,
            'competitor':'B2-LV','budget_eligible':config['competitor_cost']<=config['cost_ratio_max']*config['method_cost'],
            'power_correction':correction_rejections/cfg['power_repetitions'],
            'label_probabilities':{key:value/cfg['power_repetitions'] for key,value in sorted(labels.items())},
            'config':config,'raw':raw,
            'limitations':'Synthetic planning model. Injected-error and Holm families require separately specified contrast effects; no alpha is transferred.'}
