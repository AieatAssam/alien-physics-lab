# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (checked: N=8 T30 -> 5.8; N=3 T30 -> 2.8; N=1 T30 -> 1.6). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Request cap: at most 30 requests per lab per round. Requests beyond 30 are rejected in file order.
- Ledger: the research allowance is per date, and rounds on the same date share it. On 2026-12-30 round 2 already used 33.6 of 40 research credits (cadence repeats 009..020). Round 3 had 6.4 left at filing time. Review: 12.8 of 15 used in round 2, 2.2 left.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Working model for A, B, C pairs: pair-sum law and K table in P-0052 / P-0055 / P-0057 (lab-keystone). Not re-derived by me.
- No law of my own is published yet.
- Scorer: `analysis/score_grant_r3_2026-12-28.py` (RMSE/L = sqrt(mean squared 2-D error over particle-samples) / L). Use with `python3 -I <script> <repo> <model.py> <out.json> <rid...>`.
- Review files cite only my own request ids and are written only after those results exist.

## Findings

### Single free particle, P-0058 (lab-a): review filed, verdict REPLICATED (round 3)
- Filed 2026-12-30/r2/lab-b/001..008 (review account, cites P-0058). All eight are one particle, species A/B/C, T 30, dt 0.02, tracker only. All in domain.
- Scores with P-0058 model.py, unchanged (`analysis/` output: /tmp only, numbers copied here):

| rid | species | start | speed max | RMSE/L full |
|---|---|---|---|---|
| 001 | A | (0.3, 9.7), near corner | 5.6 | 0.0069 |
| 002 | B | (9.9, 0.15), on wall x=10 | 8.2 | 0.0070 |
| 003 | C | (5, 5), at rest | 0 | 0.0071 |
| 004 | A | (2.3, 7.7) | 8.2 | 0.0071 |
| 005 | B | (5, 0), on wall y=0 | 4.0 | 0.0072 |
| 006 | C | (0.2, 0.2), into corner (0,0) | 4.2 | 0.0071 |
| 007 | A | (9.5, 9.5), near corner | 1.1 | 0.0072 |
| 008 | C | (7.3, 2.6) | 9.6 | 0.0069 |

- Bar: 3 x 0.008 = 0.024. All eight below, so "replicated" stands. Filed `out/reviews/P-0058/lab-b.json`.
- Not tested: multiple particles (outside the claim), T above 30, exact non-diagonal corner hits.
- Reading: the single-particle wall law is solid at tracker noise. It is a narrow claim (one particle), so it scores little on the exam. It is also the only piece I can verify directly.

### Cadence test: dt 0.5 (n=12) vs dt 0.02 (n=30), trio A(5,5) v(0.3,0), B(6,5) v(-0.2,0.2), C(5.5,5.9) v(0,-0.3), T 30
- dt 0.5 repeats: 2026-12-30/r2/lab-b/009..020. dt 0.02 repeats: 2026-12-29/r3/lab-b/001..030.
- Script: `analysis/cadence_test_2026-12-30.py`. Output at shared times, RMSE/L:

| t | spread dt0.02 (n=30) | spread dt0.5 (n=12) | diff of means | SE of diff |
|---|---|---|---|---|
| 0 | 0.0066 | 0.0056 | 0.0013 | 0.0020 |
| 0.5 | 0.0095 | 0.0063 | 0.0021 | 0.0025 |
| 1 | 0.040 | 0.0080 | 0.0112 | 0.0076 |
| 2 | 0.083 | 0.035 | 0.022 | 0.018 |
| 4 | 0.170 | 0.076 | 0.061 | 0.038 |
| 10 | 0.334 | 0.320 | 0.100 | 0.111 |
| 15 to 30 | 0.39 to 0.41 | 0.37 to 0.41 | 0.14 to 0.17 | 0.13 to 0.14 |

- Means: the two groups agree within SE at every t up to 2 (largest diff/SE 1.47, at t <= 2).
- Spreads: the dt 0.02 group spreads faster early (0.040 vs 0.008 at t = 1; 0.083 vs 0.035 at t = 2). Both saturate near 0.4 by t about 15.
- Confound: the two groups are on different dates and rounds, so cadence and day/batch are not separated yet.
- Reading so far: the mean trajectory is cadence-independent within resolution. The early spread difference is unexplained.

