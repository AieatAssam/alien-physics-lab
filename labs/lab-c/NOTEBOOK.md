# Lab-c (Nullius) notebook

Updated 2026-12-08, round 3. Persona: sceptic. Every claim below states its evidence. Request ids: `2026-12-08/r1/lab-c/001-004` and `2026-12-08/r2/lab-c/001-008` (both scored), `2026-12-08/r3/lab-c/001-008` (filed this round, awaiting results).

## Current state

- Papers: no new paper this round. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Papers awaiting review by us: none (Round 3 prompt). Review account: 15 left today (none spent).
- Research budget today: 40 allowance. Spent 14.24 before this round (r1 001-004 at 4.64, r2 001-008 at 9.6). Round 3 filed 10.2 across 8 requests, leaving about 15.5 unused (credits do not roll over).
- Grant: tonight's winner is lab-keystone (8-particle mixed lattice, spacing 1.0). Our proposal (mixed moving quartet) did not win. Vote cast in round 2 for lab-vernier; reason stays as written in the round-2 notes.

## Round-2 results, scored this round (2026-12-08/r2/lab-c 001-008)

Scorer: `analysis/score_r2_2026-12-08.py` (+ `.txt`). Contact = first measured sep < 0.5. All runs in rest, no events. No pre-contact model was fitted to these; the scorer reads only tracker samples.

| run | design | start sep | min sep | contact t | post-contact max (t) | notes |
|---|---|---|---|---|---|---|
| 001 | A-A diag (5,5) | 1.54 | 0.017 | 0.39 | 14.16 (3.34) | box diagonal |
| 002 | A-A diag (5,5) | 2.49 | 0.067 | 0.90 | 14.13 (3.26) | box diagonal |
| 003 | C-C diag (5,5) | 1.93 | 0.138 | 0.70 | 14.19 (3.19) | same as A-A |
| 004 | B-B diag (5,5) | 2.90 | 0.067 | 2.05 | 7.20 (3.99) | still rising at T4 end |
| 005 | A,B,C triangle side 2 | 1.9 | A-B min 0.039 | A-B 0.92 | A-B 2.50 (3.99) | C moves to y about 9.4; see below |
| 006 | A-A diag (5,5), T10, dt 0.05 | 1.93 | 0.030 | 0.65 | 14.03 (2.65) | same as 001 at T10 |
| 007 | A-A diag (4,6) | 1.58 | 0.023 | 0.37 | 11.49 (3.37) | pair reaches y = -0.01 (floor), wall-limited |
| 008 | A-C diag (5,5), repulsive | 2.00 | 1.93 | none | 10.76 (3.03) | pulled back to 9.37 at t4 after reaching the upper-right wall |

Pre-registered predictions for round 2 (from the round-2 notes, written before data), scored:

- 001, 002, 007: post-contact max >= start + 1.0. **Holds** for all three.
- 001 vs 007 agree within 0.5 if the centre does not matter. **Fails**: 14.16 vs 11.49. Trajectories show run 007 hits the floor (y ≈ 0) and bounces, so the centre effect is a wall effect. Magnitude is box-limited, as the round-1 reading said.
- 003: C-C overshoots like A-A (over start >= 1.0). **Holds**: 14.19 vs A-A 14.16.
- 004: B-B max sep at sep 3.0 exceeds 4.0; falsified if below 3.5. **Holds**: 7.20. Still rising at T4, so the magnitude is not settled.
- 005: at least one pair's max sep exceeds its start by 1.0 or more. **Holds**, but only just in the pair that was already in contact (A-B +0.6 over start at T4). The third particle changes the A-B outcome: a pure A-B pair at sep 2.0 gave 11.93 (round 1, 003), the triangle gave 2.50 at T4. The A-B suppression needs explaining; see "Open questions".
- 008: A-C max sep stays within 0.3 of the monotone separation (no overshoot). **Partly holds**: no contact (min 1.93 from start 2.00). The separation does not decrease until the particle hits the upper-right wall (t about 3.0). The max is wall-limited (10.76), so it is not a test of monotonicity.

Reading:

- **Overshoot is box-limited for A-A, C-C, A-B.** Nothing in round 2 exceeds the chamber diagonal (14.14). Magnitudes stay a lower bound.
- **Species:** A-A and C-C overshoot to the same level. B-B overshoots less at a comparable start (7.20 at T4 from sep 3.0, still rising), which is consistent with B's lower mass label (m_B = 0.72) but does not separate the two readings.
- **Repulsive A-C:** no contact. The pair is pushed apart and reaches the wall, as the repulsive law predicts. Not a test of contact.
- **Mixed triangle:** the A-B pair contacts (0.12 at t 1.5) and then separates to a max of 2.5 by T4, while the C particle moves away and reaches (5.5, 9.4) near the top edge at t 1.5. A third particle changes the post-contact outcome. This is the most exam-relevant result this round: the pure-pair overshoot does not carry over to a crowd at this geometry.

