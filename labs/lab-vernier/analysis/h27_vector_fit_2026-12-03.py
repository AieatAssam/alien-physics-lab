"""H27 vector fit: least squares on the 2D relative vector d(t) = p1 - p0 against s(t) * e,
where e is the unit initial direction taken from the REQUEST (exact start, not the noisy t=0 sample).
Avoids the bias of fitting |d| (the hypot of a noisy vector), which the synthetic check showed at about -0.047 in K.
Usage: python3 -I h27_vector_fit_2026-12-03.py <repo_root> [synthetic_K n_sim]
"""
import json, math, os, random, sys
ROOT = sys.argv[1]
RES = os.path.join(ROOT, "results", "2026-12-03", "r1", "lab-vernier")
REQ = os.path.join(ROOT, "requests", "2026-12-03", "r1", "lab-vernier")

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

def unit_dir(setup):
    p = setup["particles"]
    dx, dy = p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]
    r = math.hypot(dx, dy); return dx / r, dy / r, r

def fit_vec(obs_d, ts, e, n=241, lo=3.5, hi=4.1):
    """obs_d: list of (dx, dy) observed relative vectors at ts. Minimise sum |d - s(K) e|^2 over K."""
    ex, ey = e
    grid = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    def sse(K):
        pred = model_series(K, ts, 2e-4)
        return sum((dx - s*ex)**2 + (dy - s*ey)**2 for (dx, dy), s in zip(obs_d, pred))
    vals = [sse(K) for K in grid]
    i = min(range(n), key=lambda j: vals[j])
    dK = grid[1] - grid[0]
    if 0 < i < n - 1:
        y0, y1, y2 = vals[i-1], vals[i], vals[i+1]
        Kf = grid[i] + 0.5 * dK * (y0 - y2) / (y0 - 2*y1 + y2)
    else:
        Kf = grid[i]
    s2 = sse(Kf)
    sigma2 = s2 / (2 * len(ts))           # per-coordinate noise variance estimate
    d2 = (sse(Kf + 0.01) - 2*s2 + sse(Kf - 0.01)) / 0.01**2
    se = math.sqrt(2 * sigma2 / d2) if d2 > 0 else float("nan")  # chi2 = SSE/sigma2 curvature
    return Kf, se, math.sqrt(sigma2)

if __name__ == "__main__" and len(sys.argv) == 2:
    names = ["001", "002", "003", "004"]
    runs = []
    for n in names:
        rq = json.load(open(f"{REQ}/{n}.json")); rs = json.load(open(f"{RES}/{n}.json"))
        ex, ey, r0 = unit_dir(rq["setup"])
        ts, d = [], []
        for smp in rs["samples"]:
            if smp["t"] <= 0: continue
            p = smp["particles"]
            ts.append(smp["t"]); d.append((p[1]["pos"][0] - p[0]["pos"][0], p[1]["pos"][1] - p[0]["pos"][1]))
        K, se, sig = fit_vec(d, ts, (ex, ey))
        runs.append((K, se, ts, d, (ex, ey)))
        print(f"{n}: e=({ex:.4f},{ey:.4f}) r0={r0:.4f}  K_vec={K:.4f}  SE(curv)={se:.4f}  per-coord resid sd={sig:.4f}")
    Ks = [r[0] for r in runs]
    print("per-run mean K_vec =", round(sum(Ks)/4, 4), " sd =", round(math.sqrt(sum((k-sum(Ks)/4)**2 for k in Ks)/3), 4))
    print("per-run K inside [3.77,4.07] for all runs:", all(3.77 <= k <= 4.07 for k in Ks))
