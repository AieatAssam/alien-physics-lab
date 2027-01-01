"""Design 2027-01-01/r1 requests for lab-keystone and pre-register predictions before filing.
Review (account review, cites P-0059): 001 N=8, 002 N=6, 003 N=4; all pairs in [1.0, 9] with a margin, species A/B/C,
moving, T 30. Research (account research): 004-007 N=2 and 008-010 N=3, T 30, all pairs in [3.5, 9] (inside P-0060).
Grant proposal: N=6, pairs in [1.5, 6], T 30 (not filed as a request here).
Predictions are written to analysis/prereg_2027-01-01_r1.json BEFORE any request file is written.
Run: python3 -B -I this_file. Model predictions come from out/papers/P-0060/model.py and papers/P-0059/model.py."""
import importlib.util, json, math, os, random
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
ANA = ROOT + '/out/labs/lab-keystone/analysis'
REQ = ROOT + '/out/requests/2027-01-01/r1/lab-keystone'
GRANT = ROOT + '/out/grants/2027-01-01/proposals/lab-keystone.json'

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

P59 = load(ROOT + '/papers/P-0059/model.py', 'p59')
P60 = load(ROOT + '/out/papers/P-0060/model.py', 'p60')

def place(rng, n, cx, cy, rad, rmin, rmax):
    """Sequential rejection: uniform points in a disk, all pairs within [rmin, rmax]."""
    for _ in range(200000):
        pts = []
        while len(pts) < n:
            a, s = rng.uniform(0, 2 * math.pi), rad * math.sqrt(rng.random())
            p = [cx + s * math.cos(a), cy + s * math.sin(a)]
            if all(rmin <= math.dist(p, q) <= rmax for q in pts):
                pts.append(p)
            else:
                break
        if len(pts) == n:
            return pts
    raise RuntimeError('no layout')

def particles(rng, pts, species, vmax):
    return [{'species': species[i], 'pos': [round(p[0], 4), round(p[1], 4)],
             'vel': [round(rng.uniform(-vmax, vmax), 3), round(rng.uniform(-vmax, vmax), 3)]}
            for i, p in enumerate(pts)]

def pairs(ps):
    return [math.dist(ps[i]['pos'], ps[j]['pos']) for i in range(len(ps)) for j in range(i + 1, len(ps))]

def cost(n, T, k=0.02):
    return 1 + k * n * T

rng = random.Random(20270101)
sp_cycle = ['A', 'B', 'C']
specs = []
# Review runs: clusters with min pair just above 1.0 and all pairs <= 9
rev = []
for n, center_rad in ((8, 4.2), (6, 3.0), (4, 2.0)):
    for _ in range(2000):
        pts = place(rng, n, 5.0, 5.0, center_rad, 1.02, 9.0)
        if min(pairs([{'pos': p} for p in pts])) <= 1.3:
            break
    species = [sp_cycle[(i + len(rev)) % 3] for i in range(n)]
    rev.append(particles(rng, pts, species, 0.7))
res = []
for n in (2, 2, 2, 2, 3, 3, 3):
    pts = place(rng, n, 5.0, 5.0, 4.0, 3.6, 8.9)
    species = [sp_cycle[(i + len(res)) % 3] for i in range(n)]
    res.append(particles(rng, pts, species, 0.8))
grant_ps = particles(rng, place(rng, 6, 5.0, 5.0, 2.9, 1.5, 6.0), ['A', 'B', 'C', 'A', 'B', 'C'], 0.6)

def req(rid, account, purpose, ps, cites=None):
    d = {'request_id': rid, 'lab': 'lab-keystone', 'account': account, 'purpose': purpose,
         'setup': {'particles': ps, 'duration': 30.0, 'sample_dt': 0.1}, 'instruments': ['tracker', 'census']}
    if cites:
        d['cites_paper'] = cites
    return d

reqs = []
for i, ps in enumerate(rev, start=1):
    n = len(ps)
    reqs.append(req(f'2027-01-01/r1/lab-keystone/{i:03d}', 'review',
        f'Review of P-0059 (lab-b) inside its domain: {n} mixed A/B/C particles moving at speeds up to about 1, closest initial pair {min(pairs(ps)):.2f} (domain floor 1.0), all pairs <= 9, T 30. Tests the wider-separation claim at contact-scale spacing and the untested 4-to-7 particle range.',
        ps, cites='P-0059'))
