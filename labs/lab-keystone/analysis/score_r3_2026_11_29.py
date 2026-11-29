"""Score round-3 pre-registered runs (lab-keystone, 2026-11-29) against prereg_2026-11-28_r3.json.

Same chi2 scan as scale_fit_2026_11_28.fit (grid 0.94 to 1.10, sigma 0.05). No quadratic across contact.
Run:  python3 -I score_r3_2026_11_29.py   (from any directory)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scale_fit_2026_11_28 as S  # noqa: E402

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
GRID = [0.94, 0.96, 0.98, 1.00, 1.02, 1.04, 1.06, 1.08, 1.10]
RUNS = [
    ('2026-11-28/r3/lab-keystone/003', 'A-A r0 3.5 vertical, centred, T 1 (decision: [1.02,1.08] offset)'),
    ('2026-11-28/r3/lab-keystone/004', 'A-A r0 3.5 horizontal at y 2.0, T 1 (decision: [1.02,1.08] not centred artefact)'),
    ('2026-11-28/r3/lab-keystone/005', 'A-A r0 3.0 horizontal, centred, T 1 (decision: [1.02,1.08] offset extends to r 3.0)'),
]

if __name__ == '__main__':
    for rid, label in RUNS:
        day, rnd, lab, nnn = rid.split('/')
        req_p = '%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, nnn)
        res_p = '%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, nnn)
        out = S.fit(req_p, res_p, GRID)
        print(rid, label)
        if out['s_hat'] is None:
            print('  no convex minimum on grid')
        else:
            print('  s = %.4f +/- %.4f  chi2/dof = %.2f' % (out['s_hat'], out['sigma_s'], out['chi2_per_dof']))
        print('  chi2/n:', ' '.join('%.2f:%.3f' % (g, v) for g, v in out['grid_chi2']))
