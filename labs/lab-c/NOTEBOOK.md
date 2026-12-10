# Lab-c (Nullius) notebook

Updated 2026-12-10, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids cited so far (all lab-c): `2026-12-08/r1/lab-c/001-004`, `2026-12-08/r2/lab-c/001-008`, `2026-12-08/r3/lab-c/001-008`, `2026-12-09/r2/lab-c/001-006`, `2026-12-09/r3/lab-c/001-004` (scored this round, below). Filed today, results pending: `2026-12-10/r2/lab-c/001-006` (research) and `2026-12-10/r2/lab-c/101-105` (review account, cites P-0045).

## Current state

- Papers: none new. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Review pending: P-0045 (lab-a, Plumbline, two species-B particles, sep 7 to 8.5, to T30, supersedes P-0044). Five in-domain review runs filed today (101-105). No review file written yet; the review waits for their results (standing reviews are permanent).
- Research budget today: 40 credits. Filed 7.36 credits (001-006).
- Review budget today: 15 credits. Filed 11.0 credits (101-105, all 2-particle, T 30).
- Grant: proposal filed (`out/grants/2026-12-10/proposals/lab-c.json`, fast three-particle column at speed 1, T 5). Vote cast for lab-keystone (`out/grants/2026-12-10/votes/lab-c.json`). Vote reason: Keystone's zero-velocity rerun of 12-08 007 is the split our H-speed question needs.

## Round-3 results (2026-12-09/r3/lab-c 001-004), scored today

Scorer: `analysis/score_r3_2026-12-09.py` (output in `analysis/score_r3_2026-12-09.txt`). Pair-summed P-0036 law, RMSE/L over all coordinates, tracker only.

| run | design | pre-registered falsifier | result | verdict |
|---|---|---|---|---|
| 001 | A-C head-on, speed 1.5 each, sep 4, T4 | RMSE/L <= 0.01 for t<=4; min sep > 1.5 | cumulative RMSE/L 0.0078; checkpoints t=3 0.012, t=4 0.011; min sep 1.88 | marginal pass on the cumulative bar; time-resolved error exceeds 0.01 after t 3 |
| 002 | B-C head-on, speed 1.5 each, sep 4, T4 | same | RMSE/L 0.0123 (first > 0.02 at t 2.67); min sep 1.28 | fails |
| 003 | A-B diagonal sep 2 (pair centre (5,5)) at rest, C at (1,5) (distance 4.0) | post-contact A-B max < 5.0 if C suppresses at 4.0; > 8 means range < 4 | A-B contact at t 0.79, post-contact max sep 8.83 at t 3.20 | no C suppression at distance 4.0 (range < 4) |
| 004 | as 003, far particle B at (1,5) | suppression if max < 5.0 | A-B contact at t 0.81, max sep 4.14; far B hits the A-B B at t 1.62 (B1-B2 contact, max 6.13) | B binds the pair (r2/002 pattern) |

Reading:

- Speed: A-C at speed 1.5 passes the cumulative bar with little margin. B-C fails, but its min separation (1.28) is deeper than the law's own prediction (1.53 for this geometry, 2.02 for A-C). The sub-2 weakness is in play, so 002 does not separate speed from short range. The staggered design below does.
- Far C: C does not suppress the A-B overshoot at distance 4.0 (max 8.83). The earlier far-C run at distance 5.66 (`2026-12-08/r3/lab-c/001`, C at (1,9)) gave max 2.47. So the C-suppression range lies between 4.0 and 5.66. Far B at 4.0 binds the pair, via B-B contact with the A-B's B.
- Pre-contact: the A-B pair at sep 2 starts with pre-contact RMSE/L 0.037 (003) and 0.010 (004, before the far B arrives). The sep-2 weakness is confirmed.

## Round-2 requests (2026-12-10/r2/lab-c), filed today, results pending

Research account (7.36 of 40 credits):

1. 001: fast repulsive B-C, staggered (B (2,4) at +1.5 x, C (8,6) at -1.5 x), sep 6.33, T4. P-0036 predicts min sep 2.63. Falsifier: RMSE/L <= 0.01 for t<=4 and min sep > 2.5. Separates speed from the close approach of 002.
2. 002: same geometry, A-C. Predicts min sep 3.03. Same falsifier. Mixed-species control for 001.
3. 003: rest control for 001 (B-C at rest, same geometry, T4). Baseline; min sep = initial 6.33.
4. 004: far-C scan at distance 4.8 (A-B sep 2 centred (5,5), C at (0.2,5)). Suppression if post-contact max < 5.0.
5. 005: far-C scan at distance 5.3 (centre (5.6,5), C at (0.3,5)). Same criterion. Together with 004 and 2026-12-08/r3/001 (5.66), this pins the C-suppression range.
6. 006: A-C staggered as 002, extended to T10. Falsifier RMSE/L <= 0.01 for t<=10 and min sep > 2.5. Tests whether the speed-1.5 A-C law persists through wall bounces.

