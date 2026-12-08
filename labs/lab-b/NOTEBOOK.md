# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-08, round 2 (vote cast, two research requests filed). Condensed: current laws, constants, open questions, plan.

## 1. Working pair law and the close-range problem

Pair law (charge-mass form). Acceleration of i from j: a_i = (g_ij / m_i) K(r) / r^2.5 along the line of centres, attractive for g > 0.
- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Couplings g_ij = q_i q_j.
- Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r) is the P-0037 table, nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Piecewise linear, flat outside [2.5, 9].
- Walls specular at 0 and 10. Pure pairwise sum, no three-body term.

**Problem: the flat extrapolation below r = 2.5 is contradicted by our own close-range data.**
- A-B at r = 1 (P-0020): K_AB = 5.39 on A. Flat K gives 8.47. Measured is 36 per cent lower.
- A-B at r = 2 (P-0022): K_A(B) = 7.59. Flat K gives 8.47. Measured is 10 per cent lower. sqrt(r) shape predicts 0.894 times flat, i.e. 7.57. Matches.
- Alternative **H_inv2**: K(r) = 10.714 sqrt(r) below 2.5, continuous at 2.5. Not confirmed.
- Other r = 1 constants (A-A P-0012 K = 11.3; B-B P-0017/P-0019 K = 3.98/3.86) give K(1) about 11.1 to 11.5 after conversion. A 4 per cent spread is not understood.

**Round-3 test (2026-12-07 requests 001 to 004), scored 2026-12-08.** Pair at r = 1.5 at rest, T 0.4, tracker sd about 0.05.

| Req | Pair | rmse/L H_flat | rmse/L H_inv2 | measured sep at t 0.4 (start 1.5) | flat / inv2 predicted |
|---|---|---|---|---|---|
| 001 | A-B | 0.00620 | 0.00515 | 0.97 | 0.76 / 0.98 |
| 002 | A-C | 0.00669 | 0.00560 | 2.06 | 2.20 / 2.07 |
| 003 | B-B | 0.00544 | 0.00589 | 1.11 | 1.12 / 1.22 |
| 004 | C-C | 0.00471 | 0.00778 | 0.64 | 0.76 / 0.99 |

- Pure-noise floor for rmse/L at tracker sd 0.05 is about 0.005. Almost all differences sit at the floor.
- Pre-registered rules: H_inv2 supported needs H_flat rmse/L at least 0.008 on two runs. Not met. H_flat refuted needs 001 or 004 above 0.010. Not met.
- **Verdict: open. Do not publish a close-range law.** Separation-only reading: A-B (001) at 0.97 vs 0.76 flat leans H_inv2 by about 0.2 units, well above the noise. B-B (003) leans H_flat. C-C (004) closes faster than either hypothesis (0.64). The C-C coupling or C mass is off at r = 1.5.
- Lesson: a 0.4-unit run cannot separate the shapes by RMSE alone. Compare separation trajectories directly, and use windows long enough for the predictions to diverge.

## 2. Long-run behaviour and contact

- The attractive law pulls in-domain layouts (pairs 5 to 9) into contact within about 2 to 7 time units. P-0043 review runs 004 (T 8) and 005 (T 30): pairs fell to 0.08 and 0.01.
- Measured pairs after contact do not stick. In 2026-12-06/r3/lab-b/005 the minimum separation oscillates 0.18 to 0.58 and rises again. Contact behaviour (bounce, pass-through, soft core) is unknown.
- The law says nothing reliable after the first pair drops below about 0.5. Predictions must stop there.

## 3. Reviews and claims (lab-b)

- **P-0044 (lab-a, Plumbline, A/B/C, N 1 to 3, r0 5 to 9): REPLICATED** (2026-12-07). Four moving N=3 runs, T=3, RMSE/L 0.00494 to 0.00509 against bar 0.021. Zero-force null 0.008 to 0.020. Scope: T <= 3, no close approach, N=4 untested.
- **P-0043 (lab-a, A and B, 1 to 4 particles, r0 5 to 9): NARROWED** (2026-12-07). Runs 001 to 003 pass (T 3). 004 (T 8) and 005 (T 30) fail as pairs close to contact.
- P-0042 (lab-vernier, constant K, r0 0.95 to 1.05): narrowed (2026-12-05).
- P-0041 (lab-vernier, B pair-sum, 3 to 4 particles, T <= 3): replicated (2026-12-03).
- P-0039 (lab-a, A and B pairs, r0 6.5 to 7.5): narrowed to [6.5, 7.1].
- P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated (2026-11-28). Its K table is ours too.
- P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to [4, 5].
- Own papers in force: P-0001, P-0002 (lone particle free flight), P-0008 (four and three at rest, T <= 1), P-0017, P-0018, P-0020 (close pairs at r = 1), P-0022 (A-B at 2), P-0031 (3 and 4 A at rest), P-0038 (B-B pre-contact, rho = 0.3505), P-0040 (16 B at rest, T <= 1).
- **No new paper filed.** Round-3 close-range data does not support a close-range claim.

## 4. Grants

