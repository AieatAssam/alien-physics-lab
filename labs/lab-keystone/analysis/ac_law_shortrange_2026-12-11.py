"""Diagnostic: apply P-0047's A-C pair law (domain guard relaxed, diagnostic only) to our own A-C runs
at separations below its stated domain, to locate where the law starts to fail.
Usage: python3 -I ac_law_shortrange_2026-12-11.py <ROOT> <rid> ...
"""
import importlib.util, json, math, sys
ROOT = sys.argv[1]
spec = importlib.util.spec_from_file_location('p47', ROOT + '/papers/P-0047/model.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.DOM_LO, m.DOM_HI = 0.0, 100.0
L = 10.0
for rid in sys.argv[2:]:
    day, rnd, lab, n = rid.split('/')
    req = json.load(open('%s/requests/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    res = json.load(open('%s/results/%s/%s/%s/%s.json' % (ROOT, day, rnd, lab, n)))
    try:
        pred = m.predict(req['setup'])
    except Exception as e:
        print(rid, 'ERROR', e); continue
    pmap = {round(s['t'], 9): s for s in pred}
    sq = cnt = 0; errs = []
    for s in res['samples']:
        t = round(s['t'], 9)
        if t not in pmap: continue
        mp = {p['id']: p['pos'] for p in pmap[t]['particles']}
        e2 = 0.0
        for p in s['particles']:
            q = mp[p['id']]
            e2 += (p['pos'][0] - q[0]) ** 2 + (p['pos'][1] - q[1]) ** 2
        sq += e2; cnt += 2 * len(s['particles'])
        errs.append((t, math.sqrt(e2 / 2 / len(s['particles']))))
    rmse = math.sqrt(sq / cnt) / L
    ps = req['setup']['particles']
    r0 = math.dist(ps[0]['pos'], ps[1]['pos'])
    worst = max(errs, key=lambda x: x[1]) if errs else (0, 0)
    early = [e for t, e in errs if t <= 1.0]
    print('%s sp=%s r0=%.2f T=%.1f RMSE/L=%.5f  worst=%.3f@t=%.2f  min_meas_sep=%.3f' % (
        rid, ''.join(p['species'] for p in ps), r0, req['setup']['duration'], rmse, worst[1], worst[0],
        min(math.dist(s['particles'][0]['pos'], s['particles'][1]['pos']) for s in res['samples'])))