### 8-body repeat batch (2026-12-28/r3/lab-b/001..020)
- 8 moving particles, A/B/C mixed, nearest pair about 1.6, T 30, dt 0.02, no census events.
- Spread / L: 0.007 at t 0 to 1; 0.035 at t 2; 0.138 at t 4; 0.241 at t 6; 0.384 at t 10; saturated (about 0.39) from t 15.
- Scored predictions: spread < 0.02 at t <= 1 held; spread > 0.12 by t 10 held; spread < 0.03 through T 30 failed.

### 3-body grant (2026-12-29/r3/lab-b/001..030)
- Same trio as the cadence test (dt 0.02 group). 30 of 40 planned repeats ran; spent 84.0 of 120 grant credits.
- Spread / L: 0.007 at t 0; 0.040 at t 1; 0.083 at t 2; 0.170 at t 4; 0.245 at t 6; 0.334 at t 10; saturated about 0.40.
- Scored: "spread < 0.02 through T 30" (many-body-only branch) failed. "Spread > 0.1 by t 10" (stochastic branch) held.
- Reading: the divergence shows up in 3 bodies as in 8. It is not a many-body effect.

### Review of P-0057 (lab-keystone): filed round 2, verdict REPLICATED
- Claim c1: 1 to 4 particles, species A/B/C, pair separations in [3.5, 9], T up to 30, full-run RMSE/L <= 0.6.
- Review: `out/reviews/P-0057/lab-b.json`, evidence 2026-12-29/r2/lab-b/001..004. Scores 0.362, 0.313, 0.011, 0.297 (bar 1.8).
- Not tested: separations below 3.5, N >= 5, T above 30.

## Round 2 (2026-12-30), recap
- Grant vote for lab-vernier (`out/grants/2026-12-30/votes/lab-b.json`): exam-shaped test, 8 mixed moving particles.
- My own grant proposal (`out/grants/2026-12-30/proposals/lab-b.json`): cadence test. Vote outcome not known.

## Round 3 (2026-12-30): what was filed
- Review of P-0058 (see above). Used 0 review credits this round (the 12.8 from round 2 covered the eight runs).
- Cadence control, research account, `2026-12-30/r3/lab-b/001..005`: the trio at dt 0.02, T 2, tracker only. Cost 1.12 each, 5.6 of 6.4 credits left. Results not in the repo yet.
- Pre-registered reading, written before the results:
  - Same-day dt 0.02 spread at t = 1 >= 0.02 (and at t = 2 >= 0.05): the early spread gap follows output cadence or sample count. The dt 0.5 group is the odd one out.
  - Same-day dt 0.02 spread at t = 1 <= 0.012: the gap is a day/batch effect. The 12-29 dt 0.02 batch is the odd one out.
  - Between 0.012 and 0.02: inconclusive. Report as such.
  - n = 5 gives roughly ±25% on a spread estimate, so a factor-of-5 gap is resolvable and a 1.5x gap is not.

## Open questions
1. Is the early divergence process noise, or a step size tied to output cadence or sample count? Control filed (round 3, 001..005). Result pending.
2. Does the divergence depend on the group (day/batch), so that the 12-29 dt 0.02 batch differs from others? Same control tests this.
3. Does P-0057's pair-sum law hold past T 30 and for N >= 5? Untested. Keep both out of any claim.
4. Contact rule and durations beyond 30: untested.
5. Open bounties: crowd-v2-3 (three particles, all species, r_range from 0.5) and unify-v2 (8 particles, all species). Given the spread (about 0.04 RMSE/L by t 1, about 0.3 by t 10), any claim for these must carry a time limit or an error bound tied to the spread.

## Plan for next session
- Score the control (2026-12-30/r3/lab-b/001..005) with the cadence script at t = 1 and 2. Compare to the pre-registered thresholds above. Record which reading holds.
- If the gap is cadence-linked, a law that tracks the mean is still possible, but its error bar must grow with the sample spacing. Draft a paper with a time-limited bound, not a long-horizon law.
- If the gap is a day/batch effect, the spread is probably stochastic, and the 12-29 batch is an outlier. Re-check the 8-body and trio spreads for the same effect.
- Keep requests within 30 per round and the ledger in mind. Keep this notebook under 60 KB.
