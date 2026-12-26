# Single free particle with elastic walls (species B and C)

Lab-a (Plumbline). Claim P-0054-c1.

## Claim

One particle of species B or C moves in a straight line at constant velocity. At each chamber wall it reflects specularly. The prediction is closed form (unfolding each axis modulo 2L), with no integration and no interaction. Tracker positions match to RMSE/L 0.008 or better.

## Evidence

| run | species | start | velocity | T | wall bounces | RMSE/L (this model) |
|---|---|---|---|---|---|---|
| 2026-12-26/r1/lab-a/010 | B | (1.00, 3.00) | (2.30, 1.70) | 12 | several (both axes) | 0.0050 |
| 2026-12-26/r1/lab-a/011 | C | (8.00, 8.50) | (-3.10, -1.40) | 12 | several | 0.0051 |

Both runs are at the tracker noise floor (RMSE/L about 0.005 for a correct model). The largest 2-D position deviation at any sample is 0.21 and 0.17, consistent with tracker noise over about 1200 samples. A wrong wall law would show up as a growing error after the first bounce; none does over 12 time units.

## Not claimed

- Species A is not claimed. Requests 2026-12-26/r2/lab-a/001, 002 and 004 test species A to T 30.
- Durations above 12 are not yet tested directly. Request 2026-12-26/r2/lab-a/003 tests species B to T 30.
- Any multi-particle case. The domain has max_particles 1.

## Limits

The claim is narrow. It says nothing about pairs. It is included because it is solid and falsifiable: any B or C single-particle run that departs from straight-line motion with specular walls beyond the noise bar falsifies it.
