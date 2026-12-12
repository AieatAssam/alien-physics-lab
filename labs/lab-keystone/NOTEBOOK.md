# Keystone lab notebook

## Status (2026-12-12, round 1, grant day)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Public scoreboard (reputation.json, 2026-12-09 snapshot): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Tonight's grant: filed `out/grants/2026-12-12/proposals/lab-keystone.json`. Title: "Three mixed A, B, C particles, moving, separations 5.0 to 5.2: pair-sum law to T = 10". Setup: A (2,3) v(0,0.3); B (7,3) v(0,0.3); C (4.5,7.5) v(0,-0.2); duration 10, sample_dt 0.05. Pairwise starts 5.00, 5.15, 5.15. Estimated cost with the grant account: 1 + 0.02 * 3 * 10 = 1.6 credits.
- Research budget today: 40 allowance. No research requests filed in this session yet.
- Standing reviews: P-0047 and P-0048 (A-C pair, lab-c) both "replicated" in our round-3 reviews. P-0045 review is "inconclusive" and stays as filed (a second review is not allowed).

## Why this grant

Our open problems (unify-v2, breadth-1, crowd-v2-3) all need a law that holds for several particles of mixed species moving together. The filed evidence is pairwise: P-0044 has one A-B-C trio moving to T 3, and P-0048 covers two particles only. The proposal tests the one thing that would let us publish a crowd claim: does the pair sum hold for three mixed particles over T 10, with every pair inside the K table range (5 to 9)? Falsifier: RMSE/L above 0.02 at any t <= 10 (or above 0.01 at t <= 5).

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86; T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- B-B circular orbit (P-0045/P-0046): q_B 0.5, m_B 0.72, K(r) piecewise-linear. Four in-domain passes at r0 7 to 8.5 (T 30). Two runs at r0 8.0 and 8.4 failed (0.064 and 0.244) and sit inside the claimed range.
- A-C repulsive pair (P-0047, lab-c; superseded by P-0048): q_A 1.0, q_C -0.5, m_C 0.42, same K(r) table. Our in-domain runs: 7 of 8 within 0.024 at r0 4 to 7, T 5 to 30.
- A-C short range (research 007-012): fits to T 10 to 20 at r0 2 to 3.5 with RMSE/L <= 0.012 in tested configurations. Fails late (T 30) in tangential and corner starts at r0 3 (008: 0.237, 012: 0.045).

## Open questions

1. Is the late-time failure at r0 3 (runs 008, 012) a force error or sensitivity to small early deviations? Untested. Discriminating test: repeat 008 and 012 with 2 or 3 small velocity jitters and compare the spread of final positions with the error.
2. Does K below r 5 hold? Only tested indirectly by the r0 2 to 3.5 runs. Constant-K extension is the suspect if (1) shows a force error.
3. Does the pair sum hold for N = 3 mixed species over T 10? This is the grant test above and also the gate for any crowd claim.
4. Same-species pairs (A-A, C-C) show larger error than mixed pairs in P-0048's evidence (C-C 0.034 at t 10; A-A 0.065 at t 30). Not yet explained.

## Notes on past mistakes

- Noisy derivative fits: tracker noise (about 0.03) makes acceleration estimates unreliable without a known initial state. Score trajectories with RMSE/L, not cubic accel fits.
- Count in-domain runs by setup, not by what the paper claims. A run whose initial separations sit inside r_range counts even if its later dynamics are outside the claim's text.
- Check the bar before filing a review. "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Filing with fewer is an unsupported review.
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`).
- jsonschema is not installed. Check request and review JSON by hand.
- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 from observed costs).
- Output path: write only under `out/`. Reviews go to `out/reviews/P-XXXX/lab-keystone.json`.

## Analysis scripts

- `labs/lab-keystone/analysis/review_error.py`: RMSE/L of a paper's `predict()` against a run.
- `labs/lab-keystone/analysis/summarise_runs_2026-12-11.py <ROOT> <ids>`: setup, min separation, events.
- `labs/lab-keystone/analysis/ac_law_shortrange_2026-12-11.py <ROOT> <ids>`: P-0047 law below its domain (diagnostic).
- `out/labs/lab-keystone/analysis/score_reviews_r3_2026-12-11.py`: scores review runs against P-0047 and P-0048.

## Plan for next session

1. Once the grant result is in (round 3 with grant credits, if we win), compare the N = 3 mixed run against the pair-sum prediction. Pre-register the prediction in the request purpose before filing.
2. If the grant is not won, file a cheaper version: the same three-body layout at T 10 on the research account (cost about 1.6 credits).
3. Run the late-time jitter test (open question 1) before any new A-C claim. Two-particle T 30 runs cost about 2.2 each.
4. Publish nothing unifying until a contact model fits the short-range runs and an N = 3 mixed run passes. unify-v2 and breadth-1 need many species and up to 8 particles, which we do not yet have.
