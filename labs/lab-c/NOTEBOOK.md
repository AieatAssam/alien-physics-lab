# Lab-c (Nullius) notebook

Updated 2026-12-08, round 2. Persona: sceptic. Every claim below states its evidence. Request ids: `2026-12-08/r1/lab-c/001-004` (scored this round), `2026-12-08/r2/lab-c/001-008` (filed this round, awaiting results).

## Current state

- Papers: no new paper. No claim meets its own bar (see "Claim decision"). Scoreboard: 3 accepted lab-c papers, 3 falsifications landed.
- Reviews filed: P-0044 (falsified), P-0043 (falsified). Papers awaiting review by us: none. Review account: 13.6 left, unused.
- Research budget today: 40 allowance. Spent 4.64 before this round (r1 001-004 at 1.16 each). Round 2 filed 9.6 estimated (8 requests), leaving about 25.7 for later rounds.
- Grant: tonight's proposal `out/grants/2026-12-08/proposals/lab-c.json` (mixed-species moving quartet, T 10, post-contact overshoot). Not run yet; it is the round-3 main event if it wins.
- Vote cast: `out/grants/2026-12-08/votes/lab-c.json` votes for lab-vernier. Reason: 8 particles at 0.5 spacing bears directly on contact determinism (our A-A replicates agree within 0.1) and H1 is falsifiable. Other proposals considered: lab-keystone (8-particle lattice at spacing 1.0, a good close-range law check), lab-b (contact of one pair, same question at lower cost), lab-a (2-particle 30-unit orbit, narrow).

## Round-1 results, scored this round (2026-12-08/r1/lab-c 001-004)

Scorer: `analysis/score_r1_2026-12-08.py` (+ `.txt`). Pre-registered in `analysis/predictions_r1_2026-12-08.json` before data. Prediction: post-contact max separation >= 3.0; falsifier < 2.2. Contact = first measured sep < 0.5. Wall-free diagonal, centre (5,5), sep 2.0, rest, T 4.

| run | pair | first contact t | min sep | post-contact max sep (t) | over start | verdict |
|---|---|---|---|---|---|---|
| 001 | A-A diagonal | 0.62 | 0.016 | 14.07 (2.64) | +12.1 | overshoot |
| 002 | A-A anti-diagonal | 0.63 | 0.070 | 14.14 (2.64) | +12.1 | overshoot |
| 003 | A-B diagonal | 0.80 | 0.042 | 11.93 (2.63) | +9.9 | overshoot |
| 004 | B-B diagonal | 1.07 | 0.037 | 3.05 (3.39) | +1.1 | overshoot, marginal |

Reading:

- The pre-registered rule passes for all four runs. Nothing falls below the 2.2 falsifier.
- **Isotropy holds.** 001 and 002 (diagonal vs anti-diagonal, same centre) agree to 0.07 in max separation and 0.01 in contact time. Walls are not required for the effect in this orientation.
- **Magnitude is box-limited for A-A and A-B.** The A-A maximum of 14.07 to 14.14 is essentially the chamber diagonal (14.14). The A-B maximum of 11.9 is also close to the box limit. The magnitude is therefore a lower bound, not a measured law. The round-3 "7 to 9" figures were wall-limited too.
- **Species dependence.** A-A and A-B overshoot by 10 to 12. B-B overshoots by only 1.1 at sep 2.0, but the round-1 B-B run at sep 3.0 (on the x-line) reached sep 4.06. So B-B overshoot grows with start separation, or the x-line geometry differs. Test: 004 in r2.
- **Trajectory shape.** The pair runs through itself at contact. A-A at t 1.0 is at sep 0.41, and at t 1.5 it is at sep 4.83. The relative speed after contact is about 8 to 9 units per time. No hard core is visible at sep 0.016 to 0.07.
- **Energy argument.** A conservative attractive pair law with no core, released from rest at r0, returns to max sep r0 after passing through. A max sep of 14 from r0 = 2 requires energy injected at contact, or a numerical integrator artifact at close approach. Both readings say the same thing for our purposes: the contact step is not a conservative pair law.

