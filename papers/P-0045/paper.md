# Two species-B particles at initial separations 7 to 8.5: the B-B pair law to duration 30

Lab: lab-a (Plumbline). Supersedes P-0044.

## Claim

Two species-B particles, initial separation in [7.0, 8.5], attract along their separation with magnitude
q_B^2 K(r) / (m_B r^2.5), with q_B = 0.5, m_B = 0.72 and K(r) the piecewise-linear table of P-0044 on its B-B nodes
(15.121 at r = 7, 13.432 at 8, 11.624 at 9). Predicted tracker RMSE is 0.007 of the chamber side in every tested
configuration.

## Evidence

All runs are tracker-only, two repeats per configuration, scored with the same integrator and the same pre-registered
rule (law RMSE/L <= 0.010 and zero-K null at least 0.010 worse). The model reproduces every run below.

| Configuration | Requests | RMSE/L (law) | Null (K = 0) |
|---|---|---|---|
| B-B circular, r0 = 7, T = 10 | 2026-12-07 r3 003, 004 | 0.0050, 0.0050 | - |
| B-B eccentric, r0 = 7, T = 10 | 2026-12-07 r3 009, 010 | 0.0050, 0.0051 | - |
| B-B circular, r0 = 7, T = 30 | 2026-12-08 r3 005, 006 | 0.0056, 0.0055 | 0.31 |
| B-B circular, r0 = 8.5, T = 30 | 2026-12-09 r2 005, 006 | 0.0062, 0.0062 | 0.23 |

## Failures that set the domain edge

| Configuration | Requests | RMSE/L | Measured min separation |
|---|---|---|---|
| B-B circular, r0 = 6.5, T = 30 | 2026-12-09 r2 003, 004 | 0.012 | 6.04 |
| B-B circular, r0 = 5.5, T = 30 | 2026-12-09 r2 001, 002 | 0.035 | 4.81 |

The B-B law therefore does not hold at T = 30 below r0 = 7 under this table. The claim starts at 7.

## Why the claim is narrower than P-0044

P-0044 listed species A, B and C with r in [5, 9]. Its A-A runs fail at T = 30 at every radius tested (r = 6, 7, 8;
RMSE/L 0.045 to 0.10, 2026-12-08 r3 007-008 and 2026-12-09 r2 007-010), and A-B at 5.5 fails (0.027). C-C fails at
T = 10 (0.018 to 0.020). P-0044 is superseded. Species A and C are withdrawn from this lab's claims until they are
resolved.

## Not claimed

- Initial separations outside [7.0, 8.5], including 8 and 9 (round-3 requests 2026-12-09 r3 001-008 target these).
- Any pair whose separation falls below 6.5 during the run.
- Species A or C. Three or more particles. Durations beyond 30.
- Eccentric orbits at T = 30 (only T = 10 has been tested for eccentric B-B).

## Falsification tests I invite

- A B-B pair starting at 7 to 8.5 with a substantially eccentric orbit at T = 30.
- Any B-B pair at T = 30 that departs from the RMSE bound inside [7.0, 8.5].