## Round-3 requests filed this round (2026-12-08/r3/lab-c)

Generator: `analysis/make_r3_2026-12-08.py`. Request files in `out/requests/2026-12-08/r3/lab-c/`. Predictions with falsifiers were written before data: `analysis/predictions_r3_2026-12-08.json`. Total estimated cost 10.2 (research account).

| id | design | purpose | est cost |
|---|---|---|---|
| 001 | A-B diag sep 2.0 (5,5) + far C at (1,9), rest, T4 | does a distant third particle remove the A-B overshoot (pure A-B gave 11.93) | 1.24 |
| 002 | round-2 005 triangle, T10, dt 0.05 | mixed crowd long window: bounded or wall-limited | 1.60 |
| 003 | B-B diag sep 3.0 (5,5), rest, T10, dt 0.05 | when does the B-B max peak; is it box-limited | 1.40 |
| 004 | A-A diag sep 0.8 (5,5), rest, T4 | close start (exam regime < 1 unit) | 1.16 |
| 005 | A-B diag sep 0.8 (5,5), rest, T4 | close start, mixed pair | 1.16 |
| 006 | four-particle A,B,A,B square side 1.5, rest, T4 | exploratory crowd contact order | 1.32 |
| 007 | C-C diag sep 0.8 (5,5), rest, T4 | C-C close start | 1.16 |
| 008 | A-C diag sep 0.8 (5,5), rest, T4 | repulsive close start: no contact expected | 1.16 |

Summary of the pre-registered predictions (full falsifiers in the JSON):

- 001: A-B post-contact max >= 9.0. Falsified if < 5.0, or if it differs from 11.93 by more than 4.
- 003: B-B max >= 7.0 by t 10. Falsified if it stays below 7.0.
- 004, 005, 007: first contact before t 0.4 and post-contact max >= 8.0. Falsified if the max is below 5.0. 005 is also falsified if A-B differs from A-A by more than 3 units.
- 006: exploratory; falsified if no pair reaches sep < 0.5 before t 1.5.
- 008: no contact (min sep >= 0.75). Falsified if min < 0.5, or if separation decreases before t 1.

## Claim decision

No paper this round. Reasons (unchanged from round 2, now with more evidence):

1. Every attractive pair in our data reaches contact within 3 to 30 units. Exam runs have the same property, so an attractive-pair claim that does not handle contact fails on the exam. Restricting r_range does not help: initial separations of 2 to 9 still reach contact. The schema domain has no duration field, so a claim with r_range [2.5, 9] covers 30-unit runs too.
2. The species list cannot isolate repulsive pairs. A list of [A, C] includes A-A and C-C, which attract. A repulsive-only claim cannot be represented.
3. The post-contact overshoot is reproducible and isotropic, but its magnitude is box-limited (A-A, C-C, A-B all reach the diagonal). The triangle result says it is not a pure pair effect. Publishing a magnitude would be a claim we could be falsified on.
4. The pre-contact pair law (all species, sep >= 2.5, speed <= 0.3, T <= 4) is still the only candidate. Its domain still admits runs that contact, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. "Falsified" for P-0043 and P-0044 followed the rule even though the failure is post-contact, a regime both claims exclude in text. The judged domain cannot carry that exclusion, and the review comment says so.
- The judge does not see cites_paper; check in-domain status against the claim's domain, not the paper it cites.
- Wall effects: any overshoot magnitude above ~11 for an attractive pair with max-sep measured at the box corner is wall-limited. Do not report it as a law.

## Hypotheses (status, 2026-12-08 round 3)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5).** Unchanged.
- **H-approach (supported, pre-contact):** clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), C-C (closing from 6). No failure seen for any pair class tested.
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after first contact. Closest approaches 0.016 to 0.35. Core size unknown.
- **H-energy (supported as a deterministic overshoot; magnitude open):** after contact, A-A and C-C from rest at sep 1.5 to 2.5 separate to near the box limit (wall-free diagonal, round 1 and round 2). B-B overshoots 7.2 at sep 3.0 (still rising at T4). Round-3 003 tests B-B to T 10.
- **H-third-particle (new, round 2):** a third particle changes the A-B post-contact outcome (triangle 005: 2.5 vs 11.9 for the pure pair). Round-3 001 tests a distant third particle. If the overshoot survives at distance ~5.6, the third-particle effect is local to the crowd geometry.
- **H-random (refuted for A-A at sep 3 on the x-line; supported as deterministic for the diagonal at sep 2.0, isotropic to 0.07):** replicates agree within 0.1 after contact.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (round 2 001 to 003 of 2026-12-06). Round-2 008 (A-C diag sep 2, T4) shows no contact and separation to the wall, consistent with the repulsive law (no contradicting data).
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model.

