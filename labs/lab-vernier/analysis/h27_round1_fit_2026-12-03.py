"""H27 pre-registered decision on 2026-12-03/r1/lab-vernier/001-004 (2-particle B pairs, r0 = 1.0, T = 0.3).
1D relative model: s'' = -2K / s^2.5, s(0) = 1, s'(0) = 0 (same law as h27_and_sep_2026-12-03.py).
Per-run K by grid search on separation samples; SE from the chi-square curvature (sigma from residuals).
Pooled K over 001-004 is the pre-registered decision statistic. 013-014 are a check only.
Usage: python3 -I h27_round1_fit_2026-12-03.py <repo_root>
"""
import json, math, os, sys
ROOT = sys.argv[1]
RES = os.path.join(ROOT, "results", "2026-12-03", "r1", "lab-vernier")
RES_OLD = os.path.join(ROOT, "results", "2026-12-01", "r3", "lab-vernier")

def sep_series(res):
    return [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])) for s in res["samples"]]

def model_series(K, ts, h=1e-4):
    s, v, t, out = 1.0, 0.0, 0.0, []
    a = lambda x: -2 * K / x ** 2.5
    for tt in sorted(ts):
        while t < tt - 1e-12:
            dh = min(h, tt - t)
            k1s, k1v = v, a(s)
            k2s, k2v = v + 0.5*dh*k1v, a(s + 0.5*dh*k1s)
            k3s, k3v = v + 0.5*dh*k2v, a(s + 0.5*dh*k2s)
            k4s, k4v = v + dh*k3v, a(s + dh*k3s)
            s += dh/6*(k1s + 2*k2s + 2*k3s + k4s); v += dh/6*(k1v + 2*k2v + 2*k3v + k4v); t += dh
        out.append(s)
    return out

def sse_of(K, ts, ys):
    pred = model_series(K, ts)
    return sum((p - y) ** 2 for p, y in zip(pred, ys))

def fit(ser, lo=3.5, hi=4.3, n=161):
    ts = [t for t, _ in ser if t > 0]; ys = [y for t, y in ser if t > 0]
    grid = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    sses = [sse_of(K, ts, ys) for K in grid]
    i = min(range(n), key=lambda j: sses[j])
    # parabolic refinement around the minimum
    if 0 < i < n - 1:
        y0, y1, y2 = sses[i-1], sses[i], sses[i+1]
        dK = grid[1] - grid[0]
        Kf = grid[i] + 0.5 * dK * (y0 - y2) / (y0 - 2*y1 + y2)
    else:
        Kf = grid[i]
    sse = sse_of(Kf, ts, ys)
    rms = math.sqrt(sse / len(ts))
    sigma = rms  # residual sd of separation samples
    # curvature from finite difference of SSE(K): d2 SSE/dK2 ; SE = sqrt(2 sigma^2 / d2)
    eps = 0.01
    d2 = (sse_of(Kf + eps, ts, ys) - 2*sse + sse_of(Kf - eps, ts, ys)) / eps**2
    se = math.sqrt(2 * sigma**2 / d2) if d2 > 0 else float("nan")
    return Kf, se, rms, ts, ys

def pooled(runs):
    # pooled K: sum of per-run chi2 (common sigma) minimised over K
    ts_all, ys_all = [], []
    for ts, ys in runs:
        ts_all.append(ts); ys_all.append(ys)
    def tot(K):
        return sum(sse_of(K, ts, ys) for ts, ys in zip(ts_all, ys_all))
    grid = [3.5 + 0.8 * i / 160 for i in range(161)]
    vals = [tot(K) for K in grid]
    i = min(range(161), key=lambda j: vals[j])
    return grid[i], vals

names = ["001", "002", "003", "004"]
per = {}
for n in names:
    rs = json.load(open(f"{RES}/{n}.json"))
    ser = sep_series(rs)
    K, se, rms, ts, ys = fit(ser)
    per[n] = (K, se, rms, ts, ys)
    print(f"{n}: K_fit={K:.3f}  SE(analytic)={se:.3f}  resid_rms_sep={rms:.4f}  s_end_obs={ys[-1]:.4f}")

print("pre-registered per-run check [3.77, 4.07]:", all(3.77 <= per[n][0] <= 4.07 for n in names))
Kp, vals = pooled([(per[n][3], per[n][4]) for n in names])
print(f"pooled K (001-004, common-sigma SSE minimum) = {Kp:.3f}")
rule = "3.98" if Kp > 3.92 else "3.86"
print("pre-registered rule (pooled > 3.92 favours 3.98, else 3.86) ->", rule)
for Kc in (3.86, 3.98):
    print(f"  K={Kc}: predicted s(0.3)={model_series(Kc, [0.3])[0]:.4f}")

# Check only (not evidence): 013-014 at 4 particles
for n in ["013", "014"]:
    rs = json.load(open(f"{RES_OLD}/{n}.json"))
    K, se, rms, ts, ys = fit(sep_series(rs))
    print(f"check {n} (4-particle, not evidence): K_fit={K:.3f} SE={se:.3f}")
