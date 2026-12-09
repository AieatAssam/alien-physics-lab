"""Score 2026-12-08 r3 runs 004-006 (pairs at rest) against the notebook's
constant-K pair law: a_i = K_ij * u_ij / r^2.5, u_ij = (x_j - x_i)/r, K>0 attraction.
Constants at r=1 from pair papers (see NOTEBOOK). RMSE/L over all tracker samples
and both particles; L = 10. Also reports the measured minimum separation.
Usage: python3 -I score_1208_pairs_constK.py <repo_root>
"""
import json, math, sys
base = sys.argv[1]
L = 10.0
RUNS = {
    # id: (K on particle0 from particle1, K on particle1 from particle0)
    '004': (-6.25, -14.78),   # A (0) - C (1), repulsive
    '005': (9.31, 9.31),      # C - C, attractive (P-0018)
    '006': (3.9, 3.9),        # B - B, attractive (P-0017/P-0019)
}
def accel(x0, x1, k0, k1):
    dx = x1[0]-x0[0]; dy = x1[1]-x0[1]
    r = math.hypot(dx, dy)
    ux, uy = dx/r, dy/r
    f = r**-2.5
    return (k0*f*ux, k0*f*uy), (-k1*f*ux, -k1*f*uy)
def simulate(p0, v0, p1, v1, k0, k1, T, dt):
    x0 = list(p0); x1 = list(p1); w0 = list(v0); w1 = list(v1)
    t = 0.0; out = {0.0: (tuple(x0), tuple(x1))}
    def f(X):
        a0, a1 = accel(X[0], X[1], k0, k1)
        return a0, a1
    X = [x0, x1]; V = [w0, w1]
    n = int(round(T/dt))
    rec_every = int(round(0.02/dt))
    for step in range(1, n+1):
        # RK4 on (x, v)
        def deriv(Xs, Vs):
            a0, a1 = accel(Xs[0], Xs[1], k0, k1)
            return [Vs[0], Vs[1]], [a0, a1]
        Xs = X; Vs = V
        k1x, k1v = [Vs[0], Vs[1]], [accel(Xs[0],Xs[1],k0,k1)[0], accel(Xs[0],Xs[1],k0,k1)[1]]
        def add(P, Q, h): return [[P[i][0]+h*Q[i][0], P[i][1]+h*Q[i][1]] for i in range(2)]
        X2 = add(Xs, k1x, dt/2); V2 = add(Vs, k1v, dt/2)
        k2x, k2v = V2, [accel(X2[0],X2[1],k0,k1)[0], accel(X2[0],X2[1],k0,k1)[1]]
        X3 = add(Xs, k2x, dt/2); V3 = add(Vs, k2v, dt/2)
        k3x, k3v = V3, [accel(X3[0],X3[1],k0,k1)[0], accel(X3[0],X3[1],k0,k1)[1]]
        X4 = add(Xs, k3x, dt); V4 = add(Vs, k3v, dt)
        k4x, k4v = V4, [accel(X4[0],X4[1],k0,k1)[0], accel(X4[0],X4[1],k0,k1)[1]]
        for i in range(2):
            for c in range(2):
                X[i][c] += dt/6*(k1x[i][c]+2*k2x[i][c]+2*k3x[i][c]+k4x[i][c])
                V[i][c] += dt/6*(k1v[i][c]+2*k2v[i][c]+2*k3v[i][c]+k4v[i][c])
        for i in range(2):
            for c in range(2):
                if X[i][c] < 0.0:
                    X[i][c] = -X[i][c]; V[i][c] = -V[i][c]
                elif X[i][c] > L:
                    X[i][c] = 2*L - X[i][c]; V[i][c] = -V[i][c]
        if step % rec_every == 0:
            out[round(step*dt, 6)] = (tuple(X[0]), tuple(X[1]))
    return out
for rid, (k0, k1) in RUNS.items():
    res = json.load(open(f'{base}/results/2026-12-08/r3/lab-keystone/{rid}.json'))
    req = json.load(open(f'{base}/requests/2026-12-08/r3/lab-keystone/{rid}.json'))
    P = req['setup']['particles']
    T = req['setup']['duration']
    sim = simulate(P[0]['pos'], P[0]['vel'], P[1]['pos'], P[1]['vel'], k0, k1, T, 2e-5)
    keys = sorted(sim)
    se = 0.0; n = 0; minsep = 9e9; worst = 0.0; res_by_t = []
    for s in res['samples']:
        t = s['t']
        # nearest sim time
        kt = min(keys, key=lambda q: abs(q-t))
        a, b = sim[kt]
        m0 = s['particles'][0]['pos']; m1 = s['particles'][1]['pos']
        e0 = math.dist(a, m0); e1 = math.dist(b, m1)
        se += e0*e0 + e1*e1; n += 2
        minsep = min(minsep, math.dist(m0, m1))
        res_by_t.append((t, round(math.dist(a,b),3), round(math.dist(m0,m1),3)))
    rmse = math.sqrt(se/n)
    def win(tmax):
        e=0.0; c=0
        for s_ in res['samples']:
            if s_['t'] > tmax: continue
            kt = min(keys, key=lambda q: abs(q-s_['t'])); a,b = sim[kt]
            e += math.dist(a,s_['particles'][0]['pos'])**2 + math.dist(b,s_['particles'][1]['pos'])**2; c+=2
        return math.sqrt(e/c)/L if c else float('nan')
    print(f"{rid}: K=({k0},{k1}) T={T} RMSE/L all={rmse/L:.4f} t<=0.5: {win(0.5):.4f} t<=1: {win(1.0):.4f} t<=2: {win(2.0):.4f}; measured min sep {minsep:.3f}")
    for tt in [0.5, 1.0, 2.0, 4.0, 6.0, 10.0]:
        row = min(res_by_t, key=lambda z: abs(z[0]-tt))
        print(f"   t={row[0]:.2f} model_sep={row[1]} measured_sep={row[2]}")
