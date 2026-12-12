"""For run 001 (P-0044 test): minimum pair separation (measured) over time, and per-time error vs P-0044 predictor.
Shows whether the error onset coincides with a pair dipping below the tabulated r = 5 range. python3 -I."""
import importlib.util, json, math
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('m44', ROOT + '/papers/P-0044/model.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rid = '2026-12-12/r2/lab-keystone/001'
rq = json.load(open(ROOT + '/requests/2026-12-12/r2/lab-keystone/001.json'))
rs = json.load(open(ROOT + '/results/2026-12-12/r2/lab-keystone/001.json'))
pred = {round(s['t'], 9): s for s in m.predict(rq['setup'])}
for s in rs['samples']:
    t = round(s['t'], 9)
    if abs((t * 20) - round(t * 20)) > 1e-6 or t > 10.0001: continue
    if int(round(t * 20)) % 4 != 0: continue  # print every 0.2
    P = [p['pos'] for p in s['particles']]
    d = [math.dist(P[i], P[j]) for i in range(3) for j in range(i + 1, 3)]
    pp = pred[t]['particles']
    e = math.sqrt(sum((P[i][k] - pp[i]['pos'][k]) ** 2 for i in range(3) for k in range(2)) / 6) / 10.0
    print('t=%5.2f  pair seps %s  min=%.2f  err/L=%.4f' % (t, ' '.join('%.2f' % x for x in d), min(d), e))
