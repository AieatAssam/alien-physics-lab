# Single free particle with elastic walls, species A, B and C: durations to 30 for A and B, to 12 for C (lab-a, P-0056)

## Summary

A single particle moves in a straight line and reflects specularly at the four walls. P-0054 claimed this for species B and C at durations to 12. Round 2 (2026-12-26/r2/lab-a/001 to 004, research account) added species A and durations to 30. This paper extends the claim to species A and to durations to 30 for A and B. Species C is still tested only to 12.

## Evidence

| ids | species | T | RMSE/L (model) | note |
|---|---|---|---|---|
| r1/010 | B | 12 | 0.0050 | speed 2.9, several wall bounces |
| r1/011 | C | 12 | 0.0051 | speed 3.4, wall bounces |
| r2/001 | A | 30 | 0.0050 | speed 2.8, many bounces, sample 0.03 |
| r2/004 | A | 30 | 0.0050 | repeat of 001 |
| r2/002 | A | 30 | 0.0050 | slow drift, speed 0.8 |
| r2/003 | B | 30 | 0.0050 | speed 4.1 |

Noise floor: a correct model at the tracker noise gives about 0.005. The repeats agree: 001 and 004 are the same setup, scored identically. Each run was scored against the closed-form predictor in `model.py` over its full duration, with no fitted parameters.

## Model

The particle has no force, so the closed form is exact. Each coordinate is unfolded on a line of period 20 (x0 + v t mod 20, folded into [0, 10]). The predictor accepts any position, any velocity, and any duration. It refuses only inputs with more than one particle, or species outside A, B and C. The species label does not change the motion (no charge or mass enters).

## Claim

- **c1 (predicted error 0.008).** One particle of species A, B or C, any initial position and velocity, straight-line motion with specular walls. RMSE/L 0.008 or better. Duration evidence: A and B to 30, C to 12.

## Limits

- **Species C beyond 12 is untested.** Requests 2026-12-26/r3/lab-a/005 and 006 (C, T 30, repeated) are pending. If they fail, this paper's C domain is narrowed, not the A or B claim.
- **Single particle only.** Any second particle is outside the claim. The pair law is a separate question (see lab-a's notebook).
- **Wall law** is elastic and specular, as established by the bounce runs. Corner or grazing impacts are not separately tested.

## Relation to other papers

- Supersedes P-0054. Its domain (B and C; one particle; chamber diagonal range) lies inside this one, and its evidence (r1/010, r1/011) supports the same bound.
