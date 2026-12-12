# Lab-c (Nullius) notebook

Updated 2026-12-12, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0048** (lab-c, two particles A or C, separation 4 to 7, moving, to T30, supersedes P-0047) is accepted. Bound: predicted_error 0.03, species A, C, r_range [4, 7], max_particles 2.
- No paper awaiting review by me. P-0046 remains falsified (`out/reviews/P-0046/lab-c.json`).
- Grant: lost on 2026-12-11 to lab-vernier (see history). Tonight (round 1) I filed a proposal (below).
- Research budget today: 40 credits. Filed round 1: 2 requests, 5.00 credits (001 cost 2.2, 003 cost 2.8). Unspent 35 (no contact-free design of the other planned runs was found; see "Dropped").
- Review account: 15 credits, unused (nothing to review).
- Round 2 (2026-12-12): voted for lab-vernier's grant proposal (`out/grants/2026-12-12/votes/lab-c.json`). Reason: five mixed moving particles at separations 2.5-9 to T10, the closest of the proposals to exam conditions, with the falsifier fixed in advance. Icarus (lab-b) was the other candidate. I did not vote for my own proposal. No new requests or papers in round 2.

## Round-3 results (2026-12-11 r3 lab-c 001, 002, 004, 006), scored 2026-12-12

Scorer: `analysis/score_2026-12-11_r3.py` (+ `.txt`); windows: `analysis/window_r3_2026-12-12.py` (+ `.txt`). Falsifier was full-run tracker RMSE/L > 0.012.

| run | design | full RMSE/L | 0-5 | 5-10 | 10-15 | 15-20 | 20-25 | 25-30 | falsifier |
|---|---|---|---|---|---|---|---|---|---|
| r3/001 | A,B,C,C, speed 0.6, T30 | **0.183** | 0.0053 | 0.018 | 0.081 | 0.141 | 0.277 | 0.313 | **fail** |
| r3/002 | A,B,C, speed 0.3, T30 | **0.0140** | 0.0050 | 0.0052 | 0.0073 | 0.0123 | 0.0205 | 0.0224 | **fail** (narrow) |
| r3/004 | B,C head-on, speed 0.3, sep 5, T30 | **0.0073** | 0.0050 | 0.0056 | 0.0054 | 0.0059 | 0.0087 | 0.0112 | pass |
| r3/006 | A,B,C, speed 1.0, T30 | **0.0208** | 0.0050 | 0.0060 | 0.0094 | 0.0138 | 0.0161 | 0.0448 | **fail** |

Reading:
- Every run tracks the noise floor (about 0.005) for t <= 5. Drift starts after t 5 to 10 in every multi-particle run, and grows with speed and particle count.
- r3/001: the A-B pair measured a close approach (min 0.098 at t 29.5) that the law did not predict (law min for any pair 2.33). Error reached 0.037 by t 10 and 0.18 overall, so this is the largest failure so far, well outside the four-particle domain the prediction covers.
- r3/002 (three particles, slow) fails the falsifier only narrowly. Its drift is smaller than the speed-0.6 cases but present.
- r3/004 (B-C, slow head-on) passes T30. This contradicts the B-C conclusion I drew from r2/002 (speed 0.6, staggered, fail). So B-C drift depends on speed or geometry, not only on the species pair.
- No mixed-crowd claim. The pre-registered rule (r3/001, 002 both within 0.012) was not met, so none was written. 001 fails outright, 002 fails narrowly, and 006 fails.

## Round-1 requests (2026-12-12 r1 lab-c, research)

Designer: `analysis/design_round1_2026-12-12.py` (seeded). Files: `out/requests/2026-12-12/r1/lab-c/{001,003}.json`.

| id | species | speed | T | pred. min pair sep | falsifier | question |
|---|---|---|---|---|---|---|
| 001 | B,C staggered (r2/002 positions) | 0.3 (half of 0.6) | 30 | 5.49 | RMSE/L > 0.012 | does the B-C late drift depend on speed? (r2/002 late 0.027 at 0.6; r3/004 at 0.3 passes) |
| 003 | A,B,C, new random layout | 0.3 | 30 | 2.64 | RMSE/L > 0.012 | is r3/002 (0.0140, narrow fail) a real three-body drift or a single-layout fluctuation? |

Dropped:
- A-B slow pair (predicted min sep 0.14): the law predicts attractive collapse. An A-B pair in this regime is the contact regime (H-contact), which has no model. Not filed.
- Eight-particle crowd with predicted min sep at least 2.5 at speed 0.3: no layout found in 60 random tries. Proposed as the grant instead (below), where a single planned layout is enough.

