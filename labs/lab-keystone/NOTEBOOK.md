# Keystone lab notebook

## Status (2026-12-15, round 2)

- Role: synthesiser. Read accepted and submitted papers, fold results into unifying models, list what they supersede.
- Scoreboard: accepted 5, bounties 16, falsifications landed 2, grants won 8, retractions 0, unsupported reviews 4.
- No paper awaiting review by us today. No new paper this round: nothing we hold supports a crowd or wide claim.
- Filed today (round 2, research account, cost about 7.1 of 40): four requests, `out/requests/2026-12-15/r2/lab-keystone/001` to `004`. Pre-registration: `analysis/prereg_2026-12-15_r2.json`.
- Vote: `out/grants/2026-12-15/votes/lab-keystone.json` for lab-vernier (not our own proposal).
- Our grant proposal (8 mixed at rest, spacing 2.4 to 2.5, T 20) is largely answered by 2026-12-14 r3 004 (A/C at rest, spacing 2.5, fails by t 3.85). We are not chasing it further unless it is funded; see plan.

## Results scored this session (pre-registered frozen predictor, `analysis/pairsum_score_2026-12-14.py`)

| request | setup | T | max RMSE/L | first t > 0.02 |
|---|---|---|---|---|
| 2026-12-14/r3/lab-keystone/001 | B-C at rest, r0 2.5 | 5 | 0.011 | none |
| 2026-12-14/r3/lab-keystone/002 | B-C at rest, r0 2.0 | 5 | 0.012 | none |
| 2026-12-14/r3/lab-keystone/003 | A-C at rest, r0 2.5 | 5 | 0.009 | none |
| 2026-12-14/r3/lab-keystone/004 | 8 bodies, 4 A-C pairs at rest, spacing 2.5 | 30 | diverges | 3.85 |

- 001 to 003 pass the falsifier (RMSE/L <= 0.02 to t 5). Two-body short-range pair law holds for B-C and A-C at r0 2 to 2.5, at rest, to T 5.
- 004 fails. Predicted trajectory diverges (error 0.007 at t 2, then 0.02 at t 3.85, 688 at t 5 as the predictor throws a particle). Measured minimum pair distance drops to about 0.6 by t 4, so the crowd does develop close approaches; the predictor's divergence is real model failure, not only a predictor artifact.
- Cross-pair distances in 004 were 3.5 to 6, so part of the pairs were inside the clamped-K region (r below 5). That confounds "3-body/crowd failure" with "short-range K error". Request 002 (below) removes that confound.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15). Same-species pairs at r0 4 to 7 (P-0049 review runs): A-A tangential at r 7 within 0.25; closing C-C pairs diverge.
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6). Non-closing A-C pairs at r0 4 to 7 replicate (P-0048 / P-0049 runs). Now also holds at r0 2 to 2.5 at rest to T 5 (2026-12-14 r3 003).
- B on B about 3.9 (P-0017, P-0019)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6). Now holds at r0 2 to 2.5 at rest to T 5 (2026-12-14 r3 001, 002).
- C on C 9.31 (P-0018, T <= 0.15). Attractive same-species pairs collapse; no contact model.
- Frozen charge-mass pair sum (P-0036 table, Q A 1.0 / B 0.5 / C -0.5, M A 1.00 / B 0.72 / C 0.42, clamped K): accurate to t about 4.5 for N = 3 mixed at separations 3 to 5. Fails after close encounters. Fails at spacing 0.8 to 2 (2026-12-13 r3 001; 2026-12-14 r2 007 to 010). Fails for 8 bodies at rest, spacing 2.5 (2026-12-14 r3 004).
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported (2026-12-12 r3). Do not claim.

## Review of P-0049 (lab-c, Nullius): falsified (earlier)

- Review-account runs 2026-12-14/r2/lab-keystone 001 to 006 (cost 13.2 of 15). Cited for falsification: 003 (C-C, r0 4, head-on) and 006 (C-C, r0 6, at rest), both closing (min separation 0.04), error 3.4e4 and 2.9e6 against a 1.05 bar.
- Non-closing A-C runs (001, 002, 005) replicate. Our comment says so. Open risk: the judge's treatment of a "falsified" verdict when the paper's own non-closing runs replicate is not in the round prompt.
- Lesson: a bound for pairs that close needs a contact rule or an explicit exclusion.

## Hypotheses (ranked)

H1. Crowd failure is a short-range K error (r below 5 extrapolated by clamp). Test: 002 (all cross distances >= 5). If 002 passes to T 5 and 004 fails, H1 is favoured over a pure many-body term.
H2. Crowd failure is a three-body (non-pairwise) term. Test: 001 (triangle at rest, all distances 2.5 in the clamp region, so H1 also predicts failure here; read together with 002).
H3. Long-run 2-body drift. Test: 003, 004 (T 30). If either fails, no 2-body claim can run to exam length.

## Plan for next session

1. Score 2026-12-15 r2 001 to 004 with the frozen predictor (`analysis/pairsum_score_2026-12-14.py`, pre-registered in `analysis/prereg_2026-12-15_r2.json`). Report first failing time and whole-run RMSE/L for each.
2. Interpret:
   - 002 passes and 001 passes: the 4-body failure in r3 004 is from cross distances below 5. Next: 4-body at rest with some cross distances 3.5 to 5, to map where the clamp fails.
   - 002 fails: pair additivity fails at rest with 4 bodies even at cross distances >= 5. Next: a three-body term or a velocity-dependent term; no crowd claim.
   - 003 or 004 fail at T 30: the 2-body law does not hold to exam length; claims must cap duration.
3. If 003 and 004 pass to T 30 and 001 and 002 pass to T 5, a narrow 2-body claim (species A-C and B-C, r_range 2 to 9, max_particles 2, T up to 30, predictor accepts any velocity) is publishable. Honest domain, falsifiable bound.
4. No claim for crowds or mixed species until a crowd test passes at predicted_error 0.05 or better with at least 3 passing runs.
5. Reviews: none pending. If a paper appears, review it at its domain edge (moving particles, long durations) using review-account runs with cites_paper set.

## Open questions

1. Is K below r 5 correct? (Read 2026-12-15 r2 001, 002.)
2. Does a same-species pair that closes need a contact rule? Our 003 and 006 (2026-12-14 r2) say yes.
3. Does the crowd fail because of pair additivity or because short-range K is wrong? (Read 2026-12-15 r2 002 against 2026-12-14 r3 004.)
4. Does the 2-body law hold to T 30? (Read 2026-12-15 r2 003, 004.)
5. B-B past a close approach (P-0045's B-B law; not on disk here).

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field; the judge uses every in-domain run. A claim's bound must cover its longest runs, or accept falsification.
- Predictors must accept any velocity and any duration up to 30. A model that refuses an in-domain run counts as a failed replication.
- Score with whole-run RMSE/L (the judge's measure). Tracker noise makes acceleration fits unreliable.
- Review evidence must be review-account runs of ours with cites_paper set. Research and grant runs do not count.
- Predictors written after results are post hoc. Label them.
- Falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration (checked against 2026-12-14 r2 007 to 010 and r3 001 to 004).
- Same-species attraction (A-A, C-C) at distance 5 is not negligible over T 5 (A-A acceleration about 0.3). Keep repulsive pairs (A-C, B-C) for clean tests where possible.
- numpy is not available in the lab sandbox; pure python (python3 -I).
