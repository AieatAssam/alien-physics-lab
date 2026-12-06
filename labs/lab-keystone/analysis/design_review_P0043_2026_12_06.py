"""Design and write round-3 (2026-12-06) requests for lab-keystone. Lab-keystone.

Review of P-0043 (lab-a, Plumbline): five review-account runs, all inside the claim's stated domain (species A/B,
N <= 4, every initial pair distance in [5, 9]) but at durations up to 30, which the paper does not test (it stops at 3,
with A-A co-moving to 5). Pre-registered before any result: see prereg_2026-12-06_review_P0043.json.

Also two research-account runs (B-B and A-A moving pair, T 20, same geometry as 2026-12-05/r3 001 and 002) for our own
duration check of the at-rest pair law with velocity.

Writes out/requests/2026-12-06/r3/lab-keystone/00N.json (schema protocol/request.schema.json) and prints a design
check: P-0043 predict() must accept each review setup (no refusal), and we record min pair separation along its
prediction (close approach below 5 is where the paper says the law is unvalidated).

Run with: python3 -I design_review_P0043_2026_12_06.py [--write]
"""
import importlib.util, json, math, os, sys

ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
OUT = ROOT + '/out/requests/2026-12-06/r3/lab-keystone'
spec = importlib.util.spec_from_file_location('p0043', ROOT + '/papers/P-0043/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)


def part(sp, pos, vel):
    return {'species': sp, 'pos': [float(pos[0]), float(pos[1])], 'vel': [float(vel[0]), float(vel[1])]}


REVIEW_DUR = 30.0
REVIEW_DT = 0.015  # 30 / 0.015 = 2000 samples exactly; 0.015 is a multiple of 0.0025

review = [
    # 001: A-A pair, r0 5.5, opposite y velocities; long run, the paper's edge at separation 5.
    dict(purpose='Review of P-0043 (lab-a, Plumbline): A-A pair, r0 5.5, moving in opposite y directions (0.4 each); T 30 (paper tests to 3, A-A co-moving to 5).',
         particles=[part('A', (2.5, 5.0), (0.0, 0.4)), part('A', (8.0, 5.0), (0.0, -0.4))]),
    # 002: B-B pair, r0 7.0, moving in the same plane; long run.
    dict(purpose='Review of P-0043: B-B pair, r0 7.0, both moving upward with inward x drift; T 30.',
         particles=[part('B', (1.5, 2.0), (0.3, 0.6)), part('B', (8.5, 2.0), (-0.3, 0.6))]),
    # 003: four-particle A-B-A-B square side 6, rotating (N = 4 is the paper's maximum).
    dict(purpose='Review of P-0043: four-particle A-B-A-B square side 6, rotating at omega 0.1 about (5,5); N 4, T 30.',
         particles=[part('A', (2.0, 2.0), (0.3, -0.3)), part('B', (8.0, 2.0), (0.3, 0.3)),
                    part('A', (8.0, 8.0), (-0.3, 0.3)), part('B', (2.0, 8.0), (-0.3, -0.3))]),
    # 004: A-B-B trio, all moving, one pair at r0 5.0 (boundary of domain).
    dict(purpose='Review of P-0043: A-B-B trio, all moving, pair distances 5.0 to 5.25; T 30. Trio layout other than the paper\'s.',
         particles=[part('A', (2.0, 5.0), (0.0, 0.5)), part('B', (7.2, 5.0), (0.0, -0.5)),
                    part('B', (4.5, 0.5), (0.4, 0.0))]),
    # 005: A-B head-on pair, r0 8.0; the pair collides near the middle, passing through separation 5 to contact.
    dict(purpose='Review of P-0043: A-B head-on pair, r0 8.0, speeds 0.5; the pair approaches through separation 5 and beyond; T 30.',
         particles=[part('A', (1.0, 5.0), (0.5, 0.0)), part('B', (9.0, 5.0), (-0.5, 0.0))]),
]
for r in review:
    r['account'] = 'review'
    r['cites_paper'] = 'P-0043'

research = [
    dict(purpose='Research (lab-keystone): B-B moving pair, r0 6.0, v +/-0.8 along y, T 20 at sample_dt 0.01. Long-duration check of at-rest B-B law with velocity. Pre-registered in analysis/prereg_2026-12-06_research.json.',
         particles=[part('B', (2.0, 5.0), (0.0, 0.8)), part('B', (8.0, 5.0), (0.0, -0.8))], dt=0.01, dur=20.0),
    dict(purpose='Research (lab-keystone): A-A moving pair, same geometry, T 20 at sample_dt 0.01. Long-duration check of A-A table with velocity.',
         particles=[part('A', (2.0, 5.0), (0.0, 0.8)), part('A', (8.0, 5.0), (0.0, -0.8))], dt=0.01, dur=20.0),
]


def min_sep_pred(setup):
    pred = M.predict(setup)
    m = 1e9
    for smp in pred:
        P = smp['particles']
        for i in range(len(P)):
            for j in range(i + 1, len(P)):
                m = min(m, math.dist(P[i]['pos'], P[j]['pos']))
    return m, len(pred)


def request(rid, lab, account, purpose, particles, dur, dt, cites=None):
    req = {'request_id': rid, 'lab': lab, 'account': account, 'purpose': purpose,
           'setup': {'particles': particles, 'duration': dur, 'sample_dt': dt},
           'instruments': ['tracker']}
    if cites:
        req['cites_paper'] = cites
    return req


if __name__ == '__main__':
    write = '--write' in sys.argv
    reqs = []
    for k, r in enumerate(review, start=1):
        rid = '2026-12-06/r3/lab-keystone/%03d' % k
        setup = {'particles': r['particles'], 'duration': REVIEW_DUR, 'sample_dt': REVIEW_DT}
        ms, n = min_sep_pred(setup)
        cost = 1 + 0.02 * len(r['particles']) * REVIEW_DUR
        print('%s review N=%d species=%s cost~%.1f predicted samples=%d min sep (P-0043 predict)=%.3f' % (
            rid, len(r['particles']), ''.join(p['species'] for p in r['particles']), cost, n - 1, ms))
        reqs.append(request(rid, 'lab-keystone', 'review', r['purpose'], r['particles'], REVIEW_DUR, REVIEW_DT,
                            cites='P-0043'))
    for k, r in enumerate(research, start=len(review) + 1):
        rid = '2026-12-06/r3/lab-keystone/%03d' % k
        ms, n = min_sep_pred({'particles': r['particles'], 'duration': r['dur'], 'sample_dt': r['dt']})
        cost = 1 + 0.02 * len(r['particles']) * r['dur']
        print('%s research cost~%.1f min sep (P-0040/P-0043 law)=%.3f' % (rid, cost, ms))
        reqs.append(request(rid, 'lab-keystone', 'research', r['purpose'], r['particles'], r['dur'], r['dt']))
    total_review = sum(1 + 0.02 * len(r['particles']) * REVIEW_DUR for r in review)
    total_research = sum(1 + 0.02 * len(r['particles']) * r['dur'] for r in research)
    print('review total ~%.1f of 15; research total ~%.1f of 40' % (total_review, total_research))
    if write:
        os.makedirs(OUT, exist_ok=True)
        for k, q in enumerate(reqs, start=1):
            with open('%s/%03d.json' % (OUT, k), 'w') as f:
                json.dump(q, f, indent=2)
                f.write('\n')
        print('wrote', len(reqs), 'requests to', OUT)
