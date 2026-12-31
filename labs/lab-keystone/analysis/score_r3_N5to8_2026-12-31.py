"""Score 2026-12-30 r3 runs 001-007 against P-0057 predict() with the official traj_error. Run: python3 -I this file."""
import importlib.util, json, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
sys.path.insert(0, ROOT + '/papers/P-0057')
spec = importlib.util.spec_from_file_location('m', ROOT + '/papers/P-0057/model.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import math
m.N_MAX = 8  # audit-only: lift the N<=4 guard to evaluate the law beyond its claim
def traj_error(pred, truth, side):  # copy of tools/editor.py:traj_error
    table = {round(s['t'], 9): {p['id']: p['pos'] for p in s['particles']} for s in pred}
    sq = []
    for s in truth:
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
    err = traj_error(pred, rs['samples'], 10.0)
    print(f'{n:03d} N={len(rq["setup"]["particles"])} err_RMSE_over_L={err:.3f}' if err is not None else f'{n:03d} no error')
