"""Check whether tracker residuals (data minus model at s = 1) are white across samples.
If white, finer sample_dt (up to 2000 samples) lowers sigma_s at the same cost.
Run: python3 -I resid_whiteness_2026_11_29.py
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pairsum as PS  # noqa: E402
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
RUNS = ['2026-11-29/r2/lab-keystone/001', '2026-11-29/r2/lab-keystone/002',
        '2026-11-28/r3/lab-keystone/005']
for rid in RUNS:
    day, rnd, lab, nnn = rid.split('/')
    req = json.load(open('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, nnn)))
    res = json.load(open('%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, nnn)))
    ps = req['setup']['particles']
    sp = [p['species'] for p in ps]; pos = [p['pos'] for p in ps]; vel = [p['vel'] for p in ps]
    T = req['setup']['duration']; dt = req['setup']['sample_dt']
    traj = PS.simulate(sp, pos, vel, T, dt, kscale=1.0)
    tmap = {round(i * dt, 9): f for i, f in enumerate(traj)}
    series = {0: [], 1: []}  # per particle, x residuals in time order
    for s in res['samples']:
        t = round(s['t'], 9)
        if t not in tmap: continue
        for p in s['particles']:
            q = tmap[t][p['id']]
            series[p['id']].append((p['pos'][0] - q[0], p['pos'][1] - q[1]))
    for pid, rs in series.items():
        for c, name in ((0, 'x'), (1, 'y')):
            v = [r[c] for r in rs]
            m = sum(v) / len(v)
            var = sum((a - m) ** 2 for a in v) / len(v)
            ac1 = sum((v[i] - m) * (v[i + 1] - m) for i in range(len(v) - 1)) / (len(v) * var)
            print('%s p%d %s: n=%d mean=%+.4f sd=%.4f lag1_acf=%+.3f' % (rid, pid, name, len(v), m, math.sqrt(var), ac1))
