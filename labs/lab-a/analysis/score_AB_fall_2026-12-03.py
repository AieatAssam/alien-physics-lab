#!/usr/bin/env python3
"""Score lab-a 2026-12-03 r1/001: A-B radial fall from r0 = 9 (A at 0.5, B at 9.5, T = 10, tracker).

Factorisation test H9 (pre-registered in the grant proposal and the notebook): K_AB(r)/K_AA(r) constant
to 5 per cent over separation 9 to contact (pre-contact part only).
Model: equal masses, force s * K_table(r) / r^2.5 on each particle (attractive), specular walls at 0 and 10,
RK4 with h = dt/3. K_table = P-0027 A-A node table, clamped at 17.683 below 3 (as in the round-2 scorers).
Fit: one scale s over the whole pre-contact window (chi2 on samples before the first measured separation < 2.5),
and a window-by-window s (separation windows 9-7, 7-5, 5-2.5), each from the same full-run simulation.
Sigma = 0.05 per coordinate. Run: python3 -I score_AB_fall_2026-12-03.py <repo_root>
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
REQ = ROOT / "requests/2026-12-03/r1/lab-a/001.json"
RES = ROOT / "results/2026-12-03/r1/lab-a/001.json"


def K_table(r):
    return float(np.interp(max(r, 3.0), NODE_R, NODE_K))


def simulate(x0, v0, dt, n_samp, s):
    nsub = 3
    h = dt / nsub

    def acc(x):
        d = x[1] - x[0]
        r = math.hypot(d[0], d[1])
        g = s * K_table(r) / r ** 3.5
        return np.array([g * d, -g * d])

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


def main():
    req = json.loads(REQ.read_text())
    res = json.loads(RES.read_text())
    parts = req["setup"]["particles"]
    x0 = [p["pos"] for p in parts]
    v0 = [p["vel"] for p in parts]
    dt = req["setup"]["sample_dt"]
    samples = res["samples"]
    n_samp = len(samples) - 1
    t = np.array([s["t"] for s in samples])
    meas = np.array([[q["pos"] for q in sorted(s["particles"], key=lambda q: q["id"])] for s in samples])
    sep_meas = np.linalg.norm(meas[:, 1] - meas[:, 0], axis=1)
    # pre-contact window: all samples before the first measured separation below 2.5
    below = np.where(sep_meas < 2.5)[0]
    last = (below[0] - 1) if len(below) else n_samp
    idx = np.arange(0, last + 1)
    windows = {"9-7": (7.0, 9.1), "7-5": (5.0, 7.0), "5-2.5": (2.5, 5.0)}
    grid = np.arange(0.30, 1.00001, 0.002)
    chi_all = []
    chi_win = {w: [] for w in windows}
    for s in grid:
        sim = simulate(x0, v0, dt, n_samp, s)
        resid2 = ((sim[:, :, :] - meas) ** 2).sum(axis=(1, 2)) / SIG ** 2
        chi_all.append(resid2[idx].sum())
        sep_sim = np.linalg.norm(sim[:, 1] - sim[:, 0], axis=1)
        for w, (lo, hi) in windows.items():
            m = idx[(sep_meas[idx] >= lo) & (sep_meas[idx] < hi)]
            chi_win[w].append(resid2[m].sum() if len(m) else np.nan)
    chi_all = np.array(chi_all)
    dof = 4 * len(idx)
    j = int(np.argmin(chi_all))
    print(f"pre-contact samples: {len(idx)} (t up to {t[last]:.3f}), measured min separation {sep_meas[idx].min():.3f}")
    print(f"whole pre-contact s_hat = {grid[j]:.4f}, chi2/dof = {chi_all[j] / dof:.3f}")
    # 1-sigma from delta chi2 = 1 on the whole-window curve
    ok = grid[chi_all <= chi_all[j] + 1.0]
    print(f"  delta chi2 = 1 range: [{ok.min():.4f}, {ok.max():.4f}]")
    print(f"  chi2 at s = 1.000: {np.interp(1.0, grid, chi_all) / dof:.3f} per dof")
    for w in windows:
        c = np.array(chi_win[w])
        if np.all(np.isnan(c)):
            print(f"window {w}: no samples")
            continue
        k = int(np.nanargmin(c))
        m = np.sum((sep_meas[idx] >= windows[w][0]) & (sep_meas[idx] < windows[w][1]))
        ok = grid[c <= c[k] + 1.0]
        print(f"window {w}: samples {m}, s_hat {grid[k]:.4f}, delta-chi2=1 range [{ok.min():.4f}, {ok.max():.4f}], "
              f"chi2/dof at s=1: {np.interp(1.0, grid, c) / (2 * m):.3f}")


if __name__ == "__main__":
    main()
