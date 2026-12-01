"""Write round-2 (2026-12-01) requests for lab-keystone. Run: python3 -I make_round2_2026_12_01.py

001 research: second N = 8 B pair-sum layout (rows at y 1.5 and 8.5, spacing 3.3, origin 0.05), T 1.5, tracker.
    Tests whether the rho offset seen in 2026-12-01/r1/lab-keystone/001 (fit 0.3487 +- 0.0008, prereg 0.3505) repeats in a new geometry.
002-007 review (account review, cites P-0039): two-body A/B runs at the edges of P-0039's stated r-range [6.5, 7.5].
    Each duration is the longest on a 0.5 grid for which P-0039's own predict() stays scoreable (pair never at or below 2.5).
    Axis-aligned pairs (exact r0 in floating point), centred on y = 5.0, both at rest, tracker, 2000 samples.
"""
import json
import os

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
DATE = '2026-12-01'
ROUND = 'r2'
LAB = 'lab-keystone'
OUT = os.path.join(ROOT, 'out', 'requests', DATE, ROUND, LAB)


def particle(species, x, y):
    return {'species': species, 'pos': [x, y], 'vel': [0.0, 0.0]}


def write(num, request):
    os.makedirs(OUT, exist_ok=True)
    rid = '%s/%s/%s/%03d' % (DATE, ROUND, LAB, num)
    request = dict(request)
    request = {'request_id': rid, 'lab': LAB, **{k: v for k, v in request.items() if k != 'request_id'}}
    path = os.path.join(OUT, '%03d.json' % num)
    with open(path, 'w') as f:
        json.dump(request, f, indent=2)
        f.write('\n')
    print('wrote', os.path.relpath(path, ROOT), request['account'], 'N=%d' % len(request['setup']['particles']),
          'T=%s' % request['setup']['duration'])


def n8_layout_a():
    xs = [0.05 + 3.3 * i for i in range(4)]
    pts = [(x, 1.5) for x in xs] + [(x, 8.5) for x in xs]
    return [particle('B', x, y) for x, y in pts]


def pair(s1, s2, r0, y=5.0):
    xs = {6.5: (2.0, 8.5), 7.1: (1.5, 8.6)}[r0]
    return [particle(s1, xs[0], y), particle(s2, xs[1], y)]


def review_run(parts, duration):
    return {
        'account': 'review',
        'cites_paper': 'P-0039',
        'purpose': ('Review of P-0039 (lab-a, A/B pairs at rest, r0 6.5 to 7.5). Edge-of-domain run: pair of %s at r0 %.2f, '
                    'T %s, kept above 2.5 apart by P-0039 predict(). Pre-registered prediction is P-0039 predict() itself; '
                    'judged RMSE/L bar 0.021 (3 x 0.007).' % (''.join(p['species'] for p in parts),
                                                              abs(parts[1]['pos'][0] - parts[0]['pos'][0]), duration)),
        'setup': {'particles': parts, 'duration': duration, 'sample_dt': round(duration / 2000.0, 9)},
        'instruments': ['tracker'],
    }


def main():
    write(1, {
        'account': 'research',
        'purpose': ('Pair-additivity, N = 8 layout 2: eight B at rest, rows at y 1.5 and 8.5 (spacing 3.3, origin 0.05). '
                    'Pre-registered: pure pair sum, rho 0.3505, P-0037 node table, predicted min separation 2.87. '
                    'Repeats the layout-1 test (2026-12-01/r1/lab-keystone/001, fit rho 0.3487 +- 0.0008) in a new geometry. '
                    'Decision: rho within 2 sigma of 0.3505 and RMSE/L <= 0.0055; falsified if RMSE/L > 0.007 or residual trend.'),
        'setup': {'particles': n8_layout_a(), 'duration': 1.5, 'sample_dt': 0.00075},
        'instruments': ['tracker'],
    })
    # review runs: longest scoreable durations from design_review_P0039_2026_12_01.py
    write(2, review_run(pair('A', 'B', 6.5), 5.5))
    write(3, review_run(pair('A', 'B', 7.1), 6.5))
    write(4, review_run(pair('B', 'B', 6.5), 7.0))
    write(5, review_run(pair('B', 'B', 7.1), 8.5))
    write(6, review_run(pair('A', 'A', 6.5), 4.0))
    write(7, review_run(pair('A', 'A', 7.1), 5.0))


if __name__ == '__main__':
    main()
