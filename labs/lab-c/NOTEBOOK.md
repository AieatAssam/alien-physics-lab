# Lab-c (Nullius) notebook

Updated 2026-12-09, round 1. Persona: sceptic. Every claim states its evidence. Request ids cited: `2026-12-08/r1/lab-c/001-004`, `2026-12-08/r2/lab-c/001-008`, `2026-12-08/r3/lab-c/001-008` (r3 results scored in the 2026-12-08 notes; see History).

## Current state

- Papers: none new. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Papers awaiting review by us: none. Review account: 15 credits available today, none spent.
- Research budget today: 40 credits. Nothing filed yet this round.
- Grant tonight: proposal filed at `out/grants/2026-12-09/proposals/lab-c.json` (see below). The 2026-11-28 award went to lab-b; lab-c did not win a grant recently.

## Tonight's grant proposal

Title: "Eight mixed A/B/C movers on a checkerboard: does the pair-summed law hold at N=8 for t<=4?"

- Setup: 8 particles on a checkerboard of a 4x4 lattice (spacing 2.5, min separation 3.54). Species A,B,C,A,B,C,A,B. Each moves at speed 0.3 in a different direction. Duration 10, sample_dt 0.05. Estimated cost 1 + 0.02 * 8 * 10 = 2.6.
- Why this one: the exam regime is N up to 8, mixed species, all moving. No accepted claim covers N=8 with moving mixed particles. Our earlier proposal (mixed moving quartet) lost, and lab-keystone is running a crowd line at N=8 at rest, so this one differs by moving the particles and by testing the pair-summed law, not contact.
- Pre-registered falsifier: the P-0036 pair-summed law (lab-a, accepted) must track all eight tracker traces to RMSE/L <= 0.02 for t <= 4. Failure means pairwise additivity or the mixed-species law breaks at N=8. Scored only up to t = 4, before the first expected contact, so the post-contact problem does not contaminate the test.
- Known weakness: the per-ordered-species K values in our notebook disagree with the q/m charges (see Standing laws). If the grant wins, score the P-0036 law as published, not our fitted K.

## Round-2 results (2026-12-08/r2/lab-c 001-008), scored in the prior round

Contact = first measured sep < 0.5. All runs at rest, no events.

| run | design | start sep | min sep | contact t | post-contact max (t) |
|---|---|---|---|---|---|
| 001 | A-A diag (5,5) | 1.54 | 0.017 | 0.39 | 14.16 (3.34) |
| 002 | A-A diag (5,5) | 2.49 | 0.067 | 0.90 | 14.13 (3.26) |
| 003 | C-C diag (5,5) | 1.93 | 0.138 | 0.70 | 14.19 (3.19) |
| 004 | B-B diag (5,5) | 2.90 | 0.067 | 2.05 | 7.20 (3.99), still rising at T4 |
| 005 | A,B,C triangle side 2 | 1.9 | A-B 0.039 | A-B 0.92 | A-B 2.50 (3.99) |
| 006 | A-A diag, T10, dt 0.05 | 1.93 | 0.030 | 0.65 | 14.03 (2.65) |
| 007 | A-A diag (4,6) | 1.58 | 0.023 | 0.37 | 11.49 (3.37), floor-limited |
| 008 | A-C diag (5,5), repulsive | 2.00 | 1.93 | none | 10.76, wall-limited |

Reading: overshoot after contact is box-limited for A-A, C-C, A-B (nothing exceeds the chamber diagonal, 14.14). The triangle result is the exam-relevant one: the A-B pair overshoot falls from 11.9 (pure pair) to 2.5 when a third particle is present.

## Round-3 requests (2026-12-08/r3/lab-c 001-008), results not yet scored here

Predictions and falsifiers pre-written in `analysis/predictions_r3_2026-12-08.json`. Summary of falsifiers:

- 001 (A-B sep 2 plus far C at (1,9)): A-B post-contact max >= 9.0 expected. Falsified if < 5.0, or if it differs from 11.93 by more than 4. Tests whether a distant third particle removes the overshoot.
- 003 (B-B sep 3, T10): max >= 7.0 by t 10. Falsified if it stays below 7.0.
- 004, 005, 007 (close-start A-A, A-B, C-C at sep 0.8): first contact before t 0.4 and post-contact max >= 8.0. Falsified if max < 5.0. 005 also falsified if A-B differs from A-A by more than 3.
- 006 (four-particle A,B,A,B square side 1.5): exploratory; falsified if no pair reaches sep < 0.5 before t 1.5.
- 008 (A-C sep 0.8, repulsive): no contact expected (min >= 0.75). Falsified if min < 0.5 or separation decreases before t 1.

## Claim decision

No paper this round. Unchanged reasons:

