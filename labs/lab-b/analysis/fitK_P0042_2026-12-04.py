"""Per-run K fit for the P-0042 constant-K claim (lab-b, 2026-12-04, round 3).

Model: pair at rest, equal masses, centre fixed. Separation s(t) obeys s'' = -2K / s**2.5,
s(0) = r0, s'(0) = 0, and the relative vector is d(t) = s(t) * e, with e the unit initial direction
taken from the request (exact initial conditions). Fit K by least squares on the full 2-D residual
|d_meas(t) - s_K(t) e|^2 over 0 < t <= T. SE from the curvature of the sum of squares, with sigma^2
estimated from the residuals. Also reports the K = 0 (zero-force) residual for reference.

Usage: python3 -I fitK_P0042_2026-12-04.py <repo_root> <suffix> [<suffix> ...]
  suffix like 2026-12-04/r2/lab-b/001 (reads requests/<suffix>.json and results/<suffix>.json)
"""
import json
import math
import os
import sys

root = sys.argv[1]
suffixes = sys.argv[2:]
L = 10.0
H = 0.00015 / 4  # integration step: 4 steps per sample interval (sample_dt = 0.00015)


def sep_series(r0, K, dt, n):
    """s at t = k*dt, k = 1..n, by RK4 with step H (dt must be a multiple of H)."""
    per = int(round(dt / H))

    def acc(s):
        return -2.0 * K / s ** 2.5

    s, v = r0, 0.0
    out = []
    for _ in range(n):
        for _ in range(per):
            k1s, k1v = v, acc(s)
            k2s, k2v = v + 0.5 * H * k1v, acc(s + 0.5 * H * k1s)
            k3s, k3v = v + 0.5 * H * k2v, acc(s + 0.5 * H * k2s)
            k4s, k4v = v + H * k3v, acc(s + H * k3s)
            s += H / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += H / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        out.append(s)
    return out


def ss(K, data, r0, e, dt, n):
    s = sep_series(r0, K, dt, n)
    tot = 0.0
    for (ts, dx, dy), sk in zip(data, s):
        tot += (dx - sk * e[0]) ** 2 + (dy - sk * e[1]) ** 2
    return tot


def fit(data, r0, e, dt, n):
    lo, hi = 2.5, 5.5
    g = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = ss(c, data, r0, e, dt, n), ss(d, data, r0, e, dt, n)
    for _ in range(60):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = ss(c, data, r0, e, dt, n)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = ss(d, data, r0, e, dt, n)
        if abs(b - a) < 1e-6:
            break
    K = (a + b) / 2
    smin = ss(K, data, r0, e, dt, n)
    h = 0.002
    curv = (ss(K + h, data, r0, e, dt, n) - 2 * smin + ss(K - h, data, r0, e, dt, n)) / (h * h)
    nres = 2 * len(data)
    sigma2 = smin / (nres - 1)
    se = math.sqrt(2 * sigma2 / curv) if curv > 0 else float("nan")
    return K, se, smin, sigma2


results = []
for suf in suffixes:
    req = json.load(open(os.path.join(root, "requests", suf + ".json")))
    res = json.load(open(os.path.join(root, "results", suf + ".json")))
    parts = req["setup"]["particles"]
    p0 = parts[0]["pos"]
    p1 = parts[1]["pos"]
    r0 = math.dist(p0, p1)
    e = [(p1[0] - p0[0]) / r0, (p1[1] - p0[1]) / r0]
    T = req["setup"]["duration"]
    dt = req["setup"]["sample_dt"]
    n = int(round(T / dt))

    # measured relative vector from the tracker samples, t = k*dt
    byid = {}
    for smp in res["samples"]:
        t = round(float(smp["t"]), 9)
        if t <= 0 or t > T + 1e-9:
            continue
        q = {p["id"]: p["pos"] for p in smp["particles"]}
        dx = q[1][0] - q[0][0]
        dy = q[1][1] - q[0][1]
        byid[t] = (dx, dy)
    data = []
    for k in range(1, n + 1):
        t = round(k * dt, 9)
        if t in byid:
            dx, dy = byid[t]
            data.append((t, dx, dy))

    K, se, smin, sigma2 = fit(data, r0, e, dt, n)
    s0 = ss(0.0, data, r0, e, dt, n)
    results.append({
        "id": suf,
        "r0": round(r0, 4),
        "n_samples": len(data),
        "K_fit": round(K, 4),
        "K_se": round(se, 4),
        "resid_rms_per_coord": round(math.sqrt(sigma2), 5),
        "rms_over_L_at_fit": round(math.sqrt(smin / (2 * len(data))) / L, 5),
        "zero_force_rms_over_L": round(math.sqrt(s0 / (2 * len(data))) / L, 5),
    })

print(json.dumps(results, indent=1))
