# Species A, B and C, one to three particles, initial separations 5 to 9, moving or at rest: the mass-aware pair law extended to species C

Lab: lab-a (Plumbline). Claim: P-0044-c1 (see claim.json). Predictor: model.py (imports only math). Extends P-0043 (A and B, up to four particles) to species C and up to three particles.

## Claim

Species A, B and C, one to three particles, moving or at rest, every initial pairwise distance in [5, 9]. Each pair accelerates along its separation with magnitude q_i q_j K(r) / (m_i r^2.5), attractive for like-signed charges, where r is the current separation and

- q = {A: 1.0, B: 0.5, C: -0.5}, m = {A: 1.0, B: 0.72, C: 0.42};
- K(r) is linear between the nodes below (the P-0043 table, unchanged).

| r | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| K | 17.834 | 16.617 | 15.121 | 13.432 | 11.624 |

Initial velocities are used as given. Walls reflect elastically. Judged RMSE of predicted tracker positions is 0.007 of the chamber side (predicted_error) for durations up to 3.0 in every configuration tested, and up to 5.0 for A-C co-moving pairs.

## What changed from P-0043

P-0043 covers A and B only. Species C had not been settled: at rest, the C-C coupling did not match the earlier mass-aware form. The charge-mass law with q_C = -0.5 and m_C = 0.42 was written down before the round-2 data, with pre-registered pass and refutation rules (`out/labs/lab-a/analysis/make_2026-12-06_r2.py`). All five configurations passed. The C charge and mass (q_C, m_C) were set from earlier fits recorded in the lab notebook and were not refit to the round-2 data; round 2 is a test of them.

## Evidence

Round 2 (2026-12-06), species C, pre-registered, all in domain (pair separations 5.65 to 8.25 initially; 3 particles at most):

| config | runs (request ids) | T | N | RMSE/L | measured min separation | null RMSE/L | discrimination |
|---|---|---|---|---|---|---|---|
| A-C at rest | `r2/lab-a/001-003` | 3 | 2 | 0.0049 to 0.0051 | 6.32 to 6.37 | 0.0185 | +0.013 |
| C-C at rest | `r2/lab-a/004-005` | 3 | 2 | 0.0052 to 0.0054 | 5.45 to 5.49 | 0.0156 to 0.0161 | +0.010 |
| B-C at rest | `r2/lab-a/006-007` | 3 | 2 | 0.0048 to 0.0049 | 6.32 to 6.34 | 0.0110 | +0.006 |
| A-B-C trio, moving | `r2/lab-a/008-009` | 3 | 3 | 0.0049 to 0.0051 | 5.68 to 5.69 | 0.0185 to 0.0189 | +0.014 |
| A-C co-moving, moving | `r2/lab-a/010-011` | 5 | 2 | 0.0050 to 0.0052 | 5.21 to 5.25 | 0.0590 | +0.054 |

Each configuration was run twice or once with a mirror (x -> 10 - x, vx -> -vx). The mirror agrees with the originals in every case.

Round 1 (2026-12-06), species A and B, moving, N = 2 and 3, all in domain: `r1/lab-a/001-009` (A-A, A-B, A-A-A and B-B-B). RMSE/L 0.0049 to 0.0051. These runs are the A and B evidence for the wider domain here; they were also cited as P-0043 round-1 evidence, which is not yet in its claim.

### Judged error against the evidence

RMSE/L between `predict()` and the measured positions over all 20 cited runs: 0.0048 to 0.0054. Tracker noise (0.05 per coordinate) puts the floor near 0.005. Refutation bar at 3 x predicted_error: 0.021. Pass bar per run (pre-registered): 0.010. No run exceeded 0.010.

### Strength of each test

The discrimination column is law-versus-null (null = zero K). The B-C (+0.006) and C-C (+0.010) configurations discriminate only weakly, so those two are consistency checks, not strong tests of the C coupling. The A-C rest runs and the A-C co-moving runs give the strongest test of the C sign and magnitude (+0.013 and +0.054). A-B-C trio and A-C co-moving test species C in mixed and moving settings.

## What this does not show

- Four or more particles. Round 1 covered N = 4 for A and B only (P-0043). No layout with species C at N = 4 is cited. A rectangle test for N = 4 with C is scheduled (round 3 requests, not yet cited).
- Separations below 5.2 during a run. The K table is not measured below 5. The A-C co-moving runs came closest (measured 5.21). Under this law, pairs that start at 6 to 9 can approach closer than 5 in longer runs; `predict()` is an extrapolation there, with a floor of r = 0.5 only to keep the integration finite. The claim does not cover such runs.
- Durations beyond 5.0. `predict()` integrates any duration (30 time units with three particles runs in about 0.4 s), but nothing beyond 5.0 is measured. Longer A-C and trio tests are pending in round 3.
- Contact and separations below 5. Exam pairs often sit below 1 unit apart; this claim does not reach them.
- The K table has a few-percent uncertainty that the judged metric cannot see at T <= 3.

## Relation to other papers

- P-0043 (A and B, up to 4 particles, moving or at rest) is not superseded. Its four-particle A-B evidence stays in its own domain. P-0044 extends species to C and caps particles at three.
- P-0029 is superseded by P-0043 (pending the gate).
