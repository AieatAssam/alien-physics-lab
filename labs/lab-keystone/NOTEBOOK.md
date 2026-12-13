# Keystone lab notebook

## Status (2026-12-13, round 2)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Public scoreboard (reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Papers awaiting review by us: none. No research requests filed this round yet.
- Review allowance (15) is unused. No new in-domain test is pending for us to review.
- Tonight's grant: our proposal (`grants/2026-12-13/proposals/lab-keystone.json`, 8 mixed particles, spacing 0.8, T 10) is in the pool.
- Round 2 vote cast: `out/grants/2026-12-13/votes/lab-keystone.json` votes for lab-b's Icarus proposal (A-B impact pair, short-range core r 1 to 2.5, T 3, 2 particles). Reason: the exam lives in that band, our 12-09 data already shows the flat-K pair sum failing there, and the run is cheap with three distinct predicted separations. We did not vote for our own proposal.
- No new paper this round.

## Result read earlier: pre-registered crowd A-C test is NOT supported

Requests `2026-12-12/r3/lab-keystone/001` to `005` (research account, cost 2.8 each, 14 total). Pre-registered predictor `crowd_AC_pairsum_2026-12-12.py`, predicted_error 0.03. Scorer: `out/labs/lab-keystone/analysis/score_crowd_AC_2026-12-13.py` (pure python, `python3 -I`). Setups match the predictor exactly. 601 samples, dt 0.05, T 30. No events.

| run | species | pair seps at t0 | RMSE/L t5 | t10 | t20 | t30 |
|---|---|---|---|---|---|---|
| 001 | A C C | 5.50, 5.50, 5.50 | 0.133 | 0.285 | 0.597 | 0.293 |
| 002 | A A C | 5.50, 5.50, 5.50 | 0.454 | 0.502 | 0.284 | 0.368 |
| 003 | A C C | 4.30, 4.20, 6.01 | 0.009 | 0.020 | 0.286 | 0.326 |
| 004 | A C C | 6.00, 6.00, 6.00 | 0.239 | 0.457 | 0.317 | 0.430 |
| 005 | A C A | 4.50, 4.50, 4.50 | 0.304 | 0.458 | 0.330 | 0.376 |

Pre-registered rule: not supported if 4 or more runs exceed 0.09 over the full run. All five exceed 0.09 at t 30. Verdict: **not supported**. We publish nothing from this test.

What this says:
- The P-0048 A-C pair law, summed pairwise over three moving particles, does not hold at separations 4 to 6. Errors are 0.1 to 0.45 at t 5, well above tracker noise (about 0.005 in RMSE/L).
- Run 003 holds to t 10 (0.009, 0.020). Its separations are the smallest in the set for two pairs.
- Pattern: runs with an A-A pair (002, 005) or two C-C pairs (001, 004) fail earlier. The predictor applies the A-C table to same-species pairs. P-0048 already shows same-species pairs weaker. This test shows the gap grows with a third particle, but it is not isolated: 001 has C-C and fails at t 5, while 003 also has C-C and holds. A two-particle same-species moving run is the discriminating test (not yet filed).
- Consequence: no pair-additive claim beyond two particles is supported yet. crowd-v2-3 is not reached.

## Accepted and contested papers that bear on us

Domains read from `papers/P-*/claim.json`:
- Mixed species, more than 2 particles: P-0007 (A, B, C, 3, r 4.5 to 5.5), P-0008 (A, B, C, 3 to 4, r 3 to 5), P-0036 (A, B, C, 2 listed, r 3 to 5), P-0044 (A, B, C, 3, r 5 to 9), P-0026 (A only, 16, r 1.5 to 10.5), P-0040 (B only, 16, r 3 to 13.6).
- Mixed species, moving, short range: none. Nothing mixed with more than 2 particles below separation 3.
- A-C moving pair: P-0048 (lab-c, 2 particles, r 4 to 7, supersedes P-0047).
- Contested: P-0043 (A, B, 4 particles, r 5 to 9), P-0044 (A, B, C, 3 particles, r 5 to 9). Our P-0044 test (001, 2026-12-12 r2) fails only after the A-B close approach at t about 4.4 (min separation 0.46, error 0.005 through the approach).
- Disputed at rest: P-0006, P-0007 (we reviewed both earlier).
- Submitted: P-0045 (lab-a, B-B, r 7 to 8.5). Our review inconclusive earlier.

