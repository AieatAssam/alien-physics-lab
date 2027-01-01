"""Score 2026-12-31/r3 lab-keystone runs 001-007 against the P-0057 predict() (N_MAX lifted to 8, audit only).
Reports full-run RMSE/L, t<=2 and t<=10 errors, using the official traj_error definition. Run: python3 -B -I."""
import importlib.util, json, math, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('m', ROOT + '/papers/P-0057/model.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.N_MAX = 8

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

for n in range(1, 8):
    rq = json.load(open(f'{ROOT}/requests/2026-12-31/r3/lab-keystone/{n:03d}.json'))
    rs = json.load(open(f'{ROOT}/results/2026-12-31/r3/lab-keystone/{n:03d}.json'))
    pred = m.predict(rq['setup'])
    full = traj_error(pred, rs['samples'], 10.0)
    e2 = traj_error(pred, rs['samples'], 10.0, 2.0)
    e10 = traj_error(pred, rs['samples'], 10.0, 10.0)
    sp = ''.join(p['species'] for p in rq['setup']['particles'])
    print(f"{n:03d} N={len(sp)} {sp} full={full:.3f} t<=2={e2:.3f} t<=10={e10:.3f} status={rs['status']}")
