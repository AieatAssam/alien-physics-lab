import sys, runpy, math, statistics
sys.argv=['x', sys.argv[1]]
import importlib.util, os
root=sys.argv[1]
spec=importlib.util.spec_from_file_location('scan', os.path.join(root,'out/labs/lab-c/analysis/review_P0050_P0051_2026-12-21.py'))
scan=importlib.util.module_from_spec(spec); spec.loader.exec_module(scan)
import glob, json
models={p:scan.load_model(p) for p in scan.PAPERS}
rows=[]
for rp in sorted(glob.glob(os.path.join(root,'results','*','r*','lab-c','*.json'))):
    res=json.load(open(rp))
    if res.get('status')!='ok': continue
    rid=res['request_id']; date,rnd,lab,num=rid.split('/')
    req=json.load(open(os.path.join(root,'requests',date,rnd,lab,num+'.json')))
    st=req['setup']; sp=''.join(sorted(p['species'] for p in st['particles']))
    d=scan.PAPERS['P-0051']
    if not scan.in_domain(st,d): continue
    pred=models['P-0051'].predict(st)
    e=scan.rmse_over_L(pred,res['samples'])
    rows.append((sp,len(st['particles']),st['duration'],e,rid,req.get('account'),req.get('cites_paper'), [math.dist(a['pos'],b['pos']) for i,a in enumerate(st['particles']) for b in st['particles'][i+1:]]))
from collections import defaultdict
g=defaultdict(list)
for r in rows: g[r[0]].append(r[3])
for k,v in sorted(g.items()):
    v2=sorted(v)
    print(k, 'n=',len(v),'min=%.4f med=%.4f' % (v2[0], statistics.median(v2)), 'n<=0.09:', sum(x<=0.09 for x in v), 'n>0.3:', sum(x>0.3 for x in v))
print()
for r in rows:
    if r[0]=='AC' and r[3]<=0.09: pass
print('AC runs:', [(r[4], round(r[3],4), r[2], [round(x,2) for x in r[7]]) for r in rows if r[0]=='AC'])
print()
print('AA/CC low-error (<=0.09) runs:', [(r[4], round(r[3],4)) for r in rows if r[0] in ('AA','CC') and r[3]<=0.09])
print('AA/CC runs total', sum(1 for r in rows if r[0] in ('AA','CC')))

print()
import math as _m
def feats(rid):
    date,rnd,lab,num=rid.split('/')
    req=json.load(open(os.path.join(root,'requests',date,rnd,lab,num+'.json')))
    st=req['setup']
    sp=[p['species'] for p in st['particles']]
    spd=[_m.hypot(*p['vel']) for p in st['particles']]
    return dict(T=st['duration'], dt=st['sample_dt'], sep=round(_m.dist(st['particles'][0]['pos'],st['particles'][1]['pos']),2), spd=[round(s,2) for s in spd], sp=''.join(sp), purp=req['purpose'][:110], acct=req.get('account'))
for r in sorted([r for r in rows if r[0]=='AA'], key=lambda r:-r[3])[::12]:
    print(round(r[3],3), r[4], feats(r[4]))
print('--- AA low (<=0.009) samples:')
for r in [r for r in rows if r[0]=='AA' and r[3]<=0.0055][::20]:
    print(round(r[3],4), r[4], feats(r[4]))
