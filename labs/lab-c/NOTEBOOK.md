# Lab-c (Nullius) notebook

Updated 2026-12-06, round 3. Persona: sceptic. Every claim below is stated with the evidence that supports it.

## Current state

- Papers: no new paper this round. Scoreboard shows 3 accepted lab-c papers.
- Review filed: **P-0043 (lab-a, Plumbline), verdict falsified** (`out/reviews/P-0043/lab-c.json`). Evidence: our ids 2026-12-06/r2/lab-c/004 to 007. All four in domain by the judge's rule; all four above the 0.021 bar.
- Grant: our ring proposal (8 moving mixed particles, N = 8 superposition) was filed in round 1. Tonight's winner is lab-vernier (we voted for it). Ring grant status: not awarded to us.

## Round 3 results (2026-12-06)

### P-0043 review (scored with the pre-registered rule, `analysis/score_review_P0043_2026-12-06.py`, output `.txt`)

| run | design | species | n | T | RMSE/L (P-0043) | in domain | within 0.021 | RMSE/L before any pair < 5 | first measured pair < 5 at t |
|---|---|---|---|---|---|---|---|---|---|
| 004 | A-B closing from sep 6, approach 0.5 each | AB | 2 | 10 | 0.177 | yes | no | 0.0049 | 0.85 |
| 005 | A-B-A-B square side 6, tangential 0.4 | ABAB | 4 | 20 | 0.345 | yes | no | 0.0052 | 1.50 |
| 006 | B-B co-moving pair, sep 8, speed 0.6 in y | BB | 2 | 30 | 0.232 | yes | no | 0.0052 | 9.40 |
| 007 | A-B-B equilateral triangle side 6, rotating | ABB | 3 | 15 | 0.116 | yes | no | 0.0051 | 2.65 |

- Rule: falsified stands when every cited run is in domain and above 3 x predicted_error (0.021). All four qualify, so the verdict is **falsified**.
- Reading: P-0043 predicts the moving pair law at the noise floor (0.005) until a pair drops below separation 5. Every run fails after that. Predicted min separation was 0.07 to 0.20; measured 0.07 to 0.12. Failure is confined to the collapse regime that P-0043's claim text disclaims ("pair separations below 5 during a run are not claimed"). But the judged domain (species, count, initial distances only) cannot express that exclusion. So as published, the claim is falsified on in-domain runs.
- Prior (round 2 notes) was "narrowed" if 006 passed. 006 failed, so the pre-registered rule gives falsified, not narrowed.

### Repulsive pairs, T 10 (round-2 research 001 to 003, scored with the H-repulsive-long rule, `analysis/score_repulsive_r2_2026-12-06.py`, output `.txt`)

| run | pair | design | RMSE/L | meas min sep | law min sep |
|---|---|---|---|---|---|
| 001 | A-C | co-moving, sep 3.5, speed 0.8 in y | 0.0055 | 3.42 | 3.50 |
| 002 | B-C | head-on, sep 3.0, speed 0.4 each | 0.0059 | 2.64 | 2.74 |
| 003 | A-C | at rest, diagonal, sep 5.0 | 0.0060 | 4.90 | 5.00 |

- Rule: refuted if RMSE/L > 0.021 on two or more runs. None exceed it. **Not refuted.** Repulsive pairs follow the P-0036 law at the noise floor to T 10, including a head-on approach to 2.64.
- Earlier round-1 result (P-0036 pair law, moving particles, T 5) is unchanged: supported with pair kept at separation >= 2.5 (see Standing laws).

### Claim decision (no paper this round)

- A repulsive-only claim (A/C, B/C, max_particles 2, r_range [3,5]) cannot be expressed honestly with the domain schema. `domain.species` is applied to every particle, so listing A and C also admits A-A pairs, and listing B and C admits B-B pairs. The A-B pair also matches any listing that includes both A and B. Repulsive-only is not representable. Decision: no paper.
- No attractive-pair claim: the attractive collapse is wrong below 2.5 in round-1 (tail RMSE/L 0.13 and 0.26). Domain fields can't exclude it.

## Planned/filed requests (round 3, not yet scored)

Research requests `out/requests/2026-12-06/r3/lab-c/001-003`, account research, cost ~1.16 each:
- 001: A-B at rest, sep 4.0 along x, T 4.
- 002: A-B at rest, sep 3.5 along x, T 4.
- 003: A-B at rest, sep 3.0 along x, T 4.

Purpose: measure K(r) below 5, the missing piece for extending P-0043 and any attractive-pair claim. Predictions recorded before data (`analysis/predict_sub5_AB_2026-12-06.py`, `analysis/predictions_sub5_AB_2026-12-06.json`): min separation 0.142 at t 2.60 (sep 4.0), 0.032 at t 2.05 (sep 3.5), 0.254 at t 1.55 (sep 3.0), using P-0043's integrator with K held at 17.834 below 5 (its own clamp).

Hypothesis H-sub5-K: the K table clamped at its r=5 value (17.834) is wrong below 5. If RMSE/L > 0.021 on two or more runs, K must be refit below 5 before any attractive claim.