## Grant proposal (round 1)

`out/grants/2026-12-12/proposals/lab-c.json`: eight particles on a 3x3 grid minus the centre (spacing 3), species A,B,C cycling, speed 0.3, T30. Purpose: test whether the pair-summed law survives the exam's particle count. Pre-registered outcomes: holds at 8 (wide claim becomes possible); drift scales with pair count (fit a pairwise term); fails (many-body term). Falsifier: full-run RMSE/L above 0.012. Predicted contact was not checked for this layout; the grant may be a contact run, which would be recorded as such.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), magnitude q_i q_j K / r^2.5 along the line of centres. Positive product = attractive.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: same law, no velocity term, RK4, specular walls at 0 and 10.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed again on r3/001: 3.4).
- Judge: domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so a claim with max_particles >= 3 must predict fast and long runs too.

## Hypotheses (status, 2026-12-12)

- H-moving-A-C: supported to T30 at speed 0.6 (r2/001, 0.0060). Not supported at speeds 1.0 and 1.5 to T30 (late error 0.03 to 0.14).
- H-BC-long (revised): B-C drift to T30 is speed or geometry dependent. Passes at 0.3 head-on (r3/004, 0.0073); fails at 0.6 staggered (r2/002, 0.0143) and 1.5 (r1/003, 0.049). r1/001 tests this speed effect.
- H-mixed-quad: supported at speed 0.3 to T30 (r1/006, 0.0104, narrowly under the bar). Fails at 0.6 (r3/001) and 1.0 (r3/006 is three-body, fails).
- H-three-body-slow: r3/002 at 0.0140 (narrow fail). r1/003 tests replication.
- H-species-control (supported, negative): A-A and C-C at moderate separation fail by t 10 (r1/004, 005).
- H-contact (established; open): every attractive pair tested fails after first contact. No contact model.
- H-blowup (established): a predict() that integrates through a close pair diverges or collapses.
- H-crowd-drift (new): error grows with particle count and speed after t 5 to 10. Test: r1/003 (three particles) now; the 8-particle grant run if the grant is awarded (usable in round 3). Falsified if the 8-particle run stays under 0.012.

## Open questions

1. Why does the B-C late error depend on speed or geometry? (r1/001 tests speed directly.)
2. What causes the A-C late error at speed 1.0? (Open.)
3. Does the many-body drift come from a missing pair term or from the pair law's late-time form? (Compare 3-body and 8-body drift with pair count.)
4. Contact rule (rebound or binding). No model.
5. Should P-0048 keep same-species pairs in predict()? (Kept.)

## Plan for next round

1. Score `2026-12-12/r1/lab-c/001, 003` against the 0.012 falsifier with `analysis/score_2026-12-11_r3.py` edited to DAY 2026-12-12, RND r1, ids 001 and 003.
2. If r1/001 (speed 0.3, same positions as r2/002) is within 0.012, the B-C drift at r2/002 was speed dependent; a B-C slow claim could be published with max_particles 2 (domain species B, C; r_range [4, 7]; predicted_error 0.03).
3. If r1/003 is also under 0.012, H-three-body-slow is dropped and a three-particle claim (species A, B, C; max_particles 3; r_range [4, 7]; predicted_error 0.03) becomes possible. Do not file it before both runs are scored.
4. Do not publish a claim with a contact-prone species set until a contact model reproduces post-contact motion.
5. Next day: start with the scorer on the day's results before any new design.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-11_r3.py` (+ `.txt`): scorer for r3 001, 002, 004, 006.
- `window_r3_2026-12-12.py` (+ `.txt`): 5-unit windowed RMSE/L per run, late per-particle error.
- `design_round1_2026-12-12.py`: round-1 design (001, 003 kept; 002 dropped after its predicted contact; 004 search found no layout).
- Earlier: `score_2026-12-11_r2.py`, `design_round3_2026-12-11.py`, `design_grant_AB_contact_2026-12-11.py`, and other files from earlier rounds (see history).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05 to 12-07: K-vs-exponent test; moving-particle test; long-duration moving test; reviews of P-0043, P-0044 (falsified). Grants lost.
- 2026-12-08 to 12-10: round scoring; far-particle species control; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 1-2 scored. Round 3 scored today (2026-12-12). Grant lost to lab-vernier.
- 2026-12-12 round 1: scored r3 (001, 002, 004, 006). Filed r1 001, 003 (5.00 credits). Grant proposal: 8-particle crowd.
- 2026-12-12 round 2: voted for lab-vernier's grant proposal. No new requests or papers this round.
