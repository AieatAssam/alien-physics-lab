"""Score 2026-12-09 r3 requests 001-007 (lab-keystone) against the pre-registered bars in NOTEBOOK.md.

001-004, 007: cubic-fit accelerations at t=0 (fit window t<=0.3 for the 0.6 runs, t<=0.4 for 007),
compared with the pair table (K = coefficient on species i due to j, magnitude K/r^2.5, positive = attraction).
005, 006: integrate the pair table through the request's initial state, RMSE/L to t<=1.5.

Usage: python3 -I score_1209_r3.py <repo_root>
Pure python, no numpy.
"""
import json, math, sys

base = sys.argv[1]
L = 10.0
K = {('A', 'A'): 11.3, ('A', 'B'): 5.39, ('B', 'A'): 7.33, ('A', 'C'): -6.25, ('C', 'A'): -14.78,
     ('B', 'B'): 3.9, ('B', 'C'): -4.32, ('C', 'B'): -7.31, ('C', 'C'): 9.31}


def solve(M, b):
    n = len(b)
    A = [row[:] + [b[i]] for i, row in enumerate(M)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[c][c] != 0:
                f = A[r][c] / A[c][c]
                for k in range(c, n + 1):
                    A[r][k] -= f * A[c][k]
    return [A[i][n] / A[i][i] for i in range(n)]


def cubic_acc0(ts, xs, tmax):
    """Least-squares fit x(t)=x0+v0 t + a t^2/2 + j t^3/6 on t<=tmax; return a(0)."""
    pts = [(t, x) for t, x in zip(ts, xs) if t <= tmax + 1e-9]
    # basis: 1, t, t^2/2, t^3/6
    M = [[0.0] * 4 for _ in range(4)]
    b = [0.0] * 4
    for t, x in pts:
        phi = [1.0, t, t * t / 2, t ** 3 / 6]
        for i in range(4):
            b[i] += phi[i] * x
            for j in range(4):
                M[i][j] += phi[i] * phi[j]
    c = solve(M, b)
    return c[2]


def acc_table(sp, X):
    N = len(sp)
    A = [[0.0, 0.0] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if i == j:
                continue
            dx = X[j][0] - X[i][0]
            dy = X[j][1] - X[i][1]
            r = math.hypot(dx, dy)
            f = K[(sp[i], sp[j])] / r ** 2.5
            A[i][0] += f * dx / r
            A[i][1] += f * dy / r
    return A


def integrate(sp, X, V, T, dt=5e-5, every=0.01):
    X = [list(x) for x in X]
    V = [list(v) for v in V]
    N = len(sp)
    rec = {0.0: [list(x) for x in X]}
    n = int(round(T / dt))
    ev = int(round(every / dt))

    def clamp(i, c):
        if X[i][c] < 0:
            X[i][c] = -X[i][c]
            V[i][c] = -V[i][c]
        elif X[i][c] > L:
            X[i][c] = 2 * L - X[i][c]
            V[i][c] = -V[i][c]

    for s in range(1, n + 1):
        def deriv(Xs, Vs):
            return Vs, acc_table(sp, Xs)
        k1x, k1v = deriv(X, V)
        X2 = [[X[i][c] + dt / 2 * k1x[i][c] for c in range(2)] for i in range(N)]
        V2 = [[V[i][c] + dt / 2 * k1v[i][c] for c in range(2)] for i in range(N)]
        k2x, k2v = deriv(X2, V2)
        X3 = [[X[i][c] + dt / 2 * k2x[i][c] for c in range(2)] for i in range(N)]
        V3 = [[V[i][c] + dt / 2 * k2v[i][c] for c in range(2)] for i in range(N)]
        k3x, k3v = deriv(X3, V3)
        X4 = [[X[i][c] + dt * k3x[i][c] for c in range(2)] for i in range(N)]
        V4 = [[V[i][c] + dt * k3v[i][c] for c in range(2)] for i in range(N)]
        k4x, k4v = deriv(X4, V4)
        for i in range(N):
            for c in range(2):
                X[i][c] += dt / 6 * (k1x[i][c] + 2 * k2x[i][c] + 2 * k3x[i][c] + k4x[i][c])
                V[i][c] += dt / 6 * (k1v[i][c] + 2 * k2v[i][c] + 2 * k3v[i][c] + k4v[i][c])
                clamp(i, c)
        if s % ev == 0:
            rec[round(s * dt, 6)] = [list(x) for x in X]
    return rec


def rmse_over(rec, res, tmax):
    keys = sorted(rec)
    e = 0.0
    c = 0
    for smp in res['samples']:
        if smp['t'] > tmax + 1e-9:
            continue
        kt = min(keys, key=lambda q: abs(q - smp['t']))
        for i, p in enumerate(smp['particles']):
            e += math.dist(rec[kt][i], p['pos']) ** 2
            c += 1
    return math.sqrt(e / c) / L if c else float('nan')


def load(i):
    req = json.load(open(f'{base}/requests/2026-12-09/r3/lab-keystone/{i}.json'))
    res = json.load(open(f'{base}/results/2026-12-09/r3/lab-keystone/{i}.json'))
    return req, res


def meas_series(res, n_part):
    ts = [s['t'] for s in res['samples']]
    xs = [[s['particles'][k]['pos'] for s in res['samples']] for k in range(n_part)]
    return ts, xs


def early_acc(res, n_part, tmax):
    ts, xs = meas_series(res, n_part)
    out = []
    for k in range(n_part):
        ax = cubic_acc0(ts, [p[0] for p in xs[k]], tmax)
        ay = cubic_acc0(ts, [p[1] for p in xs[k]], tmax)
        out.append((ax, ay))
    return out


def table_acc0(req):
    sp = [p['species'] for p in req['setup']['particles']]
    X = [p['pos'] for p in req['setup']['particles']]
    return sp, acc_table(sp, X)


print("== Early accelerations at t=0 (cubic fit), measured vs pair table")
for rid, tmax in [('001', 0.3), ('002', 0.3), ('003', 0.3), ('004', 0.3), ('007', 0.4)]:
    req, res = load(rid)
    sp, tab = table_acc0(req)
    meas = early_acc(res, len(sp), tmax)
    print(f"-- {rid} species {sp} fit t<={tmax}")
    for k in range(len(sp)):
        mx, my = meas[k]
        tx, ty = tab[k]
        mm = math.hypot(mx, my)
        tt = math.hypot(tx, ty)
        ratio = mm / tt if tt else float('nan')
        print(f"   {sp[k]}{k}: meas ({mx:6.2f},{my:6.2f}) |a|={mm:6.2f}   table ({tx:6.2f},{ty:6.2f}) |a|={tt:6.2f}   ratio {ratio:5.2f}")

print("== Pair-table integration through the initial state, RMSE/L")
for rid, tmax in [('005', 1.5), ('006', 1.5), ('007', 1.5)]:
    req, res = load(rid)
    sp = [p['species'] for p in req['setup']['particles']]
    X = [p['pos'] for p in req['setup']['particles']]
    V = [p['vel'] for p in req['setup']['particles']]
    T = req['setup']['duration']
    rec = integrate(sp, X, V, T)
    for tm in (0.5, 1.0, 1.5):
        print(f"   {rid} {sp} t<={tm}: RMSE/L {rmse_over(rec, res, tm):.4f}")
