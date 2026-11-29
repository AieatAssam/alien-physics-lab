"""Plumbline scoring of 2026-11-29 round 1 (r1/001-005) and the pre-registered grant prediction (2026-11-29).

Model (pairwise, Newton III, walls elastic at 0 and 10):
  F_ij = s * q_i q_j * K(r_ij) / r_ij^2.5, along the line i-j, attractive for q_i q_j > 0
  a_i = sum_j F_ij / m_i,   q = {A: 1, B: +0.5, C: -0.5},  m = {A: 1, B: 0.72, C: 0.42}
  K(r): flat clamp at K(5) = 17.834 below 5, then the P-0029 table (linear 5..9), flat beyond 9 (np.interp).
s = 1 is the charge-mass law as stated. s is a single global scale on all pair couplings,
fitted per run to the tracker positions (sigma 0.05, 1-sigma from chi2 + 1).

Judged-style RMSE/L: sqrt(mean over samples, particles, coords of (pred - meas)^2) / L, L = 10.

Run: python3 -I score_2026-11-29_r1.py <repo_root> <site-packages dir for numpy>
"""
import json
import math
import os
import sys

sys.path.insert(0, sys.argv[2])
import numpy as np  # noqa: E402

ROOT = sys.argv[1]
L = 10.0
SIG = 0.05
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
R_TAB = np.array([5.0, 6.0, 7.0, 8.0, 9.0])
K_TAB = np.array([17.834, 16.617, 15.121, 13.432, 11.624])
H = 0.002


def K(r):
    return float(np.interp(r, R_TAB, K_TAB))


def simulate(x0, species, T, dt_out, s=1.0):
    n = len(species)
    q = np.array([Q[sp] for sp in species])
    m = np.array([M[sp] for sp in species])
    x = np.array(x0, dtype=float)
    v = np.zeros_like(x)

    def acc(x):
        a = np.zeros_like(x)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                d = x[j] - x[i]
                r = math.hypot(d[0], d[1])
                f = s * q[i] * q[j] * K(r) / r ** 2.5
                a[i] += f * d / r / m[i]
        return a

    def walls(x, v):
        for k in range(2):
            lo = x[:, k] < 0
            hi = x[:, k] > L
            x[lo, k] = -x[lo, k]
            v[lo, k] = -v[lo, k]
            x[hi, k] = 2 * L - x[hi, k]
            v[hi, k] = -v[hi, k]
        return x, v

    n_out = int(round(T / dt_out))
    out = [x.copy()]
    t = 0.0
    for i in range(1, n_out + 1):
        target = i * dt_out
        while t < target - 1e-12:
            h = min(H, target - t)
            k1x, k1v = v, acc(x)
            x2, v2 = x + h / 2 * k1x, v + h / 2 * k1v
            k2x, k2v = v2, acc(x2)
            x3, v3 = x + h / 2 * k2x, v + h / 2 * k2v
            k3x, k3v = v3, acc(x3)
            x4, v4 = x + h * k3x, v + h * k3v
            k4x, k4v = v4, acc(x4)
            x = x + h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
            v = v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            x, v = walls(x, v)
            t += h
        out.append(x.copy())
    return out


def load(rd, n):
    req = json.load(open(os.path.join(ROOT, "requests", rd, n + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", rd, n + ".json")))
    return req, res


def measured(res):
    return [np.array([p["pos"] for p in smp["particles"]]) for smp in res["samples"]]


def min_pair(traj):
    m = 1e9
    for p in traj:
        p = np.array(p)
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                m = min(m, math.dist(p[i], p[j]))
    return m


def rmse_l(pred, meas):
    se = 0.0
    cnt = 0
    for a, b in zip(pred, meas):
        se += float(np.sum((a - b) ** 2))
        cnt += b.size
    return math.sqrt(se / cnt) / L


def scale_fit(req, res):
    s_ = req["setup"]
    species = [p["species"] for p in s_["particles"]]
    x0 = [p["pos"] for p in s_["particles"]]
    T, dt = s_["duration"], s_["sample_dt"]
    meas = measured(res)
    grid = np.round(np.arange(0.70, 1.3001, 0.01), 3)
    chis = []
    for sc in grid:
        pred = simulate(x0, species, T, dt, s=sc)
        c = sum(float(np.sum((a - b) ** 2)) for a, b in zip(pred, meas)) / SIG ** 2
        chis.append(c)
    chis = np.array(chis)
    i = int(np.argmin(chis))
    ok = grid[chis <= chis[i] + 1.0]
    ndof = 2 * len(species) * len(meas)
    return grid[i], ok.min(), ok.max(), chis[i] / ndof


if __name__ == "__main__":
    print("== 2026-11-29 r1 (research), charge-mass law, s = 1 as stated")
    for n in ["001", "002", "003", "004", "005"]:
        req, res = load("2026-11-29/r1/lab-a", n)
        s_ = req["setup"]
        species = [p["species"] for p in s_["particles"]]
        x0 = [p["pos"] for p in s_["particles"]]
        T, dt = s_["duration"], s_["sample_dt"]
        pred = simulate(x0, species, T, dt, s=1.0)
        meas = measured(res)
        r0min = min_pair(x0[None, :, :]) if False else min(math.dist(x0[i], x0[j]) for i in range(len(x0)) for j in range(i + 1, len(x0)))
        best, lo, hi, rchi = scale_fit(req, res)
        print("%s %s N=%d T=%.2f r0min=%.2f  RMSE/L(s=1)=%.5f  min pair (model) %.2f  s_fit=%.2f (%.2f..%.2f) chi2/dof=%.2f" % (
            n, "".join(species), len(species), T, r0min, rmse_l(pred, meas), min_pair(pred), best, lo, hi, rchi))

    print("== grant prediction (2026-11-29, pre-registered before filing)")
    gp = json.load(open(os.path.join(ROOT, "grants", "2026-11-29", "proposals", "lab-a.json")))["setup"]
    species = [p["species"] for p in gp["particles"]]
    x0 = [p["pos"] for p in gp["particles"]]
    T, dt = gp["duration"], gp["sample_dt"]
    pred = simulate(x0, species, T, dt, s=1.0)
    mp = [min(math.dist(p[i], p[j]) for i in range(len(p)) for j in range(i + 1, len(p))) for p in pred]
    t_grid = np.arange(0, T + 1e-9, dt)
    first_below = next((t_grid[k] for k, v in enumerate(mp) if v < 1.0), None)
    print("model min pair over T=%.1f: %.3f  (first below 1.0 at t=%s)" % (T, min(mp), first_below))
    for tt in [0.5, 1.0, 1.5, 2.0]:
        k = int(round(tt / dt))
        if k < len(mp):
            print("  t=%.1f model min pair %.3f" % (tt, mp[k]))