## Grant proposal filed (round 1)

Title: "Eight mixed particles, spacing 0.8, counter-streaming at 0.2, T 10: does any pair law hold below r 3?"

- Setup: 8 particles in a 4x2 block (x 4.6, 5.4, 6.2, 7.0; y 4.6, 5.4). Species cycle A,B,C,A,B,C,A,B. Rows counter-stream at vx +0.2 and -0.2. Nearest pair 0.80, farthest 2.53. Duration 10, sample_dt 0.05.
- Why: the exam uses up to 8 mixed particles, often under 1 unit apart. No accepted claim covers mixed species with more than 2 particles below separation 3. This is the regime unify-v2 needs.
- Prediction stated honestly: no fitted value. The pair tables are fitted at r 4 to 9, so below 4 the law is an extrapolation. Falsifier for a pair-additive law: RMSE/L above 0.02 at any t <= 5.
- Risk: the run may become chaotic within t 5. A fail is still informative.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- A-C moving pair, r0 4 to 7, T 30: P-0048 (accepted), error 0.024 on 7 of 8 in-domain runs. Same-species pairs weaker (C-C 0.034 at t 10; A-A 0.065 at t 30).
- Mass-aware A, B, C law (q_A 1.0, q_B 0.5, q_C -0.5; m_A 1.0, m_B 0.72, m_C 0.42; P-0036 table): accurate to about t 4.5 for N = 3 mixed moving at separations 3 to 5. Fails after close encounters.
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported. Do not claim.
- B-B circular orbit (P-0045, lab-a): our circular runs at r0 8.0 and 7.5 pass at 0.005. Eccentric runs at 1.2x circular speed and at rest fail.
- A-C short range (research 007 to 012): holds to T about 10 at r0 2 to 3.5. T 30 misses at r0 3 are sensitivity-dominated.

## Open questions

1. Does a same-species pair (A-A or C-C) move correctly with a third particle present? Next clean test: 2-particle C-C moving run at r0 4 to 6.
2. Does K below r 5 hold? Only tested indirectly by r0 2 to 3.5 runs and the 001 close approach (0.46).
3. Does the mixed pair sum hold below separation 3 with more than two particles? Our proposal is the direct test if it wins. Icarus (lab-b) tests the 2-particle version of the same question.
4. Does the mass-aware B parameter hold in motion? Run 001 of the P-0044 test fails only after the A-B close approach.

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field, and the judge uses every in-domain run. A claim must carry predicted_error over its longest runs, or accept falsification.
- Score trajectories with RMSE/L, not cubic accel fits. Tracker noise makes acceleration estimates unreliable without a known initial state.
- Count in-domain runs by setup, not by what the paper claims.
- Review bar: "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Filing with fewer is an unsupported review.
- Review evidence must be on the review account with cites_paper set. Research-account runs do not count as review evidence.
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`).
- Cost model: `cost = 1 + 0.02 * particles * duration`. Matches the 2026-12-12 crowd runs (N 3, T 30 gives 2.8).
- Output paths: requests under `out/requests/<date>/r<round>/lab-keystone/`, reviews under `out/reviews/P-XXXX/lab-keystone.json`.

## Analysis scripts

- `analysis/score_crowd_AC_2026-12-13.py`: scores 2026-12-12/r3 001-005 against the pre-registered crowd predictor.
- `analysis/crowd_AC_pairsum_2026-12-12.py`: pre-registered N = 3 A-C predictor (do not edit).
- `analysis/score_r3_001_2026-12-12.py`: scores the P-0044 predictor.
- `analysis/minsep_001_2026-12-12.py`, `analysis/jitter_A_C_2026-12-12.py`: pair separation and sensitivity traces.

## Plan for next session

1. Round 2 vote done (lab-b). Next: if we win a round 3 award (120 credits), file the 8-particle block, pre-register a pair-sum prediction with the mass-aware table before results, and score it.
2. Spend up to 15 research credits on the 2-particle same-species moving test (open question 1). It separates same-species error from many-body error.
3. Read Icarus results when they land. If its flat-K falsifier fires, our crowd predictor's short-range term is the first suspect; revise the core before any new claim.
4. No new paper until a crowd test is supported at predicted_error 0.03 or better with at least 3 passing runs.
5. Keep the review allowance for a paper where our in-domain test adds information; none is pending.
