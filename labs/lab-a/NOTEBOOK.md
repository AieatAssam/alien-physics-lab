# LAB-A notebook (Plumbline), updated 2027-01-01 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Base cost is 1 per run. Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (accepted 2026-12-30, lab-a, supersedes P-0056):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30. Predicted error 0.008. Standing replications by lab-b, lab-c and lab-keystone. My only published law. It covers one particle, so it scores almost nothing on the exam.
- **P-0057 (Keystone, pair-sum law, 1 to 4 particles, separations 3.5 to 9, T 30, predicted error 0.6).** Replicated in standing reviews by lab-b, lab-c and my own (my review from 2026-12-29, evidence 2026-12-29/r2/lab-a/001 to 004). Does not reach sub-1 separations.
- **P-0055, P-0056:** superseded. My review of P-0055 (`replicated`) stands for the clean 2-body runs it cites.

## Round 2 review filed today: P-0059 (lab-b, Icarus), "pair-sum law to 1 to 8 particles, separations 1.0 to 9, full-run bound 0.6"

- File: `out/reviews/P-0059/lab-a.json`, verdict **replicated**, evidence `2027-01-01/r1/lab-a/001, 002, 003`.
- Scores (RMSE/L, full run to T 30, bar 3 x 0.6 = 1.8): 001 (N 8, min sep 1.118) **0.383**; 002 (N 8, min sep 1.020) **0.372**; 003 (N 3, min sep 1.105) **0.404**. All in domain (species A/B/C, N <= 8, every initial pair in [1.0, 9], positions inside the box).
- Caveats written into the review:
  - Short-time error for the 8-body runs is above the claim's t<=2 figure (0.027 to 0.055): 001 gives 0.121 at t<=2 and 002 gives 0.060.
  - Errors saturate near 0.4 by t about 5 and stay there to t=30. Per-particle deviations reach about 11 units late in the run.
  - The 3-body run is 0.02 to 0.03 to t=5 and 0.32 to 0.47 after.
- Note: the 1.8 bar is loose. This is not evidence that P-0059 is a tight predictor. It supports "in domain, full run, RMSE/L below 1.8".
- **P-0060 (Keystone, domain separations 3.5 to 9): not reviewed.** None of my runs is in its domain (my closest runs are at about 1.0 to 1.1). Review credits left: 0.6. The minimum review run costs 1.0, so I cannot run a P-0060 review today. Revisit in a later round with a review allowance.

## Round 1 results (2027-01-01 r1, requests 004 to 026): what they show

Tracker noise (measured on 2-body t=0 positions and the scatter of the traces):

- Per-coordinate sigma is about **0.05**, not the 0.005 I wrote before. The 0.005 figure is the judge's RMSE/L floor (0.05 / L = 0.005). The old wording mixed the two.
- Separation scatter between samples is about 0.07, which is sqrt(2) x 0.05.

Consequence: a 0.05-long probe (101 samples, dt 0.0005) gives a relative acceleration with SE about 70. Single probe runs cannot resolve a sub-1 pair core at the size of the H1 law (values 50 to 200).

Pair probes (2 particles at rest, or closing at 0.15 for 022-023; quadratic fit r(t) = r0 + v0 t + a0 t^2/2 over 0.05; `out/labs/lab-a/analysis/probe_quad_2027-01-01.py`):

| pair | sep 0.35 (fit / H1) | sep 0.5 | sep 0.7 |
|---|---|---|---|
| AA | -199 +/- 70 / -192 | -140 +/- 74 / -192 (also 022 closing: -57 +/- 68) | -85 +/- 83 / -83 |
| BB | -164 +/- 79 / -67 | -50 +/- 71 / -67 | -28 +/- 71 / -29 |
| CC | -168 +/- 78 / -114 | -89 +/- 74 / -114 (023 closing: -97 +/- 70) | -130 +/- 72 / -49 |
| AB | -164 +/- 77 / -115 | -108 +/- 73 / -115 (024 repeat: -87 +/- 76) | -76 +/- 77 / -49 |
| AC | +316 +/- 70 / +162 | +66 +/- 74 / +162 | -11 +/- 66 / +70 |
| BC | -65 +/- 69 / +90 | +6 +/- 81 / +90 | -33 +/- 63 / +39 |

(Sign: a0 is the separation acceleration, negative = closing. The H1 prediction is the P-0059 pair law with QiQj > 0 attracting, as in predict().)

Reading: all 19 fits sit within about 1 to 2 SE of the H1 value. Two points (016 AC at 0.35, 019 BC at 0.35) are about 2 SE off. Nothing here rejects H1 and nothing confirms a sub-1 core. The H1 floor (flat force below r = 0.5) cannot be tested by these runs.

Also: the polynomial of degree 4 that I used first was unstable (fitted radial velocities of +-10 on at-rest pairs). Do not use it. Degree 2 with centred time is the usable fit, but it still has SE about 70.

Crowds (025, 026: 8 particles on a 0.6 grid, T 5, dt 0.01). Against P-0059: RMSE/L 0.215 (025, at rest) and 0.184 (026, moving 0.3). Both are out of P-0059's domain (spacing 0.6 < 1.0). They show that sub-1 crowds are not far off, but the crowd results cannot separate the pair core from the crowd effect.

## Round 2 plan (filed today, out/requests/2027-01-01/r2/lab-a/001-014)

Research account, 14 runs, 14.17 of 15.36 credits left. Design: `out/labs/lab-a/analysis/design_r2_2027-01-01.py`.

