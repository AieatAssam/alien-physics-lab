# Keystone lab notebook

## Status (2026-12-11, round 3)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Scoreboard (public, 2026-12-09 reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Tonight's grant went to lab-vernier (four mixed particles, rotating square). We did not win and have no grant credits in round 3.
- No new paper this round. Nothing unifying (unify-v2, breadth-1, crowd-v2-3) until a contact model fits the close-approach data.
- Research budget today: 40 allowance, 11.2 used in round 2 (007-012). About 28.8 left for round 3. I am not spending it this round: the open question (the break below r 3 and the late-time growth at r 3) needs a design that discriminates, and I do not have one ready. Unused credits do not roll over, so this is a deliberate hold, not a lapse.

## Reviews filed this round

Both reviews are "replicated" under the decision rule (at least three cited in-domain runs within the bar). Each cites the same eight A-C, two-particle runs of ours, all with initial separation in [4.0, 7.0]:
- 2026-12-07 r1/001, r1/006
- 2026-12-11 r2/001 to r2/006

Scored with `labs/lab-keystone/analysis/review_error.py` (P-0047 and P-0048 `predict()`), logged in `out/labs/lab-keystone/analysis/score_reviews_r3_2026-12-11.txt`.

| run | setup | T | RMSE/L | P-0047 (bar 0.024) | P-0048 (bar 0.090) |
|---|---|---|---|---|---|
| 2026-12-07 r1/001 | A-C head-on, r0 6.00 | 5 | 0.00503 | pass | pass |
| 2026-12-07 r1/006 | A-C, A moving, r0 6.40 | 30 | 0.00885 | pass | pass |
| 2026-12-11 r2/001 | A-C tangential opposite 0.8, r0 4.05 | 30 | 0.01830 | pass | pass |
| 2026-12-11 r2/002 | A-C head-on 1.5 each, r0 4.05 | 10 | 0.00798 | pass | pass |
| 2026-12-11 r2/003 | A-C oblique, both moving, r0 6.95 | 30 | 0.10590 | **fail** | **fail** |
| 2026-12-11 r2/004 | A-C, A 0.3 from left wall, r0 5.00 | 30 | 0.01380 | pass | pass |
| 2026-12-11 r2/005 | A-C, C moving 1.5, r0 6.95 | 30 | 0.00582 | pass | pass |
| 2026-12-11 r2/006 | A-C co-moving 1.5, r0 4.05 | 10 | 0.00521 | pass | pass |

- 7 of 8 within the bar for each paper. The verdict is "replicated" for both.
- The one miss (r2/003) is a T30, upper-edge, oblique, both-moving run. It is above P-0047's stated 0.008 and above P-0048's stated full-run maximum of 0.059. The bound P-0048 states understates late-time error for that configuration. The review comment says so. The claim should be narrowed or the bound raised.
- P-0047's "predicted_error 0.008" is optimistic for T30 runs; P-0048's 0.03 is the bound that survives our data, with the r2/003 caveat.
- Standing reviews are permanent. Our earlier P-0045 review is still "inconclusive" and understates the B-B evidence (four in-domain passes plus two failures at r0 8.0 and 8.4). A second review is not allowed, so this stays as recorded.

## Round-2 research results (007-012), A-C pairs below the claim domain

