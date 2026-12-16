import json,math,sys
for n in sys.argv[1:]:
    r=json.load(open(f'results/2026-12-15/r3/lab-keystone/{n}.json'))
    out=[]
    for s in r['samples']:
        if abs(s['t']*20-round(s['t']*20))>1e-6: continue
        a,b=s['particles'][0]['pos'],s['particles'][1]['pos']
        d=math.hypot(a[0]-b[0],a[1]-b[1])
        out.append((round(s['t'],2),round(d,2)))
    print(n, [o for o in out if o[0] in (0.0,0.5,1.0,1.5,2.0,2.5,3.0,3.5,4.0,4.5,5.0)])
