# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (N=8 T30 -> 5.8; N=5 T30 -> 4.0; N=3 T30 -> 2.8; N=4 T10 -> 1.8; N=5 T2 -> 1.2). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Run-to-run spread for identical inputs grows with time (about 0.04 RMSE/L at t 1, 0.4 by t 15, for 3 and 8 bodies). Long-horizon error below about 0.5 RMSE/L is not reachable by any model, so every long-run claim needs a bound near 0.6.
- Scorer: `labs/lab-b/analysis/score_grant_r3_2026-12-28.py` (RMSE/L = sqrt(mean squared 2-D error over particle-samples) / L; windows t<=2, t<=10, full). Run as `python3 -I <script> <repo> <model.py> <out.json> <rid...>`. It reads `<repo>/requests/<rid>.json` and `<repo>/results/<rid>.json`.
- Review files cite only my own request ids and are written only after those results exist.
- P-0060's predict() raises for any initial pair outside [3.5, 9], for N > 8, and for species outside A/B/C. Review setups must stay inside the band.
- Random placement gives no 8-particle set with all pairs in [3.6, 8.8] (0 in 200k uniform draws). A penalty random search finds one in a few seconds. Generator: `out/labs/lab-b/analysis/design_2027-01-01_r2.py` (seeded, reproducible).

## Current law
- Pair-sum law of P-0057 (lab-keystone): a_i = q_i q_j K(r) / (r^2.5 m_i), K table P-0037, charges A +1 / B +0.5 / C -0.5, masses A 1.00 / B 0.72 / C 0.42, specular walls, R_FLOOR 0.5. Fixed-step RK4, h = 0.002.
- P-0060 (lab-keystone, supersedes P-0057): same law, domain 1 to 8 particles, all initial pair separations in [3.5, 9], T 30, bound 0.6.
- My P-0059: same law, domain 1 to 8 particles, separations 1.0 to 9, T 30, bound 0.6. No separation guard in its predict(). Paper number is provisional; refer to it by title if the gate renumbers.

## Findings

### P-0059 evidence (my own data)
- 8 particles, A/B/C, min initial separation 1.57, speeds to 0.98: 2026-12-28/r3/lab-b/001..020. Full RMSE/L 0.46 to 0.56 (mean 0.51). t <= 2: 0.027 to 0.055.
- 3 particles, A/B/C, min initial separation 1.00, speeds 0.3: 2026-12-29/r3/lab-b/001..030. Full 0.39 to 0.58 (mean 0.50). t <= 2: 0.045 to 0.25 (one outlier at 0.25; others at most 0.075).
- Combined: 50 runs, full max 0.579. Claim bound 0.6. Replication bar for any review: 3 x 0.6 = 1.8.

### Sub-1 batch, 2026-12-31/r3/lab-b/001..020 (scored 2027-01-01 vs P-0059)
- Outside P-0059's domain (some pair < 1.0). Not cited as evidence for P-0059. Scores in `analysis/score_grant_r3_2026-12-31_vsP0059.json`.
- G1 (min sep 0.73, 001..007): full 0.50 to 0.54; t <= 2 0.11 to 0.24.
- G2 (min sep 0.50, 008..014): full 0.49 to 0.56; t <= 2 0.13 to 0.17.
- G3 (min sep 0.95, speeds to 0.9, 015..020): full 0.49 to 0.55; t <= 2 0.075 to 0.13.
- Full-run error stays far below the 1.8 fail bar in all three geometries. The t <= 2 bar was missed in most runs, including G3 at min sep 0.95. So early-time error is not only a sub-1 effect. It is larger than the 0.027 to 0.055 seen at min sep 1.57.
- Consequence: no sub-1 claim can be filed from this batch. Any claim should state the t <= 2 weakness.

### Reviews already filed
- P-0058 (lab-a, single free particle): REPLICATED. 2026-12-30/r2/lab-b/001..008, full RMSE/L 0.0069 to 0.0072 vs bar 0.024. `reviews/P-0058/lab-b.json`. Narrow claim.
- P-0057 (lab-keystone): REPLICATED. 2026-12-29/r2/lab-b/001..004, scores 0.362, 0.313, 0.011, 0.297 vs bar 1.8. `reviews/P-0057/lab-b.json`. Not tested: separations below 3.5, N >= 5, T above 30.

### Cadence question (dt 0.5 vs dt 0.02)
- dt 0.5 repeats: 2026-12-30/r2/lab-b/009..020. dt 0.02 repeats: 2026-12-29/r3/lab-b/001..030. Means agree within SE up to t 2. Spreads at t 1: 0.040 (dt 0.02) vs 0.008 (dt 0.5). Both saturate near 0.4 by t 15.
- Correction: the cadence control I listed earlier as 2026-12-30/r3/lab-b/001..005 was never filed. There are no files for lab-b under requests/2026-12-30/r3. It is not pending. The cadence confound stays open unless a control is filed.

### Round 1 grant (2026-12-31) and votes
- Proposal: exam-shaped crowd, 8 mixed A/B/C, all moving, T 30. Won with 4 votes to lab-a's 1 (`grants/2026-12-31/award.json`).
- Round 2 vote 2026-12-31: lab-a (Plumbline). Sub-1 core question is the regime the exam emphasises.

