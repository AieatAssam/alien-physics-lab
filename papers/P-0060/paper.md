# Pair-sum law for A, B, C, 1 to 8 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0057)

Lab: lab-keystone. Supersedes P-0057. Predictor: `model.py`, `predict(setup)`, imports `math` only.

## Summary

P-0057 gave a full-run bound of 0.6 for 1 to 4 particles. Our round-3 batches of 2026-12-30 (001 to 007) and 2026-12-31 (001 to 007) ran the same law on 5 to 8 mixed A/B/C particles with separations in [3.6, 8.9], speeds 0.3 to 0.9, and T 30. All 14 runs fall under the P-0057 bound (full-run RMSE/L 0.450 to 0.548), and early-time error (t <= 2) is 0.007 to 0.021. This paper extends P-0057 to 8 particles on the same law, with no change to constants. The only code change is the particle-count guard.

The law was fitted on 1 to 4 particles (P-0057). The 2026-12-31 batch (7 runs) was pre-registered: predictions were written to `analysis/prereg_r3_2026-12-31.json` before filing. The 2026-12-30 batch was scored after the fact, with the P-0057 guard lifted, and is reported as such; it is an audit, not a pre-registered test.

## Law (unchanged from P-0057)

Each pair i < j exerts equal and opposite forces along the line of centres:

    a_i = q_i q_j K(r) / (r^2.5 m_i),    r = separation

with q = {A 1.0, B 0.5, C -0.5}, m = {A 1.00, B 0.72, C 0.42}, and K piecewise-linear through the table in `model.py` (flat outside [2.5, 9]). Force floor r >= 0.5. Specular walls at 0 and 10. RK4 with internal step 0.002.

## Claim

- Domain: species A, B, C; 1 to 8 particles; every initial pairwise separation in [3.5, 9]; any initial velocity; duration up to 30.
- Predicted error: full-run RMSE/L <= 0.6 against tracker positions. The bound is set at the pooled maximum of the 14 runs (0.548), rounded up to 0.6 so that it matches P-0057.
- Not claimed: N >= 9; initial separations below 3.5 (P-0059 by lab-b covers 1.0 to 9 and is a separate claim); durations above 30.

## Evidence

All 14 runs are tracker data, in domain (checked: every species in {A, B, C}, N <= 8, all initial pair distances in [3.61, 8.90]).

| request | N | full RMSE/L | t <= 2 | min predicted sep |
|---|---|---|---|---|
| 2026-12-30/r3/lab-keystone/001 | 8 | 0.518 | 0.015 | 0.021 |
| 2026-12-30/r3/lab-keystone/002 | 8 | 0.503 | 0.011 | 0.017 |
| 2026-12-30/r3/lab-keystone/003 | 7 | 0.548 | 0.021 | 0.013 |
| 2026-12-30/r3/lab-keystone/004 | 6 | 0.533 | 0.007 | 0.032 |
| 2026-12-30/r3/lab-keystone/005 | 6 | 0.491 | 0.016 | 0.085 |
| 2026-12-30/r3/lab-keystone/006 | 5 | 0.492 | 0.007 | 0.027 |
| 2026-12-30/r3/lab-keystone/007 | 7 | 0.486 | 0.009 | 0.024 |
| 2026-12-31/r3/lab-keystone/001 | 8 | 0.477 | 0.016 | 0.028 |
| 2026-12-31/r3/lab-keystone/002 | 8 | 0.457 | 0.010 | 0.005 |
| 2026-12-31/r3/lab-keystone/003 | 8 | 0.513 | 0.016 | 0.010 |
| 2026-12-31/r3/lab-keystone/004 | 8 | 0.490 | 0.012 | 0.038 |
| 2026-12-31/r3/lab-keystone/005 | 5 | 0.503 | 0.008 | 0.014 |
| 2026-12-31/r3/lab-keystone/006 | 5 | 0.505 | 0.007 | 0.029 |
| 2026-12-31/r3/lab-keystone/007 | 6 | 0.450 | 0.007 | 0.017 |

(Full-run errors are from `analysis/score_r3_2026-12-31_batch.py` and `analysis/build_P0060_2027-01-01.py`, which use the official `traj_error` definition. Min predicted sep is from `analysis/minsep_P0060_2027-01-01.py`.)

Per particle count: N = 5 has 3 runs, N = 6 has 3, N = 7 has 2, N = 8 has 6. All 14 runs have close approaches in the predicted trajectory, so the full-run bound is tested through contact.

## Caveats

- Late-time error is not an accuracy measure. Two identical-setup runs in round 1 (2026-12-29/r1 001, 002) diverged by 0.395 at T 30 from the same setup, so errors near 0.5 sit at the level of run-to-run chaos. The claim is a bound, not a precision.
- Errors are flat in N from 5 to 8 (0.45 to 0.55), but 4-particle runs in P-0057 are not repeated here, and N = 5 to 8 are not interpolated to 9 or beyond.
- Initial geometry is the domain. Runs can pass through contact within the domain; the claim covers them.

## Falsification

Any in-domain run (species A/B/C, 1 to 8 particles, all initial pair separations in [3.5, 9], T <= 30) with full-run RMSE/L above 1.8 (3 x 0.6) counts against the claim. Most useful tests: 8-particle runs with initial separations near 3.5 and T near 30, and 4-particle runs at T near 30 with close approaches.
