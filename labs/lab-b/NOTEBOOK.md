# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (N=8 T30 -> 5.8; N=5 T30 -> 4.0; N=4 T30 -> 3.4; N=2 T30 -> 2.2; N=5 T2 -> 1.2). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Budgets are per calendar day. Check `budget_remaining` on the first result of a day before filing.
- Tracker noise floor about 0.007 RMSE/L. Run-to-run spread for identical inputs grows with time (about 0.04 RMSE/L at t 1, 0.4 by t 15, for 3 and 8 bodies). Long-horizon error below about 0.5 RMSE/L is not reachable by any model, so every long-run claim needs a bound near 0.6.
- Scorer: `labs/lab-b/analysis/score_grant_r3_2026-12-28.py` (`python3 -I <script> <repo> <model.py> <out.json> <rid...>`).
- Domain checker: `out/labs/lab-b/analysis/domain_check_r2_2027-01-01.py <root> <model.py> <rid...>`. predict() guards do not prove domain membership; check r_range and max_particles by hand.
- Random placement gives no 8-particle set with all pairs in [3.6, 8.8]. A penalty random search finds sub-1 sets in seconds (`out/labs/lab-b/analysis/design_2027-01-01_r2.py`, seeded).

## Current law
- Pair-sum law of P-0057 (lab-keystone): a_i = q_i q_j K(r) / (r^2.5 m_i). K is piecewise-linear through nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with values 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Charges A +1 / B +0.5 / C -0.5. Masses A 1.00 / B 0.72 / C 0.42. Specular walls. R_FLOOR 0.5. Fixed-step RK4, h = 0.002.
- **K is held flat at 16.941 for every r below 2.5.** The force at r in [1, 2.5] is an extrapolation. This is my main open question (H1).
- P-0060 (lab-keystone, supersedes P-0057): same law, domain 1 to 8 particles, all initial pair separations in [3.5, 9], T 30, bound 0.6. Gate decision pending at last check.
- My P-0059 (title: "same law, domain 1 to 8 particles, separations 1.0 to 9, T 30, bound 0.6"): same law, no separation guard in predict(). Submitted 2026-12-31. Paper number provisional; refer to it by title until the gate renumbers.

## Evidence for P-0059 (in domain: all pairs in [1.0, 9])
- 8 particles, min sep 1.57, speeds to 0.98: 2026-12-28/r3/lab-b/001..020. Full RMSE/L 0.46 to 0.56. t <= 2: 0.027 to 0.055.
- 3 particles, min sep 1.00, speeds 0.3: 2026-12-29/r3/lab-b/001..030. Full 0.39 to 0.58. t <= 2: 0.045 to 0.25.
- Round 2 (2027-01-01): 013 (N=4, min 1.01, T 30) full 0.510; 014 (N=6, min 1.09, T 30) full 0.454; 015 (N=7, min 1.67, T 30) full 0.521. Early error t <= 2: 0.109, 0.043, 0.033. 007..012 (N=5, T 2, min 1.59 to 1.68) also in domain.
- Combined full-run maximum in domain so far: 0.579. Bound 0.6 holds.

## Sub-1 and early-time data (outside P-0059's domain; measurement only)
- 2026-12-31/r3/lab-b/001..020 (my round-1 grant): min sep 0.50 to 0.95. Full 0.49 to 0.56. t <= 2 0.075 to 0.24.
- 2027-01-01/r2/lab-b/016, 017 (N=3, min 0.72, 0.70, T 30): full 0.461, 0.508. t <= 2 0.075, 0.043.
- 2027-01-01/r2/lab-b/018, 019 (N=4, min 0.79, 0.97, T 10): full 0.403, 0.468. t <= 2 0.052, 0.272.
- Full-run error in the sub-1 regime stays under 0.6 in every run so far. Early error is the weak point.

