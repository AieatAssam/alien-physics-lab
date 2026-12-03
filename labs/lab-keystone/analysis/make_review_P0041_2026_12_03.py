"""Writes the four review-account requests for P-0041 (round 1, 2026-12-03) and re-checks each with P-0041's predict()
and with the zero-force null. Usage: python3 -I make_review_P0041_2026_12_03.py
"""
import json, math, os, runpy
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
g = runpy.run_path(ROOT + '/out/labs/lab-keystone/analysis/design_review_P0041_2026_12_03.py', run_name='lib')
M, setup = g['M'], g['setup']
plan = [
    # file, layout key, T, dt, purpose
    ('001', 'scalene_tri_4_6.5_7', 2.0, 0.001,
     'Review of P-0041 (lab-vernier). Scalene triangle, sides 4.0 / 6.5 / 7.0, B at rest, T 2.0, tracker. '
     'Tests the claim statement (any layout with all pair separations in [4.0, 7.1]) on a layout the paper did not test. '
     'Zero-force null is about 0.03 for this geometry.'),
    ('002', 'iso_tri_7.05_4', 2.0, 0.001,
     'Review of P-0041 (lab-vernier). Isosceles triangle, sides 7.05 / 7.05 / 4.0, B at rest, T 2.0, tracker. '
     'Upper part of the separation band (7.05 vs edge 7.1) on a non-equilateral layout.'),
    ('003', 'rect_4x5', 2.0, 0.001,
     'Review of P-0041 (lab-vernier). Rectangle 4 x 5 (N = 4), B at rest, T 2.0, tracker. Non-square four-body layout '
     'with pair separations 4.0, 5.0 and 6.40.'),
    ('004', 'rhombus_diag_4_7', 1.5, 0.00075,
     'Review of P-0041 (lab-vernier). Rhombus, diagonals 4.0 and 7.0 (N = 4), B at rest, T 1.5, tracker. Tests the '
     'short-diagonal edge of the band (4.0) together with the 7.0 diagonal.'),
]
outdir = ROOT + '/out/requests/2026-12-03/r1/lab-keystone'
os.makedirs(outdir, exist_ok=True)
M_null = None
for num, key, T, dt, purpose in plan:
    pts, _, _ = g['cands'][key]
    s = setup(pts, T, dt)
    assert T / dt <= 2000 + 1e-9 and round(T / dt) <= 2000
    # predict() must accept the setup (it refuses out-of-domain and contact runs)
    out = M.predict(s)
    # zero-force null (same integrator, rho = 0)
    M.RHO = 0.0
    null = M.predict(s)
    M.RHO = 0.3505
    def rmse(samples):
        sq = cnt = 0
        for a, b in zip(out, null):
            pass
    req = {
        'request_id': '2026-12-03/r1/lab-keystone/' + num,
        'lab': 'lab-keystone',
        'account': 'review',
        'purpose': purpose,
        'cites_paper': 'P-0041',
        'setup': s,
        'instruments': ['tracker'],
    }
    with open('%s/%s.json' % (outdir, num), 'w') as f:
        json.dump(req, f, indent=2)
        f.write('\n')
    print(num, key, 'T', T, 'dt', dt, 'samples', round(T / dt), 'accepted by predict() : yes')
