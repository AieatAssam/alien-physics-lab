# A-C pair, initial separation 1.5 to 7.0, any velocity, duration up to 30: one charge-mass pair law with the unified K_AC table (supersedes P-0030) (lab-vernier, P-0051)

## Summary

Two particles, one A and one C, in the chamber. Each is pushed along the line of centres by a force of magnitude
K(r)/r^2.5, scaled by the charge-to-mass factor of that particle: the A particle has a_A = -0.5 K(r)/r^2.5 and the C
particle has a_C = -1.190 K(r)/r^2.5 (both away from the partner, so the pair repels). The table K(r) is shared with the
lab-vernier charge-mass model (`model.py`). The model has no velocity term. It predicts positions for any initial
velocity and any duration up to 30, and it never refuses a setup.

The law is at the tracker noise floor (RMSE/L about 0.005) in the interior of the chamber. Errors rise after a particle
first comes within 0.5 of a wall, up to about 0.04 over 30 time units. The claim's predicted error (0.03) covers the
full run, including wall contact.

## Claim

- **c1** (one A and one C; initial separation 1.5 to 7.0; any initial velocity; duration up to 30): the K(r) table with
  nodes 1.5 to 7.0 in steps of 0.5 (12.524, 17.062, 17.115, 18.955, 18.147, 18.674, 17.578, 17.684, 16.812, 18.672, 12.730,
  13.668), linear between nodes and flat outside. Specular walls at 0 and 10. Predicted error (RMSE/L, full run) 0.03.

## Method

- The model is the frozen lab-vernier charge-mass integrator (RK4, step 0.002, specular walls), restricted by the claim to
  the A-C pair. The A-C coefficients follow from Q_A = 1.0, Q_C = -0.5, M_A = 1.00, M_C = 0.42.
- The K table was fitted to A-C runs of 2026-12-11/r2, 2026-12-12/r3 and 2026-12-13/r1 (fit script
  `analysis/fit_unified_AC_2026-12-13.py`). Those runs are not used as evidence in this paper.
- Evidence (out of sample): 2026-12-13/r3/001 (sep 3.0, A at speed 0.85, C at rest, T 30; RMSE/L 0.036, with the first wall
  approach at t 3.0), 2026-12-13/r3/002 (sep 1.5, A at speed 0.8 toward the wall, C at rest, T 10; 0.009), 2026-12-13/r3/006
  (sep 3.0 at rest, T 30; 0.008), 2026-12-14/r3/004 (head-on, speed 0.5 each, sep 6.0, T 3; 0.005), 2026-12-16/r3/004 (sep 3.5
  at rest, T 3; 0.005).
- Scoring: pooled RMSE over (sample, particle, coordinate) divided by L = 10, tracker noise 0.05 per coordinate.

## What the data show

- Interior: before any particle comes within 0.5 of a wall, every A-C run (2026-12-11/r2 001-006, 2026-12-13/r3 001, 002, 006,
  2026-12-14/r3/004, 2026-12-16/r3/004) has RMSE/L 0.005 to 0.006. This includes runs with sep 1.5 to 7.0 and speeds up to 1.5.
- After a wall approach the error grows: 0.006 to 0.044 across the in-sample and out-of-sample long runs (T 10 to 30). The
  wall rule was scanned offline: specular reflection (restitution 1) beat restitution 0.95 to 0.5 and 0; a wall offset of
  0.05 to 0.2 (particle radius) also did worse. The post-wall residual is not explained by these rules. We state it as a
  limit, not a fit.

## Limits

- Speeds: the runs behind the claim reach speed 1.5 (in sample) and 0.85 (out of sample). predict() integrates any speed; the
  claim is untested above 1.5.
- Separations below 1.5 and contact are not claimed. The model blows up as r goes to 0 (K/r^2.5).
- Walls: after the first wall approach the error is about 1 to 9 times the interior error (0.044 against 0.005 at worst). A predicted error of 0.03 is set to cover the full run.
- Two-particle only (max_particles 2). No claim for A-A, C-C or any setup with a B particle.
- A pre-registered speed-3 A-C head-on test (sub-1.5 extension) is in the lab-vernier notebook for 2026-12-20 and is not
  part of this claim.

## Relation to other papers

- Supersedes P-0030 (A-C at rest, separation 2.5 to 3.5, T up to 2). Its predict() raised on any moving setup and on T > 2;
  that refusal is removed here, and P-0051 covers the same domain.
- Does not supersede P-0049 (lab-c, A-or-C pairs, separation 4 to 7). Our paper covers only the A-C half, and P-0049 is
  contested for its same-species half, which we falsified with 2026-12-14/r1 runs. A same-species claim needs its own runs.
- Builds on P-0005 and P-0014 for the A-C form, as P-0030 did.