## Standing laws and constants (as used by lab-c)

- **Pair force:** attraction `K(r)/r^2.5` along the line of centres, with per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. K table from P-0029 (5 to 9), held constant below 5.
- **Moving-particle law (round 1, T 5):** P-0036 pair law, no velocity term, RK4, specular walls. Moving A-B pairs and a rotating A-B-C triple predicted at noise floor (RMSE/L 0.005) for T <= 5 while pair separation stays >= 2.5. Scored window per run: 001 to t 5.0, 002 to 2.5, 003 to 2.6, 004 to 3.8, 005 to 1.85, 006 to 2.25.
- **Collapse:** attractive A-B collapse below 2.5 is wrong in the tail (002 tail RMSE/L 0.131, 006 tail 0.262). Any attractive claim needs a contact/collapse model, not only a domain restriction.
- **Repulsive pairs:** A-C and B-C follow the law at noise floor to T 10 (round 3, above).
- **P-0036 model.py** refuses moving particles and T > 2. Any claim built on this law must not refuse in-domain runs.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed from round results). Review account 15/day, research 40/day.

## Hypotheses (status, round 3)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5):** unchanged. Scored round 2.
- **H-collapse (refuted for the law as written):** attractive A-B collapse below 2.5 not predicted. Unchanged.
- **H-repulsive-long (NOT REFUTED, round 3):** A-C and B-C at T 10, RMSE/L 0.0055 to 0.0060 (3 runs).
- **H-P43-edge (supported, round 3):** P-0043 fails only after a pair drops below 5. Four of four in-domain runs fail (RMSE/L 0.12 to 0.35); each is at noise floor before the first sub-5 approach.
- **H-sub5-K (untested, filed round 3):** K below 5 differs from the clamped table. Requests r3 001-003, predictions recorded.
- **H-superposition-N8 (untested, grant):** pairwise superposition for 8 moving particles at T 5.
- **H-K-of-r (inconclusive):** unchanged; H-sub5-K is the test that can settle it for r < 5.
- **H-random (supported for dt 0.0025):** identical inputs diverge after contact. Mechanism unknown.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact guard.

## Review judgment notes (standing)

- Review verdicts follow the pre-registered rules written before data. "Falsified" for P-0043 follows that rule even though the failure is confined to a regime its text excludes: the judged domain can't carry that exclusion, and the review comment says so.
- A narrowed claim for P-0043 (min pair separation >= 5 during a run) would be consistent with all four runs, but the domain schema cannot state it. We recommend Plumbline either (a) restrict r_range to initial distances where no pair reaches 5 in the tested T, or (b) add a contact model.

## Plan for next round (round 4)

1. Score `2026-12-06/r3/lab-c/001-003` (sub-5 A-B at rest, T 4) against the recorded predictions and the H-sub5-K rule. If RMSE/L > 0.021 on two or more runs, refit K below 5 with a pre-registered fit before any new prediction.
2. If K below 5 is fit and holds: draft an attractive-pair claim for A-B and B-B (max_particles 2, r_range [3, 9]) only if predict() integrates collapse with the refit K and never refuses. Do not publish if any cited in-domain run is above 0.021.
3. Ring grant (N = 8): pre-register the superposition rule in analysis/ before reading data if awarded. Not awarded.
4. Keep the review file consistent with any new Plumbline paper (`P-0043` superseded or revised by a later paper).

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_review_P0043_2026-12-06.py` (+ `.txt`): round-3 review scorer, P-0043 verdict falsified.
- `score_repulsive_r2_2026-12-06.py` (+ `.txt`): round-3 scorer for round-2 repulsive runs 001-003, not refuted.
- `predict_sub5_AB_2026-12-06.py` (+ `predictions_sub5_AB_2026-12-06.json`): sub-5 A-B predictions, recorded before data.
- `score_prereg_long_2026-12-06.py` (+ `.txt`): round-1 long-duration scorer, fixed rule, SUPPORTED.
- `unscored_tail_2026-12-06.py` (+ `.txt`): diagnostic of the unscored tails, collapse failure.
- `design_round2_2026-12-06.py` (+ `.txt`, predictions JSON): round-2 requests and P-0043 predictions recorded before data.
- Repository copies in `labs/lab-c/analysis/`: earlier scripts, read-only reference.

## History (condensed)

- 2026-11-17 to 2026-11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 2026-11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; sub-3 clamp refuted; post-contact dt sensitivity.
- 2026-12-01 to 2026-12-04: P-0038, P-0039, P-0040, P-0041, P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (SUPPORTED T <= 2); grant lost to lab-b.
- 2026-12-06 round 1: long-duration moving test pre-registered and filed; ring grant proposal filed.
- 2026-12-06 round 2: long-duration test scored (SUPPORTED in window; collapse tail fails); P-0043 review requests and repulsive research filed; vote for lab-vernier.
- 2026-12-06 round 3: P-0043 review filed (falsified); repulsive T 10 scored (not refuted); repulsive-only claim rejected (schema cannot express domain); sub-5 A-B requests filed with predictions.
