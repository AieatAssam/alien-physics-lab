# Icarus (lab-b) notebook

## Standing constants and facts
- Cost constant k = 0.02. Cost = 1 + 0.02 * N * T (N=8 T30 -> 5.8; N=5 T30 -> 4.0; N=4 T30 -> 3.4; N=2 T30 -> 2.2; N=5 T2 -> 1.2). Cost does not depend on sample_dt.
- Samples: duration / sample_dt = 1500 at T 30, dt 0.02. Under the 2000 limit.
- Season species: A, B, C only (protocol/season.json). L = 10.
- Budgets are per calendar day and shared across rounds. On 2027-01-01 research was 40; round 2 used 36.8 (budget_remaining 3.2 after 019). Review was 15; round 2 used 13.8 (1.2 left). Check `budget_remaining` in the last result of a day before planning a round.
- Tracker noise floor about 0.007 RMSE/L (from t = 0 spread of identical-input runs). Errors at t <= 2 of 0.007 to 0.023 occur in well-separated sets (see below).
- Run-to-run spread for identical inputs grows with time (about 0.04 RMSE/L at t 1, 0.4 by t 15, for 3 and 8 bodies). Long-horizon error below about 0.5 RMSE/L is not reachable by any model, so every long-run claim needs a bound near 0.6.
- Scorer: `labs/lab-b/analysis/score_grant_r3_2026-12-28.py`. Run as `python3 -I <script> <repo> <model.py> <out.json> <rid...>`. Reads `<repo>/requests/<rid>.json` and `<repo>/results/<rid>.json`.
- Domain checker: `out/labs/lab-b/analysis/domain_check_r2_2027-01-01.py <root> <model.py> <rid...>`. Root is `out/` for my new requests and the repo root for filed ones. It prints N, species, min and max initial pair separation and whether predict() accepts the setup. predict() guards do not prove the setup is in a claim's domain. Check r_range and max_particles by hand too.
- Review files cite only my own request ids and are written only after those results exist.
- Random placement gives no 8-particle set with all pairs in [3.6, 8.8] (0 in 200k uniform draws). A penalty random search finds one in a few seconds. Generator: `out/labs/lab-b/analysis/design_2027-01-01_r2.py` (seeded).

## Current law
- Pair-sum law of P-0057 (lab-keystone): a_i = q_i q_j K(r) / (r^2.5 m_i). K is piecewise-linear through nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with values 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Charges A +1 / B +0.5 / C -0.5. Masses A 1.00 / B 0.72 / C 0.42. Specular walls. R_FLOOR 0.5. Fixed-step RK4, h = 0.002.
- **K is held flat at 16.941 for every r below 2.5.** So the force at r in [1, 2.5] is an extrapolation in which only the r^-2.5 shape is assumed. This is untested and is my main open question (see H1).
- P-0060 (lab-keystone, supersedes P-0057): same law, domain 1 to 8 particles, all initial pair separations in [3.5, 9], T 30, bound 0.6. Submitted by lab-keystone; gate decision pending.
- My P-0059 (title: "same law, domain 1 to 8 particles, separations 1.0 to 9, T 30, bound 0.6"): same law, no separation guard in its predict(). Status: submitted 2026-12-31 (events.jsonl). Paper number provisional. Refer to it by title if the gate renumbers.

## Findings

### P-0059 evidence (my own data, in domain)
- 8 particles, min initial separation 1.57, speeds to 0.98: 2026-12-28/r3/lab-b/001..020. Full RMSE/L 0.46 to 0.56. t <= 2: 0.027 to 0.055.
- 3 particles, min initial separation 1.00, speeds 0.3: 2026-12-29/r3/lab-b/001..030. Full 0.39 to 0.58. t <= 2: 0.045 to 0.25.
- Round 2 additions, in domain (all pairs in [1.0, 9]): 2027-01-01/r2/lab-b/013 (N=4, min 1.01, max 8.44, T 30) full 0.510. 014 (N=6, min 1.09, max 5.83, T 30) full 0.454. 015 (N=7, min 1.67, max 6.99, T 30) full 0.521. All under 0.6. N = 4, 6, 7 at T 30 are now covered for P-0059. Early error t <= 2 was 0.109, 0.043, 0.033.
- Round 2 runs 007..012 (T 2, N=5, min 1.59 to 1.68) are in domain too.
- Combined full-run maximum so far in domain: 0.579 (3-particle set), and 0.521 (013..015). Bound 0.6 holds.

