import random
mfg = sorted(["manufacturing_v1_01", "manufacturing_v1_02", "manufacturing_v1_03"])
stf = sorted(["staffing_v1_01", "staffing_v1_02", "staffing_v1_03"])
rng = random.Random(20261007)
dev = rng.choice(mfg)
mfg_rest = [b for b in mfg if b != dev]
pilot = [rng.choice(mfg_rest), rng.choice(stf)]
final = [b for b in mfg_rest if b not in pilot] + [b for b in stf if b not in pilot]
