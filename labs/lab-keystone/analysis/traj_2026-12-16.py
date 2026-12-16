import json,sys
n=sys.argv[1]
r=json.load(open(f'results/2026-12-15/r3/lab-keystone/{n}.json'))
for s in r['samples']:
    if round(s['t']*20)%2: continue
    ps=s['particles']
    print(f"{s['t']:5.2f} " + "  ".join(f"({p['pos'][0]:6.2f},{p['pos'][1]:5.2f})" for p in ps))
