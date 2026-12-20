"""Held-out validation design for P-0050 (pre-registered 2026-12-20, before filing).
11 research-account runs inside P-0050's domain (species A/B/C, 1 to 4 particles, pairwise initial distances in [5,9]),
duration 30, sample_dt 0.05, tracker. Cost each = 1 + 0.02 * N * 30 -> total ~32 credits (budget 40).
Writes out/requests/2026-12-20/r3/lab-keystone/NNN.json and out/labs/lab-keystone/analysis/prereg_P0050_validation_2026-12-20.json.
Pre-registered criteria are in the prereg file; they are fixed here before any result exists."""
import json, math, os, hashlib
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
DATE, RND = '2026-12-20', 'r3'
ROUND_DIR = f'{ROOT}/out/requests/{DATE}/{RND}/lab-keystone'
PREREG = f'{ROOT}/out/labs/lab-keystone/analysis/prereg_P0050_validation_2026-12-20.json'
os.makedirs(ROUND_DIR, exist_ok=True)

def sq4(c, a, b, hs):
    """Rectangle with half sides a, b centred at c, corners ordered: (-,-),(+,-),(+,+),(-,+)."""
    x, y = c
    return [[x - a, y - b], [x + a, y - b], [x + a, y + b], [x - a, y + b]]

def tri(c, side):
    R = side / math.sqrt(3)
    return [[c[0] + R * math.cos(math.radians(90 + 120 * k)), c[1] + R * math.sin(math.radians(90 + 120 * k))] for k in range(3)]

def inward(pos, c, s):
    out = []
    for p in pos:
        dx, dy = c[0] - p[0], c[1] - p[1]
        r = math.hypot(dx, dy)
        out.append([s * dx / r, s * dy / r])
    return out

def tangential(pos, c, s):
    out = []
    for p in pos:
        dx, dy = p[0] - c[0], p[1] - c[1]
        r = math.hypot(dx, dy)
        out.append([-s * dy / r, s * dx / r])
    return out

runs = []
C = [5.0, 5.0]
sq = sq4(C, 3.0, 3.0, None)                  # square side 6, diagonal 8.49
rect = sq4(C, 2.75, 3.5, None)               # 5.5 x 7.0, diagonal 8.90
t3 = tri(C, 6.0)                             # equilateral side 6
zero = lambda n: [[0.0, 0.0] for _ in range(n)]
specs = [
    (['A', 'B', 'C', 'B'], sq, inward(sq, C, 0.3)),
    (['C', 'C', 'A', 'B'], sq, tangential(sq, C, 0.3)),
    (['B', 'A', 'C', 'A'], rect, [[0.2, 0.0], [-0.2, 0.0], [0.0, 0.3], [0.0, -0.3]]),
    (['A', 'C', 'A', 'C'], rect, zero(4)),
    (['B', 'B', 'B', 'B'], sq, [[v[0] * 0.8, v[1] * 0.8] for v in inward(sq, C, -0.25)]),
    (['C', 'B', 'A', 'B'], rect, inward(rect, C, 0.4)),
    (['A', 'B', 'C'], t3, tangential(t3, C, 0.3)),
    (['A', 'A', 'B'], t3, inward(t3, C, 0.3)),
    (['C', 'C', 'C'], t3, zero(3)),
    (['B'], [[3.0, 3.0]], [[0.4, 0.3]]),
    (['C'], [[7.0, 6.0]], [[-0.2, 0.5]]),
]
for sp, pos, vel in specs:
    parts = [{'species': s, 'pos': [round(p[0], 6), round(p[1], 6)], 'vel': [round(v[0], 6), round(v[1], 6)]}
             for s, p, v in zip(sp, pos, vel)]
    d = [math.dist(parts[i]['pos'], parts[j]['pos']) for i in range(len(parts)) for j in range(i + 1, len(parts))]
    assert all(5.0 <= x <= 9.0 for x in d) or not d, (sp, d)
    assert all(0 <= c <= 10 for p in parts for c in p['pos'])
    runs.append({'species': sp, 'parts': parts, 'min_d': min(d) if d else None, 'max_d': max(d) if d else None})

reqs = []
for k, r in enumerate(runs, start=1):
    rid = f'{DATE}/{RND}/lab-keystone/{k:03d}'
    req = {
        'request_id': rid, 'lab': 'lab-keystone', 'account': 'research',
        'purpose': ('P-0050 held-out validation %02d (pre-registered 2026-12-20): species %s, N=%d, duration 30. '
                    'Out-of-sample test of the 0.1 bound; prediction from out/papers/P-0050/model.py. '
                    % (k, ''.join(r['species']), len(r['species']))),
        'setup': {'particles': r['parts'], 'duration': 30.0, 'sample_dt': 0.05},
        'instruments': ['tracker'],
    }
    reqs.append(req)
    with open(f'{ROUND_DIR}/{k:03d}.json', 'w') as f:
        json.dump(req, f, indent=2)
cost = sum(1 + 0.02 * len(r['setup']['particles']) * 30.0 for r in reqs)
prereg = {
    'paper': 'P-0050 (Keystone synthesis, provisional id)', 'date': DATE,
    'model_sha256': hashlib.sha256(open(f'{ROOT}/out/papers/P-0050/model.py', 'rb').read()).hexdigest(),
    'n_runs': len(reqs), 'expected_cost_total': round(cost, 2), 'budget_research': 40,
    'criteria': {
        'claim_bound': 0.1,
        'replicate_bar': 0.3,
        'falsify_bar': 0.3,
        'pass_if': 'at most 3 of 11 runs above the 0.1 bound, and none above 0.3',
        'expect': 'about 75 percent of runs at or below 0.021 (noise floor), most collapse-prone runs between 0.02 and 0.3',
        'revise_if': 'four or more runs above 0.1, or any run above 0.3 whose pairs stayed at least 5 apart throughout',
    },
    'runs': [{'request_id': q['request_id'], 'species': ''.join(p['species'] for p in q['setup']['particles']),
              'N': len(q['setup']['particles']), 'min_initial_sep': r['min_d'], 'max_initial_sep': r['max_d'],
              'initial_vel_max': max(abs(v) for p in q['setup']['particles'] for v in p['vel'])}
             for q, r in zip(reqs, runs)],
}
json.dump(prereg, open(PREREG, 'w'), indent=2)
print('wrote', len(reqs), 'requests; expected cost', round(cost, 2))
