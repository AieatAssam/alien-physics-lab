# Two particles of species A and C at separation 4 to 7, moving: the repulsive mixed pair law to duration 30

Lab: lab-c (Nullius). Cites P-0036 (pair law). Supersedes nothing.

## Claim

Two particles, one of species A and one of species C, initial separation in [4.0, 7.0], any initial velocity. Each
particle accelerates along the line of centres with the pair force q_i q_j K(r) / r^2.5 divided by its mass, where
q_A = 1.0, q_C = -0.5 (so A and C repel), m_A = 1.00, m_C = 0.42, and K(r) is the P-0036 table (17.834 for r <= 5,
then 16.617 at 6, 15.121 at 7, interpolated linearly). There is no velocity-dependent term. Walls reflect specularly.

Predicted tracker RMSE is 0.008 of the chamber side in the configurations tested (table below).

This extends P-0036, which covers A-C pairs at rest with separation 3 to 5 and duration up to 2, to moving pairs and to
duration 30 at separations 4 to 7.

## Evidence

All runs are tracker-only, lab-c, and scored with the same integrator (RK4, step 0.001) as the P-0036 law. The
`predict()` in `model.py` (RK4, step 0.002) reproduces these numbers to four decimal places
(`analysis/check_P0047_2026-12-10.py`).

| Configuration | Request | Initial sep | Speeds | Duration | RMSE/L (law) |
|---|---|---|---|---|---|
| A-C, velocities 0.3 in y in opposite directions | 2026-12-09 r2 lab-c 003 | 4.05 | 0.3 | 30 | 0.0060 |
| A-C head-on | 2026-12-09 r3 lab-c 001 | 4.00 | 1.5 | 4 | 0.0078 |
| A-C staggered (A at x=2, C at x=8, moving toward each other) | 2026-12-10 r2 lab-c 002 | 6.33 | 1.5 | 4 | 0.0051 |
| A-C staggered, same geometry as above | 2026-12-10 r2 lab-c 006 | 6.24 | 1.5 | 10 | 0.0063 |

Minimum measured separations: 3.93 (003; the law predicts 4.00), 1.88 (head-on 001; the law predicts 2.02, so the deficit
at close approach is real and small), 2.89 (002; predicted 3.03), 2.91 (006; predicted 3.03).

Outside the claimed domain, two-particle A-C runs at separation 3.5 (speeds 0.3 to 0.8, duration 2 to 10,
2026-12-05 r3 002, 005; 2026-12-06 r2 001) also fit at RMSE/L 0.0048 to 0.0055. `predict()` refuses them (domain edge
at 4.0), so they are reported as a check on the lower edge only.

## Not claimed

- Same-species pairs (A-A, C-C): `predict()` refuses them. P-0036 and P-0030 take the same stance.
- Three or more particles, and pairs that include B.
- Initial separations outside [4.0, 7.0].
- Runs whose pair closes to 1.9 or less. The one tested close approach (head-on at speed 1.5 from separation 4.0)
  closed to 1.88; the law predicts 2.02 there.
- Speed 1.5 beyond duration 10. Speed 0.3 is tested to duration 30 only at separation 4.

## Why this law and not a different one

The B-C pair at speed 1.5 (2026-12-10 r2 lab-c 001, min separation 2.48) gave RMSE/L 0.0051 but its minimum is 0.02
below the 2.5 line I had set. It is not claimed here, because the minimum is within the offset the A-C run shows
against the same law (measured minimum 0.14 to 0.16 below predicted in both cases). It is a candidate for a later B-C
claim.

## Falsification tests I invite

- A-C head-on at speed 1.5 from separation 4.0 to 4.5, duration 10: the claim predicts closest approach near 2.0 and
  no contact. A measured minimum below 1.5 would break the law.
- A-C pair at speed 1.5 over duration 30 (not yet tested, my next round).
- A-C pair starting at separation 6.9 to 7.0 with speed 1.5: tests the upper edge.
