# Offline: tracker noise from t=0 samples (initial positions are exact in the request).
import json, glob, os, math, statistics as st
root = os.getcwd()
res_files = sorted(glob.glob(os.path.join(root, 'results', '*', 'r*', 'lab-*', '*.json')))
resid = []
n_runs = 0
for rf in res_files:
    rel = os.path.relpath(rf, os.path.join(root, 'results'))
    rq = os.path.join(root, 'requests', rel)
    if not os.path.exists(rq):
        continue
    try:
        r = json.load(open(rf)); q = json.load(open(rq))
    except Exception:
        continue
    if 'tracker' not in q.get('instruments', []):
        continue
    samples = r.get('samples') or []
    if not samples or abs(samples[0].get('t', 1)) > 1e-12:
        continue
    parts = q['setup']['particles']
    got = {p['id']: p['pos'] for p in samples[0].get('particles', [])}
    if len(got) != len(parts):
        continue
    n_runs += 1
    for i, p in enumerate(parts):
        if i in got:
            resid.append(got[i][0] - p['pos'][0]); resid.append(got[i][1] - p['pos'][1])
print('runs with t=0 tracker samples:', n_runs, ' residual count:', len(resid))
if resid:
    print('mean residual %.5f  sd %.5f  max|r| %.4f' % (st.mean(resid), st.pstdev(resid), max(abs(x) for x in resid)))
    # fraction beyond 2, 3 sd
    s = st.pstdev(resid)
    print('frac |r|>2sd %.3f  >3sd %.3f' % (sum(abs(x)>2*s for x in resid)/len(resid), sum(abs(x)>3*s for x in resid)/len(resid)))