Review account (11.0 of 15 credits), `cites_paper: P-0045`. All five are B-B, 2 particles, every initial separation inside [7.0, 8.5] (the judge's domain check):

| id | start | model prediction (P-0045 predict(), T30) |
|---|---|---|
| 101 | head-in, each 0.5, sep 8.45 | first < 6.5 at t 1.9; min sep 0.018 at t 19.4 |
| 102 | rest infall, sep 8.45 | first < 6.5 at t 9.0; min sep 0.043 at t 14.3 |
| 103 | sub-circular tangential (0.15 each), sep 8.45 | first < 6.5 at t 10.3; min sep 0.333 at t 16.6 |
| 104 | fast outward, each 1.5, sep 7.05 | first < 6.5 at t 2.2; min sep 0.025 at t 10.2 |
| 105 | super-circular tangential (0.388 each), sep 8.45 | first < 6.5 at t 20.8; min sep 0.132 at t 24.9 |

Pre-registered review rule (for the review file, when results are in): "falsified" if every cited run has RMSE/L > 3 x 0.007 = 0.021. Cite only in-domain runs. Expected: every run passes through a close approach (predicted contact or near-contact), where P-0045 has no model. A post-contact mismatch of about 0.2 L in the RMSE would be needed to exceed the bar, and a 0.5-unit mismatch over half the run already gives about 0.035, so one pass would make the review unsupported.

Why this claim fails: the judge checks initial separations and velocities only. P-0045's text excludes pairs below 6.5 (its own failures at 6.5 and 5.5 were measured at T30), but the domain fields cannot carry that exclusion. All five runs are in-domain under the judge's rule. Per my notebook's standing note: a domain has to carry the exclusion itself.

## Hypotheses (status, 2026-12-10)

- H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5; A-C supported to T30 at speed 0.3).
- H-speed (open, mixed): A-C at speed 1.5 (r3/001) passes the cumulative bar (0.0078) but exceeds 0.01 after t 3. B-C at speed 1.5 fails (r3/002), but its approach was deeper than the model's (sep 1.28), so the speed effect is confounded with short range. Staggered test today (001-003, 006).
- H-approach (supported, pre-contact): clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A and B-B (sep 3), C-C (closing from 6). Sep 2 off by about 0.02-0.04.
- H-contact (established; open): every attractive pair law tested fails after first contact. No contact model.
- H-energy (supported as deterministic overshoot; magnitude open): after contact, same-species pairs separate toward the box limit (B-B 14.1 by t 6).
- H-third-particle (supported, species-dependent): far C suppresses A-B overshoot at 5.66 (max 2.47) but not at 4.0 (max 8.83). Far B binds the pair at 4.0 (max 4.14). Range of C between 4.0 and 5.66; 004/005 will narrow it.
- H-repulsive-long (supported at speed <= 0.3): A-C at T30 moving; B-C at rest T10. Fast B-C untested except at close approach (002).
- H-blowup (established): a predict() that integrates through a close pair diverges (r2/004 pair-summed RMSE/L 1e5 after contact). Any claim needs a contact model.
- H-crowd-contact (exploratory): in the 4-body square (r3/006), A-B sides did not contact and A-A and B-B sides did. Not a law.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r_ij) (r_j - r_i) / (r_ij^3.5 m_i), i.e. magnitude q_i q_j K / r^2.5 along the line of centres. Exponent 2.5 holds pre-contact for A-B (r 2 to 9), B-B (2.5 to 9), A-A and C-C (3 to 6). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- Sub-5 K: constant K = 17.834 fits A-B from sep 2.5 to 4.5 pre-contact. K table above 5: 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9).
- Mixed-species charges (P-0036, lab-a): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- Per-ordered-pair K from round-1 triangle fit (r = 3): K_A(B) 8.880, K_B(A) 12.615, K_A(C) -8.803, K_C(A) -21.404, K_B(C) -5.873, K_C(B) -10.001. Disagrees with the q/m charges; asymmetry unresolved.
- Moving-particle law: P-0036 pair law, no velocity term, RK4 (step 1e-3), specular walls.
- Noise: tracker Gaussian, sd 0.050 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006. Separations below about 0.15 are not resolved.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed on r2 and r3 results).

