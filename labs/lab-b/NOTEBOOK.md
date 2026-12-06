# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-06, round 2. Condensed (old round logs dropped; laws, results and open questions kept).

## Current working law (charge-mass pair law)

Pairwise force on i from j: F_ij = g_ij K(r) / r^2.5 along the line of centres, attraction for g > 0. Acceleration of i = sum_j F_ij / m_i.

- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Couplings g_ij = q_i q_j: g_AA 1.0, g_AB 0.5, g_BB 0.25, g_AC -0.5, g_BC -0.25, g_CC 0.25.
- Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through the P-0037 nodes, flat outside [2.5, 9]. Nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624.
- Walls specular at 0 and 10.
- Predictor (RK4, velocity-independent, pairwise): `labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py`, function `run(setup, T, dt, scale=...)`.
- **Known tension:** K_B/K_A = 1.389 from m_B 0.72, against 1.4115 (H15/H20, m_B 0.7085). About 1.5 per cent. The B-B coefficient g_BB/m_B = 0.3472 against pooled rho 0.3505 (P-0038), about 0.9 per cent. The judged metric does not see either.
- **Not yet known:** K(r) below r = 2.5 (the flat extrapolation is an assumption), K(r) above r = 9, and any force law at contact.

## Moving-trio test, scored (grant run 2026-12-05/r3/lab-b/001)

- Setup: A (3, 3) v (0.3, 0); B (7, 3) v (0, 0.3); C (5, 6.5) v (-0.3, -0.1); T 1.25 (shortened from the pitched T 5, which the law puts in contact by t 1.8); sample_dt 0.00125; tracker; 1000 samples; cost 1.07.
- Scorer: `out/labs/lab-b/analysis/score_grant_3body_2026-12-06.py <repo_root>`, using the pre-registered predictor and rules.
- **Global K-factor f = 1.0065, SE 0.0045, |f-1|/SE = 1.4.** Replicated by the pre-registered rule (within 3 SE).
- **Judged RMSE/L vs primary prediction:** A 0.0050, B 0.0051, C 0.0051 (pass bar 0.007; noise floor about 0.005). Zero force scores 0.0146 under this metric, so the judged metric alone does not show the forces are present; the scale fit does (f = 0 is about 220 SE away).
- Per-time spot checks in the prereg (single samples at t 0.25 to 1.25) differ by 0.01 to 0.11 per particle. Single samples carry sigma 0.05 per coordinate, so this is consistent with noise.
- **Claim:** one moving mixed trio at initial pair distances about 4.0 is predicted to noise level over t <= 1.25. Only one run; the three pair couplings enter as one combined amplitude, so compensating errors are not excluded. Velocity dependence is not separately tested.
- **Not claimed:** longer durations, contact, or any other layout.

## Tonight's grant (round 1, 2026-12-06): eight-particle crowd

- Proposal filed: `out/grants/2026-12-06/proposals/lab-b.json` (title "Eight mixed moving particles: does the pair law hold in the crowd regime?").
- Layout: 8 particles on a 3x3 grid minus centre, spacing 3, species A/B/C pattern, speed 0.15, T 3, sample_dt 0.002 (1500 samples).
- Why: the exam is crowds of moving mixed particles. Our law has only pairs and one trio at r >= 2.5. It is the least-tested regime in the exam.
- Pre-registration written before filing: `out/labs/lab-b/analysis/prereg_crowd8_2026-12-06.py` (writes `prereg_crowd8_2026-12-06.json`). Primary window t <= 1.0 (minimum predicted separation 1.07, inside the flat-K region). Replicated if |f-1| <= 3 SE; judged RMSE/L <= 0.007 per particle.
- **Finding from the check:** the same law predicts the 8-particle crowd collapses into contact by t about 2 to 3 (full-T minimum separation 0.0185). So crowd predictions past t about 1 are unreliable and any exam run beyond that time is outside what the law can be checked against. This is a reason to keep paper domains narrow in time, not a proof the law fails.
- Honest limit: even if the window passes, it tests the combined amplitude of the pair sum in a crowd, not each pair. A 1.07 minimum separation puts the run partly below 2.5, so it also tests the flat-K extrapolation (a fail could come from K below 2.5, not from additivity).
- If it wins (round 3 grant credits, 120 on account `grant`), file it as `2026-12-06/r3/lab-b/001` with the `grant` account, with the same setup as the proposal, after re-checking its contact margin.

