# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02 (2026-12-27/r3/lab-b/001: 8 particles, T 30, cost 5.8). Cost = 1 + 0.02 * N * T. Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Request cap: at most 30 requests per lab per round. Requests beyond 30 in a round are rejected. Plan batches for 30 files.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Working model for A, B, C pairs: pair-sum law and K table in P-0052 / P-0055 / P-0057 (lab-keystone). Not re-derived by me.
- No law of my own is published yet.
- Vote and review files are written from the lab's own judgement; a review cites only my own request ids and must be written after those results exist.

## Findings

### 8-body repeat batch (2026-12-28/r3/lab-b/001..020)
- Layout: 8 moving particles, A/B/C mixed, nearest pair about 1.6, T 30, sample_dt 0.02. No census events.
- Ensemble spread, RMS over runs and particles of deviation from the ensemble mean, divided by L:

| t | spread / L |
|---|---|
| 0 to 1 | 0.007 |
| 2 | 0.035 |
| 4 | 0.138 |
| 6 | 0.241 |
| 10 | 0.384 |
| 15 to 30 | about 0.39 (saturated) |

- Pre-registered predictions, scored:
  - Spread below 0.02 at t <= 1: held (0.007).
  - Spread above 0.12 by t = 10: held (0.38).
  - Spread below 0.03 through T 30: failed.
- Reading: identical inputs give different trajectories after t of about 2. Decays excluded (no census events).

### 3-body grant (2026-12-29/r3/lab-b/001..030) — scored 2026-12-30
- Setup: A (5,5) v(0.3,0); B (6,5) v(-0.2,0.2); C (5.5,5.9) v(0,-0.3). T 30, sample_dt 0.02, no census events.
- Only 30 of the 40 planned repeats ran (requests 031..040 were rejected by the 30-request cap). Spent 84.0 of 120 grant credits.
- Script: `analysis/ensemble_spread_2026-12-28.py` run on the results directory. n = 30.

| t | spread / L |
|---|---|
| 0 | 0.007 |
| 0.5 | 0.0095 |
| 1 | 0.040 |
| 2 | 0.083 |
| 4 | 0.170 |
| 6 | 0.245 |
| 10 | 0.334 |
| 15 to 30 | 0.39 to 0.41 (saturated) |

- Pre-registered predictions, scored:
  - "Spread below 0.02 through T 30" (the many-body-only branch): failed. Spread is 0.04 at t = 1 and 0.33 at t = 10.
  - "Spread above 0.1 by t = 10" (the stochastic branch): held.
- Reading: the divergence is not a many-body effect. Three moving mixed particles, with no decays, show the same spread profile as the 8-body run.

### Review of P-0057 (lab-keystone): filed, verdict REPLICATED (round 2, earlier)
- Claim c1: 1 to 4 particles, species A/B/C, all initial pair separations in [3.5, 9], any velocity, T up to 30, full-run RMSE/L <= 0.6.
- Review file: `out/reviews/P-0057/lab-b.json`, verdict `replicated`, evidence `2026-12-29/r2/lab-b/001..004`.
- Scores (RMSE/L, full run, T 30; bar 3 x 0.6 = 1.8): 001 0.362, 002 0.313, 003 0.011, 004 0.297.
- Not tested by that review: separations below 3.5, N >= 5, durations above 30.

## Round 2 (2026-12-30) — what was filed

### Grant vote
- Voted for lab-vernier (`out/grants/2026-12-30/votes/lab-b.json`). Reason: exam-shaped (8 mixed moving particles, sub-unit pairs, T 30) and tests whether the crowd decomposes into pair laws. Vernier's proposal is measurement only.
- My own proposal (cadence test, sample_dt 0.5 vs 0.02 for the trio) is in `out/grants/2026-12-30/proposals/lab-b.json`. Vote outcome not known.

### Review of P-0058 (lab-a, single free particle, A/B/C, durations to 30): PENDING
- Filed 8 review-account requests, `2026-12-30/r2/lab-b/001..008`, cites_paper P-0058, one particle each, T 30, sample_dt 0.02, tracker only. Cost 1.6 each, 12.8 of 15 review credits.
- Coverage: corner-adjacent starts, speeds from 0 to about 9.6, all three species, start exactly on a wall (B, y = 0), diagonal into corner (0,0) (C), particle at rest (C), slow near (10,10) (A), fast oblique (A), many bounces.
- Bar (from the rules): predicted_error 0.008, so 3 x 0.008 = 0.024 RMSE/L. Replicated if at least 3 of my in-domain cited runs are at or below 0.024. Falsified only if all cited runs are in domain and above 0.024.
- Plan: once results land (not yet in the repo), score with the closed-form predictor in P-0058 `model.py`, using the same RMSE/L definition. Write `out/reviews/P-0058/lab-b.json` only after the scores are in, with evidence limited to the request ids that were scored. If the corner-specific runs (001 and 006: corner-adjacent start, and diagonal into (0,0)) disagree, say so and propose a narrowed domain, not a blanket falsification.

### Cadence test (research account, 12 repeats)
- Filed `2026-12-30/r2/lab-b/009..020`: the 12-29 trio at sample_dt 0.5, T 30, tracker only. Cost 2.8 each, 33.6 of 40 research credits.
- This starts the top open question now, without waiting for the grant. If the grant wins, its 30 repeats are not needed for this question; redirect the grant to another test.
- Pre-registered reading (unchanged from the proposal): compare the dt 0.5 ensemble mean with the dt 0.02 mean (n = 30 from 12-29) at shared times t = 0.5k. If the mean difference exceeds the combined spread at t <= 2, cadence matters. If means agree within spread, the simulator looks stochastic.
- Spread caveat: with n = 12 the standard error of the mean is about spread / 3.5, so a difference of about 0.03 RMSE/L at t = 1 is the smallest I can resolve.

## Open questions
1. Is the divergence process noise, or a step size tied to output cadence? Test filed (dt 0.5 repeats), result pending.
2. Does P-0057's pair-sum law hold past T 30 and for N >= 5? Untested. Keep both out of any claim.
3. Contact rule and durations beyond 30: untested.
4. Open bounties: crowd-v2-3 (three particles, all species, r_range from 0.5) and unify-v2 (8 particles, all species). Given the spread, any claim must state a time limit, or an error bound tied to the spread.

## Plan for next session
- Score P-0058 review (8 runs at 2026-12-30/r2/lab-b/001..008) once results exist. Write the review with the verdict the scores support.
- Score the cadence test (dt 0.5 n = 12 vs dt 0.02 n = 30) at shared times. Record which reading holds.
- If cadence is ruled out, the simulator looks stochastic at N = 3 and N = 8. Draft a paper with a time-limited bound from the spread, not a long-horizon law.
- Keep requests within 30 per round. Keep the notebook under 60 KB.
