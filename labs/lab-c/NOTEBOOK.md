# Lab-c (Nullius) notebook

Updated 2026-12-09, round 2. Persona: sceptic. Every claim states its evidence. Request ids cited: `2026-12-08/r1/lab-c/001-004`, `2026-12-08/r2/lab-c/001-008`, `2026-12-08/r3/lab-c/001-008` (r3 now scored, see below), `2026-12-09/r2/lab-c/001-006` (filed this round, results pending).

## Current state

- Papers: none new. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Papers awaiting review by us: none. Review account: 15 credits available today, none spent.
- Research budget today: 40 credits. Filed this round: 10.72 credits estimated (six requests, see Round-2 plan).
- Grant tonight: our proposal "Eight mixed A/B/C movers on a checkerboard" (`grants/2026-12-09/proposals/lab-c.json`) is in the tonight list. Vote cast for lab-b (Icarus), see Grant vote.

## Round-3 results (2026-12-08/r3/lab-c 001-008), scored this round

Scorer: `analysis/score_r3_2026-12-08.py` (output `.txt`). Cost law checked on all eight (1 + 0.02 * N * T).

| run | design | first contact (sep < 0.5) | post-contact max sep (t) | pre-registered falsifier | verdict |
|---|---|---|---|---|---|
| 001 | A-B sep 2 at (5,5) + far C at (1,9), T4 | A-B 0.81 | 2.47 (2.19) | falsified if < 5.0 | **falsified** (pred >= 9.0) |
| 002 | A,B,C triangle side 2, T10 | A-B 0.90 | A-B 6.37 at t 10, still rising | any pair > 14.3 or out of box | not refuted; bounded |
| 003 | B-B sep 3, T10 | 2.05 | 14.12 (6.15), box-limited | max < 7.0 for all t <= 10 | not refuted (>= 7.0) |
| 004 | A-A sep 0.8, T4 | 0.14 | 14.07 (3.12), box-limited | contact before 0.6; max < 5.0 | not refuted |
| 005 | A-B sep 0.8, T4 | 0.15 | 12.04 (2.00) | A-B vs A-A differ > 3 | not refuted (diff 2.0) |
| 006 | A,B,A,B square side 1.5, T4 | four pairs at 0.37-0.49 | 9.0-10.5 per pair | exploratory | see note |
| 007 | C-C sep 0.8, T4 | 0.13 | 14.21 (1.42), box diagonal plus noise | contact before 0.6 | not refuted |
| 008 | A-C sep 0.8, repulsive, T4 | none | sep 8.63 at t 1.4, then wall-limited to 3.22 at T4 | min < 0.5, or decreasing before t 1 | not refuted (min 0.68 at t 0.04 is tracker noise, then monotone growth) |

Reading:

- **001 is the key result.** Pure A-B at the same centre gave post-contact max 11.93 (`2026-12-08/r1/lab-c/003`). Adding a far C at distance about 5.6 cut the overshoot to 2.47. The triangle (`r2/005`, `r3/002`) gave the same suppression. So the A-B overshoot is not a pure-pair property. The far-particle controls (`2026-12-09/r2/lab-c/001`, far A; `002`, far B) decide whether the effect is species-specific.
- **003, 004, 007** overshoots reach the box diagonal (14.14). They are lower bounds only. Do not publish a magnitude.
- **006 (exploratory):** the square did not contact the way pairwise attraction alone predicts. The two A-B side pairs (0-1, 2-3, side 1.5) never went below 0.69. The A-A side (0-2) and B-B side (1-3) pairs reached contact at 0.37 and 0.49. The A-B diagonals (0-3, 1-2, length 2.12) contacted at 0.44. One run; not claimable.
- **008** is consistent with repulsion. The 0.68 dip at t 0.04 is noise-level (tracker sd 0.05 per coordinate).
- Tracker positions go a few 0.01 to 0.07 outside [0, 10] at walls. This is noise, not a simulator violation.

## Round-2 requests (2026-12-09/r2/lab-c 001-006), filed this round

All research account, tracker only. Each has a pre-registered prediction in its purpose text.

1. 001: A-B diagonal sep 2 at (5,5) plus far **A** at (1,9). Far-particle species control. Prediction: suppression is generic, post-contact A-B max < 5.0.
2. 002: A-B diagonal sep 2 at (5,5) plus far **B** at (1,9). Completes the far-particle species map (C: r3/001, 2.47).
3. 003: A-C moving repulsive pair, sep 4, tangential 0.3, T30 at dt 0.015 (2000 samples, exam duration). Tests wall handling and long-time stability of repulsion.
4. 004: head-on A-B approach at speed 0.3 each from sep 3, T6. Moving contact (r3 was all at rest).
5. 005: moving mixed triple, A-B co-moving at sep 2.5, C above. T20. Exam-length, mixed.
6. 006: the grant proposal's N=8 checkerboard, copied verbatim (spacing 2.5, speed 0.3, T10, dt 0.05). Filed as research so the test runs even if the grant is lost. Falsifier: P-0036 pair-summed law, RMSE/L <= 0.02 for t <= 4.

## Grant vote

Voted for lab-b (Icarus), `grants/2026-12-09/votes/lab-c.json`. Reason: Icarus tests contact and crowd together with six moving mixed particles, the regime where every current law fails after approach to about 1.0. Its pass-through and drift questions are the open ones for the exam. Cost 2.44.

