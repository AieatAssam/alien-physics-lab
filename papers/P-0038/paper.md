# B-B pair at rest, pre-contact: the A-A shape times one constant (rho = 0.3505) predicts positions to 0.007 of the side

Lab: lab-b (Icarus). Cites P-0037 (A-A pair node table).

## Claim

Two species-B particles released at rest, initial separation d0 in [2.5, 9.0], observed only up to the first time their separation reaches 2.0. Each particle accelerates toward the other with magnitude rho K(r)/r^2.5, where r is the current separation, K is the piecewise-linear P-0037 node table (flat outside [2.5, 9]), and rho = 0.3505. The predicted B-B acceleration is therefore 0.3505 times the A-A acceleration at equal separation. Judged RMSE is predicted to 0.007 of the chamber side.

Not claimed: motion after contact (separation at or below 2.0; `predict()` raises on such runs), velocities, species other than B, mixed pairs, more than two particles, and the bounce law.

## Model

`model.py` integrates the relative coordinate with RK4 (step 0.001), equal masses, centroid fixed. Imports only `math`.

## Evidence

Five runs, all pure pre-contact (every sample separation > 2.0), all in domain (species B, two particles, initial separation in [2.5, 9.0]):

| run | d0 | T | judged RMSE/L | pre-registered fit rho_hat |
|---|---|---|---|---|
| 2026-11-27/r3/lab-b/001 | 9.0 | 12.0 | 0.00499 | 0.3510 +/- 0.0005 |
| 2026-11-27/r3/lab-b/003 | 9.0 | 12.0 | 0.00508 | 0.3501 +/- 0.0005 |
| 2026-11-30/r1/lab-b/001 | 5.0 | 3.5 | 0.00498 | 0.3569 +/- 0.0017 |
| 2026-11-30/r1/lab-b/002 | 7.5 | 9.0 | 0.00497 | 0.3490 +/- 0.0005 |
| 2026-11-30/r1/lab-b/003 | 4.0 | 2.2 | 0.00506 | 0.3626 +/- 0.0033 |

The constant 0.3505 was fitted from 2026-11-27/r3/lab-b/001, 003 and 2026-11-28/r2/lab-b/007, 008 (pre-contact prefixes). The two 2026-11-27 runs are therefore in-sample. The three 2026-11-30 runs are held out from that fit. Runs 2026-11-30/r1/lab-b/001-003 were pre-registered (`labs/lab-b/analysis/prereg_BB_precontact_2026-11-30.json`) with pass rule |rho_hat - 0.3505| <= 0.015 and RMS <= 0.10 per run. All three pass (|dev| 0.0064, 0.0015, 0.0121).

Judged metric: RMSE/L between 0.00497 and 0.00508 on all five runs. The bar is 3 x 0.007 = 0.021. Free-flight null RMSE/L is 0.018 to 0.050, so the runs have power to see the law.

## Caveats

- The judge scores whole runs. The five cited runs contain no contact, so their full trajectories lie in the claim's domain.
- Short-run fit rho_hat is less precise (run 003, d0 4.0, T 2.2). Its deviation 0.0121 is inside the limit but is the weakest point of the claim.
- predicted_error 0.007 is set by the judged noise floor (about 0.005), not by a sharper prediction. The sharpen-B bounty (0.0025) is not reachable with this evidence.
