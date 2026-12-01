"""Pre-registered trajectory fit for the 16-B grid run (lab-b, Icarus), 2026-12-01.

Pre-registration: labs/lab-b/analysis/prereg_grid16_2026-11-30.json (filed before the result).
Data: results/2026-11-30/r3/lab-b/001.json (tracker only, 101 samples x 16 particles).
Model: pure pairwise sum, B-B acceleration rho * K(r) / r^2.5 (K from the P-0037 node table,
flat beyond r = 9), equal masses, specular walls. Same simulator as grid16_precheck_2026-11-30.py.

Fit: one global rho, least squares on all x and y tracker samples, model re-simulated per trial rho.
Pass: |rho_hat - 0.3505| <= 0.010 and residual RMS (absolute, both coordinates) <= 0.075.
Fail: |rho_hat - 0.3505| > 0.020, or residual RMS > 0.10.
Also: delta chi^2 between flat-K beyond 9 (as proposed) and K = 0 beyond 9, each at its own best rho.
Noise sigma taken as 0.05 per coordinate (tracker sd from the notebook) for chi^2 only.

Usage: python3 -I grid16_fit_2026-12-01.py <repo_root>
"""
import json
import math
import os
import sys

import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
_pc_path = os.path.join(HERE, "grid16_precheck_2026-11-30.py")
_spec = importlib.util.spec_from_file_location("grid16_precheck", _pc_path)
pc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pc)

REF_RHO = 0.3505
PASS_DRHO = 0.010
FAIL_DRHO = 0.020
PASS_RMS = 0.075
FAIL_RMS = 0.10
SIGMA = 0.05


def load(repo):
    path = os.path.join(repo, "results", "2026-11-30", "r3", "lab-b", "001.json")
    with open(path) as f:
        r = json.load(f)
    assert r["status"] == "ok", r
    samples = r["samples"]
    obs = []  # list over samples of list over particles of [x, y]
    for s in samples:
        parts = sorted(s["particles"], key=lambda p: p["id"])
        assert len(parts) == 16
        obs.append([list(p["pos"]) for p in parts])
    times = [s["t"] for s in samples]
    return obs, times


def simulate(rho, kfun=None):
    if kfun is not None:
        pc.K = kfun
    traj, _ = pc.run(pc.grid(), 1.0, dt_s=0.01, rho=rho)
    return traj


def ssr(obs, model):
    tot = 0.0
    n = 0
    for so, sm in zip(obs, model):
        for po, pm in zip(so, sm):
            for k in range(2):
                tot += (po[k] - pm[k]) ** 2
                n += 1
    return tot, n


def best_rho(obs, kfun=None, lo=0.30, hi=0.42):
    orig = pc.K
    try:
        grid_rho = [lo + i * 0.0025 for i in range(int((hi - lo) / 0.0025) + 1)]
        vals = []
        for rho in grid_rho:
            m = simulate(rho, kfun)
            vals.append((ssr(obs, m)[0], rho))
        s0, r0 = min(vals)
        # local refinement by parabola through three points around the minimum
        i = grid_rho.index(r0)
        lo2 = grid_rho[max(i - 1, 0)]
        hi2 = grid_rho[min(i + 1, len(grid_rho) - 1)]
        pts = []
        for rho in [lo2, r0, hi2]:
            pts.append((rho, ssr(obs, simulate(rho, kfun))[0]))
        (x1, y1), (x2, y2), (x3, y3) = pts
        denom = (x1 - x2) * (x1 - x3) * (x2 - x3)
        a = (x3 * (y2 - y1) + x2 * (y1 - y3) + x1 * (y3 - y2)) / denom
        b = (x3 * x3 * (y1 - y2) + x2 * x2 * (y3 - y1) + x1 * x1 * (y2 - y3)) / denom
        rho_hat = -b / (2 * a)
        # curvature of SSR in rho -> standard error: SSR(rho) ~ SSR_min + a*(rho-rho_hat)^2
        # chi^2 = SSR / SIGMA^2, so var(rho) = SIGMA^2 / (a * ... ) ; with d2SSR/drho2 = 2a
        se = math.sqrt(SIGMA ** 2 / a) if a > 0 else float("nan")
        ssr_min = ssr(obs, simulate(rho_hat, kfun))[0]
        return rho_hat, ssr_min, se
    finally:
        pc.K = orig


def main():
    repo = sys.argv[1]
    obs, times = load(repo)
    assert len(times) == 101, len(times)
    orig_K = pc.K

    rho_hat, ssr_min, se = best_rho(obs)
    n = 16 * 101 * 2
    rms = math.sqrt(ssr_min / n)
    drho = abs(rho_hat - REF_RHO)
    print("flat-K beyond 9 (as proposed):")
    print("  rho_hat = %.5f  SE(stat, sigma 0.05) = %.5f" % (rho_hat, se))
    print("  |rho_hat - %.4f| = %.5f" % (REF_RHO, drho))
    print("  residual RMS (absolute) = %.5f" % rms)
    print("  SSR/sigma^2 = %.1f over %d values" % (ssr_min / SIGMA ** 2, n))

    def k_zero_beyond9(r):
        if r >= 9.0:
            return 0.0
        return orig_K(r)

    rho_k0, ssr_k0, _ = best_rho(obs, kfun=k_zero_beyond9)
    rms_k0 = math.sqrt(ssr_k0 / n)
    dchi2 = (ssr_k0 - ssr_min) / SIGMA ** 2
    print("K = 0 beyond 9 (alternative):")
    print("  rho_hat = %.5f  residual RMS = %.5f" % (rho_k0, rms_k0))
    print("  delta chi^2 (K0 minus flat, each at own best rho) = %.2f" % dchi2)
    pc.K = orig_K

    if drho <= PASS_DRHO and rms <= PASS_RMS:
        verdict = "PASS (not falsified)"
    elif drho > FAIL_DRHO or rms > FAIL_RMS:
        verdict = "FAIL (sum law in question)"
    else:
        verdict = "INDETERMINATE (between pass and fail bars)"
    print("VERDICT (prereg bar): " + verdict)


if __name__ == "__main__":
    main()
