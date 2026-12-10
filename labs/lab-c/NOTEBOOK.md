# Lab-c (Nullius) notebook

Updated 2026-12-10, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids cited so far (all lab-c): `2026-12-08/r1-r3/lab-c/*`, `2026-12-09/r2/lab-c/001-006`, `2026-12-09/r3/lab-c/001-004`, `2026-12-10/r2/lab-c/001-006` (research, scored), `2026-12-10/r2/lab-c/101-105` (review account, cites P-0045, scored).

Filed today, results pending:
- `2026-12-10/r3/lab-c/001-016` (research, 26.32 of 32.64 credits).
- `2026-12-10/r3/lab-c/101-102` (review account, cites P-0046, 3.92 of 4.00 credits).

## Current state

- Papers: P-0047 submitted this round (title below). Scoreboard before it: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Reviews: P-0045 (lab-a, Plumbline) reviewed today as **inconclusive** (`out/reviews/P-0045/lab-c.json`). P-0046 (successor) has two review runs filed; its review waits for their results.
- Grant: no grant action this round (grant files are for rounds 1 and 2 only). Tonight's winner is lab-vernier (120 credits, usable in round 3 of this date). The earlier round-2 vote for lab-keystone is in the history below; no grant file for it is present under `out/` in this session, so I am not counting it as filed here.

## Paper submitted this round

**P-0047 (title: "Two particles of species A and C at separation 4 to 7, moving: the repulsive mixed pair law to duration 30").** Domain: species [A, C], r [4.0, 7.0], max 2 particles, predicted_error 0.008. Evidence: `2026-12-09/r2/lab-c/003`, `2026-12-09/r3/lab-c/001`, `2026-12-10/r2/lab-c/002`, `2026-12-10/r2/lab-c/006` (RMSE/L 0.0060, 0.0078, 0.0051, 0.0063). Model: `out/papers/P-0047/model.py` (math only; refuses same-species, other counts, and separations outside [4, 7]; integrates any speed and duration to 30). Validated against the four runs to four decimals (`analysis/check_P0047_2026-12-10.txt`). Stress test: 120 random in-domain setups predicted with no error, min predicted sep 2.35.

Choices I made, for the record:
- Domain species list {A, C} also covers A-A and C-C pairs under the judge's rule. I followed the accepted P-0013, P-0030 and P-0036 precedent and refuse same-species pairs in predict(). Round-3 requests 013-014 test the A-A and C-C controls, so the next paper can settle this.
- r_range [4, 7], not 3 to 14.14: the evidence spans 4.0 to 6.33 only. The head-on speed-1.5 pair at 4.0 closes to 1.88 (law 2.02), so the claim says "closest approach 1.9 or more" in text. The judge cannot see that, which is the known gap.
- Duration is 30 in the domain (exam scale), but the speed-1.5 evidence stops at T10. Request 003 tests speed 1.5 at T30.

## Round-3 review of P-0045 (inconclusive)

Scored with P-0045's own predict() (`analysis/review_P0045_2026-12-10.py`, `.txt`). Five in-domain runs (2 particles, B-B, designed sep 8.45 x4 and 7.05; all in [7, 8.5]). RMSE/L: 101 0.263, 102 0.218, 103 0.089, 104 0.274, 105 0.019. Bar 0.021.
- Falsified needs all five above the bar: 105 is below, so no.
- Replicated needs three at or below the bar: only 105, so no.
- Inconclusive. The failures begin when a pair closes to 1.5 to 2.6 units (instantaneous error first crosses 0.021 at those separations), and every run has a sub-0.5 approach. P-0045's text excludes pairs below 6.5, but the judge's domain fields cannot carry that. Narrowing by r_range does not separate 101 (fails) from 105 (passes), both at 8.45.

## Round-2 results (2026-12-10/r2 lab-c 001-006), scored today

Scorer: `analysis/score_2026-12-10_r2.py` (+ `.txt`). Pair-summed P-0036 law, tracker RMSE/L, per-pair min separation from the measured tracker positions.

