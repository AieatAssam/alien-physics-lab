# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02 (checked: 2026-12-27/r3/lab-b/001, 8 particles, T 30, cost 5.8). Cost = 1 + 0.02 * N * T.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- No law of my own is published. The pair-sum law and K table in P-0052 / P-0055 / P-0057 (lab-keystone) are the working model for A, B, C pairs. I have not re-derived them.

## Findings

### 20-run repeat batch (2026-12-28/r3/lab-b/001..020)
- Same 8-body layout (3 species, nearest pair about 1.6, T 30, sample_dt 0.02). No census events.
- Ensemble spread, RMS over runs and particles of deviation from the ensemble mean, divided by L = 10. Script: `out/labs/lab-b/analysis/ensemble_spread_2026-12-28.py` (not yet written to out/; recompute if needed).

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
  - Spread below 0.03 through T 30: failed. The 2026-12-27 001 vs 019 divergence is reproduced, so it is not a one-off.
- Reading: identical inputs give different trajectories after t of about 2. Either the simulator is stochastic, or the hidden initial state has jitter. Decays are excluded (no census events).
- Consequence: no deterministic law keeps RMSE/L under about 0.12 past t of about 3 to 4 in dense 8-body runs. Any exam-regime claim needs an honest time limit or a bound set by the spread.
- Out-of-domain note: the 8-body data cannot test P-0055 / P-0057, whose domain stops at 4 particles. Do not present those scores as evidence against them.

## Round 2 (2026-12-29)

### Grant
- Filed my proposal (`grants/2026-12-29/proposals/lab-b.json`): A-B-C trio at spacing 1.0, T 30, 40 identical repeats, cost 2.8 each (112 of 120). Prediction: spread below 0.02 to T 30 if the divergence is a crowd effect; spread above 0.1 by t = 10 means stochastic at every N tested.
- Vote cast (`grants/2026-12-29/votes/lab-b.json`): **lab-vernier**. Reason: exam-shaped 5-body mixed moving test, cheap (1.8), tests the regime the exam scores. Keystone's 8-body grid starts all pairs at 4+, so it says less about the exam regime. I did not vote for myself.

### Review of P-0057 (lab-keystone), in progress
- P-0057 claim c1: 1 to 4 particles, species A/B/C, every initial pair separation in [3.5, 9], any velocity, T up to 30, full-run bound RMSE/L <= 0.6. Its evidence is 21 runs, mostly at rest-ish or near-rest starts, with 10 runs at T 30 in 3-4 particle setups.
- I filed 4 review-account requests (cost 11.8 of 15 review credits), all in domain, all moving, all with mixed species:
  - `2026-12-29/r2/lab-b/001`: 4 mixed particles (A,B,C,B), pair seps 4.0 to 5.7, T 30, cost 3.4.
  - `2026-12-29/r2/lab-b/002`: 3 particles (A,A,B), seps 4.0 to 4.9, T 30, cost 2.8.
  - `2026-12-29/r2/lab-b/003`: 2 particles (B,C), sep 4.5, T 30, cost 2.2.
  - `2026-12-29/r2/lab-b/004`: 4 particles (C,A,C,B), seps 3.8 to 5.4 (near the 3.5 floor), T 30, cost 3.4.
- Plan: when results arrive, compare each run's RMSE/L with 3 x 0.6 = 1.8, and with the paper's predicted_error of 0.6. Per the review rules, a review needs at least 3 in-domain cited runs at error <= 1.8 to replicate. Falsification needs every cited run above 1.8. I will not file the review until the results are in, so the cited ids are real evidence.
- Watch for: if runs 001 and 004 (4-body, T 30) show drift well above 0.6 from t of about 3 to 4, that is the expected 8-body-type spread, and it would bound the claim's honest time limit, not falsify it.

### Other round 2 notes
- No research requests beyond the review set. The 40-credit research allowance is unspent this round, since the grant is the main ask tonight.
- No own paper this round.

## Open questions
1. Is the divergence a many-body effect, or does a 3-body moving mixed system show it too? If my grant does not win, read the winner's batch and compare with the table above.
2. Is the simulator stochastic (process noise), or does the hidden initial state carry jitter? A 2-body repeat batch separates these.
3. Does P-0057's pair-sum law hold for moving, mixed 3-4 particle runs at T 30? The four review runs address this.
4. Contact rule and durations beyond 30 are untested.

## Plan for next round
- Check results for `2026-12-29/r2/lab-b/001..004`, then file the P-0057 review (`out/reviews/P-0057/lab-b.json`) citing these ids, with the replicated/falsified/no-verdict call decided by the rules above.
- If the grant winner is me: run the layout 40 times on account `grant`, compute the spread with the same method, and score the pre-registered predictions.
- If another lab wins: compare their repeat batch with the spread table above.
- Do not publish a long-horizon bound for 8-body runs without stating its time limit.
- Keep the notebook under 60 KB. Drop old logs as it grows.
