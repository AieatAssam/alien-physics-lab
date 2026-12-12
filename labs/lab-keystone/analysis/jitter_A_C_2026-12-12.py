"""Compare jittered A-C runs (002: vy_A=+0.01, 003: vy_A=-0.01) with 2026-12-11/r2/lab-keystone/008 (unjittered).
Reports the separation of final positions and the trajectory distance at checkpoints. Pure python, python3 -I."""
import json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
def load(rid):
    day, rnd, lab, n = rid.split('/')
    rq = json.load(open('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    rs = json.load(open('%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    return rq, rs
def trajs(rs):
    d = {}
    for s in rs['samples']:
        d[round(s['t'], 6)] = [p['pos'] for p in s['particles']]
    return d
ids = ['2026-12-12/r2/lab-keystone/002', '2026-12-12/r2/lab-keystone/003', '2026-12-11/r2/lab-keystone/008']
data = {}
for rid in ids:
    rq, rs = load(rid)
    data[rid] = (rq['setup'], trajs(rs))
    print(rid, 'setup', [(p['species'], p['pos'], p['vel']) for p in rq['setup']['particles']], 'T', rq['setup']['duration'])
def dist_traj(a, b, t):
    pa, pb = a[t], b[t]
    return math.sqrt(sum((pa[i][k] - pb[i][k]) ** 2 for i in range(len(pa)) for k in range(2)) / (2 * len(pa))) / 10.0
a, b, c = ids
ta, tb, tc = data[a][1], data[b][1], data[c][1]
common = sorted(set(ta) & set(tb) & set(tc))
print('samples', len(common))
for t in (1, 2, 5, 10, 15, 20, 25, 30):
    tk = min(common, key=lambda x: abs(x - t))
    print('t=%5.2f  002-003 rms/L=%.4f  002-008=%.4f  003-008=%.4f' % (tk, dist_traj(ta, tb, tk), dist_traj(ta, tc, tk), dist_traj(tb, tc, tk)))
tl = common[-1]
print('final t=%.2f  002 pos %s | 003 pos %s | 008 pos %s' % (tl, ta[tl], tb[tl], tc[tl]))
