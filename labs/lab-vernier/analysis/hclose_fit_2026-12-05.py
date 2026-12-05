"""H_close verdict fit (round 3, 2026-12-05), pre-registered in NOTEBOOK.md on 2026-12-04.

Reads results 2026-12-04/r3/lab-vernier/001-003 (tracker only, four B pairs per run).
Pairs (0,1), (2,3), (4,5), (6,7). Run 001 and 002 use r0 = 0.5; run 003 uses r0 = 0.7.
Model: relative separation s'' = -2K / s**p, s(0) = r0, s'(0) = 0 (pair-only ODE, RK4, h = 2e-4).
Fit window: model separation >= 0.25 (pre-contact, selected on the model, not on the data),
samples t <= tmax. Residual = measured separation - model separation.

Pre-registered rule (from NOTEBOOK.md): constant K = 3.86 is rejected if K_close (r0 0.5)
is outside [3.71, 4.01], or if K at r0 0.5 and K at r0 0.7 differ by more than 0.20.

Usage: python3 -I hclose_fit_2026-12-05.py [tmax] [smin]
"""
import json
import math
import sys

BASE = "/home/runner/work/alien-physics-lab/alien-physics-lab/results/2026-12-04/r3/lab-vernier/"
PAIRS = [(0, 1), (2, 3), (4, 5), (6, 7)]
RUNS = {"001": 0.5, "002": 0.5, "003": 0.7}
H = 2e-4


def load_traj():
    traj = []
    for rid, r0 in RUNS.items():
        samples = json.load(open(BASE + rid + ".json"))["samples"]
        for a, b in PAIRS:
            tr = []
            for smp in samples:
                p = {q["id"]: q["pos"] for q in smp["particles"]}
                tr.append((smp["t"], math.dist(p[a], p[b])))
            traj.append((rid, r0, tr))
    return traj


def ode(r0, K, pw, T):
    s, v, t = r0, 0.0, 0.0
    out = []
    for _ in range(int(round(T / H)) + 1):
        out.append(s)
        acc = lambda x: -2.0 * K / x ** pw
        k1s, k1v = v, acc(s)
        k2s, k2v = v + 0.5 * H * k1v, acc(s + 0.5 * H * k1s)
        k3s, k3v = v + 0.5 * H * k2v, acc(s + 0.5 * H * k2s)
        k4s, k4v = v + H * k3v, acc(s + H * k3s)
        s += H / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
        v += H / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        t += H
        if s < 0.02:
            break
    return out


def residuals(traj, K, pw, tmax, smin, r0sel, cache):
    key = (K, pw)
    for rid, r0, tr in traj:
        if r0 != r0sel:
            continue
        if (key, r0) not in cache:
            cache[(key, r0)] = ode(r0, K, pw, 0.31)
        mod = cache[(key, r0)]
        for t, sm in tr[::10]:
            if t > tmax:
                break
            sp = mod[min(int(round(t / H)), len(mod) - 1)]
            if sp < smin:
                continue
            yield sm - sp


def best_fit(traj, tmax, smin, r0sel, pws, Ks):
    best = None
    cache = {}
    for pw in pws:
        for K in Ks:
            rs = list(residuals(traj, K, pw, tmax, smin, r0sel, cache))
            if not rs:
                continue
            m = sum(x * x for x in rs) / len(rs)
            if best is None or m < best[0]:
                best = (m, K, pw, len(rs))
    return best


if __name__ == "__main__":
    tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 0.10
    smin = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
    traj = load_traj()
    Ks = [1.0 + 0.04 * i for i in range(0, 90)]  # 1.00 .. 4.56
    pws = [2.3 + 0.05 * i for i in range(9)]     # 2.30 .. 2.70
    for r0sel in (0.5, 0.7):
        m, K, pw, n = best_fit(traj, tmax, smin, r0sel, pws, Ks)
        print(f"r0={r0sel} free(K,p): K={K:.2f} p={pw:.2f} rms={math.sqrt(m):.4f} n={n}")
        m, K, pw, n = best_fit(traj, tmax, smin, r0sel, [2.5], Ks)
        print(f"r0={r0sel} p=2.5:     K={K:.2f} rms={math.sqrt(m):.4f} n={n}")
        rs = list(residuals(traj, 3.86, 2.5, tmax, smin, r0sel, {}))
        print(f"   rms at constant K=3.86, p=2.5: {math.sqrt(sum(x * x for x in rs) / len(rs)):.4f}")
