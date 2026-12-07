"""Additivity test on mixed 8-particle crowds (2026-12-07/r1 runs 021, 022).

Model: constant-coefficient pairwise power law, a_i = sum_j coup[(s_i,s_j)] * (x_j - x_i)/r^(P+1), P = 2.5 fixed.
Nine ordered species-pair coefficients are fitted per run (fit_tools.fit_couplings, golden-section
coordinate descent on tracker mean squared error, sampled every 0.02 time units to keep it fast).
Start values are the notebook's round-1 pair fits (BB from P-0042 / 3.86 at r=1).
Reported: fitted coefficients, tracker RMSE/L, and the same score for a 'start values only' model.
Noise floor: tracker sd 0.05 per coordinate, i.e. RMSE/L about 0.005.

Usage: python3 -I crowd_additivity_2026-12-07.py
"""
import math
import os
import sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
sys.path.insert(0, os.path.join(ROOT, "labs/lab-vernier/analysis"))
import fit_tools as ft  # noqa: E402

RES = os.path.join(ROOT, "results/2026-12-07/r1/lab-vernier")
REQ = os.path.join(ROOT, "requests/2026-12-07/r1/lab-vernier")

START = {("A", "A"): 10.7, ("B", "B"): 3.86, ("C", "C"): 9.2,
         ("A", "B"): 6.5, ("B", "A"): 6.5,
         ("A", "C"): -9.7, ("C", "A"): -9.7,
         ("B", "C"): -5.5, ("C", "B"): -5.5}
KEYS = sorted(START)
BOUNDS = {k: (-20.0, 20.0) for k in KEYS}


def rmse_over_L(setup, res, coup):
    """RMSE of positions over all samples (every 0.02) divided by L."""
    sim = ft.simulate(setup, coup, 2.5)
    tot, n = 0.0, 0
    for t, obs in ft.observed_by_t(res).items():
        if t not in sim:
            continue
        for pid, (x, y) in obs.items():
            px, py = sim[t][pid]
            tot += (x - px) ** 2 + (y - py) ** 2
            n += 2
    return math.sqrt(tot / n) / ft.L


def coarse_setup(req):
    s = dict(req["setup"])
    s["sample_dt"] = 0.02
    return s


def main():
    for run in ("021", "022"):
        req = ft.load_json(os.path.join(REQ, run + ".json"))
        res = ft.load_json(os.path.join(RES, run + ".json"))
        setup = coarse_setup(req)
        base = rmse_over_L(setup, res, START)
        coup, mse = ft.fit_couplings(setup, res, START, KEYS, BOUNDS, P=2.5, sweeps=2)
        fit = rmse_over_L(setup, res, coup)
        print(f"run {run}: species {[p['species'] for p in req['setup']['particles']]}")
        print(f"  start-values RMSE/L = {base:.4f}")
        print(f"  fitted       RMSE/L = {fit:.4f}   (noise floor about 0.005)")
        for k in KEYS:
            print(f"    K{k[0]}{k[1]} = {coup[k]:+.2f}   (start {START[k]:+.2f})")


if __name__ == "__main__":
    main()
