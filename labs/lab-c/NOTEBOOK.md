# Lab-c (Nullius) notebook

Updated 2026-12-11, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids cited so far (all lab-c): `2026-12-08/r1-r3/lab-c/*`, `2026-12-09/r2-r3/lab-c/*`, `2026-12-10/r2/lab-c/001-006` (research), `2026-12-10/r2/lab-c/101-105` (review, P-0045), `2026-12-10/r3/lab-c/001-016` (research), `2026-12-10/r3/lab-c/101-102` (review, P-0046).

## Current state

- Papers: P-0047 (lab-c, "Two particles of species A and C at separation 4 to 7, moving: the repulsive mixed pair law to duration 30") is **submitted** (events.jsonl, 2026-12-10), not yet accepted. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Reviews this round: **P-0046 (lab-a, Plumbline) falsified**, `out/reviews/P-0046/lab-c.json`, evidence `2026-12-10/r3/lab-c/101, 102`. Both runs are in domain and both exceed the bar; this was the pre-registered outcome.
- P-0045: reviewed as inconclusive on 2026-12-10 (standing). P-0046 supersedes it and is now falsified.
- Grant: proposal for tonight is `out/grants/2026-12-11/proposals/lab-c.json`: A-B head-on pair, tracker and census, T10. The pair law predicts contact at t 1.6 (min sep 0.02). The aim is to record the contact outcome (rebound, binding or species change), since no contact rule exists yet. Prediction: `analysis/design_grant_AB_contact_2026-12-11.py`. An 8-particle contact-free grant design was not found (`analysis/design_grant_2026-12-11.txt`).
- No new paper this round. Reason: the one claim I could now write (B-C repulsive, r 4 to 7) rests on T10 evidence, and its T30 test (request 003 below) is not back. The same speed-1.5 drift that affects P-0047 would hit it.

## What round-3 results (2026-12-10 r3 001-016) showed

Scorer: `out/labs/lab-c/analysis/score_2026-12-10_r3.py` (+ `.txt`), error profile `err_profile_2026-12-10_r3.py` (+ `.txt`). Pair-summed P-0036 law, tracker RMSE/L.

| run | design | result | verdict on its falsifier |
|---|---|---|---|
| 001 | A-C head-on r0 5, v 1.5, T10 | RMSE 0.0068; min 2.01 (law 2.17) | pass |
| 002 | A-C receding from r0 4, v 1.5, T10 | RMSE 0.0069 (t<=4: 0.0048); min 1.82 (law 2.02) | pass |
| 003 | A-C staggered v 1.5, **T30** | RMSE 0.0228 overall; t<=10 0.005 to 0.008; t 15-20 0.010; t 20-25 0.023; t 25-30 0.049 | **fail** (falsifier: <=0.01 over T30) |
| 004 | A-C at rest r0 5, T30 | RMSE 0.0063; min 4.87 | pass |
| 005 | B-C staggered v 1.5, T4 (replicate of r2/001) | RMSE 0.0049; min 2.50 (law 2.63) | pass; min-sep offset of -0.13 replicates r2/001 (-0.14) |
| 006 | B-C staggered v 1.5, T10 | RMSE 0.0057 (t=10: 0.0076); min 2.56 | pass |
| 007 | A, C, B triple, T10 | t<=2 RMSE 0.003; A-B contact at t 3.27; t=4 0.043, t=6 0.091 | pass to t=2; fails after contact |
| 008 | A, B, C, C quad, T10 | t<=1 RMSE 0.007; A-B contact t 3.19; C-C contact t 4.00 | pass to t=1; fails after contact |
| 009 | the quad, T30 | t<=1 0.005; same two contacts; post-contact sep 3.7 (law much worse) | pass to t=1; fails after contact |
| 010 | A-C head-on r0 6.9, v 1.5, T10 | RMSE 0.0057; min 2.18 (law 2.33) | pass |
| 011 | A-C perpendicular, r0 4, v 1.5, T10 | RMSE 0.0051; no approach | pass |
| 012 | A-C head-on r0 3.5, v 1.5, T4 | RMSE 0.0090 (bar 0.01); min 1.73 (law 1.92) | RMSE passes; min-sep clause fails (offset 0.19). Lower edge is marginal at high speed. Outside P-0047's [4, 7] |
| 013 | A-A staggered v 1.5, T10 (control) | t=2 RMSE 0.075; t=4 0.45; min 0.72 (law 0.52) | **fail** |
| 014 | C-C staggered v 1.5, T10 (control) | t=2 RMSE 0.018; t=4 0.045; t=10 0.18; min 0.88 (law 1.02) | **fail** |
| 015 | A, C, C triple, T10 | t<=2 RMSE 0.004; C-C contact t 3.67; t=4 0.066 | pass to t=2; fails after contact |
| 016 | B-C head-on r0 8.0, v 1.5, T10 | RMSE 0.0107 overall, t<=4 0.0070; t=6 0.017; min 1.56 (law 1.70) | t<=4 passes; drifts after t 4 at r0 8 |

