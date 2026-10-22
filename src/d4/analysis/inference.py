"""Task-cluster inference. Builder validation uses synthetic outcomes exclusively."""
from functools import lru_cache
import numpy as np

from d4.common import load_params

def _arrays(d, e):
    d, e = np.asarray(d,dtype=float), np.asarray(e,dtype=float)
    if d.ndim != 1 or e.shape != d.shape or not np.isfinite(d).all() or not np.isfinite(e).all():
        raise ValueError('INVALID_TASK_VECTORS')
    if (e < 0).any() or ((e == 0) & (d != 0)).any():
        raise ValueError('INVALID_DENOMINATOR')
    return d,e

@lru_cache(maxsize=8)
def _signs(n, exact_max, simulations, seed):
    if n <= exact_max:
        bits = (np.arange(2**n,dtype=np.uint64)[:,None] >> np.arange(n,dtype=np.uint64)) & 1
        signs = (bits.astype(np.int8)*2 - 1)
        exact = True
    else:
        rng = np.random.default_rng(seed)
        half = rng.integers(0,2,size=((simulations+1)//2,n),dtype=np.int8)*2-1
        signs = np.concatenate((half,-half),axis=0)[:simulations]
        exact = False
    signs.setflags(write=False)
    return signs,exact

def sign_flip(d, e, delta=0, alternative='greater', params=None):
    params = params or load_params()
    d,e = _arrays(d,e)
    if not len(d) or not e.sum():
        return {'estimate':None,'p':None,'status':'ZERO_DENOMINATOR'}
    cfg = params['analysis']
    signs,exact = _signs(len(d),cfg['exact_max_tasks'],cfg['sign_flips'],params['seeds']['inference'])
    residual = d-delta*e
    observed = residual.sum()
    simulated = signs @ residual
    tolerance = np.finfo(float).eps*max(1,abs(observed))*len(d)*8
    if alternative == 'greater':
        count = np.count_nonzero(simulated >= observed-tolerance)
    elif alternative == 'less':
        count = np.count_nonzero(simulated <= observed+tolerance)
    elif alternative == 'two-sided':
        count = np.count_nonzero(np.abs(simulated) >= abs(observed)-tolerance)
    else:
        raise ValueError('INVALID_ALTERNATIVE')
    p = count/len(signs) if exact else (count+1)/(len(signs)+1)
    return {'estimate':float(d.sum()/e.sum()),'p':float(p),'exact':exact,'flips':len(signs),'status':'OK'}

def inversion_ci(d,e,confidence=None,bounds=(-1.,1.),params=None):
    """Invert both monotone one-sided sign-flip tests via subset-ratio order statistics.

    For a flip subset S, the upper-tail comparison is sum_S(d-delta*e)<=0.
    Its change point is sum_S(d)/sum_S(e). This avoids a heuristic grid or
    assuming smooth p-values. Confidence bounds respect the rate-difference domain.
    """
    params = params or load_params()
    cfg = params['analysis']
    confidence = cfg['confidence'] if confidence is None else confidence
    d,e = _arrays(d,e)
    if not len(d) or not e.sum():
        return {'estimate':None,'lower':None,'upper':None,'status':'ZERO_DENOMINATOR'}
    signs,exact = _signs(len(d),cfg['exact_max_tasks'],cfg['sign_flips'],params['seeds']['inference'])
    subset = (signs < 0).astype(float)
    denominators = subset @ e
    numerators = subset @ d
    ratios = numerators[denominators>0]/denominators[denominators>0]
    zero = int(np.count_nonzero(denominators==0))
    alpha_tail = (1-confidence)/2
    # Reject at p <= alpha; the added-one Monte Carlo correction is inverted too.
    required = int(np.floor(alpha_tail*(len(signs)+(0 if exact else 1)) - zero - (0 if exact else 1)))
    if required < 0:
        lower,upper = bounds
    elif required >= len(ratios):
        raise ValueError('INVALID_CONFIDENCE')
    else:
        partition = np.partition(ratios,[required,len(ratios)-1-required])
        lower = max(bounds[0],float(partition[required]))
        upper = min(bounds[1],float(partition[len(ratios)-1-required]))
    return {'estimate':float(d.sum()/e.sum()),'lower':lower,'upper':upper,'confidence':confidence,
            'exact':exact,'status':'OK','method':'sign-flip test inversion'}

def cluster_bootstrap(d,e,params=None):
    params = params or load_params()
    d,e = _arrays(d,e)
    if not len(d) or not e.sum():
        return {'lower':None,'upper':None,'status':'ZERO_DENOMINATOR'}
    cfg = params['analysis']
    rng = np.random.default_rng(params['seeds']['inference'])
    indices = rng.integers(0,len(d),size=(cfg['bootstrap_samples'],len(d)))
    denominator = e[indices].sum(axis=1)
    valid = denominator > 0
    draws = d[indices].sum(axis=1)[valid]/denominator[valid]
    if not len(draws):
        return {'lower':None,'upper':None,'status':'NO_VALID_DRAWS'}
    alpha = 1-cfg['confidence']
    lower,upper = np.quantile(draws,[alpha/2,1-alpha/2])
    return {'lower':float(lower),'upper':float(upper),'samples':int(valid.sum()),
            'zero_denominator_draws':int((~valid).sum()),'status':'OK'}

def holm(pvalues,alpha=None,params=None):
    cfg = (params or load_params())['analysis']
    alpha = cfg['alpha_holm'] if alpha is None else alpha
    if any(p is None or not 0 <= p <= 1 for p in pvalues.values()):
        raise ValueError('INVALID_P_VALUE')
    ordered = sorted(pvalues,key=lambda k:(pvalues[k],k))
    result,maximum = {},0.
    for rank,key in enumerate(ordered):
        maximum = max(maximum,min(1.,(len(ordered)-rank)*pvalues[key]))
        result[key] = {'p':pvalues[key],'adjusted_p':maximum,'reject':maximum<=alpha}
    return result

def e4_label(cr, kr, severe_lower=None, evaluator_valid=True, params=None):
    cfg = (params or load_params())['analysis']
    if not evaluator_valid or any(x.get('status')!='OK' for x in (cr,kr)):
        return {'label':'BLOCKED','reason':'INVALID_EVALUATOR_OR_INFRASTRUCTURE'}
    if kr['lower'] > 0 or (severe_lower is not None and severe_lower > 0):
        return {'label':'NEGATIVE-HARM','reason':'HARM_LOWER_BOUND_POSITIVE'}
    cr_positive = cr['lower']>0 and cr['estimate']>=cfg['mme_cr']
    safety = kr['upper']<=cfg['nim_kr'] and severe_lower is not None and severe_lower<=0
    if cr_positive and safety:
        return {'label':'POSITIVE','h2_correction_eligible':True}
    if cr['upper']<cfg['mme_cr']:
        return {'label':'NEGATIVE-NO-MEANINGFUL-GAIN','h2_correction_eligible':cr['lower']>0}
    reason = ('SEVERITY-UNAVAILABLE' if severe_lower is None else
              'GAIN-SAFETY-UNRESOLVED' if cr_positive else
              'GAIN-SIZE-UNCERTAIN' if cr['lower']>0 else 'UNDERPOWERED')
    return {'label':'INCONCLUSIVE','reason':reason,'h2_correction_eligible':cr['lower']>0}

def metrics(z0,zr,zf,zx):
    """Common eligible criterion arrays; missing values must be filtered by the analyst."""
    arrays = [np.asarray(v,dtype=float) for v in (z0,zr,zf,zx)]
    if len({a.shape for a in arrays})!=1 or any(a.ndim!=1 or not np.isin(a,[0,1]).all() for a in arrays):
        raise ValueError('BINARY_COMMON_COHORT_REQUIRED')
    z0,zr,zf,zx = [a.astype(int) for a in arrays]
    errors,correct = z0==0,z0==1
    ratio = lambda numerator,denominator: float(numerator/denominator) if denominator else None
    fsrm = int(np.count_nonzero(errors & (zr==0) & (zf==1)))
    error_count,correct_count = int(errors.sum()),int(correct.sum())
    return {'CR':ratio(np.count_nonzero(errors & (zx==1)),error_count),
            'KR':ratio(np.count_nonzero(correct & (zx==0)),correct_count),
            'FFP':ratio(np.count_nonzero(errors & (zf==1)),error_count),
            'H_CR':ratio(np.count_nonzero(errors & (zf==1)&(zr==0))-np.count_nonzero(errors & (zf==0)&(zr==1)),error_count),
            'G_R':ratio(fsrm,error_count),'FSRM_count':fsrm,
            'REVERT_RISK':int(np.count_nonzero(errors & (zr==1)&(zf==0))),
            'KR_RECOV':int(np.count_nonzero(correct & (zr==0)&(zf==1)))}

def omp(z0,zf):
    if len(z0)!=len(zf) or any(v not in (0,1) for v in list(z0)+list(zf)):
        raise ValueError('BINARY_MATCHED_INPUTS_REQUIRED')
    return [max(a,b) for a,b in zip(z0,zf)]
