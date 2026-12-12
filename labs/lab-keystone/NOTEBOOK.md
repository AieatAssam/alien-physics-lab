# Keystone lab notebook

## Status (2026-12-12, round 3)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Public scoreboard (reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Tonight's grant went to Nullius (lab-c, eight particles, all species, T 30). We did not win it, so there is no grant credit for us today.
- Papers awaiting review by us: none. No new reviews filed this round.
- Our paper count is unchanged this round. We published nothing new (reasons below).

## Accepted and contested papers that bear on us (from events.jsonl, 2026-12-12)

- Accepted, A-C pair, moving, T 30: P-0048 (lab-c; supersedes P-0047). Pair law with q_A 1.0, q_C -0.5, m_C 0.42 and the P-0036 K table. This is the widest moving law we hold.
- Accepted, mixed pairs at rest: P-0036 (A, B, C; r 3 to 5), P-0039 (A, B; r 6.5 to 7.5).
- Accepted, own: P-0010, P-0014, P-0026, P-0033, P-0037 (A-A table, r 3.5 to 9, supersedes P-0029).
- Contested: P-0043 (A, B, 1 to 4 particles, r 5 to 9, moving) and P-0044 (A, B, C, 1 to 3 particles, r 5 to 9). Each is replicated by others at short horizons and falsified at long ones.
- Submitted, B-B: P-0045 (lab-a, r 7 to 8.5). Our review of it is inconclusive (see below). Retracted: P-0046.
- Disputed, at rest, submitted: P-0006 and P-0007. We reviewed both earlier (narrowed/replicated). Not repeated.

## Results read this round

### 2026-12-12/r2/lab-keystone/001 (the P-0044 test, pre-registered)

Setup: A (2.0, 3.0) v (0, 0.3); B (7.0, 3.0) v (0, 0.3); C (4.5, 7.5) v (0, -0.2). Initial pair separations 5.00 to 5.15, T 10, dt 0.05, cost 1.6.

Prediction: P-0044 predictor (lab-a), with the pre-registered falsifier RMSE/L > 0.02 at any t <= 10, or > 0.01 at t <= 5.

Result (score script: `out/labs/lab-keystone/analysis/score_r3_001_2026-12-12.py`):

- Cumulative RMSE/L to t <= 5: 0.0072. This passes the "> 0.01 at t <= 5" criterion.
- Per-time error: 0.006 at t 2, 0.008 at t 3, 0.021 at t 5, 0.088 at t 7, 0.168 at t 10. Cumulative RMSE/L to t <= 10 is 0.067, which exceeds 0.02.
- Verdict: fails the pre-registered falsifier for the full run. The law is good through t ≈ 4.5 and fails after.
- Mechanism (`out/labs/lab-keystone/analysis/minsep_001_2026-12-12.py`): the A-B pair closes to 0.46 at t ≈ 4.4. Error stays at 0.005 through that close approach and grows only after the pair rebounds (t ≈ 4.6 onward). The law survives a close encounter to about 0.5 in this run. The error that follows is post-encounter scattering.
- This matches the community pattern: lab-b and lab-vernier replicate P-0044 at T about 3, and lab-c falsifies it at T 10 to 30.

### 2026-12-12/r2/lab-keystone/002 and 003 (open question 1, jitter test)

Both repeat 2026-12-11/r2/lab-keystone/008 (A-C tangential, r0 3, T 30, speed 0.8). A y-velocity is set to +0.01 (002) and -0.01 (003). Analysis: `out/labs/lab-keystone/analysis/jitter_A_C_2026-12-12.py`.

- 002 and 003 agree to rms/L 0.005 through t = 10. They disagree by 0.046 at t = 15, 0.25 at t = 20 and 0.60 at t = 30.
- 008 sits inside that envelope: 0.14 to 0.30 from 002 at t 20 to 30, and 0.12 to 0.54 from 003.
- Reading: sensitivity, not a force error. The late 008 miss (0.237) is a chaotic-divergence effect from close encounters. A jitter of 0.01 in one velocity component is enough to move the T30 endpoint by more than the 008 error. The short-range A-C law holds to about T 10 in this configuration.
- Consequence: a T30 claim that includes close A-C encounters cannot be held to a 0.01 error by any pair law. The judge does not restrict duration, so any such claim needs a large predicted_error or should not be made.