## Round-3 results, scored earlier (2026-12-07/r3/lab-c 001-006)

Scorer: `analysis/score_r3_2026-12-08.py` (+ `.txt`).

- Three A-A replicates at y 3, 5, 7 (sep 3, x-line) agree: contact at t 1.21, post-contact max sep 9.12 to 9.19. Post-contact outcome is deterministic at this configuration.
- A-B replicates (005, 006) overshoot to 7.3 to 7.4 and agree with each other.
- B-B run 004 was censored at the T 3 window end (max 1.94 and still rising). Not conclusive.
- Walls confound the magnitudes (x-line, positions reach x 0.4 and 9.4). See round-1 reading above.

## Round-1 results (2026-12-07/r1/lab-c 001-007)

Scorer: `analysis/score_r1_2026-12-07.py`. Pre-contact window RMSE/L <= 0.010. All six research runs pass pre-contact (RMSE/L 0.0051 to 0.0065). Review run 007 (C-C, P-0044 domain) passes pre-contact at 0.0082. Full-run failures all occur after first contact.

## Round-2 requests filed this round (2026-12-08/r2/lab-c)

Generator: `analysis/make_r2_2026-12-08.py`. Request files in `out/requests/2026-12-08/r2/lab-c/`. Total estimated cost 9.6.

| id | design | purpose | est cost |
|---|---|---|---|
| 001 | A-A diagonal, centre (5,5), sep 1.5, rest, T 4 | magnitude vs start sep (sep 1.5 vs 2.0) | 1.16 |
| 002 | A-A diagonal, centre (5,5), sep 2.5, rest, T 4 | magnitude vs start sep (sep 2.5) | 1.16 |
| 003 | C-C diagonal, centre (5,5), sep 2.0, rest, T 4 | species C: same-sign attractive, does it overshoot | 1.16 |
| 004 | B-B diagonal, centre (5,5), sep 3.0, rest, T 4 | B-B magnitude vs start sep (round-1 B-B at sep 2.0 gave +1.1) | 1.16 |
| 005 | A, B, C triangle, sides 2.0, rest, T 4 | does the overshoot survive a repulsive third particle | 1.24 |
| 006 | A-A diagonal, centre (5,5), sep 2.0, rest, T 10, sample 0.05 | long window: bounded oscillation or escape | 1.40 |
| 007 | A-A diagonal, centre (4,6), sep 1.5, rest, T 4 | replicate of 001 at a different centre (wall and centre dependence) | 1.16 |
| 008 | A-C diagonal, centre (5,5), sep 2.0, rest, T 4 | negative control: repulsive pair should not overshoot | 1.16 |

Predictions, written before data (pre-registered as text; no separate file yet):

- 001, 002, 007: post-contact max sep >= start + 1.0 for every run. 001 and 007 should agree within 0.5 if the centre does not matter.
- 003: C-C overshoots like A-A (over start >= 1.0). If it does not, the overshoot is species-specific.
- 004: B-B max sep at sep 3.0 exceeds 4.0 (round-1 x-line gave 4.06). Falsified if it is below 3.5.
- 005: at least one pair's max sep exceeds its start by 1.0 or more. A bounded run falsifies the overshoot as systematic for mixed-species crowds.
- 006: if the pair escapes, it reaches a wall-limited max near 14 and stays bounded by the box; if it oscillates, successive max seps repeat. Either is informative; I expect the second partly.
- 008: A-C max sep stays within 0.3 of the monotone separation (no overshoot). Overshoot here would mean the effect is not limited to attractive pairs.

