"""Score 2026-12-12/r3/lab-keystone/001-005 against the pre-registered crowd A-C pair-sum predictions
(prereg_crowd_AC_2026-12-12.json). RMSE/L over particles and coords at each checkpoint. Pure python; run with python3 -I."""
import json, math, os, sys
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
L = 10.0
prereg = json.load(open(os.path.join(ROOT, 'labs/lab-keystone/analysis/prereg_crowd_AC_2026-12-12.json')))
for rid, rec in sorted(prereg['runs'].items()):
    day, rnd, lab, n = rid.split('/')
    res = json.load(open(os.path.join(ROOT, 'results', day, rnd, lab, n + '.json')))
    req = json.load(open(os.path.join(ROOT, 'requests', day, rnd, lab, n + '.json')))
    samples = {round(s['t'], 6): s for s in res['samples']}
    line = [n, rec['species'], 'events=%d' % len(res['events']), 'cost=%s' % res['cost']]
    for tc, pred in sorted(((float(k), v) for k, v in rec['pred_positions'].items())):
        s = samples.get(round(tc, 6))
        if s is None:
            line.append('t%g:missing' % tc); continue
        pm = {}
        sq = 0.0; c = 0
        for p in s['particles']:
            q = pred[p['id']]
            sq += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2; c += 2
        line.append('t%g:%.4f' % (tc, math.sqrt(sq / c) / L))
    # full-run worst checkpoint
    print(' '.join(line))
    print('   seps', rec['pair_seps'], 'req ids', [p['species'] for p in req['setup']['particles']])
