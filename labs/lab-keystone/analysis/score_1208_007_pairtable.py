"""Score 2026-12-08 r3/007 (A,B,C,A moving, T 15) against the pair-sum of the
notebook's close-range table (K = coefficient on species i due to j, magnitude K/r^2.5,
positive = attraction). Reflecting walls at 0 and 10. RK4, dt 2e-5.
Usage: python3 -I score_1208_007_pairtable.py <repo_root>
"""
import json, math, sys
base = sys.argv[1]; L = 10.0
K = {('A','A'):11.3, ('A','B'):5.39, ('B','A'):7.33, ('A','C'):-6.25, ('C','A'):-14.78,
     ('B','B'):3.9, ('B','C'):-4.32, ('C','B'):-7.31, ('C','C'):9.31}
req = json.load(open(f'{base}/requests/2026-12-08/r3/lab-keystone/007.json'))
res = json.load(open(f'{base}/results/2026-12-08/r3/lab-keystone/007.json'))
sp = [p['species'] for p in req['setup']['particles']]
N = len(sp)
def acc(X):
    A = [[0.0,0.0] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if i==j: continue
            dx = X[j][0]-X[i][0]; dy = X[j][1]-X[i][1]
            r = math.hypot(dx,dy); f = K[(sp[i],sp[j])]/r**2.5
            A[i][0] += f*dx/r; A[i][1] += f*dy/r
    return A
def step(X,V,dt):
    def k(Xs,Vs):
        return Vs, acc(Xs)
    k1x,k1v = k(X,V)
    X2=[[X[i][c]+dt/2*k1x[i][c] for c in range(2)] for i in range(N)]
    V2=[[V[i][c]+dt/2*k1v[i][c] for c in range(2)] for i in range(N)]
    k2x,k2v = k(X2,V2)
    X3=[[X[i][c]+dt/2*k2x[i][c] for c in range(2)] for i in range(N)]
    V3=[[V[i][c]+dt/2*k2v[i][c] for c in range(2)] for i in range(N)]
    k3x,k3v = k(X3,V3)
    X4=[[X[i][c]+dt*k3x[i][c] for c in range(2)] for i in range(N)]
    V4=[[V[i][c]+dt*k3v[i][c] for c in range(2)] for i in range(N)]
    k4x,k4v = k(X4,V4)
    for i in range(N):
        for c in range(2):
            X[i][c] += dt/6*(k1x[i][c]+2*k2x[i][c]+2*k3x[i][c]+k4x[i][c])
            V[i][c] += dt/6*(k1v[i][c]+2*k2v[i][c]+2*k3v[i][c]+k4v[i][c])
            if X[i][c] < 0: X[i][c] = -X[i][c]; V[i][c] = -V[i][c]
            elif X[i][c] > L: X[i][c] = 2*L-X[i][c]; V[i][c] = -V[i][c]
X = [list(p['pos']) for p in req['setup']['particles']]
V = [list(p['vel']) for p in req['setup']['particles']]
T = req['setup']['duration']; dt = 2e-5
rec = {}
n = int(round(T/dt)); every = int(round(0.03/dt))
rec[0.0] = [list(x) for x in X]
for s in range(1,n+1):
    step(X,V,dt)
    if s % every == 0: rec[round(s*dt,6)] = [list(x) for x in X]
keys = sorted(rec)
def mean_err(tmax):
    e=0.0; c=0
    for smp in res['samples']:
        if smp['t'] > tmax: continue
        kt = min(keys, key=lambda q: abs(q-smp['t']))
        for i,p in enumerate(smp['particles']):
            e += math.dist(rec[kt][i], p['pos'])**2; c+=1
    return math.sqrt(e/c)/L if c else float('nan')
print("species", sp, "T", T)
print(f"RMSE/L t<=1: {mean_err(1):.4f}  t<=3: {mean_err(3):.4f}  t<=6: {mean_err(6):.4f}  full: {mean_err(T):.4f}")
for tt in [1,3,6,10,15]:
    kt = min(keys, key=lambda q: abs(q-tt))
    smp = min(res['samples'], key=lambda s_: abs(s_['t']-tt))
    print(f" t={tt}: model", [[round(c,2) for c in x] for x in rec[kt]])
    print(f"        meas ", [[round(c,2) for c in p['pos']] for p in smp['particles']])
