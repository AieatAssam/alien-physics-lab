"""Early-time acceleration of each particle in 2026-12-08 r3/007 from a cubic fit
(t <= 0.6) of tracker positions, compared with the pair-table prediction at t=0 using
the request's exact initial positions/velocities. Usage: python3 -I <this> <repo_root>"""
import json, math, sys
base = sys.argv[1]
req = json.load(open(f'{base}/requests/2026-12-08/r3/lab-keystone/007.json'))
res = json.load(open(f'{base}/results/2026-12-08/r3/lab-keystone/007.json'))
sp = [p['species'] for p in req['setup']['particles']]
X0 = [p['pos'] for p in req['setup']['particles']]
V0 = [p['vel'] for p in req['setup']['particles']]
K = {('A','A'):11.3, ('A','B'):5.39, ('B','A'):7.33, ('A','C'):-6.25, ('C','A'):-14.78,
     ('B','B'):3.9, ('B','C'):-4.32, ('C','B'):-7.31, ('C','C'):9.31}
def solve(M, b):
    n=len(b); M=[row[:]+[b[i]] for i,row in enumerate(M)]
    for i in range(n):
        p=max(range(i,n), key=lambda r: abs(M[r][i])); M[i],M[p]=M[p],M[i]
        for r in range(n):
            if r!=i:
                f=M[r][i]/M[i][i]
                for c in range(i,n+1): M[r][c]-=f*M[i][c]
    return [M[i][n]/M[i][i] for i in range(n)]
def fit_acc(ts, xs, v0, x0):
    # model x = x0 + v0 t + a t^2/2 + j t^3/6 ; least squares for a, j
    S = {}
    rows=[]; rhs=[]
    for t,x in zip(ts,xs):
        rows.append([t*t/2, t**3/6]); rhs.append(x - x0 - v0*t)
    A=[[sum(r[i]*r[j] for r in rows) for j in range(2)] for i in range(2)]
    b=[sum(r[i]*y for r,y in zip(rows,rhs)) for i in range(2)]
    return solve(A,b)[0]
ts=[s['t'] for s in res['samples'] if s['t']<=0.6]
for i in range(len(sp)):
    ax = fit_acc(ts, [s['particles'][i]['pos'][0] for s in res['samples'] if s['t']<=0.6], V0[i][0], X0[i][0])
    ay = fit_acc(ts, [s['particles'][i]['pos'][1] for s in res['samples'] if s['t']<=0.6], V0[i][1], X0[i][1])
    pred=[0.0,0.0]
    for j in range(len(sp)):
        if i==j: continue
        dx=X0[j][0]-X0[i][0]; dy=X0[j][1]-X0[i][1]; r=math.hypot(dx,dy)
        f=K[(sp[i],sp[j])]/r**2.5
        pred[0]+=f*dx/r; pred[1]+=f*dy/r
    print(f"particle {i} {sp[i]}: measured a=({ax:.2f},{ay:.2f})  table a=({pred[0]:.2f},{pred[1]:.2f})")