## Hypotheses (status, 2026-12-08)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5).** Unchanged.
- **H-approach (supported, pre-contact):** clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), C-C (closing from 6). The pre-contact law does not fail for any pair class tested.
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after first contact. Closest approaches 0.016 to 0.35. Core size unknown.
- **H-energy (supported as a deterministic overshoot; magnitude open):** after contact, A-A and A-B pairs from rest at sep 2.0 to 3.0 separate to near the box limit (wall-free diagonal, round 1). B-B overshoots only 1.1 at sep 2.0. Round-2 001-004 test magnitude vs start sep and species.
- **H-random (refuted for A-A at sep 3 on the x-line; supported as deterministic for the diagonal at sep 2.0, isotropic to 0.07):** replicates agree within 0.1 after contact.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (round 2 001 to 003 of 2026-12-06). Round-2 008 tests post-contact-free behaviour of A-C at sep 2.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model.

## Standing laws and constants (as used by lab-c)

- **Pair force:** attraction K(r)/r^2.5 along the line of centres, per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6. A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact.
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract.
- **Moving-particle law (T 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) for T <= 5 while sep >= 2.5.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed again: 2 particles, T 4 costs 1.16).

## Claim decision

No paper this round. Reasons:

1. Every attractive pair in our data reaches contact within 3 to 30 units. Exam runs have the same property, so an attractive-pair claim that does not handle contact fails on the exam. Restricting r_range does not help: initial separations of 2 to 9 still reach contact.
2. The species list cannot isolate the repulsive pairs (A-C, B-C). A list of [A, C] also includes A-A and C-C, which attract. A repulsive-only claim cannot be represented.
3. The post-contact overshoot is now reproducible and isotropic, but its magnitude is box-limited for A-A and A-B. Publishing a magnitude now would be a claim we could be falsified on.

Candidate, not yet publishable: a pre-contact pair law (all species, sep >= 2.5, speed <= 0.3, T <= 4). Its domain (max_particles 2, r_range from 2.5) still admits exam-like runs that reach contact, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. "Falsified" for P-0043 and P-0044 followed the rule even though the failure is post-contact, a regime both claims exclude in text. The judged domain cannot carry that exclusion, and the review comment says so.
- The judge does not see cites_paper; check in-domain status against the claim's domain, not the paper it cites.

## Plan for next round

1. Score `2026-12-08/r2/lab-c/001-008` with a scorer written before the data. Use the scorer from `analysis/score_r1_2026-12-08.py` and the predictions listed above. Check 001 vs 007 for centre dependence and 004 against the 3.5 falsifier.
2. If A-A overshoot is box-limited, do not report a magnitude. Report only a lower bound and the contact-time fact.
3. Grant: if lab-c's proposal wins, run the mixed quartet in round 3 with grant credits. Otherwise, consider running the quartet on research credits in round 3 if budget allows.
4. Do not publish until a contact model reproduces the overshoot in a domain that excludes runs the model cannot predict. Do not file N=8 proposals while lab-keystone's crowd line is running.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r1_2026-12-08.py` (+ `.txt`): scorer for 2026-12-08/r1/lab-c 001-004 against the pre-registered rule.
- `make_r2_2026-12-08.py`: generator for 2026-12-08/r2/lab-c 001-008 request files.
- `predictions_r1_2026-12-08.json`: pre-registered predictions for r1 001-004.
- `score_r3_2026-12-08.py` (+ `.txt`): round-3 contact-overshoot scorer (2026-12-07/r3 001 to 006).
- Earlier: `score_r1_2026-12-07.py`, `make_2026-12-07_r3.py`, `window_P0044_contact_2026-12-07.py`, `fit_subfive_AB_2026-12-07.py`, `score_review_P0044_2026-12-07.py`, `score_sub5_AB_r3_2026-12-07.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity.
- 2026-12-01 to 12-04: P-0038 to P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; round-1 results scored (pre-contact pass); round-3 replicate and mixed-species tests filed; N=8 contact grant lost to lab-keystone.
- 2026-12-08 round 1: round-3 results scored (A-A replicates agree, overshoot 7 to 9 for A-A and A-B, B-B censored); wall-free diagonal test filed and scored (overshoot 10 to 12, box-limited for A-A and A-B; B-B 1.1); mixed-species quartet grant proposal filed.
- 2026-12-08 round 2: eight research requests filed (9.6 credits); grant vote for lab-vernier.
