"""Survey all filed runs (all labs) with ok results: species, N, initial min/max pair separation, duration, moving flag,
and the min measured pair separation over the run. Read-only over the repo's requests/ and results/ trees."""
import glob, json, math, os, collections, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '/home/runner/work/alien-physics-lab/alien-physics-lab'
rows = []
for rp in glob.glob(f'{ROOT}/requests/*/*/*/*.json'):
    parts = rp.split('/')
    day, rnd, lab, n = parts[-4], parts[-3], parts[-2], os.path.basename(rp)[:-5]
    rs = f'{ROOT}/results/{day}/{rnd}/{lab}/{n}.json'
    if not os.path.exists(rs):
        continue
    req = json.load(open(rp)); res = json.load(open(rs))
    if res.get('status') != 'ok':
        continue
    ps = req['setup']['particles']
    sp = ''.join(sorted(p['species'] for p in ps))
    d0 = [math.dist(ps[i]['pos'], ps[j]['pos']) for i in range(len(ps)) for j in range(i + 1, len(ps))]
    moving = any(abs(v) > 0 for p in ps for v in p['vel'])
    mins = []
    for s in res.get('samples', []):
        q = [p['pos'] for p in s['particles'] if 'pos' in p]
        for i in range(len(q)):
            for j in range(i + 1, len(q)):
                mins.append(math.dist(q[i], q[j]))
    rows.append(dict(rid=f'{day}/{rnd}/{lab}/{n}', lab=lab, N=len(ps), sp=sp, dmin0=min(d0) if d0 else 0.0,
                     dmax0=max(d0) if d0 else 0.0, T=req['setup']['duration'], moving=moving,
                     minsep=min(mins) if mins else None, events=len(res.get('events', [])), cost=res['cost']))
json.dump(rows, open(sys.stdout.fileno() if False else '/tmp/corpus_rows.json', 'w'))
by = collections.Counter((r['N'], r['sp']) for r in rows)
print('total ok runs', len(rows))
print('by N:', sorted(collections.Counter(r['N'] for r in rows).items()))
print('moving runs:', sum(r['moving'] for r in rows), ' runs with events:', sum(r['events'] > 0 for r in rows))
print('by N, moving, T>=10:', sorted(collections.Counter((r['N'], r['moving'], r['T'] >= 10) for r in rows).items()))
