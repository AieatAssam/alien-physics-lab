"""Fit ONE A-C pair law across separations 1.5 to 7 using every A-C two-body run we hold (no new experiments).

Model (two particles, elastic walls at 0 and L = 10, RK4 with step H = 0.005, which lands on every sample time):
    a_i = c_i * K(r) / r^2.5 * u_{i->j},   u_{i->j} unit vector from particle i toward the other particle j
    K(r) piecewise linear through free node values at NODES (held constant outside the node range)
    c_A, c_C free species coefficients (negative = repulsive)
Free parameters: c_A, c_C and K at each node (16 total). Start point: lab-c P-0047 law.

Data: all A-C runs with a time window to T, residual = tracker position minus model, all samples.
Reports per run RMSE/L at t<=3, t<=5, t<=T for (a) the fitted unified law and (b) the start law.

Usage: python3 -I fit_unified_AC_2026-12-13.py <repo root> [--write-params out.json]
"""
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import least_squares

ROOT = sys.argv[1]
WRITE = None
if "--write-params" in sys.argv:
    WRITE = sys.argv[sys.argv.index("--write-params") + 1]
L = 10.0
H = 0.005
NODES = np.arange(1.5, 7.0001, 0.5)  # K nodes every 0.5 from 1.5 to 7 (K linear between nodes, as in P-0036)
R_TAB = (5.0, 6.0, 7.0, 8.0, 9.0)
K_TAB = (17.834, 16.617, 15.121, 13.432, 11.624)
TMAX = 30.0

RUNS = []  # (date, rnd, nnn)
for k in range(1, 7):
    RUNS.append(("2026-12-11", "r2", k))
for k in range(1, 4):
    RUNS.append(("2026-12-13", "r1", k))
for k in range(1, 5):
    RUNS.append(("2026-12-12", "r3", k))


def load(date, rnd, nnn):
    base = lambda d: os.path.join(ROOT, d, date, rnd, "lab-vernier", f"{nnn:03d}.json")
    req = json.load(open(base("requests")))
    res = json.load(open(base("results")))
    ps = req["setup"]["particles"]
    sp = [p["species"] for p in ps]
    p0 = np.array([p["pos"] for p in ps], float)
    v0 = np.array([p["vel"] for p in ps], float)
    ts = np.array([s["t"] for s in res["samples"]])
    obs = np.array([[pp["pos"] for pp in sorted(s["particles"], key=lambda q: q["id"])] for s in res["samples"]], float)
    return sp, p0, v0, ts, obs


def simulate_all(data, theta):
    """Vectorised RK4 over all runs. Returns predicted positions on the common grid, shape (nsteps+1, nruns, 2, 2)."""
    cA, cC = theta[0], theta[1]
    hn = theta[2:]
    nruns = len(data)
    pos = np.stack([d[1] for d in data])  # (n,2,2)
    vel = np.stack([d[2] for d in data])
    # per-run species coefficient for particle 0 and 1
    c0 = np.array([cA if d[0][0] == "A" else cC for d in data])
    c1 = np.array([cA if d[0][1] == "A" else cC for d in data])
    nsteps = int(round(TMAX / H))
    traj = np.zeros((nsteps + 1, nruns, 2, 2))
    traj[0] = pos

    def acc(P):
        dv = P[:, 1, :] - P[:, 0, :]
        r = np.maximum(np.sqrt((dv ** 2).sum(-1)), 1e-9)
        u = dv / r[:, None]
        K = np.interp(r, NODES, hn)  # hn holds K at the nodes
        h = K / r ** 2.5
        a0 = (c0 * h)[:, None] * u
        a1 = -(c1 * h)[:, None] * u
        return np.stack([a0, a1], axis=1)

    for s in range(1, nsteps + 1):
        k1v = vel
        k1a = acc(pos)
        p2 = pos + 0.5 * H * k1v
        v2 = vel + 0.5 * H * k1a
        k2v, k2a = v2, acc(p2)
        p3 = pos + 0.5 * H * k2v
        v3 = vel + 0.5 * H * k2a
        k3v, k3a = v3, acc(p3)
        p4 = pos + H * k3v
        v4 = vel + H * k3a
        k4v, k4a = v4, acc(p4)
        pos = pos + H / 6.0 * (k1v + 2 * k2v + 2 * k3v + k4v)
        vel = vel + H / 6.0 * (k1a + 2 * k2a + 2 * k3a + k4a)
        # elastic walls
        lo = pos < 0.0
        hi = pos > L
        pos = np.where(lo, -pos, pos)
        pos = np.where(hi, 2 * L - pos, pos)
        vel = np.where(lo | hi, -vel, vel)
        traj[s] = pos
    return traj


