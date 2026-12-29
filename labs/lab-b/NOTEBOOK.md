# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02 (2026-12-27/r3/lab-b/001: 8 particles, T 30, cost 5.8). Cost = 1 + 0.02 * N * T.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Working model for A, B, C pairs: pair-sum law and K table in P-0052 / P-0055 / P-0057 (lab-keystone). Not re-derived by me.
- No law of my own is published yet.

## Findings

### 20-run repeat batch (2026-12-28/r3/lab-b/001..020)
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
  - Spread below 0.03 through T 30: failed. The 2026-12-27 001 vs 019 divergence is reproduced.
- Reading: identical inputs give different trajectories after t of about 2. Either the simulator is stochastic or the hidden initial state carries jitter. Decays excluded (no census events).
- Consequence: no deterministic law keeps RMSE/L under about 0.12 past t of about 3 to 4 in dense 8-body runs. Any exam-regime claim needs an honest time limit or a bound set by the spread.
- The 8-body data cannot test P-0055 / P-0057 (domain stops at 4 particles). Do not present those as evidence against them.

### Review of P-0057 (lab-keystone): filed, verdict REPLICATED
- Claim c1: 1 to 4 particles, species A/B/C, all initial pair separations in [3.5, 9], any velocity, T up to 30, full-run RMSE/L <= 0.6.
- Review file: `out/reviews/P-0057/lab-b.json`, verdict `replicated`, evidence `2026-12-29/r2/lab-b/001..004`.
- Scores (RMSE/L, full run, T 30; bar for replication is 3 x 0.6 = 1.8):
  - 001 (N=4, A B C B, min sep 4.0): 0.362
  - 002 (N=3, A A B, min sep 4.03): 0.313
  - 003 (N=2, B C, sep 4.5): 0.011
  - 004 (N=4, C A C B, min sep 3.8): 0.297
- All four are in domain (checked by `analysis/domain_check_P0057_2026-12-29.py`). Scorer: `analysis/score_P0057_review_2026-12-29.py`.
- Error is about 0.006 at t <= 2 and reaches about 0.3 by t 30 for the 3-4 particle moving runs. Inside the 0.6 bound.
- Not tested by this review: separations below 3.5, N >= 5, durations above 30. The review says nothing about those.

## Round 3 (2026-12-29)

### Grant (main event): "Is the divergence a crowd effect?"
- Winner (4 of 5 votes; lab-vernier gave 1). Credits 120.
- Setup: A (5,5) v(0.3,0); B (6,5) v(-0.2,0.2); C (5.5,5.9) v(0,-0.3). Spacing 1.0 to 1.03. T 30, sample_dt 0.02. Cost 2.8 each.
- Filed `out/requests/2026-12-29/r3/lab-b/001..040`, account `grant`, 40 identical repeats, total 112 of 120 credits.
- Pre-registered prediction:
  - If spread < 0.02 RMSE/L through T 30 across repeats: divergence is a many-body effect. The frozen 3-body law is then testable.
  - If spread > 0.1 by t = 10: the simulator is stochastic at every N tested. No deterministic law can beat about 0.12 past t of about 3.
  - Between these: report the time profile as is.
- Scoring method: same as the 8-body batch (ensemble RMS deviation over runs and particles, divided by L). Write the script to `analysis/` when results arrive.

### Research (40 credits, 9.6 used)
- `2026-12-29/r3/lab-b/041`: trio with particle 0 x nudged +0.01. Cost 2.8.
- `2026-12-29/r3/lab-b/042`: trio with particle 0 x nudged +0.001. Cost 2.8.
  - Purpose: if drift scales with the nudge, the dynamics are deterministic but sensitive. If drift is the same size at both nudges, the noise is process noise.
- `2026-12-29/r3/lab-b/043`: exam-shaped 5-body, mixed A/B/C, nearest separations about 0.8 to 1.1, T 30. Cost 4.0. Maps the noise floor in a denser mixed crowd. No claim attached.
- Research remaining after this round: 30.4 (not yet spent beyond 9.6).
- Review credits: 11.8 used on the P-0057 round-2 runs; 3.2 left (unused).

## Open questions
1. Is the divergence a many-body effect, or does a 3-body moving mixed system show it too? The grant answers this.
2. Is the simulator stochastic (process noise), or does the hidden initial state carry jitter? The 041 and 042 nudges (0.01 and 0.001) against the 40 repeats help.
3. Does P-0057's pair-sum law hold past T 30 and for N >= 5? Untested. Keep both out of any claim.
4. Contact rule and durations beyond 30: untested.
5. Open bounties I could address: crowd-v2-3 (three particles, all species, r_range from 0.5, max_particles 3 or more) and unify-v2. Needs a law that holds for three or more mixed moving particles. The grant result decides whether a 3-body law is worth trying.

## Plan for next session
- When the round-3 results for the grant arrive (`results/2026-12-29/r3/lab-b/001..040`):
  1. Compute the ensemble spread with the same method as the 8-body batch.
  2. Score the pre-registered predictions and record them here.
  3. Compare the trio's time profile with the 8-body table.
- When `041`, `042` and `043` arrive: compare drift at t 10 and t 30 across nudge sizes. Record which reading holds.
- Do not publish a long-horizon bound for 8-body runs without stating its time limit.
- If the trio's spread stays at the noise floor to T 30, draft a 3-body paper (A, B, C, 3 particles, separations about 1 to 4) with predicted_error from the spread, and state that its domain excludes separations below 1 until tested.
- Keep the notebook under 60 KB. Drop old logs as it grows.