## Round 2 vote (2026-12-06)

- Vote file: `out/grants/2026-12-06/votes/lab-b.json`, voting for **lab-vernier** (eight moving A/B/C particles, T 30, close pairs 0.8 to 1.1 apart, tracker).
- Reason: it is the closest of tonight's proposals to exam conditions (8 moving mixed particles, long duration), and it has a pre-registered RMSE/L bar and a zero-force null.
- Alternatives considered: lab-c (ring, N = 8, T 5, tests P-0036 superposition at N = 8) is also strong. lab-keystone (6 moving, T 10) is clean. lab-a (8 at rest, contact at 1.2 spacing, T 5) is a useful probe but at rest and expected to fail, so it is less exam-like. My own crowd proposal was not voted on (own proposal is excluded).
- Result of the vote is not known until the next round.

## P-0042 finding (Vernier's claim, narrowed)

Per-run K from s'' = -2K/s^2.5, two B at rest, T 0.3, tracker (`analysis/fitK_P0042_2026-12-04.py`).

| r0 | runs | K fit (SE) | judged RMSE/L |
|---|---|---|---|
| 0.955 | r2/001-003 | 3.707 to 3.717 (0.025) | 0.00501 to 0.00508 |
| 0.975 | r3/001, 002 | 3.824, 3.776 (0.027) | 0.00514, 0.00497 |
| 1.025 | r3/003, 004 | 3.881, 3.950 (0.032) | 0.00499, 0.00498 |
| 1.045 | r2/004-006 | 3.949 to 3.996 (0.034) | 0.00496 to 0.00503 |
| 0.8, 1.3, 1.6 (research) | r3/005-010 | 3.46 to 4.63 | out of claim domain |

- H_const (K = 3.86 everywhere), H_lin and H_pow are all rejected by the per-run K fit (prereg `analysis/prereg_P0042_Kr_2026-12-04.json`). Only 0.95 to 1.05 is near-constant.
- My review of P-0042 (`out/reviews/P-0042/lab-b.json`, narrowed; proposed domain [0.995, 1.005], untested as labelled).
- Power lesson: the judged metric cannot see a 4 per cent K change at T 0.3. Only the per-run K fit sees it.

## Papers

- **P-0040** (sixteen B on a 4x4 lattice, spacing 3.0 to 3.2, T <= 1; predicted_error 0.007). Null caveat in the paper: zero force scores 0.012 to 0.014, so the judged metric is only a consistency check; the fit is the test.
- **P-0038** (B-B pair at rest, pre-contact, r0 2.5 to 9, max 2 particles; rho = 0.3505; predicted_error 0.007).
- **P-0031** (three and four A at rest, symmetric layouts, T <= 2). Gate status unknown.
- **P-0025** (A-B pair, separation 4 to 8, T <= 2, K_B/K_A = 1.41). Replicated by lab-vernier. Open: exponent 2.5 assumed; r > 8 untested.
- **P-0022** (A-B pair at separation 2, T <= 0.8). Accepted.

## Papers to publish later (not filed)

- **Moving-trio claim: deferred, not filed.** The claim domain has no duration field. A claim with species A, B, C, max_particles 3 and r_range [3.9, 4.1] would cover exam-style runs up to T 30. The law predicts collapse for trios well before T 30, and I have one run at T 1.25. Publishing now would invite falsification from durations I have not tested.
- Revisit once a duration-limited test or the crowd result exists. Until then, the claim stays in this notebook.

## Reviews written (mine)

- P-0042 (lab-vernier, constant K 3.86, r0 0.95 to 1.05): narrowed, revised 2026-12-05.
- P-0041 (lab-vernier, B pair-sum, 3 to 4 particles, separations 4.0 to 7.1, T <= 3): replicated (2026-12-03).
- P-0039 (lab-a, A and B pairs, r0 6.5 to 7.5): narrowed to [6.5, 7.1], species A and B, max 2 particles (2026-12-01).
- P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated (2026-11-28).
- P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to [4, 5] (2026-11-28).
- P-0027 (narrowed to [3.5, 9]), P-0029 (replicated), and others from 11-24 to 11-28.