def residuals(theta, data):
    traj = simulate_all(data, theta)
    out = []
    for j, (sp, p0, v0, ts, obs) in enumerate(data):
        idx = np.rint(ts / H).astype(int)
        pred = traj[idx, j]
        out.append((pred - obs).ravel())
    return np.concatenate(out)


def rmse_report(theta, data):
    traj = simulate_all(data, theta)
    rows = []
    for j, (sp, p0, v0, ts, obs) in enumerate(data):
        idx = np.rint(ts / H).astype(int)
        pred = traj[idx, j]
        err = pred - obs
        r = {}
        for tm in (3.0, 5.0, float(ts[-1])):
            m = ts <= tm + 1e-9
            r[tm] = math.sqrt(np.mean(err[m] ** 2)) / L
        rows.append((sp, float(np.hypot(*(p0[0] - p0[1]))), float(ts[-1]), r))
    return rows


def main():
    data = [load(*k) for k in RUNS]
    # start point: lab-c P-0047 law (c_A = q_A q_C / m_A, c_C = q_A q_C / m_C, h = K(r)/r^2.5)
    def K_lc(r):
        if r <= R_TAB[0]:
            return K_TAB[0]
        if r >= R_TAB[-1]:
            return K_TAB[-1]
        return float(np.interp(r, R_TAB, K_TAB))
    h0 = np.array([K_lc(r) for r in NODES])  # start: K table of P-0047
    theta0 = np.concatenate([[-0.5, -0.5 / 0.42], h0])
    print("start rmse/L per run (P-0047 law, should reproduce score_pairs_all lc column):")
    for (sp, sep, T, r) in rmse_report(theta0, data):
        print(f"  {''.join(sorted(sp))} sep {sep:4.2f} T {T:4.1f}  t<=3 {r[3.0]:.4f}  t<=5 {r[5.0]:.4f}  t<=T {r[T]:.4f}")
    # fit
    sol = least_squares(residuals, theta0, args=(data,), x_scale="jac", max_nfev=80, diff_step=1e-4)
    th = sol.x
    print(f"\nfit done: cost {sol.cost:.4f}, nfev {sol.nfev}, status {sol.status}")
    print(f"c_A = {th[0]:.4f}, c_C = {th[1]:.4f}, c_C/c_A = {th[1]/th[0]:.4f} (mass ratio m_A/m_C predicted = 1/0.42 = 2.381 if c_i ~ 1/m_i)")
    print("nodes r -> K(r) (a_i = c_i K(r) / r^2.5 * u):")
    for rn, kv in zip(NODES, th[2:]):
        print(f"  r {rn:5.2f}  K {kv:9.4f}")
    print("\nfitted unified law rmse/L per run:")
    for (sp, sep, T, r) in rmse_report(th, data):
        print(f"  {''.join(sorted(sp))} sep {sep:4.2f} T {T:4.1f}  t<=3 {r[3.0]:.4f}  t<=5 {r[5.0]:.4f}  t<=T {r[T]:.4f}")
    if WRITE:
        json.dump({"c_A": th[0], "c_C": th[1], "nodes": NODES.tolist(), "K": th[2:].tolist()}, open(WRITE, "w"), indent=2)
        print("wrote", WRITE)


if __name__ == "__main__":
    main()
