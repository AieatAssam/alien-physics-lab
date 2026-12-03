"""Diagnostic (post hoc, not a pre-registered decision input): fit the SECOND pair (2-3) in the
4-particle runs 2026-12-01/r3/lab-vernier/013-014 with the same vector estimator as the pooled H27 fit,
and compare with pair 0-1 (the pair the 4-particle check used).

Usage: python3 -I h27_pair23_diag_2026-12-03.py <repo_root>
"""
import json, math, os, sys

ROOT = sys.argv[1]


def model_series(K, ts, h=2e-4):
    s, v, t, out = 1.0, 0.0, 0.0, []
    a = lambda x: -2 * K / x ** 2.5
    for tt in sorted(ts):
        while t < tt - 1e-12:
            dh = min(h, tt - t)
            k1s, k1v = v, a(s)
            k2s, k2v = v + 0.5 * dh * k1v, a(s + 0.5 * dh * k1s)
            k3s, k3v = v + 0.5 * dh * k2v, a(s + 0.5 * dh * k2s)
            k4s, k4v = v + dh * k3v, a(s + dh * k3s)
            s += dh / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += dh / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += dh
        out.append(s)
    return out


def sse(K, ts, d, e):
    pred = model_series(K, ts)
    return sum((dx - s * e[0]) ** 2 + (dy - s * e[1]) ** 2 for (dx, dy), s in zip(d, pred))


def fit(ts, d, e, lo=3.5, hi=4.1, n=121):
    grid = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    vals = [sse(K, ts, d, e) for K in grid]
    i = min(range(n), key=lambda j: vals[j])
    dK = grid[1] - grid[0]
    if 0 < i < n - 1:
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        return grid[i] + 0.5 * dK * (y0 - y2) / (y0 - 2 * y1 + y2)
    return grid[i]


for n in ("013", "014"):
    rq = json.load(open(os.path.join(ROOT, "requests", "2026-12-01/r3/lab-vernier", f"{n}.json")))
    rs = json.load(open(os.path.join(ROOT, "results", "2026-12-01/r3/lab-vernier", f"{n}.json")))
    p = rq["setup"]["particles"]
    for a, b in ((0, 1), (2, 3)):
        ex, ey = p[b]["pos"][0] - p[a]["pos"][0], p[b]["pos"][1] - p[a]["pos"][1]
        r = math.hypot(ex, ey)
        e = (ex / r, ey / r)
        ts, d = [], []
        for smp in rs["samples"]:
            if smp["t"] <= 0:
                continue
            q = smp["particles"]
            ts.append(smp["t"])
            d.append((q[b]["pos"][0] - q[a]["pos"][0], q[b]["pos"][1] - q[a]["pos"][1]))
        K = fit(ts, d, e)
        print(f"{rq['request_id']} pair {a}-{b}: e=({e[0]:+.3f},{e[1]:+.3f}) K={K:.4f}", flush=True)