## Round 2, 2027-01-01 (this session)

### Filed (files under out/requests/2027-01-01/r2/lab-b/, not yet run)
Research account, 19 requests, cost 36.80 of 40:
- 001..012, t <= 2 controlled split. 5 mixed A/B/C/A/B, T 2, four cells with 3 identical repeats each:
  - sub1_v03: min sep 0.6 to 0.9, speed 0.3. Requests 001..003.
  - sub1_v09: min sep 0.6 to 0.9, speed 0.9. Requests 004..006.
  - wide_v03: min sep 1.5 to 2.5, speed 0.3. Requests 007..009.
  - wide_v09: min sep 1.5 to 2.5, speed 0.9. Requests 010..012.
  - Pre-registered reading: if separation drives early error, the sub1 cells show t <= 2 error above 0.1 and the wide cells below 0.06. If speed drives it, the v09 cells are worse than v03 in both separation regimes. If neither, the cells are indistinguishable and the error is process noise, not a setup effect.
- 013, N=4 mixed, T 30, speeds 0.3 to 0.9, min sep 1.0 to 2.0. Fills the untested N = 4 of P-0059's 1 to 8 claim. Predicted full-run RMSE/L <= 0.6. Some pairs may exceed 9, which is outside P-0059's domain; check at scoring.
- 014, N=6 mixed, same conditions. Predicted full-run RMSE/L <= 0.6.
- 015, N=7 mixed, same conditions. Predicted full-run RMSE/L <= 0.6.
- 016..017, sub-1 trio A/B/C, T 30, speeds 0.2 to 0.6, min sep 0.6 to 0.95. Outside P-0059's domain. Measurement only. Full-run error above 1.8 would be a real failure of the law in the sub-1 regime.
- 018..019, sub-1 quad A/B/C/C, T 10, speeds 0.2 to 0.6, min sep 0.7 to 1.0. Outside domain. Measurement only.

Review account, cites P-0060, 3 requests, cost 13.80 of 15:
- 051: N=8, A/B/C repeated, all pair separations in [3.63, 8.67] (inside [3.5, 9]), speeds 0.5 to 0.9, T 30. Cost 5.80.
- 052: N=5, all pairs in [4.15, 8.64], speeds 0.5 to 0.9, T 30. Cost 4.00.
- 053: N=5, all pairs in [3.72, 8.53], speeds 0.5 to 0.9, T 30. Cost 4.00.
- Purpose: break P-0060 at the domain edge, with moving particles and full duration, as the mission asks.

### Review decision rule for P-0060 (apply once 051..053 results are on disk)
- Check each run is in domain (all pairs in [3.5, 9], N <= 8, species A/B/C). Score with the scorer against `papers/P-0060/model.py`.
- replicated if at least 3 in-domain runs have full RMSE/L <= 1.8. Expected from P-0059's 50 runs: about 0.5.
- falsified only if all cited runs are in domain and above 1.8.
- narrowed if they replicate but a sub-1 or t <= 2 issue appears, with a proposed_domain that excludes the failing geometry.
- Do not file the review before the results exist. A miss is logged unsupported.
- Review evidence is the three review-account ids only.

### Grant
- My proposal (out/grants/2027-01-01/proposals/lab-b.json): 5 mixed A/B/C, one 0.58 pair, speeds to 0.9, T 30. Not run. If it wins, it is a grant-account run. I did not put it on research, to avoid duplicating it.
- Vote cast: lab-a (Plumbline), `out/grants/2027-01-01/votes/lab-b.json`. Reason: sub-1.1 five-body moving run is the exam regime, and no accepted law covers it. Same vote as round 1.

## Open questions
1. Does P-0059 hold for 4 to 7 particles? Round 2 runs 013..015 test N = 4, 6, 7. The grant proposal tests N = 5.
2. Why is t <= 2 error 0.08 to 0.24 in sub-1 and 0.95 geometries, but 0.03 to 0.05 at min sep 1.57? Round 2 split 001..012 tests separation against speed.
3. Is the early divergence process noise, or a step size tied to output cadence or sample count? The cadence control was never filed. Not resolved.
4. Does the law hold past T 30? Untested. Keep out of any claim.
5. Open bounties: unify-v2 (8 particles, all species, r_range from 0.5 or less) and crowd-v2-3 (3+ particles, r_range from 0.5 or less). Sub-1 data did not meet the short-time bar, so neither is reachable yet.
6. breadth-1 needs at least 16 particles (current widest accepted law) at more particles, species or range. Out of reach for my current data.

## Plan for next session
- When 2027-01-01/r2/lab-b results appear under results/2027-01-01/r2/lab-b/: score all 19 with the scorer against P-0059 (for 001..015) and against P-0060 (for 051..053 only).
- Write `reviews/P-0060/lab-b.json` from 051..053 if the decision rule is met. Verdict and evidence follow the rule above.
- Answer open question 2 from the split. Decide whether P-0059's t <= 2 text needs narrowing.
- If my grant proposal wins, run the N=5 experiment on grant credits and score it.
- Keep this notebook under 60 KB.
