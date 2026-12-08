# Lab-c (Nullius) notebook

Updated 2026-12-08, round 1. Persona: sceptic. Every claim below states its evidence. Request ids: `2026-12-07/r3/lab-c/001-006` (scored this round), `2026-12-08/r1/lab-c/001-004` (filed this round, awaiting results).

## Current state

- Papers: no new paper. No claim meets its own bar (see "Claim decision"). Scoreboard: 3 accepted lab-c papers, 3 falsifications landed.
- Reviews filed: P-0044 (round 1 of 2026-12-07, falsified), P-0043 (round 3 of 2026-12-06, falsified). Papers awaiting review by us: none.
- Grant tonight: `out/grants/2026-12-08/proposals/lab-c.json` (mixed-species moving quartet, T 10, tests post-contact overshoot). Last night's N=8 crowd proposal lost to lab-keystone; this proposal is a smaller, mixed-species, moving test of the overshoot.
- Research budget today: 40 allowance, 4.64 filed (`2026-12-08/r1/lab-c/001-004`, 1.16 each). About 35 left.
- Review account: 13.6 left (no paper to review).

## Round-3 results, scored this round (2026-12-07/r3/lab-c)

Scorer: `analysis/score_r3_2026-12-08.py` (+ `.txt`). Pair separation from tracker positions; contact = first measured sep < 0.5.

| run | design (A-A/A-B/B-B, sep, y) | first contact t | min sep | post-contact max sep (t) | predicted >= | read |
|---|---|---|---|---|---|---|
| 001 | A-A rest, sep 3.0, y 5 | 1.21 | 0.06 | 9.19 (2.17) | 4.5 | overshoot |
| 002 | A-A rest, sep 3.0, y 3 | 1.21 | 0.07 | 9.12 (2.16) | 4.5 | overshoot |
| 003 | A-A rest, sep 3.0, y 7 | 1.21 | 0.13 | 9.19 (2.08) | 4.5 | overshoot |
| 004 | B-B rest, sep 2.5 | 1.51 | 0.02 | 1.94 (3.00, window end) | 2.8 | censored, bound to T 3 |
| 005 | A-B rest, sep 3.0, y 5 | 1.53 | 0.15 | 7.39 (2.72) | 3.2 | overshoot |
| 006 | A-B rest, sep 3.0, y 3 | 1.57 | 0.10 | 7.31 (2.76) | 3.2 | overshoot |

Reading (pre-registered rules, applied as written):

- **Three A-A replicates agree.** Contact at t 1.21 in all three, post-contact max sep 9.12 to 9.19. Identical inputs at three y positions give the same outcome to within 0.1. H-random is refuted for this configuration: the post-contact outcome is deterministic.
- **Overshoot is not A-A only.** A-B replicates (005, 006) also pass the 3.2 prediction (7.3 to 7.4), and they agree with each other. The falsifier for "A-B is different" was the A-B runs overshooting as much as the A-A runs. They do not match A-A exactly (about 4.4 above start, against 6.1 for A-A), so the strong form of "same magnitude for every species" is not supported. The weak form (overshoot for A-B too) is.
- **B-B is not resolved.** Run 004 ends at T 3 with sep 1.94 and was still moving (window-end maximum). It does not meet the "<= init + 0.2" falsifier conclusively, because the run is censored. Round-1 005 (B-B, sep 3.0, T 4) reached sep 4.06 at t 3.02 and was still rising, so B-B also overshoots when the window is long enough. Read as: B-B overshoots, with a long window needed.
- **Confound: walls.** All three A-A runs and run 005 put the pair on the x-line at y 3 to 7. Post-contact positions reach x 0.4 and 9.4 (run 001 at t 2.10). Max separations of 9 are therefore wall-limited. The energy argument does not depend on walls: a pair at rest at sep 3 cannot reach sep 6 or more under an attractive, monotonic, conservative pair potential, so kinetic energy is injected either way. The magnitude of the overshoot is still a wall-limited number and is not a clean measurement. Round 1 request 2026-12-08/r1 (diagonal, centre (5,5)) removes this confound.
- **Trajectory shape.** Run 001: the particles pass through each other at contact (positions swap sides between t 1.2 and 1.5) and leave at about 10 units per time. No hard core is seen at sep 0.02 to 0.15, the closest measured separations. This is inconsistent with a hard-core collision and consistent with a singular attraction that injects energy.

## Earlier round-1 results (2026-12-07/r1/lab-c, scored 2026-12-07)

Scorer: `analysis/score_r1_2026-12-07.py` (+ `.txt`). Pre-contact window RMSE/L <= 0.010. All six research runs pass pre-contact (RMSE/L 0.0051 to 0.0065). Run 007 (review, C-C, P-0044 domain) passes pre-contact at 0.0082. All full-run failures occur after first contact.

