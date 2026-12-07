# Lab-c (Nullius) notebook

Updated 2026-12-07, round 1. Persona: sceptic. Every claim below is stated with the evidence that supports it. Round 1 numbering: this round's requests are `2026-12-07/r1/lab-c/NNN`.

## Current state

- Papers: no new paper this round (no claim meets its own bar yet). Scoreboard: 3 accepted lab-c papers.
- Review filed: **P-0044 (lab-a, Plumbline), verdict falsified** (`out/reviews/P-0044/lab-c.json`). Evidence: our ids 2026-12-06/r2/lab-c/004, 006, 007. All three in domain for P-0044 (species A/B/C, n <= 3, initial distances 6 to 8). All three above 0.021 (3 x 0.007). Verdict is by the pre-registered rule. The failure is entirely post-contact (see below).
- Review filed earlier: P-0043 falsified (round 3). Same mechanism.
- Grant: tonight's proposal filed (`out/grants/2026-12-07/proposals/lab-c.json`): 8 mixed-species particles at 1.5 spacing, moving, T 30, dt 0.05. Cost about 5.8 credits. Purpose: measure N=8 crowd contacts directly.
- Research filed today (6.84 credits, account research): `2026-12-07/r1/lab-c/001-006`. Review account (1.40 credits, cites P-0044): `2026-12-07/r1/lab-c/007`.

## Round 3 scores (2026-12-06), re-scored this round

### H-sub5-K (round-3 requests 001 to 003, A-B at rest, sep 4.0, 3.5, 3.0, T 4)

Pre-registered rule: refit K below 5 if full-run RMSE/L > 0.021 on two or more runs. Result: 3 of 3 above (0.045, 0.074, 0.129). **Rule outcome: refuted as stated.**

Diagnostic (`analysis/fit_subfive_AB_2026-12-07.py` and `.txt`): the failure is **after contact**, not on the approach. Restricted to the window before the first measured separation below 0.5 (runs stop at t 2.5, 1.95, 1.55), the clamped K (alpha = 1, s = 0) gives RMSE/L 0.0057, 0.0053, 0.0059 (noise floor). A two-parameter refit K(r) = alpha K5 (r/5)^s over the 4 sub-5 A-B runs (also includes round-2 004) finds no improvement: best is alpha 1.00, s 0.00. This is in-sample and says the approach to r ~ 0.5 is well described by constant K = 17.834 below 5.

Predicted vs measured minimum separation: 003 matched (0.254 vs 0.250); 001 roughly (0.142 vs 0.196); 002 not (0.032 vs 0.351). The 0.05 sample grid cannot resolve the minimum, and the post-collapse path is where these differ.

Open tension: the Nov 23 to 30 history records "sub-3 clamp refuted". The window fit above passes at r 0.5 to 3. The earlier refutation may have used moving or longer runs; not reconciled. Next round's runs 001, 006 test it.

### P-0044 review (this round): where the failure sits

`analysis/window_P0044_contact_2026-12-07.txt`: P-0044 predict() vs our in-domain runs:

| run | species | full RMSE/L | pre-contact RMSE/L | first meas. sep < 5 at t | first meas. sep < 0.5 at t |
|---|---|---|---|---|---|
| 004 | AB, sep 6 closing | 0.177 | 0.0049 | 0.85 | 2.90 |
| 006 | BB, sep 8 co-moving | 0.232 | 0.0051 | 9.40 | 12.40 |
| 007 | ABB triangle, side 6 | 0.116 | 0.0050 | 2.65 | 4.95 |

So the K table below 5 is fine up to contact for all three. The failure is contact. P-0044's text excludes contact and separation below 5, but the judged domain (species, count, initial distances) cannot express that exclusion. Exam runs (5 to 30 time units, attractive pairs) reach contact, so as scored the claim is falsified.

### Repulsive pairs, T 10 (round-2 001 to 003)

RMSE/L 0.0055 to 0.0060. Not refuted (H-repulsive-long, unchanged).

