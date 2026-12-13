"""Fit each round-3 two-body at-rest run (2026-12-12/r3/lab-vernier/001-014) with a free pair law.

Model (two particles, zero initial velocity, chamber units):
  a_1 = +k1 * u / r^p   (u = unit vector from 1 to 2; k1 > 0 = attraction on particle 1)
  a_2 = +k2 * u / r^p   (k2 > 0 = attraction on particle 2; both particles pulled toward each other)
Free per run: x1_0, y1_0, x2_0, y2_0 (initial positions, tracker noise), k1, k2, p.
Integrated with RK4 at dt 0.01. Fit: scipy least_squares, multi-start over sign of k and p.
Reports per run: k1, k2, p, RMSE/L (noise floor ~0.005), k1/k2 (= m2/m1 for an equal-and-opposite force).

Usage: python3 -I fit_twobody_2026-12-13.py <repo root>
"""
import json, sys, os
import numpy as np
from scipy.optimize import least_squares

ROOT = sys.argv[1]
L = 10.0
DIR = os.path.join(ROOT, "results", "2026-12-12", "r3", "lab-vernier")
REQ = os.path.join(ROOT, "requests", "2026-12-12", "r3", "lab-vernier")
DT = 0.01


def simulate(theta, t_obs):
    x1, y1, x2, y2, k1, k2, p = theta
    def F(s):
        d = s[2:4] - s[0:2]
        r = max(np.hypot(d[0], d[1]), 1e-6)
        u = d / r
        f = u / r**p
        acc = np.concatenate([k1 * f, -k2 * f])  # placeholder sign fixed below
        return np.concatenate([s[4:], acc])
    # sign convention: particle 2 pulled toward 1 when k2 > 0  -> a_2 = -k2 * u / r^p
    def F2(s):
        d = s[2:4] - s[0:2]
        r = max(np.hypot(d[0], d[1]), 1e-6)
        u = d / r
        f = u / r**p
        acc = np.concatenate([k1 * f, -k2 * f])
        return np.concatenate([s[4:], acc])
    s = np.array([x1, y1, x2, y2, 0.0, 0.0, 0.0, 0.0])
    out = np.zeros((len(t_obs), 4))
    t = 0.0
    for i, tt in enumerate(t_obs):
        while t + 1e-12 < tt:
            h = min(DT, tt - t)
            a = F2(s); b = F2(s + 0.5 * h * a); c = F2(s + 0.5 * h * b); e = F2(s + h * c)
            s = s + h / 6.0 * (a + 2 * b + 2 * c + e)
            t += h
        out[i] = s[:4]
    return out


def load_run(k):
    res = json.load(open(os.path.join(DIR, f"{k:03d}.json")))
    req = json.load(open(os.path.join(REQ, f"{k:03d}.json")))
    sp = [p["species"] for p in req["setup"]["particles"]]
    t, obs = [], []
    for s in res["samples"]:
        t.append(s["t"])
        obs.append([c for pp in sorted(s["particles"], key=lambda q: q["id"]) for c in pp["pos"]])
    return sp, req, np.array(t), np.array(obs)


def fit_run(obs, t, p_init):
    best = None
    for k0 in ((-5.0, -5.0), (5.0, 5.0), (-5.0, 5.0), (5.0, -5.0)):
        for p0 in p_init:
            x0 = [obs[0, 0], obs[0, 1], obs[0, 2], obs[0, 3], k0[0], k0[1], p0]
            def res(th):
                return (simulate(th, t) - obs).ravel()
            sol = least_squares(res, x0, bounds=([-np.inf]*4 + [-100, -100, 0.5], [np.inf]*4 + [100, 100, 4.0]),
                                x_scale=[0.05]*4 + [1, 1, 0.1], max_nfev=200)
            rmse = np.sqrt(np.mean(sol.fun**2))
            if best is None or rmse < best[1]:
                best = (sol.x, rmse)
    return best


def main():
    rows = []
    for k in range(1, 15):
        sp, req, t, obs = load_run(k)
        th, rmse = fit_run(obs, t, p_init=(2.0,))
        ps = req["setup"]["particles"]
        d0 = np.hypot(ps[1]["pos"][0] - ps[0]["pos"][0], ps[1]["pos"][1] - ps[0]["pos"][1])
        rows.append((k, sp[0] + sp[1], d0, th[4], th[5], th[6], rmse / L))
    print(f"{'run':>3} {'pair':>4} {'r0':>5} {'k1':>8} {'k2':>8} {'p':>6} {'RMSE/L':>8} {'k1/k2':>7}")
    for k, pair, d0, k1, k2, p, rl in rows:
        ratio = k1 / k2 if k2 else float('nan')
        print(f"{k:>3} {pair:>4} {d0:5.2f} {k1:8.3f} {k2:8.3f} {p:6.3f} {rl:8.5f} {ratio:7.3f}")
    return rows


if __name__ == "__main__":
    main()
