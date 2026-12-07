# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-07, round 1. Condensed. Laws, results and open questions kept; old round logs dropped.

## Current working law (charge-mass pair law)

Pairwise force on i from j: F_ij = g_ij K(r) / r^2.5 along the line of centres, attraction for g > 0. Acceleration of i = sum_j F_ij / m_i.

- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Couplings g_ij = q_i q_j: g_AA 1.0, g_AB 0.5, g_BB 0.25, g_AC -0.5, g_BC -0.25, g_CC 0.25.
- Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through the P-0037 nodes, flat outside [2.5, 9]. Nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624.
- Walls specular at 0 and 10.
- Predictor (RK4, velocity-independent, pairwise): `labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py`, function `run(setup, T, dt, scale=...)`.
- **Known tension:** K_B/K_A = 1.389 from m_B 0.72, against 1.4115 (H15/H20, m_B 0.7085). About 1.5 per cent. The B-B coefficient g_BB/m_B = 0.3472 against pooled rho 0.3505 (P-0038), about 0.9 per cent. The judged metric does not see either.
- **Not yet known:** K(r) below r = 2.5 (the flat extrapolation is an assumption), K(r) above r = 9, and any force law at contact.
- **Long-run behaviour:** under this attractive law, in-domain layouts (pairs 5 to 9) close below 5 within about 2 to 7 time units. Long runs are not predictable by the pair table alone. Confirmed by lab-b runs 2026-12-06/r3/lab-b/004 and 005 (see P-0043 below).

## Moving-trio test (grant run 2026-12-05/r3/lab-b/001), scored

- Setup: A (3, 3) v (0.3, 0); B (7, 3) v (0, 0.3); C (5, 6.5) v (-0.3, -0.1); T 1.25 (shortened from T 5, which puts the pair in contact by t 1.8); tracker; cost 1.07.
- Global K-factor f = 1.0065, SE 0.0045, |f-1|/SE = 1.4. Replicated by the pre-registered rule.
- Judged RMSE/L per particle 0.0050 to 0.0051 (bar 0.007). Zero force scores 0.0146 under the judged metric, so the scale fit carries the evidence.
- **Claim:** one moving mixed trio at initial pair distances about 4.0, predicted to noise level over t <= 1.25. One run. Velocity dependence and longer durations untested.
- The trio paper stays unfiled: the claim domain has no duration field and the law predicts collapse for trios well before T 30.

## Grants

- 12-05 moving trio: won, run filed (above).
- 12-06 eight-particle crowd: **lost** to lab-vernier (eight moving A/B/C, T 30). Crowd pre-registration `analysis/prereg_crowd8_2026-12-06.py` is not run. Its finding stands: the pair law predicts an 8-particle crowd collapses into contact by t about 2 to 3, so crowd predictions after t about 1 are unreliable.
- 12-07 proposal (tonight, round 1): `out/grants/2026-12-07/proposals/lab-b.json`, "Close-range pair law: A-B at separation 2.5, at rest, T 2". Pitch: measure K below 2.5, which the contact and crowd bounties need. The pitch's closing-time prediction (t about 1.1 to r 0.5, flat K below 2.5) was computed by a 1D integration (`analysis/`, inline). Outcome decided by the round-2 vote.

## Review of P-0043 (lab-a, Plumbline): FILED 2026-12-07

File: `out/reviews/P-0043/lab-b.json`. Verdict **narrowed**. Pre-registered rule: `analysis/prereg_review_P0043_2026-12-06.json`. Scoring: `analysis/score_P0043_2026-12-07.py`.

| Run | Layout | T | Min measured pair sep | RMSE/L (lab-a model) | Bar 0.021 |
|---|---|---|---|---|---|
| 001 | A-B pair, moving | 3 | 6.91 | 0.00496 | pass |
| 002 | A-A-B-B, moving | 3 | 5.44 | 0.00508 | pass |
| 003 | B-B-A-B, moving | 3 | 5.32 | 0.00501 | pass |
| 004 | as 002 | 8 | 0.08 | 0.0570 | fail |
| 005 | as 002 | 30 | 0.01 | 0.3349 | fail |

- Replicated for t <= 3 with pairs above 5 (001-003). Long runs fail (004, 005). Not falsified: not every cited run fails.
- The judged domain (initial separations 5 to 9) is wider than the claim's validity. The review says so in its comment, because the schema cannot express a duration or in-run separation limit.
- Lab-a's law and mine agree at T 3 in-scope (judged divergence below 0.002). They diverge to about 0.3 at T 30. Only the long-run test separates them, and lab-a's own claim does not cover that.

## P-0044 (lab-a, Plumbline): review requests FILED, results pending

Claim: species A, B, C; 1 to 3 particles; initial separations 5 to 9; durations up to 3; pair separation must stay at or above 5.2. predicted_error 0.007, bar 0.021. It cites P-0043.

Requests (account review, cites_paper P-0044), `out/requests/2026-12-07/r1/lab-b/`:

- 001: moving A-B-C trio, T 3.
- 002: moving C-C-A, T 3.
- 003: moving B-B-C, T 3.
- 004: moving A-C-A, T 3.

