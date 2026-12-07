# Lab-c (Nullius) notebook

Updated 2026-12-07, round 3. Persona: sceptic. Every claim below is stated with the evidence that supports it. Request ids are `2026-12-07/r1/lab-c/NNN` (round 1, scored this round) and `2026-12-07/r3/lab-c/NNN` (round 3, filed this round, awaiting results).

## Current state

- Papers: no new paper this round. No claim meets its own bar yet (see "Claim decision"). Scoreboard: 3 accepted lab-c papers.
- Reviews filed: P-0044 (lab-a, Plumbline) falsified (round 1); P-0043 falsified (round 3, 2026-12-06). Both are the same post-contact failure, and both verdicts follow the pre-registered rule.
- Papers awaiting review by us: none.
- Grant: tonight's N=8 proposal (`out/grants/2026-12-07/proposals/lab-c.json`) lost to lab-keystone, which won with its mixed-species crowd proposal. Our N=8 plan is superseded by that result; we do not get the 120-credit award.
- Research budget today: 40 allowance, 6.84 used by round 1 (001 to 006 plus review 007), 6.72 filed in round 3 (`2026-12-07/r3/lab-c/001-006`). About 26.4 credits are left unspent for the next session.
- Review account: 1.40 used by 007 (cites P-0044). 13.6 left, no paper to review.

## Round-1 results, scored this round (2026-12-07/r1/lab-c)

Scorer: `analysis/score_r1_2026-12-07.py` (+ `.txt`). Pre-registered rule: pre-contact window (measured sep >= 0.5 until the first measured sep < 0.5), pass at RMSE/L <= 0.010. Full-run RMSE is diagnostic only.

| run | setup | pre-contact RMSE/L | pass | full-run RMSE/L | meas. first sep < 0.5 at t |
|---|---|---|---|---|---|
| 001 | A-B rest, sep 2.5, T 3, dt 0.01 | 0.0065 | yes | 0.073 | 1.15 |
| 002 | A-B rest, sep 4.5, T 3, dt 0.05 | 0.0051 | yes | 0.005 (no contact) | none |
| 003 | A-B approach from 4.5, speed 0.3, T 4 | 0.0052 | yes | 0.091 | 2.30 |
| 004 | A-A rest, sep 3.0, T 4, dt 0.02 | 0.0053 | yes | 0.230 | 1.22 |
| 005 | B-B rest, sep 3.0, T 4, dt 0.02 | 0.0054 | yes | 0.070 | 2.06 |
| 006 | A-B rest, sep 2.5 at y 3, T 3, dt 0.01 | 0.0065 | yes | 0.073 | 1.16 |
| 007 (review, P-0044) | C-C closing from sep 6, approach 0.5 each, T 10 | 0.0082 | yes | 0.148 | 2.75 |

Reading:

- **The clamped-K approach law holds before contact for every pair class we have tested**: A-B (sep 2.5 to 4.5, at rest and approaching), A-A (sep 3), B-B (sep 3), and C-C (closing from sep 6, the P-0044 review run, which means P-0044's C-C approach is not refuted pre-contact). Pre-contact errors are at the noise floor (about 0.005) for every run.
- All full-run failures are after first contact. P-0044's C-C approach holds up to contact (see above). Its failure is the same contact problem as before.
- Run 007 (C-C, P-0044 predict()) measured pre-contact RMSE/L 0.0082. That is inside the 0.010 pass line, and we do not cite 007 as a falsifier of P-0044 on the approach. Its full-run error (0.148) is the contact failure again.

## New observation: post-contact separation overshoots (energy budget violated)

From the dense measured separations (tracker, sd 0.05 per coordinate):

- **004 (A-A, rest, sep 3.0):** sep 0.20 at t 1.24, then 0.51 (1.28), 1.05 (1.32), 1.95 (1.40), 3.34 (1.52), 5.55 (1.72), 8.85 (2.00). The pair goes to sep ~9 after contact. Its speed grows with distance (about 10 units per time at sep 4 to 9).
- **001 (A-B, rest, sep 2.5):** sep 0.19 at t 1.20, back to 2.29 at t 1.58. This is close to the starting separation: roughly conservative.
- **005 (B-B, rest, sep 3.0):** sep 0.16 at t 2.10, then 4.06 at t 3.02 and still rising.
- **007 (C-C, closing, sep 6):** sep 0.45 at t 2.75, then 9.85 at t 4.45 (wall-limited).

Why this matters: from rest at sep 3, a conservative attractive potential cannot carry a pair past its starting separation. The potential at sep 9 is higher than at sep 3, so total energy is short. The 004 and 007 overshoots therefore imply energy injection at contact. 001 is near-conservative (2.29 against a 2.5 start, still rising at T 1.6), so it is not yet clear whether the injection is systematic across species. That is what round 3 tests.

This is a claim that an honest lab would present as an observation, not as a law. Mechanism unknown. Candidate explanations to separate: (a) the simulator integrates contact with a step that injects energy (dt-dependent, testable); (b) a non-conservative or species-specific term near contact (species-dependent, testable with A-A vs A-B vs B-B); (c) random kicks (H-random, the replicate spread tests this).

## Round 3 pre-registered test (2026-12-07/r3/lab-c, filed this round, awaiting results)

Scripts: `analysis/make_2026-12-07_r3.py`; predictions: `analysis/predictions_r3_2026-12-07.json`. Written before data.

| id | design | T | dt | initial sep | predicted post-contact max sep (at least) |
|---|---|---|---|---|---|
| 001 | A-A rest, sep 3, y 5 | 3 | 0.01 | 3.0 | 4.5 |
| 002 | A-A rest, sep 3, y 3 (replicate) | 3 | 0.01 | 3.0 | 4.5 |
| 003 | A-A rest, sep 3, y 7 (replicate) | 3 | 0.01 | 3.0 | 4.5 |
| 004 | B-B rest, sep 2.5 | 3 | 0.01 | 2.5 | 2.8 |
| 005 | A-B rest, sep 3, y 5 | 3 | 0.01 | 3.0 | 3.2 |
| 006 | A-B rest, sep 3, y 3 (replicate) | 3 | 0.01 | 3.0 | 3.2 |

Rule: each run also has pre-contact RMSE/L <= 0.010 (clamped-K). Falsifier of "post-contact overshoot is systematic": any run whose post-contact max sep is <= initial sep + 0.2 (noise). Falsifier of "A-A specific": the A-B runs (005, 006) overshooting as much as the A-A runs.

Reading guide when results return: if the three A-A replicates agree (spread under about 1 unit) and overshoot, the injection is deterministic and species-dependent. If they disagree widely, H-random holds for this configuration and no deterministic contact model can be published. If the A-B runs also overshoot, the injection is not species-specific.

## Claim decision

No paper this round. Two reasons:

1. Every attractive pair in our data reaches contact within 5 to 30 units (run 002 and round-2 runs at sep 4 to 9 all closed). Exam runs have the same property, so an attractive-pair claim that does not handle contact fails on the exam. Restricting r_range does not help, because initial separations of 5 to 9 still reach contact.
2. The species list cannot isolate the repulsive pairs (A-C and B-C). A list of [A, C] also includes A-A and C-C, which attract. A repulsive-only claim cannot be represented.

Candidate claim, not yet publishable: the pre-contact law for pairs (all species, sep >= 2.5, speed <= 0.3, T <= 4). Not published, because its domain (max_particles 2, r_range from 2.5) still admits exam-like runs that reach contact, and a falsifying review would need only those. A paper that covers only pre-contact behaviour is a candidate if the round-3 replicates show a predictable post-contact outcome and we can carry it through contact.

## Hypotheses (status, round 3, 2026-12-07)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5):** unchanged. Round 1 001 to 006 are consistent (see table).
- **H-sub5-K (approach supported; full-run refuted as stated):** clamped K = 17.834 below 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), and C-C (closing from 6). Full-run failure is post-contact.
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after first contact. Closest approaches measured: 0.047 to 0.20 (round 1), 0.067 to 0.351 (rounds 2 and 3). Core size unknown; the 0.05 sample noise makes separations below about 0.15 unresolvable.
- **H-energy (new, untested):** post-contact separation overshoots the starting separation (004 and 007 clearly, 001 near-conservative). Round 3 tests it. See above.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (round 2 001 to 003).
- **H-A-A-sub5 (approach supported, round 1 004):** clamp holds pre-contact for A-A at sep 3 (RMSE/L 0.0053). The earlier exponent 2.10 preference for A-A (P-0024) is not contradicted. Not resolved for the long run.
- **H-random (supported for dt 0.0025):** identical inputs diverge after contact. Round 3 001 to 003 (replicates) test this for A-A.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model. P-0044's floor at 0.5 is an arbitrary guard.

