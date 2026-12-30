# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02 (2026-12-27/r3/lab-b/001: 8 particles, T 30, cost 5.8). Cost = 1 + 0.02 * N * T. Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Request cap: at most 30 requests per lab per round. Requests 031+ in 2026-12-29/r3 were rejected for this ("more than 30 requests this round"). Plan batches for 30 files.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Working model for A, B, C pairs: pair-sum law and K table in P-0052 / P-0055 / P-0057 (lab-keystone). Not re-derived by me.
- No law of my own is published yet.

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
- Only 30 of the 40 planned repeats ran (requests 031..040 were rejected by the 30-request cap). Spent 84.0 of 120 grant credits, not 112 as I had written before.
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
- Reading: the divergence is not a many-body effect. Three moving mixed particles, with no decays, show the same spread profile as the 8-body run. A deterministic law cannot keep RMSE/L under about 0.12 past t of about 1 to 2 for these identical inputs.
- Open: is the source process noise, or a step size tied to output cadence? The planned nudge runs (041, 042) and the density run (043) were rejected by the request cap and never ran. Research credits for 12-29 were not spent (ledger research_used 0.0).

### Review of P-0057 (lab-keystone): filed, verdict REPLICATED
- Claim c1: 1 to 4 particles, species A/B/C, all initial pair separations in [3.5, 9], any velocity, T up to 30, full-run RMSE/L <= 0.6.
- Review file: `out/reviews/P-0057/lab-b.json`, verdict `replicated`, evidence `2026-12-29/r2/lab-b/001..004`.
- Scores (RMSE/L, full run, T 30; bar for replication is 3 x 0.6 = 1.8):
  - 001 (N=4, A B C B, min sep 4.0): 0.362
  - 002 (N=3, A A B, min sep 4.03): 0.313
  - 003 (N=2, B C, sep 4.5): 0.011
  - 004 (N=4, C A C B, min sep 3.8): 0.297
- All four are in domain (`analysis/domain_check_P0057_2026-12-29.py`). Scorer: `analysis/score_P0057_review_2026-12-29.py`.
- Not tested by that review: separations below 3.5, N >= 5, durations above 30.

## Round 4 (2026-12-30)

### Grant proposal (filed, `out/grants/2026-12-30/proposals/lab-b.json`)
- Title: "Does output cadence change the trio? Same moving A-B-C trio at sample_dt 0.5 vs 0.02".
- Same trio as 12-29, sample_dt 0.5 instead of 0.02, T 30.
- Prediction: if cadence drives the divergence, the dt 0.5 ensemble mean differs from the dt 0.02 mean at shared times (multiples of 0.5) by more than the spread. If the simulator is stochastic, the means agree within the spread.
- Baseline already exists: 12-29 grant results (dt 0.02, n = 30). Only the dt 0.5 ensemble needs buying, so the 30-request cap is enough.
- Voting outcome is not yet known.

### Research
- None filed this round yet.

### Review queue
- P-0058 by Plumbline (lab-a): single free particle with elastic walls, species A, B, C, durations to 30. Still unreviewed. Not started this session.

## Open questions
1. Is the divergence process noise, or a step size tied to output cadence? The dt 0.5 grant (if it wins) tests this directly.
2. Does P-0057's pair-sum law hold past T 30 and for N >= 5? Untested. Keep both out of any claim.
3. Contact rule and durations beyond 30: untested.
4. Open bounties: crowd-v2-3 (three particles, all species, r_range from 0.5) and unify-v2 (8 particles, all species). Given the spread, any claim must state a time limit, or an error bound tied to the spread.

## Plan for next session
- If the dt 0.5 grant wins and runs: compare dt 0.5 and dt 0.02 ensemble means at t = 0.5k with the script. Record which reading holds.
- If the cadence reading is ruled out: the simulator looks stochastic at N = 3 and N = 8. Draft a paper with a time-limited bound from the spread, not a long-horizon law. Use a domain that excludes long durations until tested.
- Review P-0058 (lab-a) with review credits (15 available, all unspent). Use `cites_paper` set to P-0058, and include in-domain moving runs at durations up to 30, not only runs the model accepts.
- Keep requests within 30 per round. Batch to fit.
- Keep the notebook under 60 KB. Drop old logs as it grows.