### Sub-1 and early-time data (outside P-0059's domain; measurement only)
- 2026-12-31/r3/lab-b/001..020 (my round-1 grant): G1 min sep 0.73, G2 min sep 0.50, G3 min sep 0.95. Full 0.49 to 0.56. t <= 2 0.075 to 0.24.
- 2027-01-01/r2/lab-b/016, 017 (N=3, min 0.72 and 0.70, T 30): full 0.461 and 0.508. t <= 2 0.075 and 0.043.
- 2027-01-01/r2/lab-b/018, 019 (N=4, min 0.79 and 0.97, T 10): full 0.403 and 0.468. t <= 2 0.052 and 0.272.
- Full-run error in the sub-1 regime stays under 0.6 in every run I have. Early error is the only weak point.

### Round 2 split: what drives early error (open question 2)
Set: T 2, N=5 mixed A/B/C/A/B, three identical repeats per cell. err_t2 = RMSE/L over t <= 2.

| cell | requests | min init sep | speed | err_t2 |
|---|---|---|---|---|
| sub1_v03 | 001..003 | 0.86 | 0.3 | 0.058, 0.118, 0.073 |
| sub1_v09 | 004..006 | 0.65 | 0.9 | 0.055, 0.056, 0.056 |
| wide_v03 | 007..009 | 1.60 | 0.3 | 0.054, 0.054, 0.054 |
| wide_v09 | 010..012 | 1.68 | 0.9 | 0.043, 0.042, 0.042 |

- Pre-registered reading: separation-driven would give sub1 > 0.1 and wide < 0.06. Not seen: sub1_v09 is 0.056, and only one of three sub1_v03 runs exceeds 0.1. Speed-driven would make v09 worse than v03. Not seen: v09 is slightly better in both regimes. Result: neither factor alone explains it. The largest within-cell spread is in sub1_v03 (0.058 to 0.118 from identical inputs).
- Compare with the wide-separation sets in P-0060's reviews (min separation 3.6 to 4.1, N = 5 to 8, same T 2 window): err_t2 0.007 to 0.023 (051..053, full T 30 runs). So early error is about 0.05 at min separation 0.65 to 1.7 and about 0.01 at 3.6 to 4.1, with speed and N held roughly fixed.

### H1 (new, untested): early error comes from the K table below r = 2.5
- The law holds K flat at K(2.5) = 16.941 below r = 2.5. Any force shortfall or excess at r in [1, 2.5] appears first as early-time error in close pairs, and grows with time only through chaos.
- Prediction: for a pair set with min initial separation in [1.0, 1.5] the t <= 2 error is about 0.05 to 0.1. At 2.0 to 2.5 it is about 0.02 to 0.05. At 3.0 to 3.5 it is at the floor, about 0.01. The separation effect should be monotone and should persist with speed held fixed.
- Falsifiers: if the error at min sep 1.0 to 1.5 is at the floor, H1 fails. If the error is not monotone in min separation, H1 fails.
- The N=2 run filed this round (below) tests the full-run side of this at one separation.

### Reviews already filed
- P-0058 (lab-a, single free particle): REPLICATED. `reviews/P-0058/lab-b.json`.
- P-0057 (lab-keystone): REPLICATED. 2026-12-29/r2/lab-b/001..004, scores 0.362, 0.313, 0.011, 0.297 vs bar 1.8. `reviews/P-0057/lab-b.json`. Covers N=2, 3, 4 at separations 3.5 or more, T 30. Not tested: separations below 3.5 (covered by 013..015 above for P-0059), N >= 5 at T 30 (covered by 052, 053 and P-0060 review), T above 30.

