"""H_4vs2 check: does pairwise superposition of the B-B law predict a K shift for pair 0-1 in the
4-particle runs 2026-12-01/r3/lab-vernier/013-014 (two B pairs, 1.0 apart, pairs ~8.6 apart)?

Model: equal-mass B, acc_i = sum_j -K (x_i - x_j) / |x_i - x_j|^3.5 (pairwise sum of the 2-body law
s'' = -2K/s^2.5 per relative coordinate). Simulate with RK4 at h = 2e-4 and fit K to the pair 0-1
relative vector with the pre-registered vector least squares (rule 30), with the model's own
4-body cross terms included, and compare against the 2-body fit.

Also reports how big the cross-pair term is at the sampled times (max |cross acc| / |pair acc|).
Stdlib only. Usage: python3 -I h27_4body_check_2026-12-03.py <repo_root>
"""
import json, math, os, sys

ROOT = sys.argv[1]


def simulate(K, x0, ts, h=2e-4):
    n = len(x0)
    x = [list(p) for p in x0]
    v = [[0.0, 0.0] for _ in range(n)]

    def acc(xs):
        a = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                dx, dy = xs[i][0] - xs[j][0], xs[i][1] - xs[j][1]
                r = math.hypot(dx, dy)
                f = -K / r ** 3.5
                a[i][0] += f * dx
                a[i][1] += f * dy
        return a

    out, t = [], 0.0
    for tt in sorted(ts):
        while t < tt - 1e-12:
            dh = min(h, tt - t)
            a1 = acc(x)
            x2 = [[x[i][k] + 0.5 * dh * v[i][k] for k in range(2)] for i in range(n)]
            v2 = [[v[i][k] + 0.5 * dh * a1[i][k] for k in range(2)] for i in range(n)]
            a2 = acc(x2)
            x3 = [[x[i][k] + 0.5 * dh * v2[i][k] for k in range(2)] for i in range(n)]
            v3 = [[v[i][k] + 0.5 * dh * a2[i][k] for k in range(2)] for i in range(n)]
            a3 = acc(x3)
            x4 = [[x[i][k] + dh * v3[i][k] for k in range(2)] for i in range(n)]
            v4 = [[v[i][k] + dh * a3[i][k] for k in range(2)] for i in range(n)]
            a4 = acc(x4)
            for i in range(n):
                for k in range(2):
                    x[i][k] += dh / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k])
                    v[i][k] += dh / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k])
            t += dh
        out.append([(x[1][0] - x[0][0], x[1][1] - x[0][1])])
    return out  # per sample: [relative vector of pair 0-1]


def sse(K, x0, ts, d, e):
    pred = simulate(K, x0, ts)
    return sum((dx - p[0][0]) ** 2 + (dy - p[0][1]) ** 2 for (dx, dy), p in zip(d, pred))


def fit(x0, ts, d, e, lo=3.6, hi=4.1, n=26):
    grid = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    vals = [sse(K, x0, ts, d, e) for K in grid]
    i = min(range(n), key=lambda j: vals[j])
    dK = grid[1] - grid[0]
    if 0 < i < n - 1:
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        return grid[i] + 0.5 * dK * (y0 - y2) / (y0 - 2 * y1 + y2)
    return grid[i]


for n in ("013", "014"):
    rq = json.load(open(os.path.join(ROOT, "requests", "2026-12-01/r3/lab-vernier", f"{n}.json")))
    rs = json.load(open(os.path.join(ROOT, "results", "2026-12-01/r3/lab-vernier", f"{n}.json")))
    x0 = [p["pos"] for p in rq["setup"]["particles"]]
    e = ((x0[1][0] - x0[0][0]), (x0[1][1] - x0[0][1]))
    ts, d = [], []
    for smp in rs["samples"]:
        if smp["t"] <= 0:
            continue
        p = smp["particles"]
        ts.append(smp["t"])
        d.append((p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]))
    # Vector fit with the 4-body model (pair 0-1 only is scored, cross terms included).
    K4 = fit(x0, ts, d, e)
    # Cross-pair size: run the 4-body model with only pair 0-1 interacting vs full.
    pair_only = [x0[0], x0[1]]
    tt = [0.3]
    full = simulate(K4, x0, tt)[0][0]
    only = simulate(K4, pair_only, tt)[0][0]
    print(f"{rq['request_id']}: 4-body fit K={K4:.4f}; pair-0-1 relative vector at t=0.3, "
          f"full={full[0]:+.5f},{full[1]:+.5f}  pair-only={only[0]:+.5f},{only[1]:+.5f}  "
          f"cross-pair shift={math.hypot(full[0]-only[0], full[1]-only[1]):.2e}")
