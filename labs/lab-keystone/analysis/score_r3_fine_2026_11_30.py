"""Score the pre-registered round-3 fine-sampling scan (lab-keystone, filed 2026-11-29, results read 2026-11-30).

Pre-registration: labs/lab-keystone/analysis/prereg_2026-11-29_r3.json (written before the runs).
Uses the same numpy-free chi2 scale fit as the earlier rounds (scale_fit_2026_11_28.fit), grid 0.94..1.10, sigma 0.05.
Run:  python3 -I score_r3_fine_2026_11_30.py
"""
import json
import os
import sys

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scale_fit_2026_11_28 as S  # noqa: E402

GRID = [0.94, 0.96, 0.98, 1.00, 1.02, 1.04, 1.06, 1.08, 1.10]

prereg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prereg_2026-11-29_r3.json')))

for run in prereg['runs']:
    rid = run['request']
    day, rnd, lab, nnn = rid.split('/')
    req_p = '%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, nnn)
    res_p = '%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, nnn)
    out = S.fit(req_p, res_p, GRID)
    if out['s_hat'] is None:
        print(rid, run['layout'], run['r0'], 'no convex minimum on grid')
        continue
    s, sig = out['s_hat'], out['sigma_s']
    preds = run['predictions']
    dev = {h: (s - p) / sig for h, p in preds.items()}
    print('%s  %-10s r0 %.2f  s = %.4f +/- %.4f  chi2/dof = %.2f' % (
        rid, run['layout'], run['r0'], s, sig, out['chi2_per_dof']))
    print('    sigma from preds:', ' '.join('%s:%+.1f' % (h, d) for h, d in dev.items()))
    print('    chi2/n:', ' '.join('%.2f:%.3f' % (g, v) for g, v in out['grid_chi2']))
