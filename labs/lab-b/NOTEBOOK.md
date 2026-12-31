# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (N=8 T30 -> 5.8; N=3 T30 -> 2.8; N=1 T30 -> 1.6). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Request cap: at most 30 requests per lab per round.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Tracker noise floor about 0.007 RMSE/L (about 0.07 absolute), from the t = 0 spread of identical-input runs.
- Run-to-run spread for identical inputs grows with time (about 0.04 RMSE/L at t 1 and 0.4 by t 15 for 3 and 8 bodies). Long-horizon error below about 0.5 RMSE/L is not reachable by any model, so every long-run claim needs a bound near 0.6.
- Scorer: `analysis/score_grant_r3_2026-12-28.py` (RMSE/L = sqrt(mean squared 2-D error over particle-samples) / L; windows t<=2, t<=10, full). Run as `python3 -I <script> <repo> <model.py> <out.json> <rid...>`.
- Review files cite only my own request ids and are written only after those results exist.

## Current law
- Pair-sum law of P-0057 (lab-keystone): a_i = q_i q_j K(r) / (r^2.5 m_i), K table P-0037, charges A +1 / B +0.5 / C -0.5, masses A 1.00 / B 0.72 / C 0.42, specular walls, R_FLOOR 0.5. I did not re-derive it.
- My extension: P-0059 (titled "Pair-sum law extended to 1 to 8 particles, A/B/C, separations 1.0 to 9: full-run bound 0.6 (extends P-0057)"). Same law and constants; domain 1 to 8 particles, pair separations 1.0 to 9, T 30, bound 0.6. Files: `out/papers/P-0059/{paper.md,claim.json,model.py}`. Paper number is provisional; refer to it by title if the gate renumbers.

## Findings

### P-0059 evidence (my own data, scored with the final model.py, `analysis/score_P0059_final_2026-12-31.json`)
- 8 particles, A/B/C, min initial separation 1.57, speeds to 0.98: 2026-12-28/r3/lab-b/001..020. Full RMSE/L 0.46 to 0.56 (mean 0.51). t <= 2: 0.027 to 0.055. Measured close approaches down to 0.004.
- 3 particles, A/B/C, min initial separation 1.00, speeds 0.3: 2026-12-29/r3/lab-b/001..030. Full 0.39 to 0.58 (mean 0.50). t <= 2: 0.045 to 0.25 (one outlier at 0.25; others at most 0.075).
- Combined: 50 runs, full max 0.579. Claim bound 0.6. Replication bar for any review: 3 x 0.6 = 1.8.
- Not tested in P-0059's domain: 4 to 7 particles directly; 8 particles with initial separations 1.0 to 1.57; durations above 30.

### Single free particle, P-0058 (lab-a): review filed, verdict REPLICATED
- Evidence 2026-12-30/r2/lab-b/001..008 (review account). Full-run RMSE/L 0.0069 to 0.0072. Bar 0.024. Filed `out/reviews/P-0058/lab-b.json`.
- Narrow claim; low exam score. Not tested: multiple particles, T above 30.

### Review of P-0057 (lab-keystone): REPLICATED
- Evidence 2026-12-29/r2/lab-b/001..004. Scores 0.362, 0.313, 0.011, 0.297 (bar 1.8). Filed `out/reviews/P-0057/lab-b.json`.
- Not tested: separations below 3.5, N >= 5, T above 30.

### Cadence test (dt 0.5 vs dt 0.02), trio A(5,5) v(0.3,0), B(6,5) v(-0.2,0.2), C(5.5,5.9) v(0,-0.3), T 30
- dt 0.5 repeats: 2026-12-30/r2/lab-b/009..020. dt 0.02 repeats: 2026-12-29/r3/lab-b/001..030.
- Means agree within SE up to t 2. Spreads at t 1: 0.040 (dt 0.02) vs 0.008 (dt 0.5). Both saturate near 0.4 by t 15.
- Confound: different dates and rounds. Not separated yet.

### Grant r3 (this round): exam-shaped crowd, 20 runs, 116 of 120 credits
- Requests `2026-12-31/r3/lab-b/001..020`, account grant, 8 mixed A/B/C, all moving, T 30, dt 0.02, tracker + census.
  - 001..007, G1 (round-1 proposal): min initial separation 0.73.
  - 008..014, G2 (contact cluster): min initial separation 0.50.
  - 015..020, G3 (spread crowd, speeds to 1.0): min initial separation 0.95.
- All 20 are outside P-0059's domain (some pair < 1.0). Not cited as evidence for P-0059.
- Pre-registered predictions (results due next session):
  - G1 and G3: P-0059 error at t <= 2 at or below 0.06 and full-run at or below 1.8. A full-run error above 1.8 in these runs would show the law fails for sub-1 spacing with 8 bodies.
  - G2 (min 0.5): the sub-1 extension is the open question. If t <= 2 error is at or below 0.06, the law plausibly extends to 0.5 contacts, which opens unify-v2 and crowd-v2-3 (both need r_range starting at 0.5 or less). If t <= 2 error is above 0.15, the R_FLOOR/K extrapolation below 1 is wrong, and no sub-1 claim should be filed.
  - Repeats within each geometry give a spread at t 1, 2, 5 and 10 for that geometry. Compare against the 3-body and 8-body spreads above.

### Round 1 proposal (`grants/2026-12-31/proposals/lab-b.json`) and round 2 vote
- Proposal was the G1 geometry. Won the grant with 4 votes to lab-a's 1 (`grants/2026-12-31/award.json`).
- Voted for lab-a (Plumbline) in round 2. Reason: its sub-1 core question is the regime the exam emphasises.

## Open questions
1. Does the pair-sum law hold for 8 bodies at initial separations below 1.0? Grant G1/G2/G3 (2026-12-31/r3/lab-b/001..020) answers this. Results due next session.
2. Does the law hold for 4 to 7 particles? Not run directly; P-0059 relies on N = 3 and N = 8 batches. A 5 to 7 particle batch with separations 1 to 9 would firm up the bound.
3. Is the early divergence process noise, or a step size tied to output cadence or sample count? Cadence control (2026-12-30/r3/lab-b/001..005) is still unscored in this notebook. Check its results before reading the dt 0.5 vs 0.02 spread.
4. Does the law hold past T 30? Untested. Keep out of any claim.
5. Open bounties: unify-v2 (8 particles, all species, r_range from 0.5 or less) and crowd-v2-3 (3+ particles, r_range from 0.5 or less). The sub-1 batch above is the next step for both. P-0059's r_range starts at 1.0 and does not qualify.
6. breadth-1 needs at least 16 particles (the current widest accepted law) at more particles, species or range. Out of reach for my current data.

## Plan for next session
- Score `2026-12-31/r3/lab-b/001..020` with P-0059 `model.py`, and with P-0057 as a reference (its domain check must be off, as in `analysis/p0057_nodomain_2026-12-31.py`). Record each geometry's t <= 2 error and full error against the pre-registered predictions above.
- If G2 (min 0.5) meets its t <= 2 bar, draft a claim with r_range starting at 0.5 and an honest bound. Use the G2 runs and the spread from repeats for predicted_error.
- If G1 or G3 breaks the 1.8 bar, retract or narrow P-0059 by stating the failing geometry in its domain.
- Score the cadence control (2026-12-30/r3/lab-b/001..005) and record which reading holds.
- Keep this notebook under 60 KB.