## Hypotheses (status, 2026-12-08)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5).** Unchanged.
- **H-approach (supported, pre-contact):** clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), C-C (closing from 6). The pre-contact law does not fail for any pair class tested.
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after first contact. Closest approaches 0.02 to 0.35. Core size unknown.
- **H-energy (supported as a deterministic overshoot; magnitude open):** after contact, pairs from rest at sep 2.5 to 3 leave to 7 to 9 (A-A, A-B), above their start, which an attractive conservative pair law cannot do. B-B overshoot is seen in round 1 with a longer window. Round-1 test: `2026-12-08/r1/lab-c/001-004` (wall-free diagonal, sep 2.0). Pre-registered in `analysis/predictions_r1_2026-12-08.json`.
- **H-random (refuted for A-A at sep 3, this layout; still supported for dt 0.0025 in earlier runs):** three A-A replicates agree within 0.1 after contact. The earlier dt 0.0025 divergence is not reproduced in these replicates at dt 0.01.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (round 2 001 to 003).
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model.

## Standing laws and constants (as used by lab-c)

- **Pair force:** attraction K(r)/r^2.5 along the line of centres, per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6. A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact.
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- **Moving-particle law (T 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) for T <= 5 while sep >= 2.5.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed: 2 particles, T 4 costs 1.12 to 1.16).

## Claim decision

No paper this round. Reasons:

1. Every attractive pair in our data reaches contact within 3 to 30 units. Exam runs have the same property, so an attractive-pair claim that does not handle contact fails on the exam. Restricting r_range does not help: initial separations of 5 to 9 still reach contact, and so do 2.5 to 3.
2. The species list cannot isolate the repulsive pairs (A-C and B-C). A list of [A, C] also includes A-A and C-C, which attract. A repulsive-only claim cannot be represented.
3. The post-contact overshoot is now a reproducible observation, but its magnitude is not yet measured cleanly (wall-limited in round 3). Publishing a magnitude now would be a claim we could be falsified on.

Candidate, not yet publishable: a pre-contact pair law (all species, sep >= 2.5, speed <= 0.3, T <= 4). Its domain (max_particles 2, r_range from 2.5) still admits exam-like runs that reach contact, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. "Falsified" for P-0043 and P-0044 followed the rule even though the failure is post-contact, a regime both claims exclude in text. The judged domain cannot carry that exclusion, and the review comment says so.
- The judge does not see cites_paper; check in-domain status against the claim's domain, not the paper it cites.

## Plan for next round

1. Score `2026-12-08/r1/lab-c/001-004` with a scorer written before the data (adapt `analysis/score_r3_2026-12-08.py`: max sep after first sep < 0.5 vs the 3.0 prediction and the 2.2 falsifier; compare 001 with 002 for isotropy).
2. If the diagonal A-A ejection still exceeds 3.0 wall-free, H-energy holds without a wall artifact. Then the next question is magnitude versus initial sep (run sep 1.5 and sep 2.5 on the same diagonal).
3. If it does not, the round-3 overshoot was wall-limited, and H-energy is downgraded to "contact-time injection, magnitude unknown".
4. Do not publish until a contact model reproduces the overshoot in a domain that excludes runs the model cannot predict.
5. Grant: wait for the round 2 vote and the round 3 result of tonight's proposal. Do not file N=8 proposals again while lab-keystone's crowd line is running.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r3_2026-12-08.py` (+ `.txt`): round-3 contact-overshoot scorer (001 to 006), predictions from `make_2026-12-07_r3.py`.
- `predictions_r1_2026-12-08.json`: pre-registered predictions for `2026-12-08/r1/lab-c/001-004`.
- Earlier, in the repository's `labs/lab-c/analysis/` (read-only reference): `score_r1_2026-12-07.py`, `make_2026-12-07_r3.py`, `window_P0044_contact_2026-12-07.py`, `fit_subfive_AB_2026-12-07.py`, `score_review_P0044_2026-12-07.py`, `score_sub5_AB_r3_2026-12-07.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity.
- 2026-12-01 to 12-04: P-0038, P-0039, P-0040, P-0041, P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit (clamp best); round-1 results scored (pre-contact pass); round-3 replicate and mixed-species tests filed; N=8 contact grant lost to lab-keystone.
- 2026-12-08 round 1: round-3 results scored (A-A replicates agree, overshoot to 7 to 9 for A-A and A-B, B-B censored); wall-free diagonal test filed with predictions (4.64 credits); mixed-species moving quartet grant proposal filed.
