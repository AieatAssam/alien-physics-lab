"""Diagnostic: integrate the P-0044 pair law (K table, charges, masses) with a free scale s on K,
and fit s to measured tracker positions of close-range runs (pure python, -I).
Usage: python3 -I scale_fit_close_2026_12_08.py <result.json> <request.json> <tmax>
Reports RMSE/L over t <= tmax for a grid of s, and the best s.
Model note: flat K below r = 5 (the P-0044 end value), no contact model, floor r = 0.5 as in P-0044.
"""
import json, math, sys

L = 10.0
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
R_FLOOR = 0.5
H = 0.002


def K(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            t = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + t * (K_TAB[i + 1] - K_TAB[i])


def accel(x, sp, s):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]; dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            rr = max(r, R_FLOOR)
            ux, uy = dx / r, dy / r
            qq = Q[sp[i]] * Q[sp[j]]
            fi = s * qq * K(rr) / (M[sp[i]] * rr ** 2.5)
            fj = s * qq * K(rr) / (M[sp[j]] * rr ** 2.5)
            a[i][0] += fi * ux; a[i][1] += fi * uy
            a[j][0] -= fj * ux; a[j][1] -= fj * uy
    return a


def simulate(x0, v0, sp, s, times):
    x = [list(p) for p in x0]; v = [list(p) for p in v0]
    out = {0.0: [list(p) for p in x]}
    t = 0.0
    ti = sorted(times)
    k = 0
    while k < len(ti) and ti[k] <= 0:
        k += 1
    nsteps = int(round(ti[-1] / H)) if ti else 0
    for step in range(nsteps):
        def f(xx, vv):
            return vv, accel(xx, sp, s)
        def add(p, q, c):
            return [[p[i][d] + c * q[i][d] for d in range(2)] for i in range(len(p))]
        k1x, k1v = f(x, v)
        k2x, k2v = f(add(x, k1x, H / 2), add(v, k1v, H / 2))
        k3x, k3v = f(add(x, k2x, H / 2), add(v, k2v, H / 2))
        k4x, k4v = f(add(x, k3x, H), add(v, k3v, H))
        x = [[x[i][d] + H / 6 * (k1x[i][d] + 2 * k2x[i][d] + 2 * k3x[i][d] + k4x[i][d]) for d in range(2)] for i in range(len(x))]
        v = [[v[i][d] + H / 6 * (k1v[i][d] + 2 * k2v[i][d] + 2 * k3v[i][d] + k4v[i][d]) for d in range(2)] for i in range(len(v))]
        t = (step + 1) * H
        for i in range(len(x)):
            for d in range(2):
                if x[i][d] < 0: x[i][d] = -x[i][d]; v[i][d] = -v[i][d]
                if x[i][d] > L: x[i][d] = 2 * L - x[i][d]; v[i][d] = -v[i][d]
        out[round(t, 6)] = [list(p) for p in x]
    return out


def main(res_path, req_path, tmax):
    S = json.load(open(res_path))['samples']
    parts = json.load(open(req_path))['setup']['particles']
    sp = [p['species'] for p in parts]
    x0 = [p['pos'] for p in parts]; v0 = [p['vel'] for p in parts]
    samples = [s for s in S if 0 < s['t'] <= tmax + 1e-9]
    times = [s['t'] for s in samples]
    best = None
    for s in [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0]:
        sim = simulate(x0, v0, sp, s, times)
        se = 0.0; cnt = 0
        for smp in samples:
            tk = min(sim.keys(), key=lambda q: abs(q - smp['t']))
            pred = sim[tk]
            meas = [q['pos'] for q in sorted(smp['particles'], key=lambda q: q['id'])]
            for a, b in zip(pred, meas):
                se += (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2; cnt += 2
        rmse = math.sqrt(se / cnt) / L
        print('s=%.2f RMSE/L(t<=%g)=%.5f' % (s, tmax, rmse))
        if best is None or rmse < best[1]:
            best = (s, rmse)
    print('best s', best)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]))
