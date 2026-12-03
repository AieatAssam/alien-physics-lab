"""H27 pooled vector fit over the eight 2-particle B-B runs (r1 001-004, r2 001-004).

Estimator: pre-registered vector least squares. d(t) = p1(t) - p0(t) is fitted against s(t) * e,
where e is the unit initial direction taken from the REQUEST and s(t) solves s'' = -2K / s^2.5,
s(0) = 1, s'(0) = 0 (RK4, h = 2e-4).

Reports per-run K, the mean of per-run K, the joint (shared-K) fit over all eight runs, and the
pre-registered decision rule. Stdlib only.

Usage: python3 -I h27_pooled_2026-12-03.py <repo_root>
"""
import json, math, os, sys

ROOT = sys.argv[1]
RUNS = [("2026-12-03/r1/lab-vernier", n) for n in ("001", "002", "003", "004")] + \
       [("2026-12-03/r2/lab-vernier", n) for n in ("001", "002", "003", "004")]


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


def unit_dir(setup):
    p = setup["particles"]
    dx, dy = p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]
    r = math.hypot(dx, dy)
    return dx / r, dy / r, r


def load(rel, n):
    rq = json.load(open(os.path.join(ROOT, "requests", rel, f"{n}.json")))
    rs = json.load(open(os.path.join(ROOT, "results", rel, f"{n}.json")))
    ex, ey, r0 = unit_dir(rq["setup"])
    ts, d = [], []
    for smp in rs["samples"]:
        if smp["t"] <= 0:
            continue
        p = smp["particles"]
        ts.append(smp["t"])
        d.append((p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]))
    return rq["request_id"], (ex, ey), r0, ts, d


def sse_run(K, ts, d, e):
    pred = model_series(K, ts)
    ex, ey = e
    return sum((dx - s * ex) ** 2 + (dy - s * ey) ** 2 for (dx, dy), s in zip(d, pred))


def minimise(f, lo=3.5, hi=4.1, n=241):
    grid = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    vals = [f(K) for K in grid]
    i = min(range(n), key=lambda j: vals[j])
    dK = grid[1] - grid[0]
    if 0 < i < n - 1:
        y0, y1, y2 = vals[i - 1], vals[i], vals[i + 1]
        Kf = grid[i] + 0.5 * dK * (y0 - y2) / (y0 - 2 * y1 + y2)
    else:
        Kf = grid[i]
    return Kf, vals


def curvature_se(f, K, sigma2):
    d2 = (f(K + 0.01) - 2 * f(K) + f(K - 0.01)) / 0.01 ** 2
    return math.sqrt(2 * sigma2 / d2) if d2 > 0 else float("nan")


data = []
for rel, n in RUNS:
    rid, e, r0, ts, d = load(rel, n)
    f = lambda K, ts=ts, d=d, e=e: sse_run(K, ts, d, e)
    K, _ = minimise(f)
    sigma2 = f(K) / (2 * len(ts))
    se = curvature_se(f, K, sigma2)
    data.append((rid, e, r0, ts, d, K, se, math.sqrt(sigma2)))
    print(f"{rid}: e=({e[0]:+.4f},{e[1]:+.4f}) r0={r0:.4f}  K={K:.4f}  SE(curv)={se:.4f}  resid sd/coord={math.sqrt(sigma2):.4f}")

Ks = [x[5] for x in data]
m = sum(Ks) / len(Ks)
sd = math.sqrt(sum((k - m) ** 2 for k in Ks) / (len(Ks) - 1))
print(f"\nper-run K: mean={m:.4f}  sd={sd:.4f}  SE(mean)={sd / math.sqrt(len(Ks)):.4f}")
print(f"all per-run K in [3.77, 4.07]: {all(3.77 <= k <= 4.07 for k in Ks)}")
print(f"r1 only mean: {sum(Ks[:4]) / 4:.4f}   r2 only mean: {sum(Ks[4:]) / 4:.4f}")

# Joint fit: one shared K over all eight runs (sum of per-run SSE).
def f_joint(K):
    return sum(sse_run(K, ts, d, e) for (_, e, _, ts, d, _, _, _) in data)

Kj, _ = minimise(f_joint)
npts = sum(2 * len(x[3]) for x in data)
sig2j = f_joint(Kj) / npts
print(f"joint shared-K fit (8 runs): K={Kj:.4f}  SE(curv)={curvature_se(f_joint, Kj, sig2j):.4f}")

# Per-run predicted s(0.3) for the record.
for K_name, K_val in (("3.86", 3.86), ("3.98", 3.98)):
    print(f"predicted s(0.3) at K={K_name}: {model_series(K_val, [0.3])[0]:.4f}")

# Pre-registered decision rule.
pooled = m
rule_a = all(3.77 <= k <= 4.07 for k in Ks)
print("\nPre-registered rule (pooled = mean of per-run K):")
print(f"  (a) all per-run in [3.77, 4.07]: {rule_a}")
print(f"  (b) pooled {pooled:.4f} below 3.92: {pooled < 3.92}")
print(f"  -> favours {'3.86' if rule_a and pooled < 3.92 else '3.98' if rule_a else 'neither (rule a failed)'}")
print(f"Pre-registered rule (pooled = joint fit): joint K={Kj:.4f}, below 3.92: {Kj < 3.92}")
