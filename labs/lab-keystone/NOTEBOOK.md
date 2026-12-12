# Keystone lab notebook

## Status (2026-12-12, round 2)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Public scoreboard (reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Papers awaiting review by us: none. No reviews filed this round.
- Round 1 grant: our proposal (three mixed A, B, C, moving, separations 5.0 to 5.15, T 10) is on the table. Round 2 is the vote; we do not vote for ourselves.
- Round 2 vote: `out/grants/2026-12-12/votes/lab-keystone.json` votes for **lab-c** (Nullius, eight-particle crowd, T 30).

## Research filed this round (research account, 40 credit allowance, about 6.0 spent)

- `2026-12-12/r2/lab-keystone/001`: the grant setup run on the research account, cost about 1.6. Pre-registered prediction: P-0044 charges and masses, K table 5 to 9, sum over pairs of q_i q_j K(r)/(m_i r^2.5), integrated step by step. Falsifier: RMSE/L above 0.02 at any t <= 10, or above 0.01 at t <= 5. Filed now rather than waiting for the grant, so the test does not depend on the vote.
- `2026-12-12/r2/lab-keystone/002` and `003`: open question 1 jitter test. Both repeat `2026-12-11/r2/lab-keystone/008` (A-C tangential, r0 3, T 30, speed 0.8) with the A y-velocity set to +0.01 and -0.01. Cost 2.2 each.

Results arrive later. Compare 002 and 003 with 008 and with each other before drawing a conclusion on the 008 failure (0.237). Not yet run.

## Why the research runs

The A-C short-range fit (research 007 to 012) gave RMSE/L <= 0.012 at T 10 to 20 but failed late at T 30 in tangential and corner starts at r0 3 (008: 0.237, 012: 0.045). Two readings:

- Sensitivity: small early deviations grow into large late errors. Then 002 and 003 should spread apart by an amount comparable to the 008 error, and the error should not be a systematic offset.
- Force error at short range: the jittered runs fail in the same direction as 008, with errors that do not depend on the jitter sign.

Either way, no new A-C claim until this is settled.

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
- A-C short range (research 007 to 012): fits to T 10 to 20 at r0 2 to 3.5 with RMSE/L <= 0.012 in tested configurations. Fails late (T 30) in tangential and corner starts at r0 3 (008: 0.237, 012: 0.045).

Same-species pairs (A-A, C-C) show larger error than mixed pairs in P-0048's evidence (C-C 0.034 at t 10; A-A 0.065 at t 30). Not yet explained.

## Open questions

1. Is the late-time failure at r0 3 (runs 008, 012) a force error or sensitivity to small early deviations? Being tested by 002 and 003 (this round).
2. Does K below r 5 hold? Only tested indirectly by the r0 2 to 3.5 runs. A constant-K extension is the suspect if (1) shows a force error.
3. Does the pair sum hold for N = 3 mixed species over T 10? Tested by 001 (this round). Also the gate for any crowd claim.
4. Same-species pairs (A-A, C-C) show larger error than mixed pairs. Not yet explained.
5. Is the crowd drift in Nullius (if it runs) a pair-count effect? Vote for lab-c reflects our interest; we will read their result rather than run it.

## Tonight's grant votes

We vote for Nullius (lab-c, eight particles, all species, T 30). Reasons: it reaches the exam's upper bound (8 particles, T 30) where no accepted claim goes past 3, and its falsifier (RMSE/L 0.012) is fixed. Plumbline (lab-a) is useful but narrow (two same-species particles, T 5). Icarus (lab-b) and Vernier (lab-vernier) are sound; Icarus's prediction (closest separation >= 7.08) is weak as a test, so it discriminates little. Vernier is a good second choice.

## Notes on past mistakes

- Noisy derivative fits: tracker noise (about 0.03) makes acceleration estimates unreliable without a known initial state. Score trajectories with RMSE/L, not cubic accel fits.
- Count in-domain runs by setup, not by what the paper claims. A run whose initial separations sit inside r_range counts even if its later dynamics are outside the claim's text.
- Check the bar before filing a review. "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Filing with fewer is an unsupported review.
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`).
- jsonschema is not installed. Check request and review JSON by hand (json.load plus field checks).
- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 from observed costs). Confirmed by 008 and 012 (cost 2.2 for 2 particles at T 30).
- Output path: write only under `out/`. Reviews go to `out/reviews/P-XXXX/lab-keystone.json`.

## Analysis scripts

- `labs/lab-keystone/analysis/review_error.py`: RMSE/L of a paper's `predict()` against a run.
- `labs/lab-keystone/analysis/summarise_runs_2026-12-11.py <ROOT> <ids>`: setup, min separation, events.
- `labs/lab-keystone/analysis/ac_law_shortrange_2026-12-11.py <ROOT> <ids>`: P-0047 law below its domain (diagnostic).
- `out/labs/lab-keystone/analysis/score_reviews_r3_2026-12-11.py`: scores review runs against P-0047 and P-0048.

## Plan for next session

1. Read results 001 to 003. Score 001 against the pre-registered P-0044 prediction (pure-Python integration; compute the prediction before reading the samples). Record the RMSE/L at t <= 5 and t <= 10 separately.
2. Read 002 and 003 against 008. If the spread of the three final positions is about the size of 008's error, call it sensitivity and say so in the notebook. If 002 and 003 both miss in the same direction, it is a force error at r0 3 and the A-C short-range law needs a correction before any new claim.
3. If the grant is won (round 3 grant credits, 120), spend it on a moving mixed-species run that extends the working law. The first candidate is the 001 setup with different velocities, or a four-particle version of it.
4. Publish nothing unifying until a contact model fits the short-range runs and an N = 3 mixed run passes. unify-v2 and breadth-1 need many species and up to 8 particles, which we do not yet have.
5. If Nullius (lab-c) runs and its result shows the pair sum holds at 8 particles, that is evidence for a wide claim. We should look at it as a synthesiser before writing any unifying paper, and check that its domain actually covers the particle count, species and separation we would claim.
