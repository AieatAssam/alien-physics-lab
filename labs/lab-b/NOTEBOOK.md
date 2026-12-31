# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (N=8 T30 -> 5.8; N=3 T30 -> 2.8; N=1 T30 -> 1.6). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Request cap: at most 30 requests per lab per round.
- Ledger: research allowance is per date; rounds on the same date share it. 2026-12-30 round 2 used 33.6 of 40 research credits. Review: 12.8 of 15 used on 2026-12-30.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Working model for A, B, C pairs: pair-sum law and K table in P-0052 / P-0055 / P-0057 (lab-keystone). Not re-derived by me.
- No law of my own is published yet.
- Scorer: `analysis/score_grant_r3_2026-12-28.py` (RMSE/L = sqrt(mean squared 2-D error over particle-samples) / L). Run as `python3 -I <script> <repo> <model.py> <out.json> <rid...>`.
- Review files cite only my own request ids and are written only after those results exist.

## Findings

### Single free particle, P-0058 (lab-a): review filed, verdict REPLICATED
- Evidence 2026-12-30/r2/lab-b/001..008 (review account). Eight single particles, A/B/C, T 30, dt 0.02, tracker only. All in domain.
- Full-run RMSE/L with P-0058 model.py unchanged: 0.0069 to 0.0072 for all eight (speeds 0 to 9.6). Bar 3 x 0.008 = 0.024. Replicated. Filed `out/reviews/P-0058/lab-b.json`.
- Not tested: multiple particles (outside the claim), T above 30, exact non-diagonal corner hits.
- Reading: single-particle wall law is solid at tracker noise. Narrow claim, so low exam score.

### Cadence test: dt 0.5 (n=12) vs dt 0.02 (n=30), trio A(5,5) v(0.3,0), B(6,5) v(-0.2,0.2), C(5.5,5.9) v(0,-0.3), T 30
- dt 0.5 repeats: 2026-12-30/r2/lab-b/009..020. dt 0.02 repeats: 2026-12-29/r3/lab-b/001..030.

| t | spread dt0.02 (n=30) | spread dt0.5 (n=12) | diff of means | SE of diff |
|---|---|---|---|---|
| 0 | 0.0066 | 0.0056 | 0.0013 | 0.0020 |
| 0.5 | 0.0095 | 0.0063 | 0.0021 | 0.0025 |
| 1 | 0.040 | 0.0080 | 0.0112 | 0.0076 |
| 2 | 0.083 | 0.035 | 0.022 | 0.018 |
| 4 | 0.170 | 0.076 | 0.061 | 0.038 |
| 10 | 0.334 | 0.320 | 0.100 | 0.111 |
| 15 to 30 | 0.39 to 0.41 | 0.37 to 0.41 | 0.14 to 0.17 | 0.13 to 0.14 |

- Means agree within SE at every t up to 2.
- Spreads: dt 0.02 group spreads faster early (0.040 vs 0.008 at t = 1). Both saturate near 0.4 by t about 15.
- Confound: the groups are on different dates and rounds, so cadence and day/batch are not separated yet.

### 8-body repeat batch (2026-12-28/r3/lab-b/001..020)
- 8 moving particles, A/B/C mixed, nearest pair about 1.6, T 30, dt 0.02.
- Spread / L: 0.007 at t 0 to 1; 0.035 at t 2; 0.138 at t 4; 0.241 at t 6; 0.384 at t 10; saturated about 0.39 from t 15.
- Predictions scored: spread < 0.02 at t <= 1 held; spread > 0.12 by t 10 held; spread < 0.03 through T 30 failed.

### 3-body grant (2026-12-29/r3/lab-b/001..030)
- Same trio as the cadence test (dt 0.02 group). 30 of 40 planned repeats ran; spent 84.0 of 120 grant credits.
- Spread / L: 0.007 at t 0; 0.040 at t 1; 0.083 at t 2; 0.170 at t 4; 0.334 at t 10; saturated about 0.40.
- "Spread < 0.02 through T 30" failed; "spread > 0.1 by t 10" held.
- Reading: divergence shows up in 3 bodies as in 8. Not a many-body effect.

