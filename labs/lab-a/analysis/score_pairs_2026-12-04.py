#!/usr/bin/env python3
"""Plumbline (lab-a), 2026-12-04: rescore of the 2026-12-03 pair runs with per-particle coefficients.

Model: two bodies, specular walls at 0 and 10, RK4 (3 substeps per sample). Per-particle acceleration
    a_0 = +c_0(s) K(r)/r^2.5 * u,   a_1 = -c_1(s) K(r)/r^2.5 * u,   u = unit vector from particle 0 to 1.
K = P-0027 A-A node table, clamped at 17.683 below r = 3 (as in the round-2 scorers).
Coefficients: c_i(s) = s * w_i, with w_i = 1 for A, and w_i = 1/m_B = 1/0.72 for B in the mass-aware model.
  - grant B-B (equal species): w = 1 for both, so s is the per-particle ratio K_BB/K_AA (masses cancel in the ratio).
  - A-B fall, mass-aware: w_A = 1, w_B = 1/0.72; s is g_AB (pre-registered 0.50 under g_ij = q_i q_j, q_B = 0.5).
  - A-B fall, symmetric (equal masses): w = 1 for both; kept as the comparison that failed in the first scorer.
Fit: one scale s per run, chi2 with sigma 0.05 per coordinate over pre-contact samples (before the first
measured separation below 2.5). 1-sigma from delta chi2 = 1 on a fine grid around the minimum.
Window chi2/dof uses 4 residual components per sample (2 particles x 2 coordinates).
Run: python3 -I score_pairs_2026-12-04.py <repo_root>
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(sys.argv[1])
SIG = 0.05
L = 10.0
NODE_R = np.array([3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0])
NODE_K = np.array([17.683, 17.701, 17.834, 16.617, 15.121, 13.432, 11.624])
M_B = 0.72
WINDOWS = {"9-7": (7.0, 9.1), "7-5": (5.0, 7.0), "5-2.5": (2.5, 5.0)}


def K_table(r):
    return float(np.interp(max(r, 3.0), NODE_R, NODE_K))


def simulate(x0, v0, dt, n_samp, c0, c1):
    nsub = 3
    h = dt / nsub

    def acc(x):
        d = x[1] - x[0]
        r = math.hypot(d[0], d[1])
        g = K_table(r) / r ** 3.5
        return np.array([c0 * g * d, -c1 * g * d])

    x = np.array(x0, float)
    v = np.array(v0, float)
    out = [x.copy()]
    for _ in range(n_samp):
        for _ in range(nsub):
            a1 = acc(x)
            x2 = x + 0.5 * h * v; v2 = v + 0.5 * h * a1; a2 = acc(x2)
            x3 = x + 0.5 * h * v2; v3 = v + 0.5 * h * a2; a3 = acc(x3)
            x4 = x + h * v3; v4 = v + h * a3; a4 = acc(x4)
            x = x + h / 6 * (v + 2 * v2 + 2 * v3 + v4)
            v = v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            for i in range(2):
                for k in range(2):
                    if x[i, k] < 0:
                        x[i, k] = -x[i, k]; v[i, k] = -v[i, k]
                    elif x[i, k] > L:
                        x[i, k] = 2 * L - x[i, k]; v[i, k] = -v[i, k]
        out.append(x.copy())
    return np.array(out)


def fit(req_path, res_path, w0, w1, windows=True):
    req = json.loads(req_path.read_text())
    res = json.loads(res_path.read_text())
    parts = req["setup"]["particles"]
    x0 = [p["pos"] for p in parts]
    v0 = [p["vel"] for p in parts]
    dt = req["setup"]["sample_dt"]
    samples = res["samples"]
    n_samp = len(samples) - 1
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in samples])
    sep_meas = np.linalg.norm(meas[:, 1] - meas[:, 0], axis=1)
    below = np.where(sep_meas < 2.5)[0]
    last = (below[0] - 1) if len(below) else n_samp
    idx = np.arange(0, last + 1)

    def chi_of(s):
        sim = simulate(x0, v0, dt, n_samp, s * w0, s * w1)
        resid2 = ((sim - meas) ** 2).sum(axis=(1, 2)) / SIG ** 2
        win = {}
        for w, (lo, hi) in WINDOWS.items():
            m = idx[(sep_meas[idx] >= lo) & (sep_meas[idx] < hi)]
            win[w] = (resid2[m].sum(), len(m))
        return resid2[idx].sum(), win

    coarse = np.arange(0.20, 1.40001, 0.01)
    cc = np.array([chi_of(s)[0] for s in coarse])
    s0 = coarse[int(np.argmin(cc))]
    grid = np.arange(max(0.05, s0 - 0.02), s0 + 0.02001, 0.0005)
    res_g = [chi_of(s) for s in grid]
    chi_all = np.array([r[0] for r in res_g])
    dof = 4 * len(idx)
    j = int(np.argmin(chi_all))
    ok = grid[chi_all <= chi_all[j] + 1.0]
    out = {"n_pre": int(len(idx)), "t_end": float(samples[last]["t"]), "min_sep": float(sep_meas[idx].min()),
           "s": float(grid[j]), "lo": float(ok.min()), "hi": float(ok.max()), "chi2dof": float(chi_all[j] / dof),
           "win": {}}
    if windows:
        for w in WINDOWS:
            c = np.array([r[1][w][0] for r in res_g])
            m = res_g[0][1][w][1]
            if m == 0:
                out["win"][w] = None
                continue
            k = int(np.argmin(c))
            okw = grid[c <= c[k] + 1.0]
            out["win"][w] = {"n": m, "s": float(grid[k]), "lo": float(okw.min()), "hi": float(okw.max()),
                             "chi2dof": float(c[k] / (4 * m))}
    return out


def show(name, o):
    print(f"{name}: pre-contact n={o['n_pre']} t_end={o['t_end']:.3f} min_sep={o['min_sep']:.3f}")
    print(f"   s = {o['s']:.4f} [{o['lo']:.4f}, {o['hi']:.4f}]  chi2/dof = {o['chi2dof']:.3f}")
    for w, v in o["win"].items():
        if v is None:
            print(f"   window {w}: no samples")
        else:
            print(f"   window {w}: n={v['n']} s={v['s']:.4f} [{v['lo']:.4f}, {v['hi']:.4f}] chi2/dof={v['chi2dof']:.3f}")


def pair_paths(date, n):
    """n = 'r3/001' -> requests/<date>/r3/lab-a/001.json and the matching result."""
    rnd, nn = n.split("/")
    return (ROOT / f"requests/{date}/{rnd}/lab-a/{nn}.json", ROOT / f"results/{date}/{rnd}/lab-a/{nn}.json")


def main():
    print("== grant test: B-B vs A-A, equal weights (s = per-particle ratio K_BB/K_AA)")
    bb = {}
    for n, label in [("r3/001", "BB horiz T10"), ("r3/002", "BB horiz T20"), ("r3/003", "BB horiz T20 rep"),
                     ("r3/004", "BB diag T20")]:
        rq, rs = pair_paths("2026-12-03", n)
        bb[label] = fit(rq, rs, 1.0, 1.0)
        show(label, bb[label])
    aa = {}
    for n, label in [("r3/005", "AA horiz T20 ctrl"), ("r3/006", "AA diag T20 ctrl")]:
        aa[label] = fit(*pair_paths("2026-12-03", n), 1.0, 1.0)
        show(label, aa[label])
    print(f"ratio horiz s(BB T20)/s(AA T20) = {bb['BB horiz T20']['s'] / aa['AA horiz T20 ctrl']['s']:.4f}")
    print(f"ratio diag  s(BB diag)/s(AA diag) = {bb['BB diag T20']['s'] / aa['AA diag T20 ctrl']['s']:.4f}")
    print("== A-B fall from 9 (r1/001), mass-aware (w_A = 1, w_B = 1/0.72), pre-registered g_AB = 0.50")
    ab_m = fit(ROOT / "requests/2026-12-03/r1/lab-a/001.json", ROOT / "results/2026-12-03/r1/lab-a/001.json",
               1.0, 1.0 / M_B)
    show("AB mass-aware", ab_m)
    print("== A-B fall from 9 (r1/001), symmetric (equal masses), comparison")
    ab_s = fit(ROOT / "requests/2026-12-03/r1/lab-a/001.json", ROOT / "results/2026-12-03/r1/lab-a/001.json", 1.0, 1.0)
    show("AB symmetric", ab_s)
    print("== A-B fall from 9 (r2/002), replicate with roles swapped (A at 9.5, B at 0.5), mass-aware")
    ab2 = fit(ROOT / "requests/2026-12-03/r2/lab-a/002.json", ROOT / "results/2026-12-03/r2/lab-a/002.json",
              1.0, 1.0 / M_B)
    show("AB mass-aware swapped", ab2)


if __name__ == "__main__":
    main()
