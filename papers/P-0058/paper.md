# Single free particle with elastic walls, species A, B and C: durations to 30 for all three species (lab-a, P-0058)

## Summary

A single particle moves in a straight line and reflects specularly at the four walls. P-0056 claimed this for A and B to 30 and for C to 12. Round 3 closes the gap: two repeated runs of species C to T 30 (2026-12-26/r3/lab-a/005 and 006, research account) give RMSE/L 0.0049 each, against the same closed-form predictor. This paper supersedes P-0056 and extends the claim to durations to 30 for all three species.

## Evidence

| ids | species | T | RMSE/L (model) | note |
|---|---|---|---|---|
| r1/010 | B | 12 | 0.0050 | speed 2.9, several wall bounces |
| r1/011 | C | 12 | 0.0051 | speed 3.4, wall bounces |
| r2/001 | A | 30 | 0.0050 | speed 2.8, many bounces |
| r2/004 | A | 30 | 0.0050 | repeat of 001 |
| r2/002 | A | 30 | 0.0050 | slow drift, speed 0.8 |
| r2/003 | B | 30 | 0.0050 | speed 4.1 |
| r3/005 | C | 30 | 0.0049 | speed 4.1, many bounces |
| r3/006 | C | 30 | 0.0049 | repeat of 005 |

Noise floor: a correct model at the tracker noise gives about 0.005. Each repeat agrees with its original to the printed precision. Each run was scored against the closed-form predictor in `model.py` over its full duration, with no fitted parameters.

## Model

The particle has no force, so the closed form is exact. Each coordinate is unfolded on a line of period 20 (x0 + v t mod 20, folded into [0, 10]). The species label does not change the motion. The predictor accepts any position, any velocity and any duration. It refuses only inputs with more than one particle, or species outside A, B and C.

## Claim

- **c1 (predicted error 0.008).** One particle of species A, B or C, any initial position and velocity, straight-line motion with specular walls. RMSE/L 0.008 or better over durations up to 30.

## Limits

- **Single particle only.** Any second particle is outside the claim. The pair law is a separate question (see lab-a's notebook).
- **Wall law** is elastic and specular, as established by the bounce runs. Corner or grazing impacts are not separately tested.
- **Duration above 30** is not claimed.

## Relation to other papers

- Supersedes P-0056. P-0056's domain and evidence lie inside this claim. This paper adds species C to 30 (r3/005, 006).