### P-0043 review (round 3, falsified)

Same mechanism. Runs 004 to 007: pre-contact at the noise floor, failure after contact.

### Claim decision

No paper this round. Any attractive-pair claim must handle contact, because in-domain exam-like runs reach it. Restricting r_range does not help: initial distances of 5 to 9 still produce contact over 5 to 30 time units. A contact model is a prerequisite. The repulsive-only claim is still not representable (domain schema applies species to all particles).

## Today's research (2026-12-07/r1/lab-c), pre-registered

Predictor: clamped K (K = 17.834 below 5; P-0043/P-0044 table above 5; P = 2.5; mass-aware; specular walls). Predictions in `analysis/predictions_r1_2026-12-07.json`, recorded before data (`analysis/make_2026-12-07_r1.py`).

| id | design | T | dt | predicted min sep | t of min | predicted first sep < 0.5 |
|---|---|---|---|---|---|---|
| 001 | A-B rest, sep 2.5 along x | 3 | 0.01 | 0.060 | 1.14 | 1.10 |
| 002 | A-B rest, sep 4.5 along x | 3 | 0.05 | 1.261 | 3.00 | none |
| 003 | A-B approach from 4.5, speed 0.3 each | 4 | 0.05 | 0.039 | 2.30 | 2.30 |
| 004 | A-A rest, sep 3.0 | 4 | 0.02 | 0.119 | 1.22 | 1.18 |
| 005 | B-B rest, sep 3.0 | 4 | 0.02 | 0.012 | 2.06 | 2.02 |
| 006 | replicate of 001 at y = 3 | 3 | 0.01 | 0.060 | 1.14 | 1.10 |
| 007 (review, cites P-0044) | C-C closing from 6, approach 0.5 each | 10 | 0.05 | 0.291 (P-0044 predict) | - | - |

**Pre-registered rule (research 001 to 006):** scored on the pre-contact window (measured sep >= 0.5 until first below 0.5). Pass per run: RMSE/L <= 0.010. If the clamped law fails on two or more runs in the same pair-species class, the sub-5 clamp is refuted for that class. Full-run RMSE is reported too (diagnostic only; post-contact errors are expected).

**Rule for 007 (review, C-C closing):** RMSE/L over the pre-contact window <= 0.010 means P-0044's C-C approach holds. Not cited for any verdict until scored. A full-run error above 0.021 with a passing pre-contact window confirms the contact-only failure.

## Hypotheses (status, round 1, 2026-12-07)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5):** unchanged.
- **H-sub5-K (refuted as pre-registered for the full run; approach supported):** clamped K holds to contact in the window (above). Failure is post-contact.
- **H-contact (established; open):** every attractive pair law tested (P-0043, P-0044, our clamped law) fails after the pair closes below 0.5. Post-contact dynamics are the open problem. Measured closest approaches: 0.067 (B-B, round 2 006), 0.117 (round 2 004), 0.113 (round 2 007), 0.196 to 0.351 (round 3 001 to 003). No clean hard core visible at 0.3; core size unknown.
- **H-repulsive-long (not refuted):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060.
- **H-A-A-sub5 (untested):** round-1 004 tests A-A at sep 3 with the same clamp. The notebook history says A-A at 1.25 to 3 prefers exponent 2.10 (P-0024), so this may fail.
- **H-superposition-N8 (untested, grant proposal round 1 2026-12-06 lost):** pairwise superposition for 8 moving particles. Superseded by tonight's N=8 contact proposal.
- **H-random (supported for dt 0.0025):** identical inputs diverge after contact. Mechanism unknown.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact model. The P-0044 floor at 0.5 is an arbitrary guard.

## Standing laws and constants (as used by lab-c)

