# Pre-registered scorer, dt 0.0025 post-contact replicates (round-3 requests 001-006).
# Revision note: a first draft classed runs by their window-mean separation. That statistic hides
# in-window oscillation (round-1 007-009 window means 0.26 to 0.42, point values at t=4.0 0.10 to 0.83),
# so it was discarded before any round-3 result existed. This version uses the notebook's Spread_W.
# Spread_W = max over common sample times t in W=[3.5, 4.0] of (max - min over runs of measured separation).
# Reproducible if Spread_W <= 0.5 across the six new runs.
#   Reproducible  -> outcome is fixed by identical inputs at dt 0.0025 (supports H-dt-mode; round-1 007-009 outlier is an anomaly).
#   Not reproducible -> identical inputs diverge at dt 0.0025 (supports H-random for this dt).
# Round-1 007-009 are reported for calibration only; their Spread_W (notebook: 0.721) must reproduce.
import json, os, math
ROOT = os.getcwd()
W0, W1 = 3.5, 4.0
def series(rf):
    r = json.load(open(rf)); out = {}
    for s in r['samples']:
        if W0 - 1e-9 <= s['t'] <= W1 + 1e-9:
            pts = {p['id']: p['pos'] for p in s['particles']}
            out[round(s['t'], 6)] = math.dist(pts[0], pts[1])
    return out
def spread(paths):
    ser = [series(p) for p in paths if os.path.exists(p)]
    if len(ser) < 2: return None, 0
    common = set.intersection(*[set(s) for s in ser])
    sp = max(max(s[t] for s in ser) - min(s[t] for s in ser) for t in common)
    return sp, len(ser)
new = [os.path.join(ROOT, 'results', '2026-12-03', 'r3', 'lab-c', f'{i:03d}.json') for i in range(1, 7)]
old = [os.path.join(ROOT, 'results', '2026-12-03', 'r1', 'lab-c', f'{i:03d}.json') for i in (7, 8, 9)]
sp_old, n_old = spread(old)
print('calibration: round-1 007-009 Spread_W = %s (n=%d; notebook 0.721)' % (None if sp_old is None else round(sp_old, 3), n_old))
for p in new:
    if not os.path.exists(p): print(os.path.basename(p), 'MISSING')
    else:
        s = series(p); print('new', os.path.basename(p), 'sep at t=4.0 =', round(s[max(s)], 3))
sp_new, n_new = spread(new)
if sp_new is None:
    print('new runs not yet available')
else:
    print('new Spread_W = %.3f over %d runs' % (sp_new, n_new))
    print('VERDICT:', 'reproducible (H-dt-mode)' if sp_new <= 0.5 else 'not reproducible (H-random for dt 0.0025)')
