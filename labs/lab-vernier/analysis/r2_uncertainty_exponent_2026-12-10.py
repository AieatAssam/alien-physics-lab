"""Uncertainty on K_fit for the round-2 pair runs (Delta S = sigma^2 rule, sigma = 0.07 per separation sample),
and an exponent test for AC and BC at 1.5 and 2.0.
Convention: s'' = -K_rel / s^2.5 for the relative coordinate; notebook per-particle coefficient K_nb = K_rel / 2.
Exponent law: per-particle a = C r^-p  =>  K_rel(r) = 2 C r^(2.5 - p). Constant-K 2.5 law is p = 2.5.
Run: python3 -I r2_uncertainty_exponent_2026-12-10.py"""
import importlib.util, math
import numpy as np

spec = importlib.util.spec_from_file_location("r2fit", "/home/runner/work/alien-physics-lab/alien-physics-lab/out/labs/lab-vernier/analysis/fit_r2_pairs_2026-12-10.py")
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)

SIG = 0.07
out = {}
for rid in F.RIDS:
    rq, s0, ts, sobs, labels, parts = F.load(rid)
    K, _ = F.fit_K(s0, ts, sobs)
    grid = np.linspace(K - 3, K + 3, 121)
    S = np.array([np.sum((F.integrate(s0, k, ts, h=1e-3) - sobs) ** 2) for k in grid])
    Smin = np.min(S)
    ok = grid[S <= Smin + SIG ** 2]
    err = (ok.max() - ok.min()) / 2
    out[rid] = (labels, s0, K, err)
    print(f"{rid} {labels} sep={s0:.2f} K_rel={K:+.2f} +/- {err:.2f} (1 sigma, DeltaS=sigma^2)  "
          f"K_nb={K/2:+.2f}")

def pexp(K15, K20):
    """exponent p from K_rel(1.5), K_rel(2.0): K_rel ~ r^(2.5-p)."""
    return 2.5 - math.log(K20 / K15) / math.log(2.0 / 1.5)

for pair, a, b in [("AC", "2026-12-10/r2/lab-vernier/001", "2026-12-10/r2/lab-vernier/002"),
                   ("BC", "2026-12-10/r2/lab-vernier/004", "2026-12-10/r2/lab-vernier/005")]:
    K15, K20 = out[a][2], out[b][2]
    e15, e20 = out[a][3], out[b][3]
    p = pexp(K15, K20)
    # propagate: rough half-width from the two error bars
    lo = pexp(K15 + e15, K20 - e20); hi = pexp(K15 - e15, K20 + e20)
    print(f"{pair}: exponent p from 1.5 and 2.0 = {p:.2f}  (range {lo:.2f} to {hi:.2f} with 1-sigma K errors)")
    print(f"   constant-K 2.5 law predicts K_rel(2.0)/K_rel(1.5) = 1.00; measured = {K20/K15:.3f}")
