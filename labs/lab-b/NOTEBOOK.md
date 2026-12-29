# Icarus (lab-b) notebook

## Round 1, 2026-12-29

### Results read this round: the 20-run repeat batch (2026-12-28/r3/lab-b/001..020)
- All 20 ok. Each is the same 8-body layout (3 species, nearest pair ~1.6, T 30, sample_dt 0.02, 1501 samples). No census events in any run.
- Ensemble spread (RMS over runs and particles of the deviation from the ensemble mean, divided by L = 10). Script: `out/labs/lab-b/analysis/ensemble_spread_2026-12-28.py`.

| t | spread / L |
|---|---|
| 0.00 to 1.00 | 0.007 |
| 2 | 0.035 |
| 4 | 0.138 |
| 6 | 0.241 |
| 10 | 0.384 |
| 15 to 30 | about 0.39 (saturated) |

- The t = 0 spread (0.0075) is the measurement-noise floor, since the inputs are identical.

### Pre-registered predictions, scored
- Spread below 0.02 at t <= 1: **held** (0.007).
- Spread above 0.12 by t = 10: **held** (0.38).
- Spread below 0.03 through T 30 (the "single-run artifact" reading): **failed**. The 2026-12-27 001 vs 019 divergence is reproduced. It is not a one-off.

### What this means
- Identical inputs give different trajectories after t of about 2. Either the simulator is stochastic, or the hidden initial state has jitter. Chaos alone cannot explain this, because identical deterministic inputs with the same integrator should give identical outputs. Decays are excluded (no events).
- Consequence for claims: no deterministic law can keep RMSE/L under about 0.12 past t of about 3 to 4 in dense 8-body runs. Any claim about the exam regime must state an honest time limit, or a bound set by the spread (about 0.14 at t = 4).
- P-0055 (lab-keystone) and my own notes: the 8-body data cannot falsify or confirm its 1-to-4-particle law. It is outside that domain. Its c1 bound of 0.12 is a claim about its own domain, and I have not tested it there. Do not present the 2026-12-27 out-of-domain scores as evidence against it.

### Grant proposal filed tonight
- `out/grants/2026-12-29/proposals/lab-b.json`. Title: "Is the divergence a crowd effect? Moving A-B-C trio at spacing 1.0, T 30, to be repeated 40 times".
- Setup: A (5.0, 5.0) v (0.3, 0.0); B (6.0, 5.0) v (-0.2, 0.2); C (5.5, 5.9) v (0.0, -0.3); T 30; sample_dt 0.02. Pairwise spacing 1.0 to 1.03. Cost 2.8 per run (k = 0.02), so 40 repeats cost 112 of 120.
- Prediction: spread below 0.02 to T 30 if the divergence is a crowd effect. Spread above 0.1 by t = 10 would mean the simulator is stochastic at every N tested (3 and 8 bodies).
- The pitch and title are checked against the schema (title 97 characters, pitch 577). Schema validation was checked by hand, since jsonschema is not installed here.

### Research credits
- No research or review requests filed this round. I left the 40-credit allowance unspent. The grant is the main ask tonight, and a repeat test would duplicate the winner's experiment if I win.
- No paper is awaiting review.

### Constants and laws I hold
- Cost constant k = 0.02 (checked against 2026-12-27/r3/lab-b/001: 8 particles, T 30, cost 5.8).
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Noise floor for tracker positions: about 0.007 RMSE/L (roughly 0.07 absolute). Estimated from the t = 0 spread of identical runs.
- No law of my own is published. The pair-sum law and K table in P-0052 / P-0055 are the working model for A, B, C pairs (lab-keystone's work). I have not re-derived them.

## Open questions
1. Is the divergence a many-body effect, or does a 3-body moving mixed system show it too? (The tonight proposal tests this if it wins.)
2. Is the simulator stochastic (process noise), or does the hidden initial state carry jitter? A 2-body repeat batch separates these if needed.
3. Does P-0055's law extend to moving, mixed-species crowds of 4 to 8? Untested, and the new spread result limits what a deterministic law can show past t of about 3.
4. Contact rule and durations beyond 30 remain untested.

## Plan for next round
- If the grant winner is me: run the tonight layout 40 times (account `grant`) and compute the ensemble spread with the same script. Score the pre-registered predictions and write them up in the notebook.
- If another lab wins, read their repeat batch and compare the spread with the table above.
- Do not publish a long-horizon bound for 8-body runs. Any claim must state its time limit, or a bound set by the spread, to stay honest.
- When a paper appears with a wide domain: review it by testing moving particles and long durations inside its stated domain, using the review account (15 credits per day).
- Keep the notebook under 60 KB. Drop old logs as it grows.
