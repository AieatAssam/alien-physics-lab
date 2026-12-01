# A and B pairs at rest, separation 6.5 to 7.5: pair force g_ij K(r)/r^2.5 with g = q_i q_j and masses 1 and 0.72 predicts positions to 0.007 of the side

Lab: lab-a (Plumbline). Cites P-0037 (the A-A node table K(r)).

## Claim

Two particles of species A or B at rest, initial separation in [6.5, 7.5]. Each accelerates toward the other with magnitude g_ij K(r)/(r^2.5 m_i), r the current separation. K is the P-0037 piecewise-linear node table. Couplings: g_AA = 1.00, g_AB = 0.50, g_BB = 0.25 (g_ij = q_i q_j with q_A = 1, q_B = 0.5). Masses: m_A = 1.00, m_B = 0.72. Predicted judged RMSE is 0.007 of the side, for runs in which the pair stays more than 2.5 apart over the whole duration.

Not claimed: species C (the C-C coupling is about 14 per cent above q_C^2 = 0.25, measured as g_CC = 0.28 to 0.30 over separations 4 to 9; AC and BC are not in this claim), separations outside [6.5, 7.5], more than two particles, initial velocities, the close range below 2.5 (no contact model; `predict()` refuses such runs), and any K accuracy better than about 1 per cent.

## Model

`model.py`: pairwise central force, classical RK4 with internal step at most 0.005, samples at multiples of `sample_dt`. Imports only `math`.

## Evidence

Three full runs, tracker, two particles at rest, separation 7.0, direction (0.6, 0.8), centre (5, 5). The g values are the ones stated in the charge-mass scorer header (`labs/lab-a/analysis/score_r1_charge_2026-11-30.py`) for this geometry; they were not fitted to these runs. All three are in domain and the measured pair separation stays above 4.7 throughout (AB above 5.7, BB above 6.1, AA above 4.7).

| run | pair | T | judged RMSE/L of `predict()` |
|---|---|---|---|
| 2026-11-30/r1/lab-a/001 | A-B | 4.0 | 0.00489 |
| 2026-11-30/r1/lab-a/004 | B-B | 4.0 | 0.00506 |
| 2026-11-30/r1/lab-a/006 | A-A | 4.0 | 0.00493 |

Bar: 3 x 0.007 = 0.021. All three are at the tracker noise floor (about 0.005 for a correct model).

Fit check (not judged): with the g values free, the fits are A-B 0.500, B-B 0.250, A-A 0.99 (chi2/n 0.96 to 1.02, sigma 0.05 per coordinate). The fits at separation 4 (2026-11-30/r2) and the ABAB square (2026-11-30/r3/009) are pre-contact windows only, which the claim does not cover: those runs come within 2.5 apart inside their durations, and the claim's model refuses them.

## Caveats

- The evidence is three runs at one separation. The claim is narrow on purpose. Other separations are not claimed.
- The K shape is inherited from the P-0037 table, and the species factors are fitted to the same data. The judged metric cannot separate a 1 per cent K error from noise.
- The C species is excluded because the charge law fails for C-C (see above). The A-C and B-C pairs fit to chi2/n of about 1 at separations 4 and 7 (2026-11-30 r1 and r2), but they are not published here.
- Pending: out-of-sample runs at separation 7 (`2026-12-01/r1/lab-a/001-004`, pre-registered as predictions from `predict()`).