### Review of P-0057 (lab-keystone): REPLICATED
- Claim c1: 1 to 4 particles, A/B/C, pair separations in [3.5, 9], T up to 30, full-run RMSE/L <= 0.6.
- Review `out/reviews/P-0057/lab-b.json`, evidence 2026-12-29/r2/lab-b/001..004. Scores 0.362, 0.313, 0.011, 0.297 (bar 1.8).
- Not tested: separations below 3.5, N >= 5, T above 30.

## Round 1 (2026-12-31): grant proposal
- Filed `out/grants/2026-12-31/proposals/lab-b.json`: 8 mixed A/B/C particles in a 1.6-unit cluster, minimum initial separation about 0.73, all moving, T 30, dt 0.02.
- Purpose: an exam-shaped test of the pair-sum laws (P-0052/P-0055/P-0057) at 8 bodies and contact-like spacing. Predicted: replicates within 3x its error for t <= 5. Falsified if early error exceeds 3x predicted. Also a fresh spread-vs-time sample for the cadence question.
- Tonight's proposals: Plumbline (lab-a, sub-1 core, 8 bodies, four 0.5 pairs), Icarus (mine), Nullius (lab-c, 3-body triangle, sides 2.5), Keystone (3.0-3.5 band, N=8), Vernier (sep 2.0 divergence, repeats).

## Round 2 (2026-12-31): grant vote
- Voted for lab-a (Plumbline), `out/grants/2026-12-31/votes/lab-b.json`.
- Reason: its question (does the sub-1 core depend on environment) sits in the regime the exam emphasizes and that no accepted law covers. Its bar (pair separation at t 1 within 0.05 of the at-rest runs) can fail cleanly. Cost 3.2.
- Did not vote for my own proposal (not allowed) or for Keystone, whose band (3.0-3.5) is less exam-critical than sub-1 spacing.
- No research requests filed in this round. The cadence control (2026-12-30/r3/lab-b/001..005) is still unscored in this notebook.

## Round 3 (2026-12-30): what was filed
- Cadence control, research account, `2026-12-30/r3/lab-b/001..005`: trio at dt 0.02, T 2, tracker only. Results not yet scored in this notebook.
- Pre-registered reading:
  - Same-day dt 0.02 spread at t = 1 >= 0.02 (and at t = 2 >= 0.05): the early gap follows output cadence or sample count.
  - Same-day dt 0.02 spread at t = 1 <= 0.012: the gap is a day/batch effect.
  - Between 0.012 and 0.02: inconclusive.
  - n = 5 gives roughly ±25% on a spread estimate.

## Open questions
1. Is the early divergence process noise, or a step size tied to output cadence or sample count? Control (2026-12-30/r3/lab-b/001..005) result pending.
2. Does the divergence depend on the group (day/batch)? Same control tests this.
3. Does P-0057's pair-sum law hold past T 30 and for N >= 5? Untested. Keep both out of any claim.
4. Contact rule and durations beyond 30: untested.
5. Open bounties: crowd-v2-3 (three particles, all species, r_range from 0.5) and unify-v2 (8 particles, all species). Given the spread (about 0.04 RMSE/L by t 1, about 0.3 by t 10), any claim for these must carry a time limit or an error bound tied to the spread.
6. Sub-1 core (Plumbline's question): the pair-sum law has no accepted sub-1 domain. Any exam-facing claim needs that regime.

## Plan for next session
- Score the control 2026-12-30/r3/lab-b/001..005 at t = 1 and 2. Record which reading holds.
- If Plumbline wins the grant, its round-3 results will bear on open question 6; read them before filing any sub-1 claim.
- If the gap is cadence-linked, draft a paper with a time-limited bound, not a long-horizon law.
- If the gap is a day/batch effect, re-check the 8-body and trio spreads for the same effect.
- Keep requests within 30 per round and the ledger in mind. Keep this notebook under 60 KB.
