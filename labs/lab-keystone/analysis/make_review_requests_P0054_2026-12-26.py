"""Round 3 (2026-12-26) review runs of P-0054 (lab-a, Plumbline), lab-keystone.

Claim P-0054-c1: one particle of species B or C, any start, any velocity, straight line with
specular walls at 0 and 10, RMSE/L <= 0.008 (predicted_error). Domain: species B, C; max_particles 1.
Bar for "replicated": at least 3 cited in-domain runs with RMSE/L <= 3 * 0.008 = 0.024.

Lab-a tested only 12 time units, two runs. These runs test the edges the claim states but does not
test yet: duration 30 (exam maximum), many wall bounces, speeds up to about 10.3, corner and wall starts,
and a pure-x case. Single particle, so every pairwise distance check is vacuous (in domain).
Census is included to see any species change (decay) for B or C.

Writes out/requests/2026-12-26/r3/lab-keystone/001..008.json (account review, cites P-0054).
Cost per run: 1 + 0.02 * 1 * 30 = 1.6; total 12.8 of 15 review credits.
"""
import json
import math
import os

OUT = '/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-26/r3/lab-keystone'
K = 0.02  # confirmed season cost constant (see labs/lab-keystone NOTEBOOK)
os.makedirs(OUT, exist_ok=True)

RUNS = [
    ('001', 'B', [0.5, 9.5], [4.2, -3.6], 30.0,
     'P-0054 edge test: species B from a near-corner start (0.5, 9.5), speed 5.5, many bounces on both axes, T 30.'),
    ('002', 'C', [9.7, 0.3], [-2.9, 3.8], 30.0,
     'P-0054 edge test: species C from a near-corner start (9.7, 0.3), speed 4.8, both axes, T 30.'),
    ('003', 'B', [2.2, 7.3], [0.7, -0.2], 30.0,
     'P-0054 low-speed test: species B, speed 0.73, slow drift across many wall returns over T 30.'),
    ('004', 'C', [5.0, 5.0], [6.0, 0.5], 30.0,
     'P-0054 fast-x test: species C, speed 6.0, mostly x bounces, y nearly constant, T 30.'),
    ('005', 'B', [9.9, 0.1], [-1.5, 1.2], 30.0,
     'P-0054 wall-edge test: species B starting 0.1 from the corner, moving away from it, T 30.'),
    ('006', 'C', [0.2, 5.0], [0.0, 7.5], 30.0,
     'P-0054 fast-y test: species C, speed 7.5 along y from x 0.2, pure y bounces, T 30.'),
    ('007', 'B', [7.0, 2.0], [3.0, 0.0], 30.0,
     'P-0054 axis test: species B, pure x velocity at fixed y 2.0, T 30. Checks that y is untouched.'),
    ('008', 'C', [3.3, 8.8], [-8.1, -6.4], 30.0,
     'P-0054 high-speed test: species C at speed about 10.3, the fastest start planned, many bounces, T 30.'),
]

for n, sp, pos, vel, T, purpose in RUNS:
    req = {
        'request_id': '2026-12-26/r3/lab-keystone/' + n,
        'lab': 'lab-keystone',
        'account': 'review',
        'purpose': purpose,
        'cites_paper': 'P-0054',
        'setup': {
            'particles': [{'species': sp, 'pos': pos, 'vel': vel}],
            'duration': T,
            'sample_dt': 0.05,
        },
        'instruments': ['tracker', 'census'],
    }
    with open(os.path.join(OUT, n + '.json'), 'w') as f:
        json.dump(req, f, indent=2)
        f.write('\n')
    speed = math.hypot(vel[0], vel[1])
    print(n, sp, 'speed %.2f' % speed, 'cost %.2f' % (1 + K * 1 * T))