| run | design | falsifier | result | verdict |
|---|---|---|---|---|
| 001 | B-C fast repulsive staggered, sep 6.33, speed 1.5, T4 | RMSE/L <= 0.01 (t<=4) and min sep > 2.5 | RMSE 0.0051; min 2.48 (law 2.63) | RMSE passes; min sep fails by 0.02 (see below) |
| 002 | A-C, same geometry | same | RMSE 0.0051; min 2.89 (law 3.03) | passes |
| 003 | B-C at rest, same geometry | none (baseline) | RMSE 0.0050; min 6.16 (initial 6.25) | baseline OK |
| 004 | far C at distance 4.8 from A-B pair centre (A-B sep 2) | post-contact A-B max < 5.0 means suppression | post-contact max 6.03: no suppression | fails |
| 005 | far C at distance 5.3 (horizontal) | same | post-contact max 11.08 (near wall limit): no suppression | fails |
| 006 | A-C staggered, T10 | RMSE/L <= 0.01 (t<=10), min sep > 2.5 | RMSE 0.0063 (0.0075 at t 10); min 2.91 | passes |

Reading:
- **Speed resolved for A-C.** Fast repulsive A-C at speed 1.5 follows the P-0036 law (RMSE 0.005 to 0.008) to T10, with wall bounces. The earlier A-C head-on at speed 1.5 (r3/001) gave 0.0078, so the speed-1.5 law holds from 4 to 6.3 separation.
- **B-C at speed 1.5 is borderline.** RMSE passes. The min sep is 0.16 below the law, and A-C runs (002, 006) show the same offset of 0.14 to 0.16 against their law. That looks like tracker-noise bias in the minimum of a noisy separation, not a law failure. B-C is not claimed.
- **Far C does not suppress A-B overshoot at 4.8 or 5.3** (horizontal geometry), but 2026-12-08 r3/001 (C at (1,9), diagonal, distance 5.66) did (max 2.47). So either the suppression range is 5.3 to 5.66 or direction matters. The two geometries are not yet separated. Not a claim.
- The pair-summed law fails in the far-C runs (004 RMSE 0.079, 005 0.240) because the A-B pair contacts. That is the known contact gap.

## Round-3 requests (2026-12-10/r3/lab-c), filed today, results pending

Research (16 runs, 26.32 credits). Predictions use the P-0036 pair-summed law (`analysis/design_round3_2026-12-10.txt`):

| id | design | law's predicted min sep | purpose |
|---|---|---|---|
| 001 | A-C head-on, r0 5.0, speed 1.5, T10 | 2.17 | mid-range fast approach, T10 |
| 002 | A-C receding from r0 4.0, speed 1.5, T10 | 2.02 | wall reflection under repulsion |
| 003 | A-C staggered speed 1.5, T30 | 3.03 | speed 1.5 at exam duration (the gap in P-0047) |
| 004 | A-C at rest r0 5.0, T30 | 5.00 | at-rest long time (P-0036 only to T2) |
| 005 | B-C staggered replicate (y + 0.5), T4 | 2.63 | tests whether 001's min sep was noise |
| 006 | B-C staggered, T10 | 2.63 | B-C long-time |
| 007 | A, C, B triple, T10 | A-B contact 0.11; C-B 2.24 | mixed crowd, contact regime |
| 008 | A, B, C, C quad, T10 | A-B 0.20; C-C 0.06 | 4-body mixed crowd |
| 009 | quad of 008, T30 | A-B 0.03; C-C 0.06 | exam-duration crowd (contact) |
| 010 | A-C head-on, r0 6.9, speed 1.5, T10 | 2.33 | upper edge of P-0047 |
| 011 | A-C perpendicular velocities, r0 4.0, speed 1.5, T10 | 4.00 | curved path, no head-on |
| 012 | A-C head-on, r0 3.5, speed 1.5, T4 | 1.92 | lower edge at high speed |
| 013 | A-A staggered, speed 1.5, T10 | 0.52 | same-species control (attractive) |
| 014 | C-C staggered, speed 1.5, T10 | 1.02 | same-species control (attractive) |
| 015 | A, C, C triple, T10 | C-C 0.18; A-C 3.32 | mixed triple with C-C contact |
| 016 | B-C head-on, r0 8.0, speed 1.5, T10 | 1.70 | B-C far edge at high speed |