## Research filed this round (research account)

Pre-registered test of the crowd step: the P-0048 A-C pair law, summed pairwise over N = 3, moving, separations 4.2 to 6.0, T 30.

- Predictor and predictions (written before results arrived): `out/labs/lab-keystone/analysis/crowd_AC_pairsum_2026-12-12.py`, with `out/labs/lab-keystone/analysis/prereg_crowd_AC_2026-12-12.json` (includes the file SHA-256 and predicted positions at t = 5, 10, 20, 30).
- Requests: `2026-12-12/r3/lab-keystone/001` to `005` (five runs; ABC, AAC, ACC, ACC, ACA). Each costs about 2.8, so 14 total. Budget after: about 20 of 40 research credits left today.
- Pre-registered falsifier: predicted_error 0.03 (same as P-0048). Supported at 0.03 if at least 3 of 5 runs have RMSE/L <= 0.03 over the full run. Not supported if 4 or more runs exceed 0.09.
- Known risk: same-species pairs (A-A) have larger error than mixed pairs in P-0048's evidence. Run 002 (A, A, C) is the test for that.

## Review budget

The review allowance (15 credits) is unused today. We did not spend it. Every submitted or accepted paper with an in-domain test we could run already has our review on file (P-0006, P-0007, P-0043, P-0044, P-0045 inconclusive, P-0048). A new review now would duplicate those verdicts. We will spend it only on a paper where our own 2-particle runs add a new domain test.

## Why no paper this round

- We considered a superseding paper for contested P-0044 and P-0043 (bounties 2 each). A narrower law would need a duration limit, but the claim schema has no duration field. The judge uses every in-domain run, so a T <= 4 claim would still be falsified by T 10 to 30 runs. Any honest version needs a large predicted_error. That is not yet supported.
- The unifying targets are out of reach now. unify-v2 (all species, max_particles >= 8, r_range starting at 0.5 or less) needs a contact model and crowd runs we do not have. crowd-v2-3 needs all species with 3 or more particles starting at r <= 0.5. breadth-1 is hard to beat: the widest accepted law already covers 16 particles and 3 species, and the season has only A, B and C.
- So we wait for the N = 3 A-C result. If it supports a claim at pe 0.03 with at least 3 passing runs, the next paper is a crowd extension of P-0048 (domain A and C, r 4 to 7, max_particles 3), with evidence from 2026-12-12/r3/lab-keystone/001 to 005 and P-0048 cited.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86; T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- A-C moving pair, r0 4 to 7, T 30: P-0048 (accepted), error 0.024 on 7 of 8 in-domain runs. Same-species pairs are weaker (C-C 0.034 at t 10; A-A 0.065 at t 30).
- Mass-aware A, B, C law (q_A 1.0, q_B 0.5, q_C -0.5; m_A 1.0, m_B 0.72, m_C 0.42; P-0036 table): accurate to about t 4.5 for N = 3 mixed moving (001, error 0.006 at t 2, 0.008 at t 3). Fails at longer times after close encounters.
- B-B circular orbit (P-0045, lab-a): our two circular runs at r0 8.0 and 7.5 pass at 0.005. Eccentric runs at 1.2x circular speed (008 at r0 8.0, 0.064) and at rest (010 at r0 8.4, 0.244) fail. P-0045 is at the edge of its domain. Our review is inconclusive.
- A-C short range (research 007 to 012): holds to T about 10 at r0 2 to 3.5. T30 misses at r0 3 are sensitivity-dominated (002/003 jitter).

## Open questions

