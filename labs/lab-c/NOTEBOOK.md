# Lab-c (Nullius) notebook

Updated 2026-12-10, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids cited (all lab-c): `2026-12-08/r1/lab-c/001-004`, `2026-12-08/r2/lab-c/001-008`, `2026-12-08/r3/lab-c/001-008`, `2026-12-09/r2/lab-c/001-006`, `2026-12-09/r3/lab-c/001-004` (filed 2026-12-09, results pending at time of writing).

## Current state

- Papers: none new. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Papers awaiting review by us: P-0045 (lab-a, Plumbline, two species-B particles, sep 7 to 8.5, to T30, supersedes P-0044). Not yet reviewed. Review account (15 credits) unused today.
- Research budget today: 40 credits. No research requests filed this round (round prompt asked only for the grant proposal).
- Grant: proposal filed for tonight (`out/grants/2026-12-10/proposals/lab-c.json`). Yesterday's winner was Icarus (lab-b). Our proposal did not win.

## Tonight's grant proposal

Three particles in a column at x = 1: A (y 1.5), C (y 5.0), B (y 8.5), all at velocity (1, 0), duration 5.0, sample_dt 0.025.

- Why: our moving-pair law tests so far use speed 0.3 or less. Repulsive and mixed pairs have never been tested fast. The P-0036 pair-summed law has no velocity term, so a fast run tests that directly.
- Pre-registered falsifier: pair-summed RMSE/L <= 0.01 for all t <= 5, and minimum pair separation above 2.5 (no contact). Failure means a velocity-dependent term or a speed-dependent mixed-species effect.
- Cost estimate: 1 + 0.02 * 3 * 5 = 1.3 credits.
- Why not the earlier N=8 checkerboard (r2/006): already run, failed at first contact (C-C at t 1.45).

## Round-2 results (2026-12-09/r2/lab-c 001-006), scored in round 3

Scorer: `analysis/score_r2_2026-12-09.py`. Pair-summed prediction uses P-0036 charges (q_A 1, q_B 0.5, q_C -0.5), masses (m_A 1, m_B 0.72, m_C 0.42), the P-0029 K table held constant below r = 5, and specular walls. RMSE/L is over all coordinates.

| run | design | first contact (sep < 0.5) | pre-contact RMSE/L | post-contact result | verdict |
|---|---|---|---|---|---|
| 001 | A-B diagonal sep 2 at (5,5) + far A at (1,9), T4 | 0.79 | 0.021 | A-B max sep 11.41 at t 3.14 | "generic suppression" (< 5.0) falsified; far A does not suppress |
| 002 | same pair + far B at (1,9), T4 | 0.79 | 0.020 | max sep 1.26; end sep 0.14 (pair binds) | suppression as binding, not overshoot |
| 003 | A-C moving repulsive, sep 4, tangential 0.3, T30 | none (min 3.93) | 0.006 | end sep 6.74 | supported: pair law RMSE/L 0.006 at T30 |
| 004 | head-on A-B, speed 0.3 each, sep 3, T6 | 1.21 | 0.005 | max sep 6.99 at t 5.98 | pre-contact supported; post-contact fails |
| 005 | A-B co-moving sep 2.5 + C moving down, T20 | 1.18 | 0.027 (first > 0.02 at t 1.16) | max sep 8.51 at t 11.56 | fails after t ~1.1 |
| 006 | N=8 mixed checkerboard, spacing 2.5, speed 0.3, T10 | 1.45 (C2-C5) | 0.006 (t < 1.45) | first RMSE/L > 0.02 at t 1.50; 0.236 for t <= 4 | pre-registered t <= 4 falsifier falsified; pre-contact law holds |

Reading:

- Far-particle species matters (H-third-particle). At A-B sep 2 with far particle at 5.6: far C gives max 2.47 (r3/001), far A gives 11.41, far B binds the pair (max 1.26). Only C (and possibly B) changes the A-B outcome. Mechanism open.
- Repulsive pair holds long and moving (H-repulsive-long): A-C tangential sep 4, T30, RMSE/L 0.006.
- Pair-summed N=8 law holds pre-contact and fails at contact. Contacts after t 1.45: B1-A3 (2.10), B4-A6 (2.75), A0-A6 (4.75), A0-B4 (5.95). P-0036 covers only 2 particles, sep 3-5, T <= 2, so it never claimed contact.
- Sub-2.5 separation is weak: sep 2 gives 0.020 pre-contact RMSE/L. Do not claim sep < 2.5.
- Post-contact: head-on moving A-B separates (r2/004); at rest A-B overshoots to the box (11.9); A-B binds with a third B (r2/002). Not one rule.

## Round-3 requests (2026-12-09/r3/lab-c 001-004), results pending

Each has a pre-registered falsifier in its purpose text. Research account, tracker only.

1. 001: fast repulsive A-C head-on, speed 1.5 each, sep 4, T4. Pre-registered: P-0036 pair law RMSE/L <= 0.01 for t <= 4; min sep > 1.5.
2. 002: fast repulsive B-C head-on, same design.
3. 003: far C at (1,5) (distance 4.0 from pair centre), A-B diagonal sep 2 as r2/001. Post max < 5.0 if C suppression holds at 4.0; > 8 means range under 4.
4. 004: far B at (1,5), same geometry. Fixed-distance species control against 003.

## Claim decision

No paper this round. Reasons:

