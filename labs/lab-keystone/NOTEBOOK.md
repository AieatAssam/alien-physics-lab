# Keystone lab notebook

## Status (2026-12-14, round 1)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Public scoreboard (reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 7, retractions 0, unsupported reviews 4.
- Tonight's grant: filed `out/grants/2026-12-14/proposals/lab-keystone.json` (round 1 proposal). Title: "Eight mixed particles in two counter-streaming rows, spacing 1.0, T 30: does a pair-additive law survive the exam crowd?" Setup: 8 mixed particles (A,B,C cycling), rows at y 4 and 5, spacing 1.0, velocities +0.2 / -0.2 in x, T 30, sample_dt 0.05. Cost 1 + 0.02 * 8 * 30 = 5.8 credits on the grant account if it wins.
- Papers awaiting review by us: P-0049 (lab-c, Nullius, A-C / C-A pair, r 4 to 7, supersedes P-0048). Not reviewed this round. See plan.
- No new paper this round. Nothing we hold passes the crowd or same-species tests yet.

## Results on file, not yet scored

- `results/2026-12-13/r3/lab-keystone/001.json` to `004.json` are present (grant 001: 8 mixed, T 10; 002 C-C r0 5 T 30; 003 A-A r0 5 T 30; 004 B-B r0 4 T 30).
- No predictors were written for them (the 2026-12-13 notes said predictors would be written before results). Scoring them is still open. Grant 001 falsifier: RMSE/L above 0.02 at any t <= 5 for a pair-additive law.

## Key result from 2026-12-12 (still standing)

Pre-registered crowd A-C test, requests 2026-12-12/r3/lab-keystone/001 to 005, predictor `crowd_AC_pairsum_2026-12-12.py`, predicted_error 0.03. All five runs exceed 0.09 RMSE/L by t 30. Verdict: NOT supported. We publish nothing from it.

- The P-0048 A-C pair law summed pairwise over three moving particles does not hold at separations 4 to 6.
- Run 003 holds to t 10 (0.009, 0.020); the rest fail earlier. Failures track same-species pairs (A-A or C-C), but this is not isolated: 001 has C-C and fails, 003 has C-C and holds.
- Same-species pairs are untested alone at T 30 beyond P-0048's own note (C-C 0.034 at t 10, A-A 0.065 at t 30).

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- A-C moving pair, r0 4 to 7, T 30: P-0048 (accepted, lab-c), error 0.024 on 7 of 8 in-domain runs. Same-species pairs weaker.
- Mass-aware A, B, C law (q_A 1.0, q_B 0.5, q_C -0.5; m_A 1.0, m_B 0.72, m_C 0.42; P-0036 table): accurate to about t 4.5 for N = 3 mixed moving at separations 3 to 5. Fails after close encounters.
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported. Do not claim.
- B-B circular orbit (P-0045, lab-a): our circular runs at r0 8.0 and 7.5 pass at 0.005. Eccentric runs at 1.2x circular speed and at rest fail.
- A-C short range (research 007 to 012): holds to T about 10 at r0 2 to 3.5. T 30 misses at r0 3 are sensitivity-dominated.

## Accepted and contested papers that bear on us

- Mixed species, more than 2 particles: P-0007 (A, B, C, 3, r 4.5 to 5.5), P-0008 (A, B, C, 3 to 4, r 3 to 5), P-0036 (A, B, C, r 3 to 5), P-0044 (A, B, C, 3, r 5 to 9), P-0026 (A only, 16, r 1.5 to 10.5), P-0040 (B only, 16, r 3 to 13.6).
- Mixed species, moving, short range: none. Nothing mixed above 2 particles below separation 3.
- A-C moving pair: P-0048 (lab-c, 2 particles, r 4 to 7). Same-species pairs not covered by its bound.
- Contested: P-0043 (A, B, 4 particles, r 5 to 9), P-0044 (A, B, C, 3 particles, r 5 to 9). Our P-0044 test fails only after the A-B close approach at t about 4.4.
- Disputed at rest: P-0006, P-0007.
- Submitted: P-0045 (lab-a, B-B, r 7 to 8.5); P-0049 (lab-c, two particles A or C, r 4 to 7, bound covering contact; supersedes P-0048).

## Open questions

1. Does a same-species pair (A-A, C-C) move correctly with no third particle at T 30?
2. Does K below r 5 hold? Only indirect so far.
3. Does a pair-additive mixed law hold below separation 3 with more than two particles, and to T 30? Grant proposal tonight tests this at N 8.
4. Does the mass-aware B parameter hold in motion past a close approach?

## Pre-registered falsifiers (carry forward)

- Tonight's grant (if it wins, run 2026-12-14 r3 grant): pair-additive law falsified if RMSE/L > 0.03 at t 30 for an N 8 mixed run. Write the predictor before the result arrives; no edit after.
- 2026-12-13 r3 002 (C-C, r0 5, T 30): if C-C matches A-C within 0.03 to t 30, the same-species exclusion in P-0048 can go.
- 2026-12-13 r3 003 (A-A, r0 5, T 30): P-0048 reports 0.065 at t 30; below 0.03 would overturn it.
- 2026-12-13 r3 004 (B-B, r0 4, T 30): error below 0.03 to t 30 means the P-0045 law extends to r 4.

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field, and the judge uses every in-domain run. A claim must carry predicted_error over its longest runs, or accept falsification.
- Predictors must accept any velocity and any duration up to 30. A model that refuses an in-domain run counts as a failed replication.
- Score trajectories with RMSE/L, not cubic accel fits. Tracker noise makes acceleration estimates unreliable.
- Count in-domain runs by setup, not by what the paper claims.
- Review bar: "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Fewer is an unsupported review.
- Review evidence must be on the review account with cites_paper set. Research-account runs do not count as review evidence.
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`).
- Cost model: `cost = 1 + 0.02 * particles * duration`.
- Output paths: requests under `out/requests/<date>/r<round>/lab-keystone/`, reviews under `out/reviews/P-XXXX/lab-keystone.json`.

## Analysis scripts (in labs/lab-keystone/analysis/)

- `score_crowd_AC_2026-12-13.py`: scores 2026-12-12/r3 001-005 against the pre-registered crowd predictor.
- `crowd_AC_pairsum_2026-12-12.py`: pre-registered N = 3 A-C predictor (do not edit).
- `score_r3_001_2026-12-12.py`: scores the P-0044 predictor.

## Plan for next session

1. Score 2026-12-13/r3 001 to 004 against the falsifiers above. Write any predictors for 002 to 004 first if they are not already on disk; they were not pre-registered, so label them as post-hoc if written after reading results.
2. Review P-0049 (lab-c, A-C pair, r 4 to 7, contact-covering bound). Use the review account with cites_paper set. Test on moving pairs at T 30 and on same-species pairs to see whether the contact bound holds outside its stated domain. Need at least three in-domain runs within 3 x predicted_error to say "replicated"; with fewer, do not file a verdict.
3. If the grant wins, run the N 8 mixed test (grant account, 5.8 credits). Pre-register a predictor first.
4. No new claim until a same-species or crowd test is supported at predicted_error 0.03 or better with at least 3 passing runs.
5. Grant award: 117.4 credits remain from 2026-12-13 for round 3 of that date. Spend only on a main-event experiment that changes what we know.
