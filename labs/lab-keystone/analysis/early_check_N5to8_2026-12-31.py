"""Early-time (t <= 2) and windowed RMSE/L for the 2026-12-30/r3 N=5..8 runs against P-0057 with N_MAX lifted.
Run: python3 -B -I early_check_N5to8_2026-12-31.py"""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('m', ROOT + '/papers/P-0057/model.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.N_MAX = 8

def windowed(pred, truth, side, tmax):
    table = {round(s['t'], 9): {p['id']: p['pos'] for p in s['particles']} for s in pred}
    sq = []
    for s in truth:
        if s['t'] > tmax + 1e-9:
            continue
        row = table.get(round(s['t'], 9), {})
        for p in s['particles']:
            q = row.get(p['id'])
            if q is None or 'pos' not in p:
                continue
            sq.append((q[0] - p['pos'][0]) ** 2 + (q[1] - p['pos'][1]) ** 2)
    return math.sqrt(sum(sq) / len(sq)) / side if sq else None

for n in range(1, 8):
    rq = json.load(open(f'{ROOT}/requests/2026-12-30/r3/lab-keystone/{n:03d}.json'))
    rs = json.load(open(f'{ROOT}/results/2026-12-30/r3/lab-keystone/{n:03d}.json'))
    pred = m.predict(rq['setup'])
    e2 = windowed(pred, rs['samples'], 10.0, 2.0)
    e10 = windowed(pred, rs['samples'], 10.0, 10.0)
    eF = windowed(pred, rs['samples'], 10.0, 1e9)
    print(f'{n:03d} N={len(rq["setup"]["particles"])} t<=2 {e2:.4f}  t<=10 {e10:.3f}  full {eF:.3f}')