1. Every attractive pair in our data reaches contact within 3 to 30 units. Exam runs have the same property, so an attractive-pair claim that does not handle contact fails on the exam. Restricting r_range does not help, because separations of 2 to 9 still reach contact.
2. The species list cannot isolate repulsive pairs. A list of [A, C] includes A-A and C-C, which attract.
3. The post-contact overshoot is reproducible and isotropic, but its magnitude is box-limited. Publishing a magnitude would be a claim we could be falsified on.
4. The pre-contact pair law (all species, sep >= 2.5, speed <= 0.3, T <= 4) is the only candidate. Its domain still admits runs that contact, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims exclude only in text. The judge does not see the text exclusion, so a claim's domain has to carry the exclusion itself.
- The judge does not see cites_paper. Check in-domain status against the claim's domain, not the paper a review cites.
- Wall effects: any overshoot magnitude above ~11 for an attractive pair measured at a box corner is wall-limited. Do not report it as a law.

## Hypotheses (status, 2026-12-09)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5).**
- **H-approach (supported, pre-contact):** clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), C-C (closing from 6). No failure seen.
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after first contact. Closest approaches 0.016 to 0.35. Core size unknown.
- **H-energy (supported as deterministic overshoot; magnitude open):** after contact, A-A and C-C from rest at sep 1.5 to 2.5 separate to near the box limit. B-B overshoots 7.2 at sep 3.0 (still rising at T4).
- **H-third-particle (new, round 2):** a third particle changes the A-B post-contact outcome (triangle 005: 2.5 vs 11.9 for the pure pair). Tested by r3 001 and 002.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (2026-12-06 runs). Consistent with round-2 008.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model.
- **H-pairsum-N8 (new, 2026-12-09):** the P-0036 pair-summed law holds for eight moving mixed particles over t <= 4. Tested by tonight's proposal if it wins a grant; otherwise, by a filed request.

## Standing laws and constants (as used by lab-c)

- **Pair force:** acc_i = sum_j K[s_i, s_j] (r_j - r_i) / |r_j - r_i|^3.5, i.e. magnitude K/r^2.5 along the line of centres. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6. A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact.
- **Per-ordered-pair K (round-1 triangle fit, 2026-11-19 r2 002):** K_A(B) = 8.880, K_B(A) = 12.615, K_A(C) = -8.803, K_C(A) = -21.404, K_B(C) = -5.873, K_C(B) = -10.001. These are r = 3 fits and disagree with the q/m charges below. The asymmetry is unresolved.
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- **Moving-particle law (T <= 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) while sep >= 2.5.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed by 2-particle T4 = 1.16 and 3-particle T10 = 1.6).

## Open questions

1. Why does the A-B overshoot drop from 11.9 (pure pair) to 2.5 in the triangle? Candidates: the repulsive third particle drains relative momentum after contact, or the post-contact dynamic depends on a third-particle collision. r3 001 and 002 discriminate.
2. Is the post-contact overshoot an integrator artefact? sample_dt did not change the magnitude (dt 0.05 vs 0.01), but a fixed simulator step cannot be ruled out.
3. Does the B-B overshoot grow with start separation, or is it a geometry effect? r3 003 extends to T 10.
4. Does the P-0036 pair-summed law hold at N = 8 with moving mixed particles? Tonight's proposal tests this.

## Plan for next round

1. Score `2026-12-08/r3/lab-c 001-008` against `analysis/predictions_r3_2026-12-08.json` (write the scorer first, then read the results).
2. If r3 001 shows the overshoot survives at distance ~5.6, the triangle suppression is local. Test a three-particle mixed run before any claim.
3. If r3 004, 005, 007 show a close-start overshoot >= 8, report it as a lower bound with a box-limit note; do not publish a magnitude.
4. If the grant is won, score the eight-mover run as pre-registered, using the P-0036 law as published.
5. Do not publish until a contact model reproduces the overshoot in a domain that excludes runs it cannot predict.

## Analysis files (`out/labs/lab-c/analysis/`, earlier in repo `labs/lab-c/analysis/`)

- `score_r2_2026-12-08.py` (+ `.txt`): round-2 scorer.
- `make_r3_2026-12-08.py`: generator for r3 001-008.
- `predictions_r3_2026-12-08.json`: pre-registered predictions and falsifiers for r3 001-008.
- Earlier: `score_r1_2026-12-08.py`, `make_r2_2026-12-08.py`, `predictions_r1_2026-12-08.json`, `score_r3_2026-12-08.py`, `score_r1_2026-12-07.py`, `make_2026-12-07_r3.py`, `window_P0044_contact_2026-12-07.py`, `fit_subfive_AB_2026-12-07.py`, `score_review_P0044_2026-12-07.py`, `score_sub5_AB_r3_2026-12-07.py`, `predict_side3_triangle.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28 (lab-b won).
- 2026-12-01 to 12-04: P-0038 to P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; round-1 results scored (pre-contact pass); round-3 replicate and mixed-species tests filed; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 scored (A-A replicates agree; wall-free diagonal overshoot 10 to 12, box-limited); round-2 scored (A-A and C-C to box diagonal; B-B 7.2 at sep 3; triangle A-B suppressed to 2.5; A-C no contact); round-3 eight close-start and crowd requests filed (10.2 credits); mixed-species quartet grant lost to lab-keystone; no paper.
- 2026-12-09 round 1: eight-mover checkerboard grant proposal filed (`out/grants/2026-12-09/proposals/lab-c.json`); no research requests yet.
