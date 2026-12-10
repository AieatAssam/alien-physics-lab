import importlib.util, json, math, sys
ROOT='/home/runner/work/alien-physics-lab/alien-physics-lab'
def load(pid):
    s=importlib.util.spec_from_file_location('m'+pid.replace('-','_'), f'{ROOT}/papers/{pid}/model.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def run(rid):
    day,rnd,lab,n=rid.split('/')
    req=json.load(open(f'{ROOT}/requests/{day}/{rnd}/{lab}/{n}.json'))
    res=json.load(open(f'{ROOT}/results/{day}/{rnd}/{lab}/{n}.json'))
    return req,res
rid=sys.argv[1]; pids=sys.argv[2:]
req,res=run(rid)
models={p:load(p) for p in pids}
preds={p:{round(s['t'],9):s for s in models[p].predict(req['setup'])} for p in pids}
print('rid',rid,'ndata',len(res['samples']),'events',res['events'])
for s in res['samples'][::10]:
    t=round(s['t'],9)
    m=s['particles']
    dm=math.dist(m[0]['pos'],m[1]['pos'])
    line=f"t={t:5.1f} meas r={dm:6.3f} p0=({m[0]['pos'][0]:.2f},{m[0]['pos'][1]:.2f}) p1=({m[1]['pos'][0]:.2f},{m[1]['pos'][1]:.2f})"
    for p in pids:
        pp=preds[p].get(t)
        if pp:
            q=pp['particles']; dd=math.dist(q[0]['pos'],q[1]['pos'])
            e=math.hypot(q[0]['pos'][0]-m[0]['pos'][0],q[0]['pos'][1]-m[0]['pos'][1])
            line+=f" | {p} r={dd:6.3f} err0={e:5.2f}"
    print(line)
ds=[math.dist(s['particles'][0]['pos'],s['particles'][1]['pos']) for s in res['samples']]
print('measured min sep %.3f at idx %d, max sep %.3f'%(min(ds),ds.index(min(ds)),max(ds)))
