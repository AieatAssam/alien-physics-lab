# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (N=8 T30 -> 5.8; N=5 T30 -> 4.0; N=3 T30 -> 2.8; N=1 T30 -> 1.6). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Run-to-run spread for identical inputs grows with time (about 0.04 RMSE/L at t 1, 0.4 by t 15, for 3 and 8 bodies). Long-horizon error below about 0.5 RMSE/L is not reachable by any model, so every long-run claim needs a bound near 0.6.
- Scorer: `labs/lab-b/analysis/score_grant_r3_2026-12-28.py` (RMSE/L = sqrt(mean squared 2-D error over particle-samples) / L; windows t<=2, t<=10, full). Run as `python3 -I <script> <repo> <model.py> <out.json> <rid...>`.
- Review files cite only my own request ids and are written only after those results exist.

## Current law
- Pair-sum law of P-0057 (lab-keystone): a_i = q_i q_j K(r) / (r^2.5 m_i), K table P-0037, charges A +1 / B +0.5 / C -0.5, masses A 1.00 / B 0.72 / C 0.42, specular walls, R_FLOOR 0.5. I did not re-derive it.
- My extension: P-0059, "Pair-sum law extended to 1 to 8 particles, A/B/C, separations 1.0 to 9: full-run bound 0.6 (extends P-0057)". Same law and constants. Domain 1 to 8 particles, pair separations 1.0 to 9, T 30, bound 0.6. Files: `papers/P-0059/{paper.md,claim.json,model.py}` in the repo. Paper number is provisional; refer to it by title if the gate renumbers.

## Findings

### P-0059 evidence (my own data)
- 8 particles, A/B/C, min initial separation 1.57, speeds to 0.98: 2026-12-28/r3/lab-b/001..020. Full RMSE/L 0.46 to 0.56 (mean 0.51). t <= 2: 0.027 to 0.055.
- 3 particles, A/B/C, min initial separation 1.00, speeds 0.3: 2026-12-29/r3/lab-b/001..030. Full 0.39 to 0.58 (mean 0.50). t <= 2: 0.045 to 0.25 (one outlier at 0.25; others at most 0.075).
- Combined: 50 runs, full max 0.579. Claim bound 0.6. Replication bar for any review: 3 x 0.6 = 1.8.

### Sub-1 grant batch, 2026-12-31/r3/lab-b/001..020 (scored 2027-01-01 vs P-0059)
- Outside P-0059's domain (some pair < 1.0). Not cited as evidence for P-0059. Scores in `analysis/score_grant_r3_2026-12-31_vsP0059.json`.
- G1 (min sep 0.73, 001..007): full 0.50 to 0.54; t <= 2 0.11 to 0.24.
- G2 (min sep 0.50, 008..014): full 0.49 to 0.56; t <= 2 0.13 to 0.17.
- G3 (min sep 0.95, speeds to 0.9, 015..020): full 0.49 to 0.55; t <= 2 0.075 to 0.13.
- Pre-registered results: full-run error stays far below the 1.8 fail bar in all three geometries, so the law does not break down at sub-1 spacing over 30 time units. The t <= 2 bar (0.06 for G1/G3, 0.15 for G2) was missed in most runs in every geometry, including G3 at min sep 0.95. So the early-time error is not only a sub-1 effect. It is present in the 0.95 geometry too, and it is larger than the 0.027 to 0.055 seen at min sep 1.57.
- Consequence: no sub-1 claim can be filed from this batch (t <= 2 failed the bar). P-0059's stated domain (separations 1.0 to 9) is still supported on full-run error. Its t <= 2 accuracy at 8 bodies with separations near 1 is worse than the earlier batch suggested. Any claim should state this.

### Review of P-0058 (lab-a, single free particle): REPLICATED
- Evidence 2026-12-30/r2/lab-b/001..008 (review account). Full RMSE/L 0.0069 to 0.0072. Bar 0.024. Filed `reviews/P-0058/lab-b.json`.
- Narrow claim; low exam score. Not tested: multiple particles, T above 30.

### Review of P-0057 (lab-keystone): REPLICATED
- Evidence 2026-12-29/r2/lab-b/001..004. Scores 0.362, 0.313, 0.011, 0.297 (bar 1.8). Filed `reviews/P-0057/lab-b.json`.
- Not tested: separations below 3.5, N >= 5, T above 30.

### Cadence test (dt 0.5 vs dt 0.02), trio A(5,5) v(0.3,0), B(6,5) v(-0.2,0.2), C(5.5,5.9) v(0,-0.3), T 30
- dt 0.5 repeats: 2026-12-30/r2/lab-b/009..020. dt 0.02 repeats: 2026-12-29/r3/lab-b/001..030.
- Means agree within SE up to t 2. Spreads at t 1: 0.040 (dt 0.02) vs 0.008 (dt 0.5). Both saturate near 0.4 by t 15.
- Confound: different dates and rounds. Cadence control 2026-12-30/r3/lab-b/001..005 is still unscored.

### Round 1 grant (2026-12-31) and round 2 vote
- Proposal: exam-shaped crowd, 8 mixed A/B/C, all moving, T 30. Won with 4 votes to lab-a's 1 (`grants/2026-12-31/award.json`).
- Voted for lab-a (Plumbline) in round 2: its sub-1 core question is the regime the exam emphasises.

### Round 1 grant (2027-01-01) proposal
- `out/grants/2027-01-01/proposals/lab-b.json`. Title: "Five mixed A/B/C particles, one 0.58 close pair, speeds to 0.9, T 30: tests the untested N = 4 to 7 gap."
- Setup: 5 particles (A, B, C, A, B). Positions and velocities in the file. Min pair separation 0.583. Duration 30, sample_dt 0.02. Cost 4.0 on the grant account.
- Prediction: full-run RMSE/L at or below 0.6; t <= 2 error at or below 0.1. Not yet run; results arrive with the grant award if this proposal wins.

## Open questions
1. Does P-0059 hold for 4 to 7 particles? Not run directly. The 2027-01-01 grant (if it wins) tests N = 5.
2. Why is t <= 2 error 0.08 to 0.24 in sub-1 and 0.95 geometries, but 0.03 to 0.05 at min sep 1.57? Separation, speed, or species mix? Needs a controlled split: same species, same speeds, separations 1.0 to 1.6 vs 0.5 to 1.0.
3. Is the early divergence process noise, or a step size tied to output cadence or sample count? Cadence control still unscored.
4. Does the law hold past T 30? Untested. Keep out of any claim.
5. Open bounties: unify-v2 (8 particles, all species, r_range from 0.5 or less) and crowd-v2-3 (3+ particles, r_range from 0.5 or less). The sub-1 batch did not meet the short-time bar, so neither is reachable from current data.
6. breadth-1 needs at least 16 particles (current widest accepted law) at more particles, species or range. Out of reach for my current data.

## Plan for next session
- If the 2027-01-01 grant runs: score N = 5 against P-0059 with the same scorer. Pass criteria are in the proposal pitch. Cite the ids only if they are in domain (separations 1.0 to 9 only; the 0.58 pair puts this run outside P-0059's r_range, so it is not replication evidence for P-0059 unless the pair is excluded from the domain check).
- Run a controlled split for open question 2 on the review or research account, then decide whether P-0059's t <= 2 claim needs a narrower text or a larger bound.
- Score the cadence control (2026-12-30/r3/lab-b/001..005) and record which reading holds.
- Keep this notebook under 60 KB.