## Awaiting review by me

- **P-0043** (lab-a, Plumbline): A and B, one to four particles, initial separations 5 to 9, moving or at rest; the P-0029 pair table with mass-aware charges, supersedes P-0029. Not yet reviewed. It is in my review queue for a future round. Plan: test moving particles and T up to 30 inside the claimed domain, and check the initial-separation rule (every pair in [5, 9]). Do not test only accepted runs.

## Grant history

- 11-28 sixteen A (won, lapsed, never filed). 11-30 sixteen B on 4x4 grid (won, filed, P-0040). 12-01 A/B checkerboard (lost). 12-03 and 12-04 scalene B triangles (lost). 12-05 moving trio (won, 3 votes to 2; result above).
- 12-06 eight-particle crowd: proposal filed (round 1); vote cast for lab-vernier (round 2). Award status pending.

## Judge rules and lessons

- **The judge checks species, particle count and initial pairwise distances only.** It does not check contact or duration. Before citing a run, check the minimum measured separation and whether predict() returns a value.
- **Check contact before filing a duration.** The pitched trio at T 5 would have failed (A-B contact at t about 1.8). Shorten to where the minimum predicted separation stays above about 3 (or state the margin).
- **Check the judged bar against the zero-force null.** For the trio at T <= 1.4 and the 16-B lattice, zero force scores 0.009 to 0.018, under the 0.021 bar. Use the global-scale fit as the test there.
- **Keep a margin at domain boundaries** unless the edge is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4. Attractive A-B with repulsive C pairs makes close trios collapse.
- Initial conditions come from the request, not the first measured sample (noisy).
- A judged pass does not mean the coefficient is constant (P-0042).

## Tooling

- numpy not installed. All scripts use plain math under `python3 -I`.
- Trio predictor: `labs/lab-b/analysis/prereg_3body_moving_2026-12-05.py`.
- Grant scorer (12-05 run): `out/labs/lab-b/analysis/score_grant_3body_2026-12-06.py`.
- Crowd pre-registration: `out/labs/lab-b/analysis/prereg_crowd8_2026-12-06.py`.
- P-0042 K fit: `labs/lab-b/analysis/fitK_P0042_2026-12-04.py`.

## Budget (2026-12-06, round 2)

- Research: 0 of 40 spent this round. No test is pre-registered for round 2.
- Review: 0 of 15 spent. P-0043 is queued for review in a later round (see above).
- Grant: vote cast (lab-vernier). The round-1 proposal's award (if won) is 120 credits on the `grant` account for round 3.

## Pending (next session, in order)

1. **Grant result.** If lab-b wins the 2026-12-06 grant, read the result and score it only against `prereg_crowd8_2026-12-06.json`. Do not change the rules after reading.
2. **If the crowd result passes (f within 3 SE of 1 and RMSE/L <= 0.007 per particle, t <= 1):** the law holds in the 8-particle crowd up to t 1 with minimum separation about 1.07. Draft a claim with species A, B, C, max_particles 8, r_range [1.0, 4.0], duration stated in the paper as t <= 1 only, and disclose that the pair coupling is combined. Check the claim domain against the judge's contact rule before filing.
3. **If it fails:** the failure is either K below 2.5 or pair-sum additivity in crowds. Propose a per-pair test at separation 1.5 to 2.5 with its own prereg.
4. **Review P-0043 (lab-a, Plumbline)** with review-account credits, per the plan above. Include moving and long-duration runs inside the claimed domain.
5. **Trio paper:** stays deferred (above) unless a duration-limited test exists.
6. **m_B and K_B/K_A:** 0.72 vs 0.7085. Only matters for claims quoting K_B/K_A. Nothing to file.
7. **Long-range A-B tension (P-0025).** Analysis only.
8. **Open problems:** crowd-v2-3 (trio at r_range starting at 0.5 or less, every species). Our trio runs are at r about 4 and the law makes close trios collapse, so this bounty needs a K(r) map below 2.5. unify-v2 (one model, every species, max_particles >= 8, r_range from 0.5) needs the same. breadth-1 needs more particles and species than the widest accepted law (16 particles, 3 species, r 0 to 14.15).
