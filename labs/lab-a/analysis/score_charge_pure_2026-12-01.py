"""Plumbline (lab-a), 2026-12-01: pure-Python rescore of the 2026-11-30 charge-mass runs (numpy is not installed here).

Model (N-body, pairwise): a_i = sum_j g_ij K(r_ij) / r_ij^2.5 * (x_j - x_i)/r_ij / m_i
K = P-0037 nodes on [2.5, 9] (linear, clamped outside). m = {A 1, B 0.72, C 0.42}. Attraction for g > 0.
Pre-registered g: AB +0.50, AC -0.50, BC -0.25, BB +0.25, AA +1.00, CC +0.25 (CC 0.28 from round-1 fit).
Per run: g_best and 1-sigma from delta chi2 = 1 (free g for two-body runs), chi2/n at g_best and at pre-reg g.
Window: contiguous from t = 0 up to the first sample with a measured pair separation <= WIN (3.0); the sim bounces at close range and the law does not model that. Sigma 0.05 per coordinate.
Usage: python3 -I score_charge_pure_2026-12-01.py <repo_root> <run_id> [<run_id> ...]
"""
import json
import math
import os
import sys

ROOT = sys.argv[1]
RUNS = sys.argv[2:]
WIN = 3.0
SIG = 0.05
R_T = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
K_T = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
MASS = {"A": 1.0, "B": 0.72, "C": 0.42}
PRE = {"AB": 0.5, "AC": -0.5, "BC": -0.25, "BB": 0.25, "AA": 1.0, "CC": 0.25}


def K(r):
    if r <= R_T[0]:
        return K_T[0]
    if r >= R_T[-1]:
        return K_T[-1]
    for i in range(len(R_T) - 1):
        if R_T[i] <= r <= R_T[i + 1]:
            f = (r - R_T[i]) / (R_T[i + 1] - R_T[i])
            return K_T[i] + f * (K_T[i + 1] - K_T[i])


def gfun(sp, gmap, i, j):
    key = sp[i] + sp[j]
    if key in gmap:
        return gmap[key]
    return gmap[sp[j] + sp[i]]


def accel(x, sp, gmap):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            F = gfun(sp, gmap, i, j) * K(r) / r ** 2.5
            ux, uy = dx / r, dy / r
            # force on i toward j is F (for g>0), force on j toward i is F
            a[i][0] += F * ux / MASS[sp[i]]
            a[i][1] += F * uy / MASS[sp[i]]
            a[j][0] -= F * ux / MASS[sp[j]]
            a[j][1] -= F * uy / MASS[sp[j]]
    return a


def traj(x0, sp, gmap, T, dt):
    n = len(x0)
    x = [list(p) for p in x0]
    v = [[0.0, 0.0] for _ in range(n)]
    out = [[list(p) for p in x]]
    steps = int(round(T / dt))
    for _ in range(steps):
        a1 = accel(x, sp, gmap)
        x2 = [[x[i][k] + 0.5 * dt * v[i][k] for k in range(2)] for i in range(n)]
        v2 = [[v[i][k] + 0.5 * dt * a1[i][k] for k in range(2)] for i in range(n)]
        a2 = accel(x2, sp, gmap)
        x3 = [[x[i][k] + 0.5 * dt * v2[i][k] for k in range(2)] for i in range(n)]
        v3 = [[v[i][k] + 0.5 * dt * a2[i][k] for k in range(2)] for i in range(n)]
        a3 = accel(x3, sp, gmap)
        x4 = [[x[i][k] + dt * v3[i][k] for k in range(2)] for i in range(n)]
        v4 = [[v[i][k] + dt * a3[i][k] for k in range(2)] for i in range(n)]
        a4 = accel(x4, sp, gmap)
        for i in range(n):
            for k in range(2):
                x[i][k] += dt / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
                v[i][k] += dt / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
        out.append([list(p) for p in x])
    return out


def load(rid):
    req = json.load(open(os.path.join(ROOT, "requests", rid + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", rid + ".json")))
    s = req["setup"]
    sp = "".join(p["species"] for p in s["particles"])
    x0 = [p["pos"] for p in s["particles"]]
    T, dt = s["duration"], s["sample_dt"]
    meas = []
    for smp in res["samples"]:
        if smp["t"] <= 0:
            continue
        P = {q["id"]: q["pos"] for q in smp["particles"]}
        ids = sorted(P)
        min_sep = min(math.dist(P[a], P[b]) for k, a in enumerate(ids) for b in ids[k + 1:])
        if min_sep <= WIN:
            break  # contiguous pre-contact window: stop at the first sample below WIN (bounces are not modelled)
        meas.append((smp["t"], [P[i] for i in ids]))
    return sp, x0, T, dt, meas, res


def chi2(gmap, x0, sp, T, dt, meas, ndt):
    tr = traj(x0, sp, gmap, T, ndt)
    c, n = 0.0, 0
    for t, P in meas:
        k = int(round(t / ndt))
        if k >= len(tr):
            continue
        for a, b in zip(P, tr[k]):
            for c_ in range(2):
                c += (a[c_] - b[c_]) ** 2
                n += 1
    return c / SIG ** 2, n


for rid in RUNS:
    sp, x0, T, dt, meas, res = load(rid)
    ndt = min(dt, 0.005)
    if not meas:
        print(rid, sp, "window empty"); continue
    # Pre-registered gmap for this run's pair (and its reverse key)
    pair_keys = {}
    for i in range(len(sp)):
        for j in range(i + 1, len(sp)):
            pair_keys[sp[i] + sp[j]] = None
    pre = {k: PRE.get(k, PRE.get(k[::-1])) for k in pair_keys}
    c_pre, n_pts = chi2(pre, x0, sp, T, dt, meas, ndt)
    line = f"{rid} {sp} T={T} n_samp={len(meas)} chi2/n at pre-reg={c_pre/n_pts:.3f} pre={ {k: v for k, v in pre.items()} }"
    if len(sp) == 2:
        key = sp
        best, scan = None, []
        for g in [round(-1.2 + 0.01 * i, 4) for i in range(281)]:
            c, n = chi2({key: g}, x0, sp, T, dt, meas, ndt)
            scan.append((g, c / n))
            if best is None or c < best[1]:
                best = (g, c, n)
        ok = [g for g, cn in scan if cn <= best[1] / best[2] + 1.0 / best[2]]  # delta chi2 = 1
        line += f" | g_best={best[0]:.3f} chi2/n={best[1]/best[2]:.3f} 1sig~[{min(ok):.3f},{max(ok):.3f}]"
    print(line, flush=True)