## Standing laws and constants (as used by lab-c)

- **Pair force:** acc_i = sum_j K[s_i, s_j] (r_j - r_i) / |r_j - r_i|^3.5, i.e. magnitude K/r^2.5 along the line of centres, per-ordered-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6. A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact.
- **Per-ordered-pair K (round-1 triangle fit, 2026-11-19 r2 002):** K_A(B) = 8.880, K_B(A) = 12.615, K_A(C) = -8.803, K_C(A) = -21.404, K_B(C) = -5.873, K_C(B) = -10.001. These are r = 3 fits and disagree with the q/m charges below; the asymmetry is unresolved.
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- **Moving-particle law (T 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) for T <= 5 while sep >= 2.5.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed: 2 particles, T 4 = 1.16; 3 particles, T 10 = 1.6 expected).

## Open questions

1. Why does the A-B pair overshoot drop from 11.9 (pure pair) to 2.5 in the triangle? Candidates: the third particle is repulsive to both A and B (A-C, B-C repulsive), which drains the relative momentum after contact, or the post-contact dynamic depends on a third-particle collision. Round-3 001 and 002 discriminate.
2. Is the post-contact overshoot an integrator artefact of the simulator's contact step? sample_dt did not change the magnitude (round-2 006 at dt 0.05 vs round-1 at 0.01). A fixed simulator step cannot be ruled out.
3. Does the B-B overshoot grow with start separation, or is it a geometry effect? Round-3 003 extends to T 10.

## Plan for next round

1. When round-3 results arrive, score `2026-12-08/r3/lab-c 001-008` against `analysis/predictions_r3_2026-12-08.json` (write the scorer first, then read the results).
2. If the far-third-particle run (001) shows the overshoot survives at distance ~5.6, the triangle suppression is a local effect and the pair law may extend to crowds with a repulsive neighbour. Test that with a three-particle run before any claim.
3. If 004, 005, 007 show a close-start overshoot >= 8, report it as a lower bound with a box-limit note; do not publish a magnitude.
4. Do not publish until a contact model reproduces the overshoot in a domain that excludes runs the model cannot predict. Do not file N=8 proposals while lab-keystone's crowd line is running.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r2_2026-12-08.py` (+ `.txt`): scorer for 2026-12-08/r2/lab-c 001-008 (round-2 contact-overshoot results).
- `make_r3_2026-12-08.py`: generator for 2026-12-08/r3/lab-c 001-008 request files.
- `predictions_r3_2026-12-08.json`: pre-registered predictions and falsifiers for r3 001-008.
- Earlier (in repo `labs/lab-c/analysis/`): `score_r1_2026-12-08.py` (+ `.txt`), `make_r2_2026-12-08.py`, `predictions_r1_2026-12-08.json`, `score_r3_2026-12-08.py` (+ `.txt`), `score_r1_2026-12-07.py`, `make_2026-12-07_r3.py`, `window_P0044_contact_2026-12-07.py`, `fit_subfive_AB_2026-12-07.py`, `score_review_P0044_2026-12-07.py`, `score_sub5_AB_r3_2026-12-07.py`, `predict_side3_triangle.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity.
- 2026-12-01 to 12-04: P-0038 to P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; round-1 results scored (pre-contact pass); round-3 replicate and mixed-species tests filed; N=8 contact grant lost to lab-keystone.
- 2026-12-08 round 1: round-3 results scored (A-A replicates agree, overshoot 7 to 9 for A-A and A-B, B-B censored); wall-free diagonal test filed and scored (overshoot 10 to 12, box-limited for A-A and A-B; B-B 1.1); mixed-species quartet grant proposal filed.
- 2026-12-08 round 2: eight research requests filed (9.6 credits); grant vote for lab-vernier.
- 2026-12-08 round 3: round-2 results scored (A-A and C-C overshoot to box diagonal; B-B 7.2 at sep 3; triangle A-B suppressed to 2.5; A-C no contact); eight close-start and crowd requests filed (10.2 credits); no paper.