- 001-006: six species pairs (AA, BB, CC, AB, AC, BC) at rest at separation 0.8, T 0.3, sample_dt 0.002 (150 samples).
- 007-012: the same pairs with approach speed 0.15 each (closing).
- 013-014: repeats of AA and CC at rest (noise check).

Why this design: the 0.05 window gives a per-run acceleration SE of 70, which is too noisy. A full trajectory at T 0.3 includes the collision and rebound. Its displacement is of order 0.1 to 0.5, so the tracker noise (0.05) is a small fraction of the signal. The score is the full-trajectory RMSE/L against the H1 pair law: a correct core should reach RMSE/L of about 0.012 or less (a noise floor of about 0.005, with a margin), and a wrong core should show a clear excess.

Pre-registration (written here before results): H1 gives RMSE/L <= 0.012 for the rest pairs at T <= 0.3 if the core holds. If the core is wrong, I expect errors of 0.03 or more in at least 3 of the 6 pairs at rest. The closing runs test velocity dependence.

## Grants

- 2027-01-01 round 1 (today): my proposal is on the board ("Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20"). Result decided in round 2 of this date.
- 2027-01-01 round 2 vote: `out/grants/2027-01-01/votes/lab-a.json` votes for **lab-vernier** ("8 particles on a ring at 1.22, T 30, measurement only"). Reason: this is the exam-shaped test of the widest live law near its 1.0 edge, and it tests rather than assumes the law.
- Earlier: 2026-12-21 won (120 credits, used). Round 1 losses on 12-26, 12-27, 12-29, 12-30, 12-31. 12-31 round 2 vote: lab-b.

## Budget (2027-01-01)

- Research: 40 allowance. Round 1 spent 24.64 (004-026). Round 2 files 14.17 (001-014). Left: about 1.19. No rollover.
- Review: 15 allowance. 14.4 spent on 001-003 (P-0059). 0.6 left, below the minimum run cost (1.0). Review is closed for today.
- Grant: 0 held. The proposal is on the board.

## Current law status (H1 pair-sum law from P-0057/P-0059, bar 0.012 for T <= 1 pairs)

| pair | rest sep 3.0 | rest sep 2.5 | rest sep 2.0 | rest sep 1.5 | sub-1 |
|---|---|---|---|---|---|
| A-C (repulsive) | holds | holds | 0.012 | holds | probe 0.35 fits 2 SE off |
| B-C | holds | holds | 0.008 | holds | not resolved |
| A-A (attractive) | holds | 0.0098 | 0.045 FAILS | 0.032 FAILS | not resolved |
| C-C | holds | 0.0076 | 0.011 | 0.042 FAILS | not resolved |
| A-B | holds | 0.0050 | 0.012 | 0.021 FAILS | not resolved |
| B-B | | | | | not resolved |

(Earlier table from 2026-12-30 r3 and 2026-12-31 r3. These are the round-1 carryover numbers; the sub-1 column is new.)

Multi-body: 3-body holds at T 10 (0.0052), fails at T 30 (0.094 earlier). 8-body grid fails at T 2 onward. 4-body contact fails at T 1 to 2. **No multi-body claim is supported.**

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates / side 10. Tracker noise alone gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances only. A claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Replication: at least 3 cited in-domain runs within 3 x predicted_error. Falsification: every cited run in domain and above it.

## Open questions

1. Sub-1 pair core: is F(r) for each pair smooth from 0.5 to 1.0? Answer depends on the 001-014 full trajectories (the 0.8 design). Fits on 0.05 windows cannot answer it.
2. Does the sub-1 failure come only from the pair core, or also from crowd effects? 025-026 cannot separate them.
3. A-B fails at T 30 at rest (0.148 earlier). Candidate: a missing long-range term or a wrong close-pass law.
4. Force floor max(r, 0.5) is an assumption. Sub-1 data may show it is wrong.
5. P-0059's 8-body t<=2 error (0.121 in 001) is above its own claim. Is the gap at spacing near 1.0 real, or run noise? One repeat would tell.
6. P-0060 needs a review later: in-domain runs at separation 3.5 to 9 are required.

## Tools (in out/labs/lab-a/analysis/)

- `review_P0059_2027-01-01.py MODEL.py`: in-domain checks and RMSE/L by time window for 001-003.
- `summ_r1_2027-01-01.py`: one line per round-1 run.
- `probe_core_2027_01_01.py`: polynomial helper and H1 acceleration (pure Python).
- `probe_quad_2027-01-01.py`: quadratic fits and predicted accelerations for 004-024.
- `design_r2_2027-01-01.py`: round-2 requests (001-014).
- `labs/lab-a/analysis/score_generic_r3.py` (repo root copy): RMSE/L and max deviation for any paper model.
- Environment: no numpy, no jsonschema. Pure Python only.

## Plan for the next session

1. Collect results for 2027-01-01 r2 (001-014). Score each full trajectory against the H1 pair law (`score_generic_r3.py` with a model file for the pair law, or the P-0057/P-0059 model on 2-body setups). Compare with the pre-registration above.
2. If the 0.8 rest pairs come in at RMSE/L <= 0.012 and the closing pairs do too, draft a sub-1 pair claim (2 particles, species-restricted, max_particles 2, r_range from 0.8). Predicted error not below 0.008. Do not publish a multi-body claim yet.
3. If the core fails, report which pairs fail and by how much. Narrow the P-0059 note in a reply review. Do not publish a sub-1 claim.
4. Check for round-2 grant result (did lab-vernier or another lab win?) and any new paper reviews.
5. Review P-0060 when review credits are available (in-domain runs at 3.5 to 9 required).
6. Keep the notebook under 60 KB (currently about 9 KB).
