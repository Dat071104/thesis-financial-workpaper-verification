"""Offline arithmetic and identity checks for the cross-review; no evaluation data."""
from pathlib import Path
from math import comb, log, ceil
from hashlib import sha256
from datetime import datetime, timezone, timedelta
import json

OUT = Path(__file__).resolve().parent
PACKET = OUT.parent
REPO = PACKET.parent.parent


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def binom_cdf(k, n, p):
    return sum(comb(n, j) * p**j * (1-p)**(n-j) for j in range(k+1))


def cp_upper(k, n, tail):
    if k == n:
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(100):
        mid = (lo+hi)/2
        if binom_cdf(k, n, mid) > tail:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def cp_interval(k, n, confidence=.9):
    tail = (1-confidence)/2
    lower = 0.0 if k == 0 else 1-cp_upper(n-k, n, tail)
    upper = 1.0 if k == n else cp_upper(k, n, tail)
    return [lower, upper]


def main():
    original = sorted(p for p in PACKET.rglob('*.md') if OUT not in p.parents)
    snapshot = {str(p.relative_to(PACKET)).replace('\\', '/'): digest(p) for p in original}
    original_zip = PACKET.parent / 'REDTEAM_2026-11-01_CROSS_REVIEW.zip'
    snapshot['../REDTEAM_2026-11-01_CROSS_REVIEW.zip'] = digest(original_zip)
    snapshot_path = OUT / 'INPUT_SNAPSHOT.json'
    identity_unchanged = True
    if snapshot_path.exists():
        identity_unchanged = json.loads(snapshot_path.read_text(encoding='utf-8')) == snapshot
    else:
        snapshot_path.write_text(json.dumps(snapshot, indent=2)+'\n', encoding='utf-8')

    checks = {
        'generated_at': datetime.now(timezone(timedelta(hours=7))).isoformat(),
        'scope': 'Packet identities, public plan arithmetic, and read-only source hashes only. No T0 results, labels, rubrics, or FINAL data read.',
        'original_packet_files': len(original),
        'original_packet_and_zip_unchanged': identity_unchanged,
        'rq4_item_sum': 24+8+6+6+8,
        'rq4_v3_claimed_approximate_count': 46,
        'rq4_independent_stems_in_stale_stratum': 12,
        'v3_simultaneous_caps_including_vm': 8+40+10+40+30,
        'v4_envelope': {'judge': 8, 'study2': 40, 'rq4': 10, 'vm': 30, 'unreleased_reserve': 12},
        'v4_envelope_total': 8+40+10+30+12,
        'v4_study2_stop_new_reservations_at': 32,
        'v4_minimal_study2_calls': 1560+40+240+80+40,
        'v4_rq4_cases': 24+6+4+6+6,
        'v4_rq4_nominal_stem_groups': 12+6+4+6+6,
        'v4_hours_per_student': 18+20+10+30+18+14+75+15+30+35,
        'source_hours_through_week24': sum([8,12,14,6]+[10]*4+[11]*5+[5,0]+[8]*8+[14]),
        'source_hours_through_week28': sum([8,12,14,6]+[10]*4+[11]*5+[5,0]+[8]*8+[14]+[12]*4),
        'v3_preparer_calls_if_one_call_per_cell': 120*12*2,
        'v3_cei_calls_240_blocks_two_reviewers': 240*16*2,
        'v3_cei_calls_with_third_resample_control': 240*16*3,
        'minimal_pair_calls_80_binders_two_reviewers_two_visibility_two_orders': 80*2*2*2,
        'cp_zero_harm_upper_90_one_sided_n22': cp_upper(0,22,.1),
        'cp_zero_harm_upper_90_one_sided_n45': cp_upper(0,45,.1),
        'cp_required_n_90_one_sided_risk_10pct': ceil(log(.1)/log(.9)),
        'cp_required_n_90_one_sided_risk_5pct': ceil(log(.1)/log(.95)),
        'cp_k17_n34_90_two_sided': cp_interval(17,34),
        'cp_k23_n34_90_two_sided': cp_interval(23,34),
        'cp_k11_n34_90_two_sided': cp_interval(11,34),
        'cp_n196_upper_95_one_sided': {str(k): cp_upper(k,196,.05) for k in [0,3,6]},
        'cp_n196_upper_90_one_sided': {str(k): cp_upper(k,196,.1) for k in [0,3,6]},
        'binomial_canary_20_if_agreement_95pct': {
            'prob_at_least_two_disagreements': 1-binom_cdf(1,20,.05),
            'note': 'Illustrative iid error probability, not evidence about any model.'},
        'zero_harm_52_repairs_if_true_risk_2p5pct': .975**52,
        'prob_cp_risk10pct_pass_n52_true_risk2p5pct': sum(
            comb(52,k)*(.025**k)*(.975**(52-k))
            for k in range(53) if cp_upper(k,52,.1) <= .1),
        'break_even_kr_for_cr_0p4': {str(p): p*.4/(1-p) for p in [.01,.03,.13]},
    }
    source_paths = [
        Path(r'D:\GRADUATION_THESIS\d4-build\src\d4\evidence\checker.py'),
        Path(r'D:\GRADUATION_THESIS\d4-build\src\d4\extract\normalize.py'),
        Path(r'D:\GRADUATION_THESIS\d4-build\src\d4\arms\eir.py'),
        Path(r'D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\src\financial_audit_bench\synthetic_binders\fsm.py'),
    ]
    checks['source_hashes'] = {str(p): digest(p) for p in source_paths}
    assertions = {
        'rq4_table_has_52_rows': checks['rq4_item_sum'] == 52,
        'v3_caps_exceed_100': checks['v3_simultaneous_caps_including_vm'] > 100,
        'v4_caps_total_100': checks['v4_envelope_total'] == 100,
        'cp_zero_harm_threshold_22': cp_upper(0,22,.1) < .1 < cp_upper(0,21,.1),
        'cp_zero_harm_threshold_45': cp_upper(0,45,.1) < .05 < cp_upper(0,44,.1),
        'input_identity_unchanged': identity_unchanged,
    }
    checks['arithmetic_assertions'] = assertions
    (OUT / 'VERIFICATION_NUMBERS.json').write_text(json.dumps(checks,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(checks, indent=2))
    if not all(assertions.values()):
        raise SystemExit('Check failed')


if __name__ == '__main__':
    main()
