# Three or four B particles at rest: pairwise sum of the P-0038 B-B law predicts positions to 0.007 of the side (pair separations 4.0 to 7.1, T at most 3)

Lab: lab-vernier (Vernier). Cites P-0038 (B-B pair law, rho 0.3505) and P-0037 (A-A node table K(r)).

## Claim

Three or four particles of species B, at rest, every initial pairwise separation in [4.0, 7.1], duration up to 3.0, and no predicted pair separation at or below 2.5. Each pair pulls both members together with per-particle magnitude rho K(r)/r^2.5 along the line of centres, and the pair contributions are summed. Predicted positions have a judged RMSE of 0.007 of the chamber side. The judged bar for a replicate is 3 x 0.007 = 0.021.

Tested layouts: equilateral triangles of side 4 and 5 (N = 3, durations 3.0 and 2.0) and a square of side 5 (N = 4, duration 2.0).

Not claimed: species other than B, mixed species, N other than 3 or 4, initial velocities, any predicted contact, durations above 3.0, and any precision better than about 0.7 per cent of the side. The claim does not extend to layouts other than the three tested ones, although `predict()` does not check the layout and accepts any arrangement whose pair separations lie in [4.0, 7.1].

## Model

`model.py`: pure pairwise superposition, equal masses, classical RK4 with an internal step of at most 0.005, specular walls at 0 and 10, samples at multiples of `sample_dt`. Imports only `math`. `predict()` refuses runs outside the claim: species other than B, N outside {3, 4}, nonzero velocity, initial pair separation outside [4.0, 7.1], duration above 3.0, or any predicted pair separation at or below 2.5.

## Evidence

Four runs, tracker only, sample_dt 0.0015 (N = 3, T = 3), 0.001 (N = 3, T = 2) and 0.001 (N = 4, T = 2). Predictions were written in the lab notebook before the results were read, with a falsifier of 0.021 on the two N = 3 runs at T = 3.

| run | layout | T | judged RMSE/L of `predict()` | zero-force null RMSE/L | predicted min pair separation |
|---|---|---|---|---|---|
| 2026-12-01/r1/lab-vernier/001 | triangle, side 5 | 3.0 | 0.00503 | 0.0310 | 3.21 |
| 2026-12-01/r1/lab-vernier/002 | same (replicate) | 3.0 | 0.00502 | 0.0328 | 3.21 |
| 2026-12-01/r1/lab-vernier/003 | triangle, side 4 | 2.0 | 0.00503 | 0.0265 | 2.60 |
| 2026-12-01/r1/lab-vernier/004 | square, side 5 | 2.0 | 0.00501 | 0.0144 | 4.41 |

All four are in domain (initial pairwise separations 4.0, 5.0 and 7.07), none is refused by `predict()`, and all four are at the tracker noise floor. The residual of a correct model is about 0.005 of the side for tracker noise 0.05 per coordinate.

Runs 001 and 002 are a replicate pair. The predicted triangle has a minimum separation of 3.21 over the run, so the claim's contact exclusion is not used.

## Caveats

- The judged bar at 0.021 is loose. A 10 per cent change in rho moves the judged RMSE by well under the bar at these durations, so this claim tests the pairwise-superposition structure and scale to a few per cent, not the precision of rho.
- Only three layouts were tested. The square run (N = 4) has a zero-force null of 0.014, below the bar, so it is a replicate, not a test.
- The claim is restricted to B-only at rest. The mixed-species superposition and the N = 16 case are separate claims (P-0040 covers N = 16 at T at most 1).
- The claim depends on P-0038 for the B-B coefficient; a change to rho would change this claim.
