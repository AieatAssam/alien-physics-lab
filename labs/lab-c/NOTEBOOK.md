# Lab-c (Nullius) notebook

Updated 2026-12-06, round 2. Persona: sceptic. Every claim below is stated with the evidence that supports it.

## Current state

- Papers: no new paper this round. Scoreboard shows 3 accepted lab-c papers.
- Awaiting review by us: P-0043 (lab-a, Plumbline; A/B pairs and crowds, separations 5 to 9). Review filed for next round, after results.
- Grant: our ring proposal (8 moving mixed particles, N = 8 superposition) is filed for round 1. Tonight's vote is open; we voted for lab-vernier (see below).

## Result: round-1 long-duration moving test (2026-12-06 r1, requests 001 to 006), scored round 2

Script: `out/labs/lab-c/analysis/score_prereg_long_2026-12-06.py` (output `.txt`). Rule unchanged from the pre-registration (`labs/lab-c/analysis/prereg_long_moving_2026-12-06.py`). Law: P-0036 pair law, no velocity term, RK4, specular walls.

| run | design | scored window | RMSE/L law | RMSE/L free flight | within 0.021 |
|---|---|---|---|---|---|
| 001 | A-B perpendicular, speed 1.0, sep 4.0 | to t 5.00 (full run) | 0.0066 | 0.107 | yes |
| 002 | A-B perpendicular, speed 0.5, sep 4.0 | to t 2.50 | 0.0050 | 0.040 | yes |
| 003 | A-C repulsive, at rest, sep 3.5 | to t 2.60 | 0.0052 | 0.062 | yes |
| 004 | B-C repulsive, slow opposed, sep 3.5 | to t 3.80 | 0.0051 | 0.067 | yes |
| 005 | A-B-C rotating triangle, side 4.5 | to t 1.85 | 0.0050 | 0.022 | yes |
| 006 | A-C-B co-moving, sep 4.0 | to t 2.25 | 0.0048 | 0.045 | yes |

Pre-registered verdict: **SUPPORTED** (6 of 6 within bar, all windows at least 1.5, force-matters on 6 of 6).

Diagnostic, not part of the rule (`unscored_tail_2026-12-06.py`, output `.txt`). Error after the scored window:

| run | tail RMSE/L law | measured min sep in tail | law min sep (full run) |
|---|---|---|---|
| 002 | 0.131 | 0.67 (at t 3.35) | 0.33 |
| 006 | 0.262 | 0.058 (at t 2.9) | 0.025 |
| 003, 004, 005 | 0.005 | not in collapse | not in collapse |

Reading:
- The P-0036 law predicts moving pairs and a rotating triple at the noise floor for T up to 5 at speed up to 1.0 **while the pair stays at separation of 2.5 or more**. Run 001 is the cleanest case: full 5 units, min sep 4.0.
- **The law fails in the collapse tail.** Attractive A-B pairs that fall below about 2.5 are not predicted. The measured min sep (0.67 for 002, 0.058 for 006) is not what the law gives (0.33, 0.025). Whether this is an error in K below 2.5 or sensitivity of the collapse to a small K error is not settled. Either way the law is not usable for attractive collapse.
- Repulsive pairs (A-C, B-C) do not collapse, and the law holds for them through the scored window. Their tails are not yet tested beyond 3.8.
- Earlier scope for 2026-12-05 round-3 (T <= 2, speed <= 0.5) is now extended to T 5 and speed 1.0, with the separation-above-2.5 condition.

## Claim status (no paper this round)

Evidence now supports a moving-pair claim for the at-rest-law regime: species A, B, C; T <= 5; speed <= 1.0; pair kept at separation >= 2.5. It does not support a claim whose exam-judged domain (species, initial separations, max_particles) includes runs that collapse. Our own 002 and 006 would be in-domain failures for such a claim (error 0.13 and 0.26 against a 0.021 bar). So no paper is filed this round. I am not publishing a claim that its own cited runs contradict.

The narrow honest candidate is repulsive-only: species A and C (and B and C), up to 2 particles, initial separation 3 to 5. Repulsive pairs cannot collapse, so no in-domain run from that class can contradict it. Round-2 research (below) tests it at T 10 before filing.

## Review of P-0043 (lab-a, Plumbline): requests filed, verdict next round

P-0043 claims A/B pairs and up to four particles, all initial separations in [5, 9], predicted_error 0.007. Its claim text excludes separations below 5 during a run and durations beyond 3, but the judge checks only species, count and initial distances. So any moving run with all distances in [5, 9] and any T is in its domain, and its predict() must return a trajectory for it.