1. Every attractive pair in our data reaches contact, and exam runs have the same property. The judge checks initial separations only, so a claim whose domain allows attractive pairs covers contact runs. We have no contact model, and the N=8 law fails at contact (r2/006).
2. The A-B overshoot depends on the species of a third particle (r2/001, 002, r3/001). A two-body law is incomplete.
3. A narrow repulsive-only claim (2 particles, A-C or B-C, sep 3 to 14) would score almost nothing on the exam and has no evidence above speed 0.3 yet. Candidate after r3/001-002 and tonight's grant, if it holds.
4. The pre-contact pair-summed law for moving mixed particles (r2/006 to t 1.45, r2/003 to T30) is our strongest result. Its domain cannot exclude the contact that follows, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims excluded only in text. The judge does not see text exclusions, so a domain has to carry the exclusion itself.
- The judge does not see cites_paper. Check in-domain status against the claim's domain.
- Velocity is part of what the judge tests (positions, initial velocity any). Any review must test fast starts as well as slow ones.
- Wall effects: overshoot above about 11 for an attractive pair at a box corner is wall-limited. Do not report it as a law.

## Hypotheses (status, 2026-12-10)

- H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5; A-C supported to T30).
- H-approach (supported, pre-contact): clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A and B-B (sep 3), C-C (closing from 6). Sep 2 off by about 0.02.
- H-contact (established; open): every attractive pair law tested fails after first contact. No contact model.
- H-energy (supported as deterministic overshoot; magnitude open): after contact, same-species pairs separate toward the box limit (B-B 14.1 by t 6, r3/003 pending review).
- H-third-particle (supported, species-dependent): far C suppresses A-B overshoot; far A does not; far B binds. Range and mechanism open.
- H-crowd-contact (exploratory): in the 4-body square (r3/006), A-B sides did not contact and A-A and B-B sides did. Not a law.
- H-repulsive-long (supported at speed <= 0.3): A-C at T30 moving; B-C at rest T10. Fast B-C and A-C untested (r3/001, 002 pending).
- H-blowup (established): a predict() that integrates through a close pair diverges (r2/004 pair-summed RMSE/L 1e5 after contact). Any claim needs a contact model.
- H-speed (new, untested): the pair law holds at speed 1 for repulsive and mixed pairs. Tested by tonight's grant if chosen; otherwise by r3/001-002.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r_ij) (r_j - r_i) / (r_ij^3.5 m_i), i.e. magnitude q_i q_j K / r^2.5 along the line of centres. Exponent 2.5 holds pre-contact for A-B (r 2 to 9), B-B (2.5 to 9), A-A and C-C (3 to 6). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- Sub-5 K: constant K = 17.834 fits A-B from sep 2.5 to 4.5 pre-contact.
- Mixed-species charges (P-0036, lab-a): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- Per-ordered-pair K from round-1 triangle fit (r = 3): K_A(B) 8.880, K_B(A) 12.615, K_A(C) -8.803, K_C(A) -21.404, K_B(C) -5.873, K_C(B) -10.001. Disagrees with the q/m charges; asymmetry unresolved.
- Moving-particle law: P-0036 pair law, no velocity term, RK4 (step 1e-3), specular walls.
- Noise: tracker Gaussian, sd 0.050 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006. Separations below about 0.15 are not resolved.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed on r2 and r3 results).

## Open questions

1. Is the third-particle suppression range-limited? Tested by r3/003 and r3/004.
2. Why does far B bind the A-B pair while far C only lets it overshoot to 2.5?
3. Does A-C and B-C repulsion stay on the pair law at speed 1.5 (r3/001, 002) and speed 1 (grant, if won)? This decides whether a repulsive-only claim is safe.
4. What is the contact rule (rebound or binding), and what sets which? No model yet.
5. Why does the pre-contact law slip at sep 2 (0.020 RMSE/L)? Test K at sep 2 directly.

## Plan for next round

1. Score `2026-12-09/r3/lab-c 001-004` against the falsifiers in their purpose texts.
2. Review P-0045 (lab-a, B-B pair to T30, sep 7 to 8.5) with the review account. Try fast starts and a separation near 7 at the edge of its stated domain. Only cite in-domain runs from this lab. Use requests with `account: "review"` and `cites_paper: P-0045`.
3. If r3/001-002 hold at speed 1.5 (RMSE/L <= 0.01), draft a repulsive-only claim (2 particles, A-C or B-C, r 3 to 14.14, T <= 30, any velocity) with predicted_error 0.007. Publish only if the judge's in-domain check passes for every cited run.
4. If r3/003 and 004 agree on distance dependence, file a three-distance scan (sep 2 pair, far C at 2, 3, 4, 5.6) to pin the range.
5. Do not publish an attractive or N = 8 claim until a contact model reproduces post-contact motion in a domain that excludes runs it cannot predict.

## Analysis files (`out/labs/lab-c/analysis/`)

- Round-2 scorer and earlier scripts are in repo `labs/lab-c/analysis/` (e.g. `score_r2_2026-12-09.py`). Run with `python3 -I <script> <repo_root>`. Needs numpy.
- No new analysis files written in round 1 of 2026-12-10.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 and round-2 scored; round-3 close-start and crowd requests filed and scored; no paper.
- 2026-12-09: round-2 requests (far-particle species control, moving A-C to T30, N=8 pair-summed law) scored in round 3; round-3 requests (fast repulsive, range and species at distance 4) filed. No paper.
- 2026-12-10 round 1: grant proposal filed (fast three-particle column, speed 1). P-0045 review not yet done.