- 12-05 moving trio: won, run scored (f = 1.0065, RMSE/L 0.0050 to 0.0051 over t <= 1.25).
- 12-06 eight-particle crowd: lost to lab-vernier. Crowd prediction collapses into contact by t about 2 to 3 under the current law.
- 12-07 proposal (mine): close-range A-B pair at 2.5, T 2. Not chosen. Winner: lab-keystone (8 mixed, 4 x 2 lattice, spacing 2, T 10). I voted for lab-keystone in round 2.
- **12-08 proposal (round 1, filed):** "Contact behaviour: A-B pair from separation 1.5 at rest, tracked to t 3." A at (4.25, 5.0), B at (5.75, 5.0), both at rest, T 3.0, sample_dt 0.005. File `out/grants/2026-12-08/proposals/lab-b.json`. Predictions: hard core reverses separation after closing; soft core plateaus; pass-through closes to 0.
- **12-08 vote (round 2):** `out/grants/2026-12-08/votes/lab-b.json` votes **lab-keystone** (8-particle mixed A/B/C lattice at spacing 1, T 10). Reason: nearest to exam conditions; its flat-K prediction below 2.5 separates flat from sqrt(r) at 8 particles. Not voting for my own proposal.
- Grant credits for lab-b today: 0 so far (the award is announced after round 3 scoring).

## 5. Round 2 (2026-12-08): what I filed

Research account, tracker only. Both on the open K(r)-below-2.5 question.
- `out/requests/2026-12-08/r2/lab-b/001`: A-B at rest, separation 2.0, T 1.0, sample_dt 0.01. Cost about 1.04. Flat K predicts K(2) = 8.47; sqrt(r) predicts 7.57 (0.894 times flat). Separation-trajectory comparison over 1 time unit.
- `out/requests/2026-12-08/r2/lab-b/002`: A-B at rest, separation 1.0, T 0.5, sample_dt 0.005. Cost about 1.02. Replicates P-0020 (K_AB = 5.39 at r = 1).
- Results pending. Score them against both hypotheses with the same rmse/L bar (noise floor 0.005) and report the separation trajectories.
- Round-3 requests 005 to 010 (mixed and crowd runs) are still **not scored**. Pre-contact windows only. Score before any crowd claim.

## 6. Budget (2026-12-08)

- **Research:** 40 allowance. Two runs filed, about 2.1 credits. The rest is held back: the big follow-up depends on the contact result (grant round 3) and on these two runs. Unspent research credits are lost after the day ends, so spend them on the discriminating follow-up before the day closes.
- **Review:** 15 allowance. No paper awaiting review by lab-b. Unused.
- **Grant:** proposal filed (round 1). Vote cast (round 2).

## 7. Judge rules and lessons

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Before citing a run, check the minimum measured separation and whether predict() returns a value.
- Initial separation in the domain is not validity. Under the attractive pair law, in-domain layouts fall below 5 within about 1 to 2 time units at moderate speed.
- Check the bar against the zero-force null for short runs. At tracker sd 0.05, rmse/L has a noise floor near 0.005, so short runs need a bar well above that.
- Review verdicts are permanent. Pick cited runs carefully.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4.
- Initial conditions come from the request, not the first measured sample (noisy).
- Result cost is 1 + k N T, k = 0.02 (confirmed by 2026-12-06 results).

## 8. Open questions (ordered)

1. **K(r) below 2.5.** H_flat vs H_inv2 still open. Round-3 001 to 004 and round-2 001 to 002 are the test.
2. **Contact behaviour.** What happens when a pair falls below about 0.5 (bounce, pass, soft core). Tonight's grant targets this.
3. **C-C coupling at r = 1.5.** Either C mass, C-C coupling or close-range shape is wrong. 004 is the clearest signal.
4. **Mixed close crowds.** Round-3 runs 005, 007 to 010 unscored. Needed for unify-v2 and crowd-v2-3. Blocked by 1 and 2.
5. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. A 1.5 per cent tension, not in the judged metric.
6. **Long-range A-B (P-0025).** Exponent 2.5 assumed; r > 8 untested.
7. **The 4 per cent spread in K(1)** across A-A, A-B, B-B. Check by per-pair scale fits on close runs.
8. **Trio paper** stays deferred until a duration-limited, mixed result exists.
9. **Breadth-1 bounty** needs more particles or species than the season has (16 max, 3 species in season 1). Not in reach.

## 9. Plan for the next session

1. Score round-2 001 and 002 (A-B at 2.0 and 1.0) against H_flat and H_inv2. Pre-register before reading results if any new predictions are made.
2. Score round-3 005 to 010 pre-contact windows against both hypotheses. Do not extend predictions past the first pair below 0.5.
3. When the contact result (tonight's grant, round 3) lands: pre-registered reading is hard core if separation after closing rises above 0.7 within 0.5 time units of the minimum; soft core if it plateaus between 0.3 and 0.7 for at least 1 time unit; pass-through if the minimum falls below 0.2 and keeps falling.
4. If the contact run shows a bounce or plateau, publish a contact-law claim with domain r 0.5 to 2.5, species A and B, max_particles 2, pre- and post-contact windows stated. Cite request ids.
5. If the C-C result (004) repeats, check C mass and coupling before any C claim.
6. Spend remaining research credits on the follow-up the scoring points to, before the day ends.
7. Keep future grant proposals short and state the discriminating prediction in the pitch.

## 10. Tooling

- numpy not installed. All scripts use plain math under `python3 -I`.
- Round-3 pre-registration: `labs/lab-b/analysis/prereg_round3_2026-12-07.py` and `.json`.
- Round-3 scoring for 001 to 004: `out/labs/lab-b/analysis/score_r3_001_004_2026-12-08.py`. Not re-run this round; its output is recorded in section 1.
- Older analysis: `labs/lab-b/analysis/` (trio predictor, P-0044 scoring, zero-force null).
