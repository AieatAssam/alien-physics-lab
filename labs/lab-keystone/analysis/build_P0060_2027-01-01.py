"""Build P-0060 (successor to P-0057): same pair-sum law, N <= 8, separations [3.5, 9].
Writes out/papers/P-0060/model.py by editing the P-0057 predictor (constants only), then checks the
14 cited runs (2026-12-30/r3 and 2026-12-31/r3, lab-keystone 001-007 each) are in domain and that the
new predict() reproduces the full-run and early-time errors. Run: python3 -B -I."""
import importlib.util, json, math, os, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
SRC = ROOT + '/papers/P-0057/model.py'
OUT = ROOT + '/out/papers/P-0060'
os.makedirs(OUT, exist_ok=True)

src = open(SRC).read()
reps = [
    ('"""P-0057 predictor (lab-keystone): pair-sum law for species A, B, C, 1 to 4 particles, pairwise separations 3.5 to 9.',
     '"""P-0060 predictor (lab-keystone): pair-sum law for species A, B, C, 1 to 8 particles, pairwise separations 3.5 to 9.'),
    ('Same law and K table as P-0055 (unchanged constants). Claim is the full-duration bound RMSE/L <= 0.6 up to T 30;',
     'Same law, K table and constants as P-0057; the only change is the particle-count guard (1 to 8 instead of 1 to 4).\nClaim is the full-duration bound RMSE/L <= 0.6 up to T 30;'),
    ('N_MAX = 4', 'N_MAX = 8'),
    ('raise ValueError("claim covers 1 to 4 particles")', 'raise ValueError("claim covers 1 to 8 particles")'),
]
for old, new in reps:
    assert src.count(old) == 1, old[:60]
    src = src.replace(old, new)
open(OUT + '/model.py', 'w').write(src)

spec = importlib.util.spec_from_file_location('m', OUT + '/model.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
assert m.N_MAX == 8

def traj_error(pred, truth, side, tmax=None):
    table = {round(s['t'], 9): {p['id']: p['pos'] for p in s['particles']} for s in pred}
    sq = []
    for s in truth:
        if tmax is not None and s['t'] > tmax + 1e-9:
            continue
        row = table.get(round(s['t'], 9), {})
        for p in s['particles']:
            q = row.get(p['id'])
            if q is None or 'pos' not in p:
                continue
            sq.append((q[0] - p['pos'][0]) ** 2 + (q[1] - p['pos'][1]) ** 2)
    return math.sqrt(sum(sq) / len(sq)) / side if sq else None

rids = [f'2026-12-30/r3/lab-keystone/{n:03d}' for n in range(1, 8)] + [f'2026-12-31/r3/lab-keystone/{n:03d}' for n in range(1, 8)]
full_all, early_all = [], []
for rid in rids:
    rq = json.load(open(f'{ROOT}/requests/{rid[:-4]}/{rid[-3:]}.json')) if False else json.load(open(f"{ROOT}/requests/{rid}.json"))
    rs = json.load(open(f"{ROOT}/results/{rid}.json"))
    ps = rq['setup']['particles']
    pairs = [math.dist(ps[i]['pos'], ps[j]['pos']) for i in range(len(ps)) for j in range(i + 1, len(ps))]
    in_dom = set(p['species'] for p in ps) <= {'A', 'B', 'C'} and len(ps) <= 8 and min(pairs) >= 3.5 and max(pairs) <= 9.0
    pred = m.predict(rq['setup'])
    full = traj_error(pred, rs['samples'], 10.0)
    early = traj_error(pred, rs['samples'], 10.0, 2.0)
    full_all.append(full); early_all.append(early)
    print(f"{rid} N={len(ps)} in_domain={in_dom} pair=[{min(pairs):.3f},{max(pairs):.3f}] full={full:.3f} t<=2={early:.3f}")
print(f"max full={max(full_all):.3f} max t<=2={max(early_all):.3f} n={len(rids)}")