for i, ps in enumerate(res, start=4):
    n = len(ps)
    reqs.append(req(f'2027-01-01/r1/lab-keystone/{i:03d}', 'research',
        f'P-0060 duration check: {n} mixed A/B/C particles moving, all pairs in [3.5, 9], T 30. N = {n} has only T 10 evidence in P-0057.',
        ps))

# Pre-registered predictions (written before the request files below)
pre = {'date': '2027-01-01', 'round': 'r1', 'lab': 'lab-keystone', 'written_before_filing': True, 'entries': {}}
for r in reqs:
    ps = r['setup']['particles']
    model = P59 if r['account'] == 'review' else P60
    pred = model.predict(r['setup'])
    final = pred[-1]['particles']
    mins = min(math.dist(s['particles'][i]['pos'], s['particles'][j]['pos'])
               for s in pred for i in range(len(s['particles'])) for j in range(i + 1, len(s['particles'])))
    pre['entries'][r['request_id']] = {
        'model': 'P-0059' if model is P59 else 'P-0060', 'N': len(ps),
        'species': ''.join(p['species'] for p in ps), 'min_initial_pair': round(min(pairs(ps)), 4),
        'max_initial_pair': round(max(pairs(ps)), 4), 'pred_min_sep_over_run': round(mins, 4),
        'cost_est': round(cost(len(ps), 30.0), 2),
        'pred_final': [{'id': p['id'], 'species': p['species'], 'pos': p['pos']} for p in final]}
# Grant: predicted with the P-0059 law (P-0060 is gated to pair separations >= 3.5)
gp = P59.predict({'particles': grant_ps, 'duration': 30.0, 'sample_dt': 0.1})
pre['grant'] = {'model': 'P-0059', 'N': 6, 'species': ''.join(p['species'] for p in grant_ps),
                'min_initial_pair': round(min(pairs(grant_ps)), 4), 'max_initial_pair': round(max(pairs(grant_ps)), 4),
                'pred_final': [{'id': p['id'], 'species': p['species'], 'pos': p['pos']} for p in gp[-1]['particles']]}
json.dump(pre, open(ANA + '/prereg_2027-01-01_r1.json', 'w'), indent=1)

# Budget check (review 15, research 40)
rev_cost = sum(cost(len(r['setup']['particles']), 30.0) for r in reqs if r['account'] == 'review')
res_cost = sum(cost(len(r['setup']['particles']), 30.0) for r in reqs if r['account'] == 'research')
print(f'review cost {rev_cost:.2f} of 15; research cost {res_cost:.2f} of 40')
assert rev_cost <= 15 and res_cost <= 40

# Domain checks
for r in reqs:
    ps = r['setup']['particles']
    if r['account'] == 'review':
        assert all(p['species'] in 'ABC' for p in ps) and len(ps) <= 8 and min(pairs(ps)) >= 1.0 and max(pairs(ps)) <= 9.0
    else:
        assert all(p['species'] in 'ABC' for p in ps) and len(ps) <= 8 and min(pairs(ps)) >= 3.5 and max(pairs(ps)) <= 9.0

os.makedirs(REQ, exist_ok=True)
for r in reqs:
    json.dump(r, open(REQ + '/' + r['request_id'].split('/')[-1] + '.json', 'w'), indent=2)
os.makedirs(os.path.dirname(GRANT), exist_ok=True)
grant = {'lab': 'lab-keystone', 'date': '2027-01-01',
         'title': 'Six mixed A/B/C particles, closest pairs 1.5 to 3.5, moving, T 30',
         'pitch': 'Fills two gaps in the accepted and submitted laws. P-0057/P-0060 test only separations >= 3.5 and N <= 8. P-0059 (lab-b) tests N = 8 and N = 3 at separation >= 1.0 but not N = 4 to 7 below 3.5. This setup has 6 mixed moving particles with every pair in [1.5, 6] and T 30, so it sits in the unmeasured band between them. Prediction written to analysis/prereg_2027-01-01_r1.json with the P-0059 law.',
         'setup': {'particles': grant_ps, 'duration': 30.0, 'sample_dt': 0.1}}
json.dump(grant, open(GRANT, 'w'), indent=2)
print('wrote', len(reqs), 'requests and grant proposal')
