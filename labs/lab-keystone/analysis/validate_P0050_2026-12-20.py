"""Validate out/papers/P-0050/model.py against every ok in-domain run in the community corpus.
In domain: 1 <= N <= 4, species in {A,B,C}, every initial pair distance in [5, 9] (tol 1e-3).
Judged error = RMSE over all samples/particles/coords / L (review_error.py definition). Writes /tmp/p0050_val.json."""
import glob, json, math, os, importlib.util
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('m_p0050', f'{ROOT}/out/papers/P-0050/model.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L = 10.0
out = []
refused = []
for rp in sorted(glob.glob(f'{ROOT}/requests/*/*/*/*.json')):
    parts = rp.split('/')
    day, rnd, lab, n = parts[-4], parts[-3], parts[-2], os.path.basename(rp)[:-5]
    rs = f'{ROOT}/results/{day}/{rnd}/{lab}/{n}.json'
    if not os.path.exists(rs):
        continue
    req = json.load(open(rp)); res = json.load(open(rs))
    if res.get('status') != 'ok':
        continue
    ps = req['setup']['particles']
    if not 1 <= len(ps) <= 4 or any(p['species'] not in 'ABC' for p in ps):
        continue
    d = [math.dist(ps[i]['pos'], ps[j]['pos']) for i in range(len(ps)) for j in range(i + 1, len(ps))]
    if d and not all(5 - 1e-3 <= x <= 9 + 1e-3 for x in d):
        continue
    rid = f'{day}/{rnd}/{lab}/{n}'
    try:
        pred = m.predict(req['setup'])
    except Exception as e:
        refused.append((rid, str(e)[:100])); continue
    pmap = {round(s['t'], 9): s for s in pred}
    sq = cnt = 0
    minsep = float('inf')
    for s in res['samples']:
        t = round(s['t'], 9)
        if t not in pmap:
            continue
        mp = {p['id']: p['pos'] for p in pmap[t]['particles']}
        q = [p['pos'] for p in s['particles'] if 'pos' in p]
        for i in range(len(q)):
            for j in range(i + 1, len(q)):
                minsep = min(minsep, math.dist(q[i], q[j]))
        for p in s['particles']:
            if 'pos' not in p:
                continue
            g = mp[p['id']]
            sq += (p['pos'][0] - g[0]) ** 2 + (p['pos'][1] - g[1]) ** 2; cnt += 2
    err = math.sqrt(sq / cnt) / L if cnt else None
    out.append(dict(rid=rid, N=len(ps), sp=''.join(sorted(p['species'] for p in ps)), T=req['setup']['duration'],
                    moving=any(abs(v) > 0 for p in ps for v in p['vel']), dmin0=min(d) if d else None,
                    minsep=(minsep if minsep < float('inf') else None), err=err, cost=res['cost']))
json.dump({'rows': out, 'refused': refused}, open('/tmp/p0050_val.json', 'w'))
print('in-domain runs', len(out), 'refused', len(refused))
