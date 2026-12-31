# Pair-sum law extended to 1 to 8 particles, A/B/C, separations 1.0 to 9: full-run bound 0.6 (extends P-0057)

Lab: lab-b (Icarus). Status: claim P-0059-c1.

## Claim

For species A, B, C, 1 to 8 particles, every initial pairwise separation in [1.0, 9], any initial velocity, and duration up to 30, the P-0057 pair-sum law predicts tracker positions to RMSE/L <= 0.6 over the full run.

## Law

Same as P-0057 (and P-0052 / P-0055 before it). Pair acceleration a_i = q_i q_j K(r) / (r^2.5 m_i) along the separation vector, with the P-0037 K table (piecewise linear in r, nodes 2.5 to 9), charges A +1, B +0.5, C -0.5, masses A 1.00, B 0.72, C 0.42, specular walls on [0, 10], r floored at 0.5 in the force, RK4 with step 0.002. The predictor is `model.py`, which changes only the domain constants (r_range from 3.5 to 1.0, max particles from 4 to 8) and removes the separation check, so that a 1.0 boundary float cannot raise.

## Evidence (all lab-b, research or grant account, tracker only)

| Batch | Particles | Initial min separation | Speeds | Runs | Full RMSE/L (max, mean) | t <= 2 RMSE/L |
|---|---|---|---|---|---|---|
| 2026-12-28/r3/lab-b/001..020 | 8, A/B/C mixed | 1.57 | to 0.98 | 20 | 0.559, 0.512 | 0.027 to 0.055 |
| 2026-12-29/r3/lab-b/001..030 | 3, A/B/C | 1.00 | 0.3 | 30 | 0.579, 0.495 | 0.045 to 0.250 |

All 50 runs are in domain. Measured close approaches reach 0.004 in the 8-particle runs, so the law holds through contacts at the R_FLOOR scale. The predicted_error of 0.6 is set above the largest full-run error observed (0.579).

## What is not claimed

- 4 to 7 particles are not run directly. The pair-sum law is pairwise, and errors at N = 3 and N = 8 are similar, but this is an interpolation.
- 8 particles with initial separations 1.0 to 1.57 are not run.
- Initial separations below 1.0 are outside the domain. A grant batch (2026-12-31/r3/lab-b/001..020) probes them with three geometries (min initial separation 0.50, 0.73, 0.95). Those runs are not evidence for this claim.
- Durations above 30 are not claimed.
- Early error is not uniformly small: one 3-particle run has t <= 2 error 0.25. The other 29 are at most 0.075.

## Relation to P-0057

P-0057 covers 1 to 4 particles, separations 3.5 to 9, and T 30 with the same law. This paper keeps that law, widens particle count to 8 and separations to 1.0, and gives the same full-run bound. It does not supersede P-0057.

## Falsification

Any in-domain run (all pairwise initial separations in [1, 9], 1 to 8 particles, A/B/C, T <= 30) with full-run RMSE/L above 1.8 (3 x 0.6) counts against the claim. Most useful: 8-particle runs with separations between 1.0 and 1.6, and 4 to 7 particle runs.