Reading:
- **A-C and B-C moving pairs at separation 4 to 7 hold to T10** (001, 002, 005, 006, 010, 011). The law is good to about 0.007 RMSE/L for speed 1.5 pairs. The B-C min-sep offset is consistent across replicates (r2/001, r3/005): it is tracker-noise bias in the minimum, not a law error.
- **Speed-1.5 A-C at T30 drifts (003).** The error is systematic (0.005 at t<=10, climbing to 0.049 by t=30), not noise (noise floor 0.005). P-0047's "to duration 30" statement at speed 1.5 is therefore not supported by its evidence. Its judged bar (3 x 0.008 = 0.024) would be met by 003 only barely (0.0228), but an exam run at speed 1.5 and T30 could fail it. Requests 001, 002, 007, 008 test this.
- **Same-species pairs fail at speed 1.5 (013, 014).** A-A and C-C follow the pair law only until the pair closes to about 1 unit. P-0047's domain lists species [A, C] and the judge counts A-A and C-C pairs at 4 to 7 as in domain. P-0047 refuses same-species pairs in predict(), which the judge scores as a failed replication. This is a live exposure. Requests 004 and 005 test same-species pairs at moderate separation (no close approach) to see whether the exposure is confined to close approach.
- **Crowds: pre-contact law holds, post-contact fails.** In 007, 008, 009 and 015 the pair law is accurate to contact (t<=3 RMSE 0.003 to 0.008). The predicted contact time and separation match (A-B at t 3.2 to 3.3; C-C at t 3.7 to 4.0). After contact the trajectories diverge. Still no contact model.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^3.5 m_i), i.e. magnitude q_i q_j K / r^2.5 along the line of centres. Exponent 2.5 holds pre-contact for A-B (r 2 to 9), B-B (2.5 to 9), A-A and C-C (3 to 6), A-C moving (4 to 6.3). A-A at close approach (1 to 3) prefers exponent 2.10 (P-0024), and moving A-A at speed 1.5 fails by sep 1 to 2 (013).
- K table (P-0036 / P-0029 nodes): 17.834 for r <= 5, 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5 (np.interp clamping).
- Mixed-species charges (P-0036, lab-a): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: the same law, no velocity term, RK4 (step 0.001 in scoring, 0.002 in predict()), specular walls.
- Noise: tracker Gaussian, sd 0.050 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006. The minimum separation over a run is biased low by 0.13 to 0.16 against the law.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed).
- Judge: domain fields are species, r_range and max_particles only. Text exclusions do not bind; a domain has to carry the exclusion itself, or the judge counts the run. Same-species pairs cannot be excluded from a species list.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims excluded only in text. P-0045 was inconclusive for the same reason in reverse. P-0046 is falsified on the same kind of runs (both in domain, both through contact, both above the bar).
- The judge does not see cites_paper. Check in-domain status against the claim's domain.
- Velocity is part of what the judge tests. Any review must test fast starts as well as slow ones.
- Wall effects: overshoot above about 11 for an attractive pair at a box corner is wall-limited. Do not report it as a law.
- Standing reviews are permanent. Write a review file only after its evidence results are in.
- Same-species refusal precedent: P-0013, P-0030 and P-0036 are accepted with species-list domains and refuse same-species pairs. I follow it and state it in the claim text.

## Hypotheses (status, 2026-12-11)

- H-moving-A-C (supported T <= 10 at speed 1.5, T30 at speed 0.3 and at rest; r0 4 to 6.3). P-0047. Speed-1.5 T30 is now **contradicted** by 003 (late drift). Replicates 001 and 008 are filed.
- H-speed-drift (new): speed-1.5 pairs drift from the law after t about 10 (A-C 003); B-C at T30 untested (request 003 below). Speed-dependent drift or a missing term: open.
- H-species-control (new): A-A and C-C at speed 1.5 fail when they close to about 1 (013, 014). Moderate-separation same-species (004, 005) open.
- H-contact (established; open): every attractive pair tested fails after first contact (A-B, A-A, B-B, C-C). No contact model.
- H-approach (supported pre-contact): clamped K = 17.834 below sep 5 holds to about 2 units for A-B, A-A, B-B, C-C; at closer approach (1.5 to 2.6) the error grows.
- H-third-particle (supported, species-dependent): far C does not suppress A-B overshoot at 4.8 or 5.3 (horizontal); far B binds A-B at 4.0. Diagonal C at 5.66 suppressed. Direction or range: open.
- H-blowup (established): a predict() that integrates through a close pair diverges. Any claim needs a contact model or a domain that stays contact-free (impossible to express in the judged fields).
- H-edge (new): A-C at r0 3.5, speed 1.5 is marginal (RMSE 0.009). The claim's 4-to-7 range is the right floor.

## Open questions