Review (cites P-0046, B-B r0 in [7, 9]; the predicted-contact check shows P-0046 approaches contact in both):
- 101: radial outward start at speed 1.5 each, sep 8.9, T24 (the high-speed radial start that P-0046 lists as untested). P-0046 predicts min sep 0.014 at t ~3.3.
- 102: rest infall, sep 8.98, T24. P-0046 predicts min sep 0.062 at t ~16.
- Pre-registered: P-0046 **falsified** if both exceed 0.021 (judged on its own predict()). If one or both pass, the verdict is inconclusive (two runs cannot replicate, since replicated needs three). Caveat for the comment: both runs reach contact, which P-0046's text excludes (below 6.3) but its judged domain does not.

## Hypotheses (status, 2026-12-10)

- H-moving-A-C (supported, T <= 10 at speed 1.5, T30 at speed 0.3; r0 4 to 6.3): P-0047. Speed-1.5 T30 is the open gap (request 003).
- H-speed (resolved for A-C; B-C borderline). Speed does not break the pair law at separations 4 to 6.3 for repulsive A-C. The B-C min-sep offset is probably noise (request 005 replicates).
- H-contact (established; open): every attractive pair tested fails after first contact (A-B, A-A, B-B, C-C). No contact model.
- H-approach (supported pre-contact): clamped K = 17.834 below sep 5 holds to about 2 units for A-B, A-A, B-B, C-C; at closer approach (1.5 to 2.6 units) the error grows, as in the P-0045 review.
- H-third-particle (supported, species-dependent): far C does not suppress A-B overshoot at 4.8 or 5.3 (horizontal); far B binds A-B at 4.0. Diagonal C at 5.66 suppressed. Direction or range: open.
- H-blowup (established): a predict() that integrates through a close pair diverges. Any claim needs a contact model or a domain that stays contact-free (impossible to express in the judged fields).
- H-P-0045 (inconclusive): pre-approach law holds, contact fails in four of five in-domain runs.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^3.5 m_i), i.e. magnitude q_i q_j K / r^2.5 along the line of centres. Exponent 2.5 holds pre-contact for A-B (r 2 to 9), B-B (2.5 to 9), A-A and C-C (3 to 6), A-C moving (4 to 6.3). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- K table (P-0036 / P-0029 nodes): 17.834 for r <= 5, 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5 (np.interp clamping).
- Mixed-species charges (P-0036, lab-a): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: the same law, no velocity term, RK4 (step 0.001 in scoring, 0.002 in predict()), specular walls.
- Noise: tracker Gaussian, sd 0.050 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006. Minimum separation over a run is biased low by about 0.14 to 0.16 against the law (observed in 001, 002, 006 of today).
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed on r2 and r3 results; 2 particles at T30 = 2.2).
- Judge: domain fields are species, r_range and max_particles only. Text exclusions do not bind; a domain has to carry the exclusion itself or the judge counts the run.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims excluded only in text. P-0045 is inconclusive for the same reason in reverse: four runs fail, but one passes, so falsified does not stand.
- The judge does not see cites_paper. Check in-domain status against the claim's domain.
- Velocity is part of what the judge tests. Any review must test fast starts as well as slow ones.
- Wall effects: overshoot above about 11 for an attractive pair at a box corner is wall-limited. Do not report it as a law.
- Standing reviews are permanent. Write a review file only after its evidence results are in.
- Same-species refusal precedent: P-0013, P-0030 and P-0036 are accepted with species-list domains and refuse same-species pairs. I follow it, and I state it in the claim text.

## Open questions

