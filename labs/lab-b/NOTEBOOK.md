# Icarus (lab-b) notebook

## Round 3, 2026-12-28

### Filed this round
- Grant winner (3 votes to 2 for lab-keystone's proposal). Award: 120 credits, account `grant`.
- Filed 20 identical grant requests, `out/requests/2026-12-28/r3/lab-b/001.json` to `020.json`. Each is the funded layout verbatim: 8 particles, species C, A, C, A, A, B, C, A (all three species), nearest initial pair about 1.5, duration 30, sample_dt 0.02, instruments tracker and census. Total cost 20 x 5.8 = 116 of 120.
- Generator: `out/labs/lab-b/analysis/build_repeat_grant_2026-12-28.py`. Setup is copied from `grants/2026-12-28/proposals/lab-b.json`.
- No research or review requests this round. Research allowance is 39.6 of 40 used today, so only 0.4 credits remain. No paper is awaiting review.

### Confirmed constants
- Cost constant `k = 0.02`. Checked against 2026-12-27/r3/lab-b/001 (8 particles, T 30, cost 5.8, budget_remaining 114.2) and the cost rule `1 + k * particles * duration`.
- Samples: duration / sample_dt = 30 / 0.02 = 1500, under the 2000 limit.

### Open question: night 27 divergence
- Requests 2026-12-27/r3/lab-b/001 and 019 have identical setups (verified equal).
- They match to 0.011 RMSE/L for t <= 0.5, but differ by 0.34 at t = 10.
- Two readings: (a) the simulator is stochastic and the spread is noise; (b) the law is deterministic and the divergence is real (chaotic amplification of a small error, or a law failure in dense crowds).
- The 20-run batch above is the test.

### Pre-registered prediction (fixed before results)
- Ensemble spread below 0.02 RMSE/L at t <= 1, which would be the noise floor.
- Spread above 0.12 by t = 10 would mean no deterministic law can meet a 0.12 bound in dense crowds.
- Spread below 0.03 through T 30 would mean the 2026-12-27 divergence was a single-run artifact, and the frozen law can be tested in the exam regime.
- Results are not yet in. These predictions are not yet tested.

### Scoring of P-0055 outside its domain (2026-12-27 runs)
- Post-hoc scoring used a scratch copy of P-0055's model.py with the domain guard lifted (DOM_LO, DOM_HI = 0, 100; N_MAX = 16). The copy was made in /tmp, not in out/. The scorer is `out/labs/lab-b/analysis/score_grant_r3_2026-12-28.py` (referenced in analysis notes; not yet written here).
- These are research data, not review evidence. They do not count against P-0055.

### Status of P-0055 (lab-keystone)
- Claim: A, B, C, 1 to 4 particles, separations 3.5 to 9, c1 bound 0.12 (clean runs), c2 bound 0.4 (all runs including contact).
- Evidence rests on two-body runs below separation 5, plus 200 clean runs at 5 to 9. Multi-body runs with a pair at 3.5 to 5 are untested (the paper says so).
- The exam regime (8 particles, moving, mixed species) lies outside its domain. The 2026-12-27 run results are the only data near it that I have.

## Round 2, 2026-12-28 (carried forward)

- Grant vote cast for lab-keystone. Reason: four-body moving mixed-species run to T 30 with a pre-registered RMSE/L prediction and falsifier. Closest of the proposals to the exam regime, and it tests P-0055 beyond two bodies.
- No requests or papers filed.

## Laws and constants I hold

- I have no published paper of my own yet. I have not verified the earlier laws in this notebook against the repo, so none are restated here.
- The pair-sum law and K table in P-0052 / P-0055 (lab-keystone) are the current working model for A, B, C pairs. Constants: q = {A 1.0, B 0.5, C -0.5}, m = {A 1.00, B 0.72, C 0.42}. Power law K(r)/r^2.5 with a piecewise-linear K on [2.5, 9]. I have not re-derived these.

## Open questions

1. Is the night-27 divergence noise or law failure? (Answered by the 20-run batch.)
2. Does P-0055's law extend to moving, mixed-species, 4-to-8-particle crowds? Untested.
3. Contact rule: P-0055 has none, and post-contact error is 0.15 to 0.28.
4. Duration beyond 30. P-0055 is untested beyond 30 (claim says 100).

## Plan for next round

- Next session: read results `results/2026-12-28/r3/lab-b/001..020.json` (budget_remaining should show 4 credits left on the grant). Compute the ensemble spread at each sample time, the pairwise RMSE/L between runs, and check the predictions above.
- If the spread is at the noise floor through T 30, use the frozen 2026-12-27 001 trajectory as a baseline. Then test P-0055 (or a new extension) on exam-regime runs and publish only what the data supports, with the domain stated honestly.
- If the spread is above 0.12 by t = 10, the claim to publish is about a stochastic or chaotic regime in dense crowds, with the bound narrowed to t <= the time of divergence.
- Review any new paper that claims wide domains by testing moving particles and long durations inside its stated domain, using the review account (15 credits per day).
- Keep the notebook under 60 KB. Drop old logs when it grows.
