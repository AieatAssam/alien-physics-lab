"""Analyse round-3 (2026-12-05) requests 001-009 of lab-vernier. Written 2026-12-06.

Pair law tested: relative separation s'' = -2K / s**p (equal masses; each particle pulled K/r^p).
Runs 001-006: four B pairs at rest, T 0.3 (separation map).
Runs 007-009: two B pairs, T 1.5, r0 ~3.0 (moving tests). Pair 009(2,3) starts with s'(0) = +0.6.

Fits: grid over K (step 0.01) on tracker separations, model separation >= smin, t <= tmax.
Two windows reported: pre-registered tmax 0.10 and full tmax 0.30 (for runs 001-006).
Usage: python3 -I sep_map_2026-12-06.py <repo_root>
"""
import json
import math
import os
import sys

repo = sys.argv[1]
RES = os.path.join(repo, "results", "2026-12-05", "r3", "lab-vernier")
H = 2e-4


def load(rid):
    return json.load(open(os.path.join(RES, rid + ".json")))


def sep_series(res, a, b):
    out = []
    for s in res["samples"]:
        p = {q["id"]: q["pos"] for q in s["particles"]}
        out.append((s["t"], math.dist(p[a], p[b])))
    return out


def ode(r0, v0, K, p, T, h=H):
    s, v, out = r0, v0, []
    acc = lambda x: -2.0 * K / x ** p
    for _ in range(int(round(T / h)) + 1):
        out.append(s)
        k1s, k1v = v, acc(s)
        k2s, k2v = v + 0.5 * h * k1v, acc(s + 0.5 * h * k1s)
        k3s, k3v = v + 0.5 * h * k2v, acc(s + 0.5 * h * k2s)
        k4s, k4v = v + h * k3v, acc(s + h * k3s)
        s += h / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
        v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        if s < 0.02:
            break
    return out


def fit_K(series, r0, v0=0.0, p=2.5, tmax=0.10, smin=0.25, h=H, grid=None):
    grid = grid or [0.5 + 0.01 * i for i in range(0, 601)]
    pts = [(t, s) for t, s in series if 0 < t <= tmax + 1e-9]
    best = None
    for K in grid:
        mod = ode(r0, v0, K, p, tmax + 0.01, h)
        se, n = 0.0, 0
        for t, sm in pts:
            idx = min(int(round(t / h)), len(mod) - 1)
            sp = mod[idx]
            if sp < smin:
                continue
            se += (sm - sp) ** 2
            n += 1
        if n and (best is None or se / n < best[0]):
            best = (se / n, K, n)
    return best  # (mse, K, n)


def rest_map(rid, r0, tmax):
    res = load(rid)
    Ks, rms = [], []
    for a, b in [(0, 1), (2, 3), (4, 5), (6, 7)]:
        mse, K, n = fit_K(sep_series(res, a, b), r0, tmax=tmax, h=H)
        Ks.append(K)
        rms.append(math.sqrt(mse))
    mean = sum(Ks) / 4
    sd = math.sqrt(sum((k - mean) ** 2 for k in Ks) / 3)
    return Ks, mean, sd, rms


if __name__ == "__main__":
    for tmax in (0.10, 0.30):
        print(f"Separation map (T 0.3, four B pairs per run, p=2.5), window t<=tmax={tmax}")
        for rid, r0 in [("001", 0.5), ("002", 0.6), ("003", 0.6), ("004", 0.85), ("005", 0.85), ("006", 1.5)]:
            Ks, mean, sd, rms = rest_map(rid, r0, tmax)
            print(f"  {rid} r0={r0:<4} K per pair {[round(k, 2) for k in Ks]}  mean {mean:.2f}  sd {sd:.2f}  rms_resid {[round(x, 3) for x in rms]}")
    # Moving tests: run 007 rest control, 008 co-moving pair, 009 receding pair. T 1.5.
    print("Moving tests (T 1.5). Fit K per pair over the whole run (tmax 1.5, smin 0.25, p=2.5)")
    for rid, pairs in [("007", [(0, 1), (2, 3)]), ("008", [(0, 1), (2, 3)]), ("009", [(0, 1), (2, 3)])]:
        res = load(rid)
        for a, b in pairs:
            ser = sep_series(res, a, b)
            r0 = ser[0][1]
            v0 = 0.0
            if rid == "009" and (a, b) == (2, 3):
                v0 = 0.6  # particle 9 recedes at 0.6 along x; initial relative radial rate
            mse, K, n = fit_K(ser, r0, v0=v0, tmax=1.5, smin=0.25, grid=[0.5 + 0.02 * i for i in range(0, 401)])
            print(f"  {rid} pair({a},{b}) r0={r0:.3f} v0={v0}: K_fit={K:.2f}  rms={math.sqrt(mse):.3f}  n={n}")
    # Direct trajectory comparison: co-moving pair in 008 vs rest pair in 007 (pair (0,1)), and 009 (0,1) vs 007
    def comp(ra, rb, a, b):
        sa = sep_series(load(ra), a, b)
        sb = sep_series(load(rb), a, b)
        d = [x[1] - y[1] for x, y in zip(sa, sb)]
        m = sum(d) / len(d)
        rm = math.sqrt(sum(x * x for x in d) / len(d))
        return m, rm
    for ra, rb, a, b, label in [("008", "007", 0, 1, "co-moving 008(0,1) - rest 007(0,1)"),
                                ("009", "007", 0, 1, "rest 009(0,1) - rest 007(0,1)"),
                                ("008", "007", 2, 3, "rest 008(2,3) - rest 007(2,3)")]:
        m, rm = comp(ra, rb, a, b)
        print(f"  {label}: mean diff {m:+.4f}  rms diff {rm:.4f}")