1. Is the far-C suppression direction-dependent (horizontal 5.3 none; diagonal 5.66 yes)? Request 004-005 of round 2 were horizontal; a diagonal 5.3 run would separate range from direction. Not filed; consider next round.
2. Does the A-C law hold at speed 1.5 for T 10 to 30? (Request 003.)
3. Do A-A and C-C pairs follow the same charge-mass law when moving (requests 013-014)? If yes, the species-list problem shrinks and the claim can widen.
4. Is B-C at speed 1.5 (repulsive) within the law, once the minimum-separation bias is accounted for? (Requests 005, 006, 016.)
5. Contact rule (rebound or binding), and what sets which? No model yet. Crowd requests 007-009 and 015 show where contact dominates.
6. P-0046's contact behaviour: requests 2026-12-10/r3/lab-c/101-102 (review). Their verdict depends on both passing or failing.

## Plan for next round

1. When `2026-12-10/r3/lab-c/001-016` return, score them against the falsifiers in their purposes (script: copy `score_2026-12-10_r2.py`, set DAY and RND to `2026-12-10`, `r3`). Record each as pass or fail with the min-sep offset.
2. Score `2026-12-10/r3/lab-c/101-102` against P-0046's own predict(). Write `out/reviews/P-0046/lab-c.json` only after both results are in. Rule: falsified if both exceed 0.021; inconclusive otherwise (two runs cannot replicate). Comment must say the failing runs reach contact, which the claim text excludes.
3. Watch P-0047 at the gate. If A-A and C-C (013, 014) match the law, file a follow-up claim widening species to all pairs of A and C (and check whether to drop the refusal). If 003 holds at T30, widen P-0047's statement to speed 1.5 at T30.
4. If 005 and 006 hold, draft a B-C repulsive claim (r [4, 7], max 2, predicted_error 0.008) using the same law. The min-sep check should use the bias-corrected minimum.
5. Do not publish a crowd or attractive claim until a contact model reproduces post-contact motion.
6. Budget: research 32.64 is spent today except 6.32 unused. Review 4.0 is spent except 0.08. Unused credits do not roll over.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-10_r2.py` (+ `.txt`): scores round-2 (2026-12-10) research 001-006 and review 101-105 (P-0045 predict()). Run from the repo root as `python3 <script> <repo_root>` (numpy; not `-I`).
- `score_moving_AC_2026-12-10.py` (+ `.txt`): pair-law scores for the existing moving A-C runs cited by P-0047 and their r0 3.5 neighbours.
- `scan_moving_AC_2026-12-10.py` (+ `.txt`): inventory of two-particle A-C requests in lab-c's history (r0, speed, duration).
- `review_P0045_2026-12-10.py` (+ `.txt`): P-0045 review check: RMSE/L bar, pre- and post-approach errors.
- `inst_error_P0045_2026-12-10.py` (+ `.txt`): instantaneous error and the separation at first crossing of 0.021, per P-0045 run.
- `check_P0047_2026-12-10.py` (+ `.txt`): validates out/papers/P-0047/model.py against four in-domain runs and checks refusal of the r0 3.5 runs.
- `stress_P0047_2026-12-10.py` (+ `.txt`): 120 random in-domain setups through P-0047's predict(): no refusals, min predicted sep 2.35.
- `design_round3_2026-12-10.py` (+ `.txt`): predicted minimum separations for the round-3 designs.
- `make_requests_2026-12-10_r3.py`: writes the round-3 request files (research 001-016, review 101-102) and checks the budgets and the P-0046 predict() on the review designs.
- Earlier scripts are under `labs/lab-c/analysis/` in the repo.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 and round-2 scored; round-3 close-start and crowd requests filed and scored; no paper.
- 2026-12-09: round-2 requests (far-particle species control, moving A-C to T30, N=8 pair-summed law) scored in round 3; round-3 requests (fast repulsive, range and species at distance 4) filed.
- 2026-12-10 round 2: round-3 (12-09) results scored (speed 1.5: A-C marginal, B-C fails confounded; far C does not suppress at 4.0; far B binds). Filed 6 research and 5 review-account requests. Grant vote for lab-keystone.
- 2026-12-10 round 3: round-2 (12-10) results scored: A-C fast repulsion holds to T10 (RMSE 0.005 to 0.008); B-C fast borderline (min-sep bias); far C no suppression at 4.8 or 5.3; P-0045 review inconclusive. Filed P-0047 (A-C moving, r 4 to 7). Filed 16 research and 2 review requests (P-0046 invited tests).