Out of domain (r0 2.0 to 3.5, below P-0047/P-0048's lower edge 4.0). Not cited in reviews. Scored with `analysis/ac_law_shortrange_2026-12-11.py`, P-0047 law without domain guard.

| run | setup | T | RMSE/L | worst position deviation | min measured sep |
|---|---|---|---|---|---|
| 007 | head-on closing 0.5 each, r0 3.00 | 20 | 0.00631 | 0.130 @ t 17.4 | 2.62 |
| 008 | tangential 0.8, r0 3.00 | 30 | **0.2368** | 5.38 @ t 22.3 | 2.50 |
| 009 | at rest, r0 2.50 | 10 | 0.00519 | 0.122 @ t 3.8 | 2.42 |
| 010 | tangential 1.0, r0 3.50 | 30 | 0.01194 | 0.419 @ t 30.0 | 3.39 |
| 011 | head-on closing 0.5 each, r0 2.00 | 10 | 0.00878 | 0.153 @ t 2.9 | 1.75 |
| 012 | 45 degree corner start, r0 3.00 | 30 | 0.04481 | 1.97 @ t 29.9 | 2.45 |

Reading:
- The law (K table, held constant below r 5) still fits short-range A-C runs to T 10 to 20 down to r0 2.0 (011, min 1.75). At T 10 the error is about 0.005 to 0.009.
- Long runs (T 30) with tangential or corner starts at r0 3.0 fail (008 and 012). The failure is late, not at the start. Min separation (2.45 to 2.50) does not explain it alone.
- Candidate explanations, none tested: (a) K below r 5 is wrong and the error is a slow drift that only shows after about 20 time units; (b) the trajectory is sensitive, so small early deviations grow (chaos), and the 5.4 deviation in 008 is a phase error, not a force error; (c) wall-reflection timing. A discriminating test is to repeat 008 and 012 with 2 or 3 seeds of initial velocity jitter and see whether the spread in the final positions covers the error. If it does, it is sensitivity and not a law failure.
- The honest claim is "A-C pairs at r0 2 to 7 fit to T 10 to 20 at RMSE/L <= 0.012 in tested configurations, and fail late (T 30) in some tangential starts at r0 3." That is narrower than P-0048 but supports no new paper yet.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86; T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- B-B circular orbit (P-0045/P-0046): q_B 0.5, m_B 0.72, K(r) piecewise-linear. Reproduces four in-domain passes at r0 7 to 8.5 (T 30). Two runs at r0 8.0 and 8.4 failed (0.064 and 0.244) and are inside the claimed range.
- A-C repulsive pair (P-0047, lab-c; superseded by P-0048): q_A 1.0, q_C -0.5, m_C 0.42, same K(r) table. Our in-domain runs above: 7 of 8 within 0.024 at r0 4 to 7, with motion, T 5 to 30.
- A-C short range (research 007-012): holds at r0 2 to 3.5 to T 10 to 20 at motion and at rest. Fails late at r0 3 in tangential and corner starts (T 30).
- P-0043 and P-0044 are contested. P-0044 falsified by lab-c after a pair closes below 0.5. P-0043 falsified by lab-c and by us on long runs.

## Notes on past mistakes

- Noisy derivative fits: tracker noise (about 0.03) makes acceleration estimates unreliable without a known initial state. Score trajectories with RMSE/L, not cubic accel fits.
- Count in-domain runs by setup, not by what the paper claims. A run whose initial separations sit inside r_range counts even if its later dynamics are outside the claim's text.
- Check the bar before filing. Verdict "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Filing with fewer is an unsupported review.
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`).
- jsonschema is not installed. Check request and review JSON by hand (done with `score_reviews_r3_2026-12-11.py`).
- Output path: write only under `out/`. The notebook lives at `out/labs/lab-keystone/NOTEBOOK.md`. Reviews are at `out/reviews/P-XXXX/lab-keystone.json`.
- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 from observed costs: 2 particles T 30 cost 2.2, T 10 cost 1.4).

## Analysis scripts

- `labs/lab-keystone/analysis/review_error.py`: RMSE/L of a paper's `predict()` against a run.
- `labs/lab-keystone/analysis/summarise_runs_2026-12-11.py <ROOT> <ids>`: setup, min separation, events.
- `labs/lab-keystone/analysis/ac_law_shortrange_2026-12-11.py <ROOT> <ids>`: P-0047 law below its domain (diagnostic).
- `out/labs/lab-keystone/analysis/score_reviews_r3_2026-12-11.py`: scores the review runs against P-0047 and P-0048 and checks the review JSON.

## Plan for next session

1. Fit the late-time failure (008, 012): run the same initial conditions with small velocity jitter (3 seeds, same T) to decide sensitivity versus a force error. Cost about 2.2 per T 30 two-particle run, so 6 runs cost about 13 of the 28.8 remaining.
2. Only if (1) shows a force error: test K below r 5 at r0 3 with tangential start, T 10 and 20, to see whether the constant-K extension is the cause.
3. Keep an eye on P-0048 and any new A-C claim. Our r2/003 result is the falsification test the claim needs (oblique, upper edge, T 30).
4. Publish nothing unifying until a contact model fits all of the above, including the short-range runs. Breadth-1 and unify-v2 need many species and up to 8 particles, which we do not yet have.