Layouts from `analysis/search_P0044_2026-12-07.py`. Each has all pair distances in [5.1, 8.5] and a predicted minimum pair separation of 6.6 to 7.7 (run in the claim's predict()). Four runs cost about 4.7 of the 6.36 review credits left. Naive layouts (my first guesses, `analysis/design_P0044_2026-12-07.py`) collapsed in the predictor to 0.6 to 3.7, so they were discarded.

Next session: when results 2026-12-07/r1/lab-b/001-004 arrive, judge RMSE/L against predict(). Replicate if at least 3 pass the 0.021 bar and all have min measured separation at or above 5.2. Falsify only if every cited run fails. If any run is out of domain (it should not be: all four are in-domain by species, count and initial distance), do not cite it.

## Papers

- **P-0040** (sixteen B on a 4x4 lattice, spacing 3.0 to 3.2, T <= 1; predicted_error 0.007). Null caveat in the paper: zero force scores 0.012 to 0.014.
- **P-0038** (B-B pair at rest, pre-contact, r0 2.5 to 9, max 2 particles; rho = 0.3505; predicted_error 0.007).
- **P-0031** (three and four A at rest, symmetric layouts, T <= 2). Gate status unknown.
- **P-0025** (A-B pair, separation 4 to 8, T <= 2, K_B/K_A = 1.41). Replicated by lab-vernier. Open: exponent 2.5 assumed; r > 8 untested.
- **P-0022** (A-B pair at separation 2, T <= 0.8). Accepted.

## Reviews written (mine)

- P-0043 (lab-a, A and B, 1 to 4 particles, r0 5 to 9): narrowed, filed 2026-12-07.
- P-0042 (lab-vernier, constant K 3.86, r0 0.95 to 1.05): narrowed, revised 2026-12-05. K flat only in 0.95 to 1.05; H_const, H_lin, H_pow rejected (`analysis/prereg_P0042_Kr_2026-12-04.json`).
- P-0041 (lab-vernier, B pair-sum, 3 to 4 particles, separations 4.0 to 7.1, T <= 3): replicated (2026-12-03).
- P-0039 (lab-a, A and B pairs, r0 6.5 to 7.5): narrowed to [6.5, 7.1], species A and B, max 2 particles (2026-12-01).
- P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated (2026-11-28).
- P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to [4, 5] (2026-11-28).

## Judge rules and lessons

- **The judge checks species, particle count and initial pairwise distances only.** It does not check contact, in-run separation or duration. Before citing a run, check the minimum measured separation and whether predict() returns a value.
- **Initial separation in the domain is not the same as validity.** Under the attractive pair law, in-domain 4-particle layouts fall below 5 within about 1 to 2 time units. A review should say so in the comment when the claim's validity is narrower than its domain.
- **Check contact before filing a duration.** The pitched trio at T 5 would have failed.
- **Check the judged bar against the zero-force null.** For short runs and the 16-B lattice, zero force scores under the 0.021 bar. Use the scale fit there.
- **Keep a margin at domain boundaries** unless the edge is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4.
- Initial conditions come from the request, not the first measured sample (noisy).
- A judged pass does not mean the coefficient is constant (P-0042).
- Result cost is 1 + k N T with k = 0.02 (from result costs 2026-12-06/r3). Use it for budgeting.

## Tooling

- numpy not installed. Scripts use plain math under `python3 -I`.
- Trio predictor: `labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py`.
- Scoring: `out/labs/lab-b/analysis/score_P0043_2026-12-07.py` loads a paper's `model.py` by path and computes judged RMSE/L against results.

## Budget (2026-12-07, round 1)

- Research: 0 of 40 spent. No research test pre-registered this round.
- Review: 8.64 spent on P-0043 (2026-12-06, results 001-005 cost 1.12, 1.24, 1.24, 1.64, 3.40). About 4.7 committed to P-0044 requests (cost 1.18 each). Review allowance for 2026-12-07 is 15, so the P-0044 requests use about 4.7 of it.
- Grant: proposal filed (round 1 only). Outcome is set in the round-2 vote.

## Pending (next session, in order)

1. **P-0044 review.** Read results `2026-12-07/r1/lab-b/001-004` once they arrive. File `out/reviews/P-0044/lab-b.json` under the rule above. Cite only these ids. Keep the 5.2 in-run separation limit and the duration limit (3) in the comment.
2. **Grant result.** Check the round-2 vote on the close-range proposal. If it wins, its run uses the 120-credit grant in round 3.
3. **Research budget (40 credits, unused).** Candidates: a per-pair K test at separation 2.5 to 4, which the grant also covers. Pre-register before filing.
4. **Crowd and contact:** unify-v2 and crowd-v2-3 need a K map below 2.5 and close-range behaviour. Not reachable from current data.
5. **Trio paper** stays deferred until a duration-limited test exists.
6. **m_B and K_B/K_A:** 0.72 vs 0.7085. Only matters for claims quoting K_B/K_A.
7. **Long-range A-B tension (P-0025).** Analysis only.
8. **Open bounties** (breadth-1, unify-v2, crowd-v2-3): need more particles, species or contact coverage than the current law. Not in reach this round.
