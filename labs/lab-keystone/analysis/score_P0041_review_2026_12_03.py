"""Score the four P-0041 review runs (lab-keystone, 2026-12-03 r1 001-004).
Judged error = RMSE/L of P-0041 predict() vs tracker positions (review_error.py logic).
Null = same metric with RHO = 0 (zero-force model, same integrator and sampling).
Usage: python3 -I score_P0041_review_2026_12_03.py
"""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
L = 10.0
spec = importlib.util.spec_from_file_location('p0041', ROOT + '/papers/P-0041/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
RUNS = ['001', '002', '003', '004']

def rmse_vs(res, pred):
    pmap = {round(s['t'], 9): s for s in pred}
    sq = cnt = 0
    for s in res['samples']:
        t = round(s['t'], 9)
        if t not in pmap: continue
        mp = {p['id']: p['pos'] for p in pmap[t]['particles']}
        for p in s['particles']:
            if 'pos' not in p: continue
            q = mp[p['id']]
            sq += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2; cnt += 2
    return math.sqrt(sq / cnt) / L

for n in RUNS:
    rid = '2026-12-03/r1/lab-keystone/' + n
    req = json.load(open('%s/requests/2026-12-03/r1/lab-keystone/%s.json' % (ROOT, n)))
    res = json.load(open('%s/results/2026-12-03/r1/lab-keystone/%s.json' % (ROOT, n)))
    setup = req['setup']
    judged = rmse_vs(res, M.predict(setup))
    M.RHO = 0.0
    null = rmse_vs(res, M.predict(setup))
    M.RHO = 0.3505
    d = [math.dist(setup['particles'][i]['pos'], setup['particles'][j]['pos'])
         for i in range(len(setup['particles'])) for j in range(i + 1, len(setup['particles']))]
    print('%s N=%d sep=[%.2f,%.2f] T=%.2f judged=%.5f null=%.5f status=%s' % (
        rid, len(setup['particles']), min(d), max(d), setup['duration'], judged, null, res['status']))