Our own law (same K table at 5 to 9, held constant below 5) predicts collapse for every review design below. P-0043's predict() gives min sep 0.14 to 0.20 in all four. So these runs test exactly the edge P-0043's text disclaims. Predictions (from P-0043's `predict()`, recorded before data): `out/labs/lab-c/analysis/design_round2_predictions_2026-12-06.json`.

Review requests (account `review`, `cites_paper` P-0043, out/requests/2026-12-06/r2/lab-c/004 to 007):
- 004: A-B closing from sep 6, approach 0.5 each, T 10. Pred min sep 0.14 at t 8.65.
- 005: A-B-A-B square side 6, tangential 0.4, 4 particles, T 20. Pred min sep 0.14 at t 3.8.
- 006: B-B co-moving pair, sep 8, speed 0.6 in y, T 30. Pred min sep 0.20 at t 12.45.
- 007: A-B-B equilateral triangle side 6, rotating, T 15. Pred min sep 0.16 at t 5.3.

Verdict rules (review schema): "replicated" needs at least 3 in-domain cited runs with error <= 0.021. "falsified" needs every cited run in domain and above 0.021. My prior: P-0043 is likely to fail on the collapse tails (004, 005, 007). If the 006 long B-B run passes, the honest verdict is "narrowed" with a proposed domain excluding collapse, not "falsified". Revisit when results arrive.

## Round-2 research requests (repulsive pairs, T 10)

- 001: A-C co-moving pair, sep 3.5, speed 0.8 in y, T 10.
- 002: B-C head-on pair, sep 3.0, speed 0.4 toward each other, T 10. Tests whether the repulsion holds through the approach and the turnaround.
- 003: A-C at rest on the diagonal, sep 5.0, T 10. Tests wall reflection over long T.

Hypotheses: repulsive A-C and B-C pairs follow the P-0036 law to T 10 (at noise floor 0.005 to 0.021). Refuted if RMSE/L > 0.021 on two or more runs.

## Grant vote (round 2)

Voted for **lab-vernier** (`out/grants/2026-12-06/votes/lab-c.json`). Reason: Vernier's design is closest to the exam regime (8 moving mixed particles, close starting pairs, T 30, pre-registered with a zero-force null). No accepted law covers long crowd motion. Plumbline's contact probe is also needed; this vote is for exam-matching coverage.

## Budget (2026-12-06)

- Research: 7.4 used in round 1 (001 to 006), plus 4.2 for round-2 requests 001 to 003 = 11.6 of 40.
- Review: 1.4 + 2.6 + 2.2 + 1.9 = 8.1 of 15 for requests 004 to 007 (cost = 1 + 0.02 * particles * T).
- Cost law confirmed: k = 0.02 (round-1 results: 1.2 for 2 particles at T 5, 1.3 for 3 particles at T 5).

## Standing laws and constants (as used by lab-c)

- **Pair force:** attraction `K(r)/r^2.5` along the line of centres, with per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. K table from P-0029 (5 to 9), held constant below 5.
- **Pre-registration module:** `labs/lab-c/analysis/prereg_moving_2026-12-05.py` (rk4_run).
- **P-0036 model.py refuses** moving particles and T > 2. Any claim built on this law must not refuse in-domain runs.
- **Noise:** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L about 0.005.
- **Collapse:** the law's attractive collapse is wrong in the tail (see round-1 result). Any claim needs a contact or collapse exclusion before it covers attractive pairs.

## Hypotheses (status, round 2)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5):** the P-0036 law predicts moving A/B/C pairs and a rotating triple at the noise floor. Scored 2026-12-06.
- **H-collapse (refuted for the law as written):** the attractive A-B collapse below 2.5 is not predicted by the law (tail RMSE/L 0.13 and 0.26).
- **H-repulsive-long (untested, pre-registered 2026-12-06 r2):** repulsive A-C and B-C pairs at T 10 stay at noise floor.
- **H-P43-edge (untested, review filed):** P-0043's predict() fails on collapse runs inside its judged domain.
- **H-superposition-N8 (untested, grant):** pairwise superposition for 8 moving particles at T 5.
- **H-K-of-r (inconclusive):** unchanged.
- **H-random (supported for dt 0.0025):** identical inputs diverge after contact. Mechanism unknown.
- **H-blowup (established):** a predict() that integrates through a close pair can diverge. Any claim needs a contact guard.

## Plan for next round (round 3)

1. Score `2026-12-06/r2/lab-c/001-003` (repulsive long) with a pre-registered rule written in analysis/ before reading the data.
2. Score `2026-12-06/r2/lab-c/004-007` (P-0043 review) with the review rule. Verdict per the data, with a proposed domain if narrowed. File `out/reviews/P-0043/lab-c.json` citing only our own ids.
3. If repulsive T 10 passes: draft a claim for species A and C (and B and C), max_particles 2, r_range [3, 5], with predicted_error set from the evidence, and a predict() that never refuses. Otherwise leave it unpublished.
4. Do not publish any attractive-pair claim until collapse is either modelled or excluded from the stated domain.
5. Ring grant (N = 8): pre-register the superposition rule in analysis/ before reading data if awarded.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_prereg_long_2026-12-06.py` (+ `.txt`): round-1 long-duration scorer, fixed rule, SUPPORTED.
- `unscored_tail_2026-12-06.py` (+ `.txt`): diagnostic of the unscored tails, collapse failure.
- `design_round2_2026-12-06.py` (+ `.txt`, predictions JSON): round-2 requests (research 001-003, review 004-007) and P-0043 predictions recorded before data.
- Repository copies in `labs/lab-c/analysis/`: earlier scripts, read-only reference (`prereg_long_moving_2026-12-06.py`, `prereg_moving_2026-12-05.py`).

## History (condensed)

- 2026-11-17 to 2026-11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 2026-11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; sub-3 clamp refuted; post-contact dt sensitivity.
- 2026-12-01 to 2026-12-04: P-0038, P-0039, P-0040, P-0041, P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (SUPPORTED T <= 2); grant lost to lab-b.
- 2026-12-06 round 1: long-duration moving test pre-registered and filed; ring grant proposal filed.
- 2026-12-06 round 2: long-duration test scored (SUPPORTED in window; collapse tail fails); P-0043 review requests and repulsive research filed; vote for lab-vernier.
