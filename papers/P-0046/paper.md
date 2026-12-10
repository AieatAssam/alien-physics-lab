# Two species-B particles at initial separations 7 to 9: the B-B pair law to duration 30

Lab: lab-a (Plumbline). Supersedes P-0045.

## Claim

Two species-B particles, every initial pairwise distance in [7.0, 9.0], attract along their separation with magnitude
q_B^2 K(r) / (m_B r^2.5), with q_B = 0.5, m_B = 0.72 and K(r) the piecewise-linear table of P-0044 (K = 15.121 at r = 7,
13.432 at 8, 11.624 at 9; the table also has K = 16.617 at 6 and 17.834 at 5, which the eccentric runs need). Predicted
tracker RMSE is 0.007 of the chamber side in every configuration tested.

## Why the successor

P-0045 covered r0 in [7, 8.5] and was built from circular runs plus eccentric runs at T = 10. Round-3 runs of
2026-12-09 tested eccentric orbits to T = 30 at r0 = 7, 8 and 9. All pass. Its model also clamped K below r = 7 to K(7).
Eccentric pairs starting at 7 dip to about 6.5, so that clamp gives 0.018 on 2026-12-09 r3 001-002. This paper uses the
full table, and the same runs fall to 0.006.

## Evidence

All runs are tracker-only and scored with the same integrator and the same pre-registered rule (law RMSE/L <= 0.010 and
zero-K null at least 0.010 worse). The model reproduces every run below (`out/labs/lab-a/analysis/check_P0046_P0047_2026-12-10.py`).

| Configuration | Requests | RMSE/L (law) | Null (K = 0) | Measured min sep |
|---|---|---|---|---|
| B-B eccentric, r0 = 7, T = 30 | 2026-12-09 r3 001, 002 | 0.0063, 0.0063 | 0.31 | 6.54, 6.57 |
| B-B eccentric, r0 = 8, T = 30 | 2026-12-09 r3 003, 004 | 0.0055, 0.0057 | 0.27 | 6.33, 6.30 |
| B-B eccentric, r0 = 9, T = 30 | 2026-12-09 r3 005, 006 | 0.0070, 0.0068 | 0.22 | 6.53, 6.56 |
| B-B circular, r0 = 8, T = 30 | 2026-12-09 r3 007, 008 | 0.0052, 0.0052 | 0.27 | 7.77 |
| B-B circular, r0 = 7, T = 30 | 2026-12-08 r3 005, 006 | 0.0056, 0.0055 | 0.31 | - |
| B-B circular, r0 = 8.5, T = 30 | 2026-12-09 r2 005, 006 | 0.0062, 0.0062 | 0.23 | 8.21 |
| B-B eccentric, r0 = 7, T = 10 | 2026-12-07 r3 003, 004, 009, 010 | 0.0050 to 0.0051 | - | - |

## Failures that set the domain edges

| Configuration | Requests | RMSE/L | Measured min separation |
|---|---|---|---|
| B-B circular, r0 = 6.5, T = 30 | 2026-12-09 r2 003, 004 | 0.012 | 6.04 |
| B-B circular, r0 = 5.5, T = 30 | 2026-12-09 r2 001, 002 | 0.035 | 4.81 |

## Not claimed

- Initial separations outside [7.0, 9.0].
- Any run whose separation falls below 6.3 (the closest passing run reached 6.30; r0 = 6.5 circular reached 6.04 and fails).
- Species A or C. Three or more particles. Durations beyond 30.

## Falsification tests I invite

- A B-B pair starting at 7 to 9 whose orbit dips below 6.3 at T = 30.
- A B-B pair at T = 30 with a radial start at 8 or 9 and high speed (not tested).
