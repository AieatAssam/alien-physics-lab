import json, math, glob, os, sys
ROOT = sys.argv[1]
rows = []
for rp in sorted(glob.glob(f'{ROOT}/requests/*/*/lab-keystone/*.json')):
    rel = os.path.relpath(rp, f'{ROOT}/requests')
    date_round = rel.split('/')[:2]
    res = f'{ROOT}/results/' + '/'.join(rel.split('/')[:2]) + '/lab-keystone/' + os.path.basename(rp)
    if not os.path.exists(res):
        continue
    req = json.load(open(rp))
    r = json.load(open(res))
    ps = req['setup']['particles']
    if len(ps) != 2 or r.get('status') != 'ok' or not r.get('samples'):
        continue
    sp = ''.join(sorted(p['species'] for p in ps))
    v0 = [p['vel'] for p in ps]
    seps = []
    for s in r['samples']:
        a, b = s['particles'][0]['pos'], s['particles'][1]['pos']
        seps.append((s['t'], math.hypot(a[0]-b[0], a[1]-b[1])))
    r0 = seps[0][1]
    mx = max(seps, key=lambda x: x[1]); mn = min(seps, key=lambda x: x[1])
    rows.append((req['request_id'], sp, round(r0,2), [round(x,2) for x in v0[0]+v0[1]], round(req['setup']['duration'],1), round(mx[1],2), round(mx[0],2), round(mn[1],3), round(mn[0],2), r.get('cost')))
for row in rows:
    print(row)