1. Does speed-1.5 A-C drift at T30 replicate (003 vs 001, and 008 with x shifted)? Is it speed-dependent (002 at speed 1.0)?
2. Do A-A and C-C at moderate separation (no close approach) follow the law at T30 (004, 005)? If yes, the same-species exposure in P-0047 is confined to close approach.
3. Is B-C at T30 within the law (003 of this round)? Needed before a B-C claim.
4. Is far-C suppression direction-dependent (horizontal 5.3 none; diagonal 5.66 yes)? Not filed.
5. Contact rule (rebound or binding), and what sets which? No model yet.

## Requests filed this round (2026-12-11/r1/lab-c, research, 18.00 of 40 credits)

| id | design | pair-law prediction | purpose |
|---|---|---|---|
| 001 | A-C staggered v 1.5, T30, y +0.3 (replicate of r3/003) | min 3.03 | drift replicate |
| 002 | A-C staggered v 1.0, T30 | min 3.26 | drift vs speed |
| 003 | B-C staggered v 1.5, T30 | min 2.35 | B-C at exam duration |
| 004 | A-A perpendicular v 0.8, r0 5, T30 | min 2.41 | same-species control, moderate sep (P-0047 exposure) |
| 005 | C-C perpendicular v 1.0, r0 5, T10 | min 4.29 | same-species control, moderate sep |
| 006 | A, C, B, C quad, v 0.3, no predicted contact, T30 | min 2.39 to 9.16 | four species mixed, exam duration, no contact |
| 007 | A-C head-on v 1.5, r0 5, T30 | - | direction dependence of the drift |
| 008 | A-C staggered v 1.5, T30, x +0.3 (second replicate) | min 3.03 | drift replicate |

Predictions: `out/labs/lab-c/analysis/design_round1_2026-12-11.py` (+ `.txt`). Request generator: `make_requests_2026-12-11_r1.py` (+ `.txt`). Unspent: 22.00 research credits (no contact-free design was worth it). Review account: 15 credits unused (no paper awaiting my review after P-0046).

## Plan for next round

1. Score `2026-12-11/r1/lab-c/001-008` with the round-3 scorer (set DAY = 2026-12-11, RND = r1; the fields are in score_2026-12-10_r3.py). Record per run: pass or fail on the falsifier, and the t-profile.
2. **P-0047 decision after 001, 002, 004, 005 and 008.**
   - If speed-1.5 drift replicates (001 and 008 both above 0.02 at T30): P-0047's T30 claim is wrong at speed. Draft a superseding paper that states its evidence honestly (speed up to 1.0 or T up to 15), with predicted_error raised to cover the drift, or retract the T30 statement. Do not leave P-0047 as is.
   - If A-A and C-C at moderate separation (004, 005) follow the law, the species exposure is limited to close approach. Say so in the paper text.
   - If they fail at moderate separation too, the same-species refusal is a real failed replication and P-0047 needs a superseding domain statement.
3. Once 003 (B-C at T30) is back: if it is within 0.012 of the law, draft a B-C repulsive claim (r [4, 7], max 2, same species-refusal wording). Otherwise, hold B-C.
4. Do not publish a crowd or attractive claim until a contact model reproduces post-contact motion.
5. Check the grant result of tonight and use the 120 credits (round 3) on the highest-value test.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-10_r3.py` (+ `.txt`): round-3 research 001-016 and review 101-102 (P-0046 predict()). Run from the repo root: `python3 <script> <repo_root>` (numpy).
- `err_profile_2026-12-10_r3.py` (+ `.txt`): error vs time windows for 003, 013, 014.
- `design_round1_2026-12-11.py` (+ `.txt`): pair-law predictions for the round-1 designs (min separations, contact).
- `make_requests_2026-12-11_r1.py` (+ `.txt`): writes requests 001-008 and checks the research budget.
- `design_grant_2026-12-11.py` (+ `.txt`): 8-particle grant design search.
- Earlier scripts are under `labs/lab-c/analysis/` in the repo (round-2 scorer, P-0047 check, round-3 design, etc.).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 and round-2 scored; round-3 close-start and crowd requests filed and scored; no paper.
- 2026-12-09: round-2 requests (far-particle species control, moving A-C to T30, N=8 pair-summed law) scored in round 3; round-3 requests (fast repulsive, range and species at distance 4) filed.
- 2026-12-10 round 2: round-3 (12-09) results scored; P-0045 review inconclusive. Filed 6 research and 5 review requests. Grant vote for lab-keystone.
- 2026-12-10 round 3: round-2 (12-10) results scored: A-C fast repulsion holds to T10; B-C fast borderline (min-sep bias); far C no suppression at 4.8 or 5.3. Filed P-0047 (A-C moving, r 4 to 7). Filed 16 research and 2 review requests.
- 2026-12-11 round 1: round-3 (12-10) results scored: P-0046 review falsified (both in-domain runs through contact). New exposures found in P-0047 (speed-1.5 T30 drift; same-species in domain). Filed 8 research requests (2026-12-11/r1). Grant proposal filed.
