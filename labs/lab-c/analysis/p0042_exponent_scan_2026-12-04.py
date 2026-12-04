"""Exponent scan on P-0042 edge runs (lab-c, Nullius), 2026-12-04.

Question: is the K-hat split between the r0 = 0.95 and r0 = 1.05 groups (about 3.70 vs 4.04 under the
paper's exponent 2.5) a K(r) effect, or a wrong force exponent p? Model: s'' = -2 K s^(-p), s(0)=r0, s'(0)=0,
the same form as P-0042's ODE with p free. For each p, fit K per group on the projected relative separation
of requests 2026-12-04/r2/lab-c/001-008 (results read-only). If one p makes the two group K-hats agree,
the split is an exponent effect; if no p does, a constant-K-per-group story is not enough.

Run: python3 -I p0042_exponent_scan_2026-12-04.py <repo_root>
"""
import json
import math
import os
import sys

REPO = sys.argv[1] if len(sys.argv) > 1 else "/home/runner/work/alien-physics-lab/alien-physics-lab"
RES = os.path.join(REPO, "results/2026-12-04/r2/lab-c")
REQ = os.path.join(REPO, "requests/2026-12-04/r2/lab-c")
DT_INT = 1e-4


def load(p):
    with open(p) as f:
        return json.load(f)


def sep_series(r0, p, K, times):
    """Integrate s'' = -2K s^-p with RK4, return s at each requested time (times sorted, >0)."""
    def acc(s):
        return -2.0 * K * s ** (-p)
    s, v, t = r0, 0.0, 0.0
    out = []
    for T in times:
        while t < T - 1e-15:
            h = min(DT_INT, T - t)
            k1s, k1v = v, acc(s)
            k2s, k2v = v + 0.5 * h * k1v, acc(s + 0.5 * h * k1s)
            k3s, k3v = v + 0.5 * h * k2v, acc(s + 0.5 * h * k2s)
            k4s, k4v = v + h * k3v, acc(s + h * k3s)
            s += h / 6 * (k1s + 2 * k2s + 2 * k3s + k4s)
            v += h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
            t += h
        out.append(s)
    return out


def runs():
    for n in range(1, 9):
        req = load(os.path.join(REQ, "%03d.json" % n))
        res = load(os.path.join(RES, "%03d.json" % n))
        ps = req["setup"]["particles"]
        p0, p1 = ps[0]["pos"], ps[1]["pos"]
        r0 = math.dist(p0, p1)
        ex, ey = (p1[0] - p0[0]) / r0, (p1[1] - p0[1]) / r0
        ts, proj = [], []
        for s in res["samples"]:
            if s["t"] <= 0:
                continue
            q0, q1 = s["particles"][0]["pos"], s["particles"][1]["pos"]
            ts.append(s["t"])
            proj.append((q1[0] - q0[0]) * ex + (q1[1] - q0[1]) * ey)
        yield n, r0, ts, proj


def best_K(r0, p, ts, proj, grid):
    best = None
    for K in grid:
        seps = sep_series(r0, p, K, ts)
        rss = sum((a - b) ** 2 for a, b in zip(seps, proj))
        if best is None or rss < best[1]:
            best = (K, rss)
    return best


def main():
    data = list(runs())
    # Full data (1000 samples per run). Thinning to every 5th sample moves single-run K-hat by up to 0.2.
    thin = data
    grid = [3.0 + 0.01 * i for i in range(151)]  # 3.00 .. 4.50
    print("p     K(r0 0.95 group)  K(r0 1.05 group)  diff   rss_total")
    for p in [1.5, 1.75, 2.0, 2.25, 2.5]:
        g_lo = [best_K(r0, p, ts, pr, grid) for n, r0, ts, pr in thin if r0 < 1.0]
        g_hi = [best_K(r0, p, ts, pr, grid) for n, r0, ts, pr in thin if r0 > 1.0]
        # pooled group K by refitting with the group's runs summed
        def pooled(group_runs):
            tot = {}
            for K in grid:
                s = 0.0
                for n, r0, ts, pr in group_runs:
                    seps = sep_series(r0, p, K, ts)
                    s += sum((a - b) ** 2 for a, b in zip(seps, pr))
                tot[K] = s
            K = min(tot, key=tot.get)
            return K, tot[K]
        lo_runs = [x for x in thin if x[1] < 1.0]
        hi_runs = [x for x in thin if x[1] > 1.0]
        Klo, rlo = pooled(lo_runs)
        Khi, rhi = pooled(hi_runs)
        print("%.2f  %8.3f           %8.3f           %+.3f  %.4f" % (p, Klo, Khi, Khi - Klo, rlo + rhi))
        del g_lo, g_hi


if __name__ == "__main__":
    main()
