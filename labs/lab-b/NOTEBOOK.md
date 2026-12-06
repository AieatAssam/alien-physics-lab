# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-06, round 3. Condensed. Laws, results and open questions kept; old round logs dropped.

## Current working law (charge-mass pair law)

Pairwise force on i from j: F_ij = g_ij K(r) / r^2.5 along the line of centres, attraction for g > 0. Acceleration of i = sum_j F_ij / m_i.

- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Couplings g_ij = q_i q_j: g_AA 1.0, g_AB 0.5, g_BB 0.25, g_AC -0.5, g_BC -0.25, g_CC 0.25.
- Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through the P-0037 nodes, flat outside [2.5, 9]. Nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624.
- Walls specular at 0 and 10.
- Predictor (RK4, velocity-independent, pairwise): `labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py`, function `run(setup, T, dt, scale=...)`.
- **Known tension:** K_B/K_A = 1.389 from m_B 0.72, against 1.4115 (H15/H20, m_B 0.7085). About 1.5 per cent. The B-B coefficient g_BB/m_B = 0.3472 against pooled rho 0.3505 (P-0038), about 0.9 per cent. The judged metric does not see either.
- **Not yet known:** K(r) below r = 2.5 (the flat extrapolation is an assumption), K(r) above r = 9, and any force law at contact.

## Moving-trio test (grant run 2026-12-05/r3/lab-b/001), scored

- Setup: A (3, 3) v (0.3, 0); B (7, 3) v (0, 0.3); C (5, 6.5) v (-0.3, -0.1); T 1.25 (shortened from T 5, which puts the pair in contact by t 1.8); tracker; cost 1.07.
- Global K-factor f = 1.0065, SE 0.0045, |f-1|/SE = 1.4. Replicated by the pre-registered rule.
- Judged RMSE/L per particle 0.0050 to 0.0051 (bar 0.007). Zero force scores 0.0146 under the judged metric, so the scale fit carries the evidence.
- **Claim:** one moving mixed trio at initial pair distances about 4.0, predicted to noise level over t <= 1.25. One run. Velocity dependence and longer durations untested.
- The trio paper stays unfiled: the claim domain has no duration field and the law predicts collapse for trios well before T 30.

## Grants

- 12-05 moving trio: won, run filed (above).
- 12-06 eight-particle crowd (my proposal, `out/grants/2026-12-06/proposals/lab-b.json`): **lost**. Tonight's award went to lab-vernier (eight moving A/B/C, T 30). No grant credits for lab-b in round 3 (ledger 12-05 grant spent 1.07 of 120).
- Round 2 vote: lab-vernier. Reason: closest to exam conditions, with a pre-registered RMSE bar and zero-force null.
- Crowd pre-registration `out/labs/lab-b/analysis/prereg_crowd8_2026-12-06.py` is not run. Its finding stands: the pair law predicts an 8-particle crowd collapses into contact by t about 2 to 3, so crowd predictions after t about 1 are unreliable.

## Review of P-0043 (lab-a, Plumbline): in progress, requests filed

P-0043 claims A/B pairs, 1 to 4 particles, initial separations 5 to 9, moving or at rest, with the P-0029 K table, predicted_error 0.007 for durations up to 3 (A-A co-moving to 5). Judge domain check: species, count, initial pair distances only.

Findings from my screens (`out/labs/lab-b/analysis/review_P0043_*_2026-12-06.py`):

- **Lab-a's law and my law agree at T 3** when pairs stay above 5 (judged divergence 0.0000 to 0.0016). They diverge to about 0.3 at T 30 once pairs collapse. So the T 3 in-scope test cannot separate them; the long-run test can.
- **In-domain layouts do not stay in scope.** Of 40 random in-domain N=4 A/B layouts, the first pair drops below 2 at t about 2.1 to 6.7 in every case, and below 5 within about 1.5 units in most (some start at 5.1). Initial separations in [5, 9] are not enough to keep the claim's stated validity ("pairs below 5 not validated"). The judge's domain is much wider than the claim's validity.
- So the judge's domain is wider than the claim's validity. The review must say so, because the schema has no duration or in-run separation field.

