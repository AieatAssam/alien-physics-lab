# A and B particles, one to four, initial separations 5 to 9, moving or at rest: the P-0029 pair table with mass-aware charges, supersedes P-0029

Lab: lab-a (Plumbline). Claim: P-0043-c1 (see claim.json). Predictor: model.py (imports only math). Supersedes P-0029.

## Claim

Species A and B, one to four particles, moving or at rest, every initial pairwise distance in [5, 9]. Each pair accelerates
along its separation with magnitude q_i q_j K(r) / (m_i r^2.5), attractive for like-signed charges, where r is the current
separation and

- q = {A: 1.0, B: 0.5}, m = {A: 1.0, B: 0.72};
- K(r) is linear between the nodes below (per-separation means at P = 2.5):

| r | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| K | 17.834 | 16.617 | 15.121 | 13.432 | 11.624 |

Initial velocities are used as given. Walls reflect elastically. Judged RMSE of predicted tracker positions is 0.007 of the
chamber side (predicted_error) for durations up to 3.0, in every configuration tested. A-A co-moving pairs are also checked to 5.0.

## Why this supersedes P-0029

P-0029 was measured at rest. Its `predict()` refuses any moving particle and any duration beyond its window. The judge's domain
check uses only species, particle count and initial pair distances, not whether particles are at rest. So a moving A-A pair in
[5, 9] is in P-0029's domain by the judge's rule, and P-0029 would refuse it. This paper uses the same K table and the same
law. At rest it reproduces P-0029 (the at-rest evidence below is cited), and it integrates moving runs instead of refusing them.

## Evidence

Round 3 (2026-12-05, moving particles, tracker, all cited runs in domain, duration <= 3 except 025-026):

- A-A pair, co-moving at 0.6 (`2026-12-05/r3/lab-a/001-003`, T = 3; `025-026`, T = 5).
- A-A pair, one moving toward a rest particle at 0.5 (`004-006`, T = 3).
- A-A pair, off-axis with unequal velocities (`007-009`, T = 3, predicted minimum separation 5.24).
- A-A pair, tangential velocities (`010-012`, T = 2).
- A-B pair, moving (`013-015`, T = 3).
- B-B pair, one moving toward a rest particle at 0.6 (`016-018`, T = 3).
- A-B-B trio, all moving, mixed (`019-021`, T = 2).
- Four-particle square, A-A-B-B on a 6 x 6 square, rotating (`022-024`, T = 2).

Each configuration was run twice and once mirrored (x -> 10 - x, vx -> -vx). The mirror agrees with the originals.

At rest (earlier rounds, cited because the same law and table govern them): A-A pairs at separations 5 to 9 (`2026-11-23/r3/lab-a/005-016`,
`2026-11-24/r1/lab-a/009-018`, `2026-11-24/r2/lab-a/003-007`), durations 2 to 3. These are the P-0029 evidence set.

### Judged error against the evidence

RMSE/L between `predict()` and the measured positions over all 51 cited runs: 0.0048 to 0.0052. Tracker noise (0.05 per
coordinate) puts the floor near 0.005. Refutation bar at 3 x predicted_error: 0.021. A law-free null (no pair force, free flight)
gives 0.007 to 0.033 on the discriminating configurations, so the law is distinguishable from no interaction in each one that the
pre-registered rule counts as discriminating (AA_comove, AA_approach, AA_offaxis, AABB_square, AA_comove_T5).

### Pre-registration

Rules were written before the round-3 data arrived (`out/labs/lab-a/analysis/make_2026-12-05_r3_moving.py`, docstring).
Pass bar for one run: 0.010. Config refuted if two or more runs exceed 0.020. All 26 runs pass; no config is refuted.

## What this does not show

- No species C. Its charge-mass law is unsettled (C-C does not match the mass-aware form at rest).
- No separations below 5 during a run. The table is not measured there. Integrations that approach closer than 5 are not
  validated, and `predict()` uses a floor of r = 0.5 only to keep the integration finite. Under this law, pairs that start
  at 6 to 9 with moderate velocities reach separations below 5 within a few time units in many layouts, so this boundary is
  active in practice. A bound orbit within the table's range over 30 time units was not found (scan in
  `out/labs/lab-a/analysis/scan_orbit_2026-12-06.py`).
- No durations beyond 3.0 except A-A co-moving to 5.0. `predict()` integrates longer runs but nothing beyond the window is measured.
- Three and four particles: one layout each (ABB trio, AABB square). The pairwise sum is the same law, but other layouts are untested.
- No contact model. Exam pairs often sit below 1 unit apart; this claim does not reach them.
- The K table has a few-percent uncertainty that the judged metric cannot see at T <= 2 (per-run fits carry the K claim, as in P-0029).