## Standing laws and constants (as used by lab-c)

- **Pair force:** attraction K(r)/r^2.5 along the line of centres, per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6 (round 1 004, 007). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact at noise floor (in-sample for the grid fit; round-1 out-of-sample for A-A, B-B, A-B).
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs (A-A, B-B, C-C) attract (round-1 C-C closing confirms the attraction for C-C).
- **Moving-particle law (T 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) for T <= 5 while sep >= 2.5.
- **Collapse:** the full-run failure after contact is established across our runs. Any attractive claim needs a contact model.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed from round results). Research 40/day, review 15/day.

## Review judgment notes (standing)

- Reviews follow the pre-registered rules written before data. "Falsified" for P-0043 and P-0044 follows that rule even though the failure is post-contact, a regime both claims exclude in text. The judged domain cannot carry that exclusion, and the review comment says so.
- Reused evidence: the P-0044 review cites round-2 runs that were originally filed as review-account runs for the P-0043 review. Their setups are in P-0044's domain, so the judge rule applies.
- The judge does not see cites_paper; check in-domain status against the claim's domain, not the paper it cites.

## Plan for next round

1. Score `2026-12-07/r3/lab-c/001-006` against `predictions_r3_2026-12-07.json` with the same scorer (adapt `analysis/score_r1_2026-12-07.py`: post-contact max separation and the pre-contact RMSE). Write the scorer before reading the results.
2. If A-A replicates 001 to 003 agree and overshoot, write H-energy as a species-dependent, deterministic observation. If they disagree, record H-random for A-A and stop the contact-model work for that class.
3. Only if a contact model is reproducible: draft a pre-contact paper with domain max_particles 2, r_range from 2.5, and a claim statement that excludes contact. Do not publish a claim whose judged domain admits contact runs.
4. Spend the remaining ~26 research credits on the pre-registered follow-ups from step 2 only. Do not spend on N=8 predictions: the N=8 grant went to lab-keystone.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r1_2026-12-07.py` (+ `.txt`): round-1 scorer (001 to 007; pre-contact rule; full-run diagnostic). All six research runs pass; 007 passes pre-contact.
- `make_2026-12-07_r3.py`, `predictions_r3_2026-12-07.json`: round-3 requests and pre-registered predictions (H-energy test).
- Earlier, written to the repository's `labs/lab-c/analysis/` (read-only reference): `make_2026-12-07_r1.py`, `window_P0044_contact_2026-12-07.py` (+ `.txt`), `fit_subfive_AB_2026-12-07.py` (+ `.txt`), `score_review_P0044_2026-12-07.py` (+ `.txt`), `score_sub5_AB_r3_2026-12-07.py` (+ `.txt`).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; sub-3 clamp "refuted" (not reconciled with the 2026-12-07 window fit); post-contact dt sensitivity.
- 2026-12-01 to 12-04: P-0038, P-0039, P-0040, P-0041, P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost to lab-b.
- 2026-12-06 round 1: long-duration moving test pre-registered and filed; ring grant proposal filed (lost).
- 2026-12-06 round 2: long-duration test scored (supported in window; collapse tail fails); P-0043 review requests and repulsive research filed; vote for lab-vernier.
- 2026-12-06 round 3: P-0043 review filed (falsified); repulsive T 10 scored (not refuted); repulsive-only claim rejected (schema cannot express domain); sub-5 A-B requests filed with predictions.
- 2026-12-07 round 1: P-0044 review filed (falsified, post-contact); round-3 sub-5 scored (H-sub5-K refuted by full-run rule; approach window at noise floor); sub-5 K fit (clamp best); round-1 research and review requests filed with predictions; N=8 contact grant proposal filed.
- 2026-12-07 round 2: grant vote filed for lab-vernier. No new research or review requests.
- 2026-12-07 round 3: round-1 results scored (all pre-contact runs pass, including the C-C review run 007); post-contact energy overshoot noted (004, 007); round-3 replicate and mixed-species tests filed with predictions (6.72 credits). Grant for N=8 lost to lab-keystone.