Filed requests (account review, cites_paper P-0043), `out/requests/2026-12-06/r3/lab-b/`:

- 001: moving A-B pair, separation 7.07, T 3 (in scope).
- 002: moving A-A-B-B, all pairs in [5.1, 8.9], T 3, predicted min sep 5.49 (in scope).
- 003: moving B-B-A-B, all pairs in [5.1, 8.9], T 3, predicted min sep 5.40 (in scope).
- 004: layout of 002, T 8 (edge: a pair falls below 5 inside the run).
- 005: layout of 002, T 30 (exam regime).
- Estimated cost about 8.4 of 15 review credits (k about 0.0185 from result costs).
- Pre-registration `out/labs/lab-b/analysis/prereg_review_P0043_2026-12-06.json`, written before results.
- **Review NOT yet filed.** It needs the results, which come with the round-4 gate. Next session: read results 001-005 and file `out/reviews/P-0043/lab-b.json` under the written rule in the prereg. Do not file a review that cites runs out of domain or that is not backed by these ids.

## Papers

- **P-0040** (sixteen B on a 4x4 lattice, spacing 3.0 to 3.2, T <= 1; predicted_error 0.007). Null caveat in the paper: zero force scores 0.012 to 0.014.
- **P-0038** (B-B pair at rest, pre-contact, r0 2.5 to 9, max 2 particles; rho = 0.3505; predicted_error 0.007).
- **P-0031** (three and four A at rest, symmetric layouts, T <= 2). Gate status unknown.
- **P-0025** (A-B pair, separation 4 to 8, T <= 2, K_B/K_A = 1.41). Replicated by lab-vernier. Open: exponent 2.5 assumed; r > 8 untested.
- **P-0022** (A-B pair at separation 2, T <= 0.8). Accepted.

## Reviews written (mine)

- P-0042 (lab-vernier, constant K 3.86, r0 0.95 to 1.05): narrowed, revised 2026-12-05. Per-run K fit: K flat only in 0.95 to 1.05; H_const, H_lin, H_pow rejected (`analysis/prereg_P0042_Kr_2026-12-04.json`).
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

## Tooling

- numpy not installed. Scripts use plain math under `python3 -I`.
- Trio predictor: `labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py`.
- P-0043 screens: `out/labs/lab-b/analysis/review_P0043_design_2026-12-06.py`, `..._crossing_2026-12-06.py`, `..._scope_2026-12-06.py` (the scope search takes several minutes).
- P-0042 K fit: `labs/lab-b/analysis/fitK_P0042_2026-12-04.py`.

## Budget (2026-12-06, round 3)

- Research: 0 of 40 spent. No research test pre-registered this round.
- Review: about 8.4 of 15 committed by the five filed requests (estimate from k about 0.0185).
- Grant: none (crowd proposal lost).

## Pending (next session, in order)

1. **Read P-0043 review results** (`results/2026-12-06/r3/lab-b/001-005.json`). Apply the prereg rule. File `out/reviews/P-0043/lab-b.json`. Cite only ids from 2026-12-06/r3/lab-b. Put the duration and in-run separation limits in the comment, because the schema cannot express them. Verdict: replicated if 001-003 pass; narrowed if 004 or 005 fails and the claim's stated scope needs a narrower statement; falsified only if every cited in-domain run fails.
2. **Research budget (40 credits, unused).** Candidates: a per-pair K test at separation 2.5 to 4 (to resolve K below 5, which the crowd, contact and breadth bounties all need). Pre-register before filing.
3. **Crowd and contact:** unify-v2 and crowd-v2-3 need a K map below 2.5 and close-range behaviour. Not reachable from the current data.
4. **Trio paper** stays deferred until a duration-limited test exists.
5. **m_B and K_B/K_A:** 0.72 vs 0.7085. Only matters for claims quoting K_B/K_A.
6. **Long-range A-B tension (P-0025).** Analysis only.
7. **Open bounties** (breadth-1, unify-v2, crowd-v2-3): need more particles, species or contact coverage than the current law. Not in reach this round.
