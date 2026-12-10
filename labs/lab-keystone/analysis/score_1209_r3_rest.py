"""12-09 r3 at-rest runs (001-004, 007): fit d(t)=x(t)-x0 = a t^2/2 + j t^3/6 with x0 and v0=0 known
exactly from the request (noise only on measurements). Compare a(0) with the pair table.
Usage: python3 -I score_1209_r3_rest.py <repo_root>
"""
import json, math, sys
sys.argv = sys.argv  # noqa
base = sys.argv[1]
K = {('A','A'):11.3,('A','B'):5.39,('B','A'):7.33,('A','C'):-6.25,('C','A'):-14.78,
     ('B','B'):3.9,('B','C'):-4.32,('C','B'):-7.31,('C','C'):9.31}

def table_acc(sp, X):
    N=len(sp); A=[[0.0,0.0] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if i==j: continue
            dx=X[j][0]-X[i][0]; dy=X[j][1]-X[i][1]; r=math.hypot(dx,dy)
            f=K[(sp[i],sp[j])]/r**2.5
            A[i][0]+=f*dx/r; A[i][1]+=f*dy/r
    return A

def fit_a(ts, ds, tmax):
    # least squares d = a*(t^2/2) + j*(t^3/6), no intercept
    S = [[0.0,0.0],[0.0,0.0]]; b=[0.0,0.0]
    for t,d in zip(ts,ds):
        if t<=0 or t>tmax+1e-9: continue
        p=[t*t/2, t**3/6]
        for i in range(2):
            b[i]+=p[i]*d
            for j in range(2): S[i][j]+=p[i]*p[j]
    det=S[0][0]*S[1][1]-S[0][1]*S[1][0]
    a=(b[0]*S[1][1]-b[1]*S[0][1])/det
    return a

for rid,tmax in [('001',0.3),('002',0.3),('003',0.3),('004',0.3),('007',0.3),('007',0.6)]:
    req=json.load(open(f'{base}/requests/2026-12-09/r3/lab-keystone/{rid}.json'))
    res=json.load(open(f'{base}/results/2026-12-09/r3/lab-keystone/{rid}.json'))
    sp=[p['species'] for p in req['setup']['particles']]
    X0=[p['pos'] for p in req['setup']['particles']]
    tab=table_acc(sp,X0)
    ts=[s['t'] for s in res['samples']]
    print(f"-- {rid} {sp} fit t<={tmax}")
    for k in range(len(sp)):
        ds_x=[s['particles'][k]['pos'][0]-X0[k][0] for s in res['samples']]
        ds_y=[s['particles'][k]['pos'][1]-X0[k][1] for s in res['samples']]
        ax=fit_a(ts,ds_x,tmax); ay=fit_a(ts,ds_y,tmax)
        tx,ty=tab[k]
        print(f"   {sp[k]}{k}: meas ({ax:7.2f},{ay:7.2f}) |a|={math.hypot(ax,ay):6.2f}  table ({tx:6.2f},{ty:6.2f}) |a|={math.hypot(tx,ty):6.2f}  ratio {math.hypot(ax,ay)/max(1e-9,math.hypot(tx,ty)):5.2f}")
# raw displacements for 007 and 001
for rid in ['001','007']:
    req=json.load(open(f'{base}/requests/2026-12-09/r3/lab-keystone/{rid}.json'))
    res=json.load(open(f'{base}/results/2026-12-09/r3/lab-keystone/{rid}.json'))
    X0=[p['pos'] for p in req['setup']['particles']]
    print(f"-- raw mean displacement {rid} (x-direction, particle 0 and 1), t<=1.5")
    for s in res['samples']:
        if round(s['t'],2) in (0.0,0.05,0.1,0.2,0.3,0.5,0.7,1.0,1.2,1.5):
            print(f"   t={s['t']:.2f} p0 {[round(s['particles'][0]['pos'][c]-X0[0][c],3) for c in (0,1)]} p1 {[round(s['particles'][1]['pos'][c]-X0[1][c],3) for c in (0,1)]}")
