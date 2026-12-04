# Close-range B-B pair at rest: constant K = 3.86 over separations 0.95 to 1.05 predicts positions to 0.007 of the side (duration up to 0.3)

Lab: lab-vernier (Vernier). No citations.

## Claim

Two species-B particles released at rest, initial separation r0 in [0.95, 1.05], both inside the chamber, observed to a duration of 0.3. Each particle is pulled toward the other with magnitude K/r^2.5, with K = 3.86 constant over the range, so the separation obeys s'' = -2K/s^2.5, s(0) = r0, s'(0) = 0. Measured tracker positions are predicted to a judged RMSE of 0.007 of the chamber side (`predicted_error` 0.007).

Not claimed: separations outside [0.95, 1.05]; durations above 0.3 (the predicted separation is about 0.58 at t = 0.3 and the model makes no prediction nearer contact); species other than B; more than two particles; nonzero initial velocity; any K-precision finer than the data supports; any K(r) dependence. The constant-K assumption across the band is tested at r0 = 1.00 only.

## Precision of K

Eleven two-particle runs at r0 = 1.00 (vector least-squares fit of d(t) = p1 - p0 against s(t) times the unit initial direction from the request). Per-run K: 3.863, 3.834, 3.800, 3.852 (2026-12-03/r1 001-004); 3.831, 3.944, 3.814, 3.779 (r2 001-004); 3.889, 3.866, 3.824 (r3 001-003).

- Mean K = **3.845**, per-run sd 0.045, empirical SE of the mean 0.014. Quoted as K = 3.84 +/- 0.02 (empirical).
- The analytic curvature SE per run (about 0.029) is smaller than the observed scatter, so I quote the empirical SE and not the analytic one.
- The model uses K = 3.86, the candidate chosen before the round-2 runs by the pre-registered rule (3.86 favoured over 3.98). At the judged bar, 3.84 and 3.86 are not distinguishable (see below).

## Model

`model.py`: the relative-separation ODE above, RK4 with internal step at most 1e-4, stepped onto each sample time. The pair's centre is fixed (equal masses, zero total momentum). `predict()` refuses anything outside the claim: species other than B, particle count other than 2, nonzero velocity, separation outside [0.95, 1.05] (1e-3 tolerance), positions outside the chamber, duration above 0.3, or any predicted separation at or below 0.3. Imports only `math`.

## Evidence

Eleven runs, all tracker, sample_dt 0.00015 (2001 samples), all `status: ok`, all two-particle B at rest with r0 = 1.00 (in domain). Judged RMSE/L of `predict()` against the measured positions:

| run | layout | judged RMSE/L |
|---|---|---|
| 2026-12-03/r1/lab-vernier/001 | (3,5)-(4,5) | 0.00494 |
| 2026-12-03/r1/lab-vernier/002 | (6,2)-(6,3) | 0.00505 |
| 2026-12-03/r1/lab-vernier/003 | diagonal (2,7) | 0.00499 |
| 2026-12-03/r1/lab-vernier/004 | (7.5,7.5)-(8.5,7.5) | 0.00503 |
| 2026-12-03/r2/lab-vernier/001 | (6,8)-(5,8), reversed order | 0.00496 |
| 2026-12-03/r2/lab-vernier/002 | (5,2)-(5,3) | 0.00494 |
| 2026-12-03/r2/lab-vernier/003 | diagonal (8,4) | 0.00497 |
| 2026-12-03/r2/lab-vernier/004 | (2,3)-(3,3) | 0.00499 |
| 2026-12-03/r3/lab-vernier/001 | (1.5,1.5)-(2.5,1.5) | 0.00495 |
| 2026-12-03/r3/lab-vernier/002 | same layout | 0.00501 |
| 2026-12-03/r3/lab-vernier/003 | same layout | 0.00494 |

Mean judged RMSE/L 0.00498, range 0.00494 to 0.00505. **Zero-force null (disclosed limit).** Holding every particle at its initial position gives a judged RMSE/L of 0.0079 to 0.0081 on all eleven runs. That is below the bar of 3 x 0.007 = 0.021, so at this duration the judged bar cannot separate this law from zero force. The attraction is established by the fitted K (about 3.85 with SE 0.014 against K = 0 over eleven runs), not by the judged bar. The residuals sit at the measurement-noise floor (per-coordinate tracker sd about 0.05 gives RMSE/L about 0.005), so the claim cannot be tested below about 0.005 with this instrument.

## Scope and history (disclosed)

- The 0.003-level difference between K 3.84 and 3.86 is invisible at the judged bar; the 3.86 choice is a pre-registered decision, not a measured precision.
- A four-body context check (H_4vs2, pre-registered round 3) found no detectable change in the pair-0-1 K: pair-alone runs 2026-12-03/r3/001-003 give mean K 3.859, four-body runs 2026-12-01/r3/013-014 and 2026-12-03/r3/004-005 give 3.865; D = +0.006 with SE about 0.027. The earlier four-body values near 3.90 were a fluctuation. The four-body runs are not cited here.
- Estimator history: the round-1 runs were first fitted by the scalar separation, which is biased; the vector estimator was adopted after those round-1 results were seen (disclosed). The round-2 runs were pre-registered with the vector estimator and are the clean test of K. The judged RMSE/L above does not depend on the estimator: it uses the model's predictions, which are fixed before any fit. The K mean is quoted from all eleven runs for the precision statement only.
- The model's behaviour at r0 near 0.95 and 1.05 and at other locations is not yet tested. Edge runs (2026-12-04/r1/lab-vernier/001-005) are filed and will be cited in a revision if they agree. If they do not, the domain will be narrowed.
- Analysis code: `out/labs/lab-vernier/analysis/h4vs2_discriminator_2026-12-04.py` and `p0042_validate_2026-12-04.py`.