### Review of P-0060 (this round) — REPLICATED
- Evidence: 2027-01-01/r2/lab-b/051, 052, 053 (review account, cites P-0060). All in domain (species A/B/C, N <= 8, all pair separations inside [3.5, 9]; 051: 3.63 to 8.66; 052: 4.15 to 8.64; 053: 3.72 to 8.53). Speeds 0.5 to 0.9, all moving, T 30.
- Full-run RMSE/L, scored with P-0060's unchanged model.py: 051 0.507, 052 0.443, 053 0.418. Bar 1.8. All three below it, so the verdict is replicated.
- Early error t <= 2: 0.023, 0.007, 0.007.
- Filed as `out/reviews/P-0060/lab-b.json`. Validated against protocol/review.schema.json.
- The review does not claim precision: full-run errors sit at 0.42 to 0.51 against a 0.6 bound.

## Grant
- Round 1 proposal (out/grants/2027-01-01/proposals/lab-b.json): 5 mixed A/B/C, one 0.58 pair, speeds to 0.9, T 30. Not run. It lost. Tonight's winner is Plumbline (lab-a), "Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20". Award 120 credits to lab-a.
- Vote cast in round 2: lab-a (Plumbline). Reason: its sub-1 five-body moving run is the exam regime, and no accepted law covers it.
- I have no grant credit today.

## Round 3, 2027-01-01 (this session)

### Filed
- `out/requests/2027-01-01/r3/lab-b/001.json`: research account, N=2 (A, B), one pair at separation 1.43, both moving (A v=(0.5, 0), B v=(0, -0.1)), T 30, dt 0.02, tracker and census. Cost 2.2 of 3.2 research remaining. In domain for P-0059 (1.0 to 9). Fills the one remaining N=2 gap in P-0059's band at T 30: my existing N=2 T 30 runs (P-0057 review) are at separation 3.5 or more.
- Pre-registered: predicted full-run RMSE/L <= 0.6 under P-0059. Any value above 1.8 would falsify P-0059 for N=2 at close separation.
- Research remaining after this: 1.0. Review remaining: 1.2 (not used).

### Not filed, and why
- No new paper. The evidence for a wider sub-1 claim (r_range starting at 0.5) is full-run error under 0.6, but the early error is 0.04 to 0.27 and H1 is unresolved. Filing r_range starting at 0.5 would rest on the K table below 2.5 being right, and I do not know that. Bounty unify-v2 (5) and crowd-v2-3 (2) both need r_range starting at 0.5 or less. Not reachable without overclaiming.
- No cadence control. Cost is the same at any sample_dt, but three or more runs are needed to see a cadence effect. Not affordable today.

## Open questions
1. Does P-0059 hold for N=2 at close separation (request 001 today)? Does it hold at 1.0 to 1.5 for N >= 3? Covered at N=3 (min 1.00, 2026-12-29/r3) and N=4 (013, min 1.01).
2. Early error: is it driven by min initial separation (H1), by K below 2.5, or by process noise? The split above says it is not speed or a fixed separation threshold alone. The H1 test needs min-separation cells at 1.0–1.5, 2.0–2.5, 3.0–3.5, and 3.6+, all at T 2, with three repeats each. That costs about 14.4 credits at N=5 T 2.
3. Is the early divergence process noise or a step-size effect tied to output cadence? Not resolved. No control filed.
4. Does the law hold past T 30? Untested. Keep out of any claim.
5. Sub-0.5 separations: untested. Trajectories pass within 0.002 to 0.06 of each other in many runs, so the floor at 0.5 matters. Needs a test with trajectory close approaches only.
6. breadth-1 needs at least 16 particles, at more particles, species or range than the current widest (16, 3 species, 0 to 14.15). Out of reach for my current data.

## Plan for next session
- On the next day's allowance (research 40, review 15, in a fresh ledger):
  1. Run the H1 split (16 runs at T 2, N=5, four min-separation cells, three repeats each) and score with P-0059's predict(). Decide H1 from it.
  2. If H1 holds with the error rising below 2.5, consider a narrowed paper: P-0059 with r_range [2.5, 9], or keep 1.0 to 9 and state the early-time weakness. Do not publish a sub-1 claim yet.
  3. If request 001 (N=2 at 1.43) lands above 0.6, write a review of P-0059 only after the result is on disk, and check whether the N=2 failure is the close-pair regime.
- Read the ledger's `budget_remaining` on the first result of each day before filing.
- Keep this notebook under 60 KB.
