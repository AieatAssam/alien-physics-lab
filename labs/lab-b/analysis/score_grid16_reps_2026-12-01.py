"""Pre-registered scoring of the 16-B lattice replicates (lab-b, Icarus), 2026-12-01.

Prereg: labs/lab-b/analysis/prereg_grid16_replicates_2026-12-01.json (filed before results).
Per run: initial positions taken from the filed request (not reconstructed), tracker samples from the result.
  - fit: one global rho, least squares on all x,y tracker samples (sigma 0.05 for SE only).
  - pass if |rho_hat - 0.3505| <= 0.010 and residual RMS <= 0.075.
  - judged RMSE/L of the B-B pairwise-sum model at rho = 0.3505 (bar 0.021).
Usage: python3 -I score_grid16_reps_2026-12-01.py <repo_root> <suffix> [<suffix> ...]
  suffix like 2026-12-01/r1/lab-b/001
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("pc", os.path.join(HERE, "grid16_precheck_2026-11-30.py"))
pc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pc)

REF = 0.3505
SIGMA = 0.05
L = 10.0


def load(repo, suf):
    req = json.load(open(os.path.join(repo, "requests", suf + ".json")))
    res = json.load(open(os.path.join(repo, "results", suf + ".json")))
    assert res["status"] == "ok", res
    pos0 = [list(map(float, p["pos"])) for p in req["setup"]["particles"]]
    assert all(p["species"] == "B" for p in req["setup"]["particles"])
    assert all(all(v == 0.0 for v in p["vel"]) for p in req["setup"]["particles"])
    obs = []
    for s in res["samples"]:
        parts = sorted(s["particles"], key=lambda p: p["id"])
        assert len(parts) == 16
        obs.append([list(p["pos"]) for p in parts])
    times = [s["t"] for s in res["samples"]]
    return req, pos0, obs, times


def sim(pos0, rho):
    traj, _ = pc.run(pos0, 1.0, dt_s=0.01, rho=rho)
    return traj


def ssr(obs, model):
    return sum((po[k] - pm[k]) ** 2 for so, sm in zip(obs, model) for po, pm in zip(so, sm) for k in range(2))


def fit_rho(pos0, obs, lo=0.30, hi=0.42, step=0.0025):
    grid = [lo + i * step for i in range(int(round((hi - lo) / step)) + 1)]
    vals = [(ssr(obs, sim(pos0, r)), r) for r in grid]
    _, r0 = min(vals)
    i = grid.index(r0)
    pts = [(r, ssr(obs, sim(pos0, r))) for r in [grid[max(i - 1, 0)], r0, grid[min(i + 1, len(grid) - 1)]]]
    (x1, y1), (x2, y2), (x3, y3) = pts
    den = (x1 - x2) * (x1 - x3) * (x2 - x3)
    a = (x3 * (y2 - y1) + x2 * (y1 - y3) + x1 * (y3 - y2)) / den
    b = (x3 * x3 * (y1 - y2) + x2 * x2 * (y3 - y1) + x1 * x1 * (y2 - y3)) / den
    rho_hat = -b / (2 * a)
    se = math.sqrt(SIGMA ** 2 / a) if a > 0 else float("nan")
    return rho_hat, se, ssr(obs, sim(pos0, rho_hat))


def main():
    repo = sys.argv[1]
    for suf in sys.argv[2:]:
        req, pos0, obs, times = load(repo, suf)
        assert len(times) == 101, (suf, len(times))
        d = [math.dist(pos0[i], pos0[j]) for i in range(16) for j in range(i + 1, 16)]
        inside = all(0.0 < c < L for p in pos0 for c in p)
        model = sim(pos0, REF)
        mind_model = min(math.dist(s[i], s[j]) for s in model for i in range(16) for j in range(i + 1, 16))
        rmse_l = math.sqrt(sum((po[k] - pm[k]) ** 2 for so, sm in zip(obs, model)
                               for po, pm in zip(so, sm) for k in range(2)) / (16 * 101 * 2)) / L
        rho_hat, se, s_min = fit_rho(pos0, obs)
        rms = math.sqrt(s_min / (16 * 101 * 2))
        drho = abs(rho_hat - REF)
        if drho <= 0.010 and rms <= 0.075:
            fit_v = "PASS"
        elif drho > 0.020 or rms > 0.10:
            fit_v = "FAIL"
        else:
            fit_v = "INDETERMINATE"
        print("%s  init min %.3f max %.3f inside=%s  model min sep %.3f" % (
            suf, min(d), max(d), inside, mind_model))
        print("   rho_hat %.5f SE %.5f |drho| %.5f  resid RMS %.5f  fit %s" % (rho_hat, se, drho, rms, fit_v))
        print("   judged RMSE/L vs B-B model (rho 0.3505): %.5f  bar 0.021  %s" % (
            rmse_l, "PASS" if rmse_l <= 0.021 else "FAIL"))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
