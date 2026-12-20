import json, math, sys
root = sys.argv[1]
def load(p):
    d = json.load(open(root + '/' + p))
    return [(s['t'], [q['pos'] for q in s['particles']]) for s in d['samples']]
def rmse_over(a, b, tmax, L=10.0):
    se = []; n = 0
    for (ta, pa), (tb, pb) in zip(a, b):
        if ta > tmax + 1e-9: break
        assert abs(ta - tb) < 1e-9
        for x, y in zip(pa, pb):
            se.append((x[0]-y[0])**2 + (x[1]-y[1])**2)
    return math.sqrt(sum(se)/len(se))/L
def sep(tr):
    return [(t, math.dist(p[0], p[1])) for t, p in tr]
runs = {
 'r3_001': load('results/2026-12-19/r3/lab-c/001.json'),
 'r3_002': load('results/2026-12-19/r3/lab-c/002.json'),
 'r2_003_orig': load('results/2026-12-18/r2/lab-c/003.json'),
 'r2_19_001_replay': load('results/2026-12-19/r2/lab-c/001.json'),
}
pairs = [('r3_001','r3_002'),('r3_001','r2_003_orig'),('r3_002','r2_003_orig'),('r3_001','r2_19_001_replay'),('r3_002','r2_19_001_replay'),('r2_003_orig','r2_19_001_replay')]
for a,b in pairs:
    print(a, 'vs', b, ' '.join(f"t<={T}:{rmse_over(runs[a],runs[b],T):.4f}" for T in (1,3,5,6,7,8,9,10)))
for k,v in runs.items():
    s = sep(v)
    contact = next((t for t,d in s if d < 0.5), None)
    maxafter = max((d for t,d in s if contact and t>contact), default=None)
    print(k, 'n', len(v), 'first contact', contact, 'max sep after contact', round(maxafter,2) if maxafter else None, 'sep at t=10', round(s[min(1000,len(s)-1)][1],3))
    # divergence time: first t where sep exceeds 5 after contact
    esc = next((t for t,d in s if contact and t>contact and d>5), None)
    print('   escape(>5) first at', esc)
