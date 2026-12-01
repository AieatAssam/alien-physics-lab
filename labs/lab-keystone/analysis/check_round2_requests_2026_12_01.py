"""Manual schema-rule check of out/requests/2026-12-01/r2/lab-keystone/*.json (jsonschema not installed) and
P-0039 predict() scoreability for the review runs. Usage: python3 -I check_round2_requests_2026_12_01.py"""
import glob, importlib.util, json, math, re
ROOT = '/home/runner/work/alien-physics-lab/alien-physics-lab'
spec = importlib.util.spec_from_file_location('p0039', ROOT + '/papers/P-0039/model.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
RID = re.compile(r'^\d{4}-\d{2}-\d{2}/r\d+/lab-[a-z0-9-]+/\d{3}$')
for f in sorted(glob.glob(ROOT + '/out/requests/2026-12-01/r2/lab-keystone/*.json')):
    q = json.load(open(f))
    assert set(q) <= {'request_id','lab','account','purpose','cites_paper','setup','instruments'}, f
    for k in ['request_id','lab','account','purpose','setup','instruments']: assert k in q, (f, k)
    assert RID.match(q['request_id']), q['request_id']
    assert q['account'] in ('research','review','grant') and len(q['purpose']) <= 500
    if q['account'] == 'review': assert re.match(r'^P-\d{4}$', q.get('cites_paper','')), f
    s = q['setup']; ps = s['particles']
    assert 1 <= len(ps) <= 16 and 0 < s['duration'] and 0 < s['sample_dt']
    assert all(re.match(r'^[A-E]$', p['species']) and len(p['pos']) == 2 and len(p['vel']) == 2 for p in ps)
    assert all(0 <= c <= 10 for p in ps for c in p['pos']), f
    n = round(s['duration'] / s['sample_dt']); assert n <= 2000 and abs(n * s['sample_dt'] - s['duration']) < 1e-9, (f, n)
    assert set(q['instruments']) <= {'tracker','census'} and len(set(q['instruments'])) == len(q['instruments'])
    cost = 1 + 0.02 * len(ps) * s['duration']
    d = [math.dist(ps[i]['pos'], ps[j]['pos']) for i in range(len(ps)) for j in range(i+1, len(ps))]
    msg = ''
    if q['account'] == 'review':
        try:
            samples = M.predict(s); msg = 'P-0039 predict OK, min sep %.3f' % min(math.dist(x['pos'], y['pos']) for smp in samples for x, y in [(smp['particles'][0], smp['particles'][1])])
        except Exception as e:
            msg = 'P-0039 predict RAISES: %s' % e
    print('%s ok  %s  %s  N=%d species=%s d0=[%.3f,%.3f] T=%s dt=%s cost=%.3f %s' % (
        f.split('/r2/')[1], q['request_id'], q['account'], len(ps), ''.join(p['species'] for p in ps),
        min(d), max(d), s['duration'], s['sample_dt'], cost, msg))