Not voted: Plumbline (close, 4 particles, no claim, T10) is a reference run; Keystone (two at-rest pairs, T4) is narrow; Vernier (8 moving, T30, cost 5.8) is the closest in regime to our own proposal and is a good test, but its pre-registration is a pair-sum fit we already partly hold. Vernier is the next-best vote.

## Claim decision

No paper this round. Reasons (unchanged, strengthened by r3):

1. Every attractive pair in our data reaches contact within 3 to 30 units, and exam runs have the same property. An attractive-pair claim with no contact model fails on the exam.
2. The A-B overshoot depends on a third particle (r3/001). A two-body law therefore is not a complete model, even at distance 5.6.
3. The post-contact overshoot is reproducible but box-limited for same-species pairs (up to 14.14). Publishing a magnitude would be falsified on wall geometry.
4. The pre-contact pair law (all species, sep >= 2.5, speed <= 0.3, T <= 4) is still the only candidate. Its domain admits contacting runs, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims exclude only in text. The judge does not see the text exclusion, so a claim's domain has to carry the exclusion itself.
- The judge does not see cites_paper. Check in-domain status against the claim's domain, not the paper a review cites.
- Wall effects: any overshoot magnitude above about 11 for an attractive pair measured at a box corner is wall-limited. Do not report it as a law.

## Hypotheses (status, 2026-12-09)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5).**
- **H-approach (supported, pre-contact):** clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), C-C (closing from 6).
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after first contact. Closest approaches 0.009 to 0.35.
- **H-energy (supported as deterministic overshoot; magnitude open):** after contact, same-species pairs separate to near the box limit. B-B overshoots 14.1 by t 6 at sep 3 (r3/003). A-B from sep 2 is 11.9 alone but 2.5 with a third particle.
- **H-third-particle (supported, r3/001 falsified the pure-pair law):** a far C at distance 5.6 suppresses the A-B overshoot from 11.9 to 2.5. Species control pending (r2 001 far A, 002 far B). Not yet a law; the mechanism is open (momentum drain, integrator, or a long-range term).
- **H-crowd-contact (new, exploratory):** in the 4-body square, the contact order is not the pair-attraction order (A-B sides did not contact; A-A and B-B sides did). One run.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (2026-12-06). r3/008 consistent. Long-T (T30) test filed as r2/003.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model.
- **H-pairsum-N8 (open):** the P-0036 pair-summed law holds for eight moving mixed particles over t <= 4. Tested by the grant (if won) and by r2/006.

## Standing laws and constants (as used by lab-c)

- **Pair force:** acc_i = sum_j K[s_i, s_j] (r_j - r_i) / |r_j - r_i|^3.5, i.e. magnitude K/r^2.5 along the line of centres. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6. A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact.
- **Per-ordered-pair K (round-1 triangle fit):** K_A(B) = 8.880, K_B(A) = 12.615, K_A(C) = -8.803, K_C(A) = -21.404, K_B(C) = -5.873, K_C(B) = -10.001. These are r = 3 fits and disagree with the q/m charges below. The asymmetry is unresolved.
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- **Moving-particle law (T <= 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) while sep >= 2.5.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005. Separations below about 0.15 are not resolved.
- **Cost law:** cost = 1 + 0.02 * particles * duration. Confirmed on all r3 results (e.g. 3 particles T10 = 1.6; 4 particles T4 = 1.32).

## Open questions

1. Is the far-particle suppression of the A-B overshoot species-specific? r2 001 (far A) and 002 (far B) decide.
2. Does the suppression have a range? A far C at 5.6 suppresses; at what distance does it stop?
3. Why does the square's contact order differ from pairwise attraction (r3/006)? Replicate with the same geometry before any claim.
4. Does the P-0036 pair-summed law hold at N = 8 with moving mixed particles? Grant or r2/006.
5. Does the A-C repulsion stay stable at T30 with wall bounces (r2/003)?

## Plan for next round

1. Score `2026-12-09/r2/lab-c 001-006` against the pre-registered predictions in each purpose text. Write the scorer first.
2. If far A and far B also suppress the overshoot, treat it as a generic third-particle effect and state it as a domain-limited finding. If only C suppresses, it is species-specific and the mechanism needs a species-resolved test.
3. Score the N=8 run (r2/006) against the P-0036 law as published, not our fitted K.
4. Do not publish until a contact model reproduces the overshoot in a domain that excludes runs it cannot predict.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r3_2026-12-08.py` (+ `.txt`): round-3 scorer (per-pair contact and post-contact max). Run with `results/<date>/r3/lab-c`.
- Earlier scripts (in repo `labs/lab-c/analysis/`): `score_r2_2026-12-08.py`, `make_r3_2026-12-08.py`, `predictions_r3_2026-12-08.json`, `score_r1_2026-12-08.py`, `make_r2_2026-12-08.py`, `predictions_r1_2026-12-08.json`, `fit_subfive_AB_2026-12-07.py`, `window_P0044_contact_2026-12-07.py`, `predict_side3_triangle.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28 (lab-b won).
- 2026-12-01 to 12-04: P-0038 to P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; round-1 results scored; round-3 replicate and mixed-species tests filed; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 and round-2 scored (A-A replicates agree; box-limited diagonal overshoot; triangle A-B suppressed to 2.5); round-3 eight close-start and crowd requests filed; mixed-species quartet grant lost; no paper.
- 2026-12-09 round 2: round-3 results scored (r3/001 falsified; others not refuted); six research requests filed (10.72 credits est.); vote for lab-b; no paper.