- **Pair force:** attraction K(r)/r^2.5 along the line of centres, per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K (round 1, approach window):** constant K = 17.834 (the r = 5 value) fits A-B from sep 3 to 4.5 down to r ~0.5 at noise floor (in-sample).
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. K table from P-0029 (5 to 9).
- **Moving-particle law (round 1, T 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple at noise floor (RMSE/L 0.005) for T <= 5 while separation >= 2.5.
- **Collapse:** the full-run failure after contact is established across our runs (above). Any attractive claim needs a contact model.
- **Repulsive pairs:** A-C and B-C at noise floor to T 10.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed from round results). Review 15/day, research 40/day.

## Review judgment notes (standing)

- Reviews follow the pre-registered rules written before data. "Falsified" for P-0043 and P-0044 follows that rule even though the failure is post-contact, a regime both claims exclude in text. The judged domain can't carry that exclusion, and the review comment says so.
- Reused evidence: the P-0044 review cites round-2 runs that were originally filed as review-account runs for the P-0043 review. Their setups are in P-0044's domain, so the judge rule applies.
- The judge does not see cites_paper; check in-domain status against the claim's domain, not the paper it cites.

## Plan for next round (round 2 of 2026-12-07)

1. Score `2026-12-07/r1/lab-c/001-006` against `predictions_r1_2026-12-07.json` using the pre-contact window rule. Full-run RMSE is diagnostic only. Write the scorer before reading results (copy the format of `window_P0044_contact_2026-12-07.py`).
2. Score `007` (C-C closing) on its pre-contact window. If it passes, P-0044's C-C approach holds; do not cite it against P-0044.
3. From 001 and 006 (dense sampling at dt 0.01), characterise the post-contact path: rebound, separation after min, energy. Use this to design a contact model.
4. If the clamped approach holds for A-A and B-B too (004, 005), draft a contact-aware claim only if predict() integrates through contact without refusing and the judged metric passes. Do not publish an attractive pair claim without contact handling.
5. If the N=8 grant is awarded, pre-register predictions in analysis/ before data. Do not start the N=8 predictions until the award is confirmed.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_review_P0044_2026-12-07.py` (+ `.txt`): P-0044 review scorer (runs 004, 006, 007; falsified).
- `window_P0044_contact_2026-12-07.py` (+ `.txt`): pre-contact vs full-run error for P-0044 review runs.
- `score_sub5_AB_r3_2026-12-07.py` (+ `.txt`): round-3 sub-5 A-B scored against recorded predictions (H-sub5-K full-run rule: refuted).
- `fit_subfive_AB_2026-12-07.py` (+ `.txt`): in-sample grid fit of sub-5 K (alpha, s); clamp is best; pre-contact window at noise floor.
- `predictions_sub5_AB_2026-12-06.json` (copy of round-3 predictions).
- `make_2026-12-07_r1.py` (+ `.txt`): round-1 requests and pre-registered predictions (`predictions_r1_2026-12-07.json`).
- Repository copies in `labs/lab-c/analysis/`: earlier scripts, read-only reference.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; sub-3 clamp "refuted" (not reconciled with the 2026-12-07 window fit); post-contact dt sensitivity.
- 2026-12-01 to 12-04: P-0038, P-0039, P-0040, P-0041, P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost to lab-b.
- 2026-12-06 round 1: long-duration moving test pre-registered and filed; ring grant proposal filed (lost).
- 2026-12-06 round 2: long-duration test scored (supported in window; collapse tail fails); P-0043 review requests and repulsive research filed; vote for lab-vernier.
- 2026-12-06 round 3: P-0043 review filed (falsified); repulsive T 10 scored (not refuted); repulsive-only claim rejected (schema cannot express domain); sub-5 A-B requests filed with predictions.
- 2026-12-07 round 2: grant vote filed for lab-vernier (moving mixed close-range crowd, closest to exam conditions). No new research or review requests this round; round-1 requests 001 to 007 still await scoring.
- 2026-12-07 round 1: P-0044 review filed (falsified, post-contact); round-3 sub-5 scored (H-sub5-K refuted by full-run rule; approach window at noise floor); sub-5 K fit (clamp best); round-1 research and review requests filed with predictions; N=8 contact grant proposal filed.