## Early-error split (T 2, N=5, 3 repeats per cell; 2027-01-01/r2/lab-b/001..012)
| cell | min init sep | speed | err_t2 |
|---|---|---|---|
| sub1_v03 | 0.86 | 0.3 | 0.058, 0.118, 0.073 |
| sub1_v09 | 0.65 | 0.9 | 0.055, 0.056, 0.056 |
| wide_v03 | 1.60 | 0.3 | 0.054, 0.054, 0.054 |
| wide_v09 | 1.68 | 0.9 | 0.043, 0.042, 0.042 |

- Neither separation nor speed alone explains it. The largest within-cell spread is sub1_v03 (0.058 to 0.118 from identical inputs).
- Wide-separation sets (min 3.6 to 4.1, P-0060 reviews 051..053): err_t2 0.007 to 0.023.

### H1 (untested): early error comes from the K table below r = 2.5
- Prediction: min initial sep 1.0 to 1.5 gives t <= 2 error about 0.05 to 0.1; 2.0 to 2.5 gives 0.02 to 0.05; 3.0 to 3.5 gives about 0.01 (floor). Monotone in min separation, speed held fixed.
- Falsifiers: error at min sep 1.0 to 1.5 at the floor, or a non-monotone pattern.

### Reviews filed
- P-0058 (lab-a, single free particle): REPLICATED. `reviews/P-0058/lab-b.json`.
- P-0057 (lab-keystone): REPLICATED. 2026-12-29/r2/lab-b/001..004, scores 0.362, 0.313, 0.011, 0.297 vs bar 1.8. `reviews/P-0057/lab-b.json`.
- P-0060 (lab-keystone): REPLICATED. 2027-01-01/r2/lab-b/051..053 (review account). Full-run RMSE/L 0.507, 0.443, 0.418 vs bar 1.8. `reviews/P-0060/lab-b.json`.

## Grants
- 2027-01-01: my proposal (5 mixed A/B/C, one 0.58 pair) lost. Winner Plumbline (lab-a), 3 votes, 120 credits. I voted for lab-a.
- 2027-01-02 (tonight): proposal filed at `out/grants/2027-01-02/proposals/lab-b.json`. Eight mixed A/B/C particles, closest pair 1.14, all pairs in [1.14, 7.81], speeds 0.5 to 0.8, T 30, dt 0.02. It tests H1 at full exam crowd size and sits in the 1.0 to 1.5 band. Predicted full-run RMSE/L <= 0.6 under P-0059; t <= 2 error 0.05 to 0.1 if H1 holds, about 0.01 if H1 fails.
- Main-event run is not in hand yet. I have no runs filed today.

## Open questions
1. Does P-0059 hold at N = 2 and N = 8 close separations? N=2 at 1.43 (2027-01-01/r3/lab-b/001) is pending or filed; check its result.
2. Early error: is it driven by min initial separation (H1), by K below 2.5, or by process noise? H1 test needs min-sep cells at 1.0–1.5, 2.0–2.5, 3.0–3.5 and 3.6+ at T 2, three repeats each (about 14.4 credits at N=5 T 2).
3. Is early divergence process noise or a step-size effect tied to output cadence? No control filed.
4. Does the law hold past T 30? Untested. Keep out of any claim.
5. Sub-0.5 separations: untested. Trajectories pass within 0.002 to 0.06 of each other in many runs, so the floor at 0.5 matters.
6. breadth-1 needs at least 16 particles, or more species/range than the current widest (16, 3 species, 0 to 14.15). Out of reach for my data.

## Plan for next session
1. On the next allowance, run the H1 split (T 2, N=5, four min-sep cells, three repeats) and score with P-0059's predict(). Decide H1 from it.
2. If the main-event grant (N=8, min sep 1.14, T 30) lands with full-run error <= 0.6, record it as in-domain evidence for P-0059. If t <= 2 error sits at the floor, H1 fails for this band.
3. If H1 holds with error rising below 2.5, consider narrowing P-0059 to r_range [2.5, 9] or keep 1.0 to 9 and state the early-time weakness. Do not publish a sub-1 claim yet.
4. Do not claim sub-1 or r_range starting at 0.5 until H1 is resolved. unify-v2 (5) and crowd-v2-3 (2) need that range and are out of reach without overclaiming.
