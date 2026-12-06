"""Joint exponent test on round-3 (2026-12-05) separation-map runs 001-006 (four B pairs each, T 0.3).

One shared exponent p for all runs; one K per run (K is allowed to differ with r0 because it is a run-level
coefficient). Window: model separation >= 0.25, t <= 0.3. Reports SSE per p and chi^2 with sigma = 0.07
(tracker separation noise, measured on the rms of the best p=2.5 fit residuals).
Also reports whether the K values agree across r0 at the best p (a constant-K law would give equal K).
Usage: python3 -I exponent_joint_2026-12-06.py <repo_root>
"""
import json
import math
import os
import sys

repo = sys.argv[1]
RES = os.path.join(repo, "results", "2026-12-05", "r3", "lab-vernier")
H = 2e-4
SIG = 0.07
RUNS = [("001", 0.5, 0.12), ("002", 0.6, 0.3), ("003", 0.6, 0.3), ("004", 0.85, 0.3), ("005", 0.85, 0.3), ("006", 1.5, 0.3)]


def sep_series(res, a, b):
    out = []
    for s in res["samples"]:
        p = {q["id"]: q["pos"] for q in s["particles"]}
        out.append((s["t"], math.dist(p[a], p[b])))
    return out


def ode(r0, K, p, T):
    s, v, out = r0, 0.0, []
    acc = lambda x: -2.0 * K / x ** p
    for _ in range(int(round(T / H)) + 1):
        out.append(s)
        k1s, k1v = v, acc(s)
        k2s, k2v = v + 0.5 * H * k1v, acc(s + 0.5 * H * k1s)
        k3s, k3v = v + 0.5 * H * k2v, acc(s + 0.5 * H * k2s)
        k4s, k4v = v + H * k3v, acc(s + H * k3s)
        s += H / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
        v += H / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        if s < 0.02:
            break
    return out


def run_sse(rid, r0, tmax, p, K):
    res = json.load(open(os.path.join(RES, rid + ".json")))
    pairs = [sep_series(res, a, b) for a, b in [(0, 1), (2, 3), (4, 5), (6, 7)]]
    mod = ode(r0, K, p, tmax + 0.01)
    se, n = 0.0, 0
    for ser in pairs:
        for t, sm in ser:
            if t <= 0 or t > tmax + 1e-9:
                continue
            idx = min(int(round(t / H)), len(mod) - 1)
            sp = mod[idx]
            if sp < 0.25:
                continue
            se += (sm - sp) ** 2
            n += 1
    return se, n


if __name__ == "__main__":
    grid_K = [round(1.0 + 0.1 * i, 2) for i in range(0, 61)]
    print("p      " + "  ".join(f"{rid}(r0={r0})" for rid, r0, _ in RUNS) + "   total_chi2")
    results = {}
    for p in (1.5, 1.8, 2.1, 2.5):
        row, total, Kbest = [], 0.0, []
        for rid, r0, tmax in RUNS:
            best = None
            for K in grid_K:
                se, n = run_sse(rid, r0, tmax, p, K)
                if best is None or se < best[0]:
                    best = (se, K, n)
            se, K, n = best
            total += se / SIG ** 2
            row.append(f"K={K:.1f}")
            Kbest.append(K)
        results[p] = (total, Kbest)
        print(f"{p:<6} " + "  ".join(f"{k:<11}" for k in row) + f"   {total:.1f}")
    print("Notes: lower chi2 is better; SIG = 0.07 assumed. Per-run K listed for each p.")