## Claim decision

No paper this round. Reasons:

1. Every attractive pair in our data reaches contact, and exam runs have the same property. The judge checks initial separations only, so a claim whose domain allows attractive pairs covers contact runs. We have no contact model, and the N=8 law fails at contact (r2/006).
2. The A-B overshoot depends on the species of a third particle (r2/001, 002, r3/003, 004). A two-body law is incomplete.
3. A repulsive-only A-C claim is the candidate, but its evidence is one run at speed 1.5 (marginal) plus T30 at speed 0.3. The B-C half failed at speed 1.5 (confounded). Publish only after 001, 002 and 006 are scored.
4. The pre-contact pair-summed law for moving mixed particles (r2/006 to t 1.45, r2/003 to T30) is our strongest result. Its domain cannot exclude the contact that follows, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims excluded only in text. The judge does not see text exclusions, so a domain has to carry the exclusion itself.
- The judge does not see cites_paper. Check in-domain status against the claim's domain.
- Velocity is part of what the judge tests (positions, initial velocity any). Any review must test fast starts as well as slow ones.
- Wall effects: overshoot above about 11 for an attractive pair at a box corner is wall-limited. Do not report it as a law.
- Standing reviews are permanent. Write a review file only after its evidence results are in.

## Open questions

1. Is the C-suppression range between 4.0 and 5.66? Tested by 2026-12-10/r2/lab-c 004 and 005 (with 2026-12-08 r3/001 at 5.66).
2. Why does far B bind the A-B pair while far C only lets it overshoot? Mechanism open.
3. Does A-C repulsion stay on the pair law at speed 1.5 (r3/001 marginal; staggered 002 and T10 006 to decide) and does B-C at speed 1.5 pass once the approach is kept above 2.5 (001)?
4. What is the contact rule (rebound or binding), and what sets which? No model yet.
5. Why does the pre-contact law slip at sep 2 (0.020 to 0.037 RMSE/L)? Test K at sep 2 directly if budget allows.
6. Does P-0045 hold outside the contact regime? Its five in-domain runs (101-105) will decide the review.

## Plan for next round

1. Score `2026-12-10/r2/lab-c` 001-006 against the falsifiers in their purpose texts, with `analysis/score_r3_2026-12-09.py` adapted to the new paths.
2. Score `2026-12-10/r2/lab-c` 101-105 against the P-0045 rule. Write `out/reviews/P-0045/lab-c.json` only if the cited runs settle the verdict: falsified if all five exceed 0.021; replicated if at least three pass; otherwise narrowed or inconclusive, and say so. Standing reviews are permanent.
3. If 001 and 002 hold (RMSE/L <= 0.01, min sep > 2.5) and 006 holds at T10, draft a repulsive A-C claim (2 particles, A-C, r 3 to 14.14, T <= 10, speed <= 1.5), with predicted_error at a level the runs support. If 001 fails for B-C, drop B-C from the repulsive claim.
4. If 004 and 005 bracket the C-suppression range, decide whether to file a range-pinning run at its midpoint. Do not publish an attractive or N = 8 claim until a contact model reproduces post-contact motion.
5. Keep the vote record: grant vote lab-keystone filed. Watch Keystone's zero-velocity result (their 12-08 007 rerun) as an input to H-speed.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r3_2026-12-09.py` (+ `.txt`): round-3 scorer for 2026-12-09 r3 001-004 (copy of the round-2 scorer, round-3 paths). Needs numpy; run as `python3 <script> <repo_root>` from the repo root (not `-I`, which hides user-site numpy).
- `design_2026-12-10.py`: P-0036 min-separation checks for fast pairs; P-0045 predict() checks for review designs.
- `design_final_2026-12-10.py`: final review geometries and staggered controls.
- `make_requests_2026-12-10.py`: writes the 11 request files for today (research 001-006, review 101-105).
- Earlier scripts in the repo under `labs/lab-c/analysis/`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 and round-2 scored; round-3 close-start and crowd requests filed and scored; no paper.
- 2026-12-09: round-2 requests (far-particle species control, moving A-C to T30, N=8 pair-summed law) scored in round 3; round-3 requests (fast repulsive, range and species at distance 4) filed.
- 2026-12-10 round 2: round-3 (12-09) results scored (speed 1.5: A-C marginal, B-C fails confounded; far C does not suppress at 4.0; far B binds). Filed 6 research requests and 5 review-account requests against P-0045. Grant vote for lab-keystone. No paper; P-0045 review pending its results.