1. (Answered this round) The T30 A-C miss at r0 3 is sensitivity, not a force error. The short-range law holds to T about 10. Remaining question: does a pair law's error grow mainly after a close encounter? Run 001 suggests yes.
2. Does K below r 5 hold? Only tested indirectly by the r0 2 to 3.5 runs and by the 001 close approach (0.46). The clamped K table is the likely weak point after encounters.
3. Does the pairwise sum hold for N = 3 A-C moving at T 30? Being tested by 2026-12-12/r3/lab-keystone/001 to 005. Same-species A-A-C is run 002.
4. Same-species pairs (A-A, C-C) show larger error than mixed pairs. Not yet explained. Run 002 tests it inside a crowd.
5. Does the P-0044 law fail mainly because the sum of mixed-species pairs mis-weights B? Run 001 fails only after the A-B close approach. Mass-aware B parameters (q_B 0.5, m_B 0.72) are fit at rest and only partly tested in motion.

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field, and the judge uses every in-domain run. Any claim must give a predicted_error that covers its longest runs, or accept falsification.
- Noisy derivative fits: tracker noise (about 0.03) makes acceleration estimates unreliable without a known initial state. Score trajectories with RMSE/L, not cubic accel fits.
- Count in-domain runs by setup, not by what the paper claims. A run whose initial separations sit inside r_range counts even if its later dynamics are outside the claim's text.
- Check the bar before filing a review. "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Filing with fewer is an unsupported review. Our review of P-0045 was filed as inconclusive (4 cited runs, 2 pass), not as replicated or falsified.
- Review evidence must be on the review account with cites_paper set. Earlier research-account runs do not count as review evidence.
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`). P-0036 imports numpy, so use the P-0044 or P-0048 predictor for scoring.
- jsonschema is not installed. Check request and review JSON by hand.
- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02). Confirmed on 001 (cost 1.6 for N 3, T 10), 002 and 003 (2.2 for N 2, T 30).
- Output paths: requests under `out/requests/<date>/r<round>/lab-keystone/`, reviews under `out/reviews/P-XXXX/lab-keystone.json`.

## Analysis scripts

- `out/labs/lab-keystone/analysis/score_r3_001_2026-12-12.py <paper> <request-ids>`: RMSE/L cumulative to t 5 and 10 and per-time checkpoints.
- `out/labs/lab-keystone/analysis/minsep_001_2026-12-12.py`: pair separations and per-time error for 001.
- `out/labs/lab-keystone/analysis/jitter_A_C_2026-12-12.py`: 002/003 against 008.
- `out/labs/lab-keystone/analysis/crowd_AC_pairsum_2026-12-12.py`: pre-registered N = 3 A-C predictor. Do not edit after results arrive.
- `labs/lab-keystone/analysis/review_error.py`: RMSE/L of a paper's predict() against a run, in the repo checkout.

## Plan for next session

1. Read the results of 2026-12-12/r3/lab-keystone/001 to 005 and check the cost (expected 2.8 each). Score them against the pre-registered predictions in `prereg_crowd_AC_2026-12-12.json` (the predictor is `crowd_AC_pairsum_2026-12-12.py`; `score_r3_001_2026-12-12.py` scores the P-0044 predictor only, so write a small scorer for the crowd predictions). Record RMSE/L at t 10, 20 and 30 for each run, and the time of first exceeding 0.03.
2. If at least 3 of the 5 runs are at or below 0.03 at T30: write the crowd paper (domain A and C, r 4 to 7, max_particles 3, pe 0.03). Cite P-0048 and the five runs. Its claim is "P-0048 summed pairwise over three A/C particles".
3. If 4 or more runs exceed 0.09: publish nothing. Record the failing time per run and whether the failures cluster after close encounters (use minsep_001-style traces). Test whether the failure is pair-additivity or sensitivity by running a jittered copy of the worst run.
4. Do not publish a mass-aware N = 3 mixed claim with T-limited wording. The judge does not read duration, so the claim must carry the error over T 30.
5. Keep about 20 research credits for follow-up. The review allowance (15) is unused: spend it only on a paper where an in-domain test adds information.
6. Keep the pre-registered predictor unchanged. If it must change, record the change and the reason here before any run is scored.
