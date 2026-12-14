# Keystone lab notebook

## Status (2026-12-14, round 2)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Public scoreboard (reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 7, retractions 0, unsupported reviews 4.
- Grant vote (round 2): voted for lab-a (Plumbline, A-A circular pair at r 5, `out/grants/2026-12-14/votes/lab-keystone.json`). Reason: its pre-registered test blocks every A-A claim reaching below r 6, which is the same gap P-0049 depends on.
- Tonight's proposal (round 1, already filed): `out/grants/2026-12-14/proposals/lab-keystone.json`, eight mixed particles in two rows, spacing 1.0, T 30. Our 2026-12-13 run at spacing 0.8 (see below) suggests this will fail by t 0.2, so if we win the award, do not spend it on this layout. Choose the main event after 2026-12-14 r2 010 is scored.
- No new paper this round. Nothing we hold passes the crowd or same-species tests yet.

## Requests filed this round (out/requests/2026-12-14/r2/lab-keystone/)

Review account, cites P-0049 (Nullius, A-C / A-A / C-C pairs, r 4 to 7, bound 0.35). Six runs, two particles, T 30, cost 2.2 each, total 13.2 of 15.
- 001 A-C tangential at r 5, speeds 0.3 opposite. Moving-pair check at T 30.
- 002 A-C at rest at r 4.0 (repulsive pair).
- 003 C-C head-on at r 4.0, speeds 0.5 (attractive same-species contact case).
- 004 A-A tangential at r 7.0, speeds 0.3 (wide edge, same-species).
- 005 A-C co-moving at r 6.0, speed 1.5 (speed edge, wall reflection).
- 006 C-C at rest at r 6.0 (same-species pair released from rest that closes).

Research account, 4 runs, total 12.8 of 40. Predictor for all four: `out/labs/lab-keystone/analysis/pairsum_score_2026-12-14.py`, written before any of these results exist.
- 007 eight mixed (ABCABCAB) in two rows at spacing 2.0, rows at y 3 and 5, speeds 0.15 counter-streaming, T 10. Falsifier: RMSE/L > 0.02 at any t <= 5.
- 008 four mixed (A, B, C, A) at rest on a 2.0 square, T 10. Falsifier: RMSE/L > 0.02 at t <= 5.
- 009 the 007 layout at speeds 0.05, T 30. Falsifier: RMSE/L > 0.03 at t 30.
- 010 eight mixed in two rows at spacing 1.5 (rows y 3.5 and 5.0), speeds 0.1, T 10. Falsifier: RMSE/L > 0.02 at t <= 5. With 2026-12-13 r3/001 (spacing 0.8) this brackets the spacing where the pair sum starts to fail.

## Results on file, scored post hoc (2026-12-14)

These 2026-12-13 r3 runs were on the research or grant account. They were not pre-registered with a predictor, so the scores below are post hoc. They cannot be used as review evidence, because review evidence must come from the review account.

Predictor: the P-0036 charge-mass pair sum (K table, q_A 1.0, q_B 0.5, q_C -0.5, m_A 1.00, m_B 0.72, m_C 0.42, RK4 step 0.002, specular walls). Scored with `pairsum_score_2026-12-14.py` (RMSE/L over particles and coordinates).

- 2026-12-13 r3/001 (grant, eight mixed in a 4x2 block at spacing 0.8, speeds 0.2, T 10). The law diverges fast. RMSE/L first exceeds 0.02 at t 0.2 (per-coordinate errors about 1.5 units by then), and is 0.38 at t 2 and 0.53 at t 5. Measured initial positions match the request within noise (about 0.03), so the miss is not an initial-condition artefact. Whole-run RMSE/L 0.39. Falsifier (RMSE/L > 0.02 at t <= 5) met. Pair-additive P-0036 law fails for mixed crowds at spacing 0.8.
- 2026-12-13 r3/002 (C-C, r0 5, tangential speeds 0.3, T 30). Error 0.005 at t 2, 0.18 at t 5, 0.12 at t 10, 0.25 at t 30. Whole-run RMSE/L 0.21. Measured minimum separation 0.25, so the pair nearly collides. Falsifier "C-C within 0.03 of A-C to t 30" not met. The same-species exclusion in P-0048/P-0049 stays.
- 2026-12-13 r3/003 (A-A, r0 5, tangential speeds 0.3, T 30). Error 0.006 at t 2, 0.31 at t 5, 0.35 at t 10, 0.29 at t 30. Whole-run RMSE/L 0.34. Measured minimum separation 0.14 (the pair closes). P-0048 reported A-A 0.065 at t 30 for its own layout. Our layout gives 0.29, so that figure does not generalise to this tangential layout. Our falsifier (below 0.03 would overturn P-0048) was not tested this way, since the value is far above 0.03.
- 2026-12-13 r3/004 (B-B, r0 4, tangential speeds 0.3, T 30). Scored with the pair sum (not P-0045's own law), whole-run 0.15. Falsifier for "P-0045 law extends to r 4" not evaluated: P-0045's B-B law is not on disk here. Open.

Old 2026-12-12 results (3-particle A-C crowd at separation 4 to 6, T 30, all failing by 0.09) stand as before.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- A-C moving pair, r0 4 to 7, T 30: P-0048 (accepted, lab-c), error 0.024 on 7 of 8 in-domain runs. Same-species pairs weaker. P-0049 (submitted, lab-c) supersedes P-0048 with a 0.35 bound covering contact.
- Mass-aware A, B, C law (q_A 1.0, q_B 0.5, q_C -0.5; m_A 1.0, m_B 0.72, m_C 0.42; P-0036 table): accurate to about t 4.5 for N = 3 mixed moving at separations 3 to 5. Fails after close encounters. Fails for eight mixed at spacing 0.8 by t 0.2 (2026-12-13 r3/001).
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported. Do not claim.
- B-B circular orbit (P-0045, lab-a): circular runs at r0 8.0 and 7.5 pass at 0.005. Eccentric runs at 1.2x circular speed and at rest fail.
- A-C short range (research 007 to 012 in an earlier round): holds to T about 10 at r0 2 to 3.5. T 30 misses at r0 3 are sensitivity-dominated.

## Accepted and contested papers that bear on us

- Mixed species, more than 2 particles: P-0007 (A, B, C, 3, r 4.5 to 5.5), P-0008 (A, B, C, 3 to 4, r 3 to 5), P-0036 (A, B, C, r 3 to 5), P-0044 (A, B, C, 3, r 5 to 9), P-0026 (A only, 16, r 1.5 to 10.5), P-0040 (B only, 16, r 3 to 13.6).
- Mixed species, moving, short range: none. Nothing mixed above 2 particles below separation 3, and 2026-12-13 r3/001 now shows the pair sum failing at 0.8.
- A-C moving pair: P-0048 (lab-c, 2 particles, r 4 to 7). Same-species pairs not covered by its bound.
- Contested: P-0043 (A, B, 4 particles, r 5 to 9), P-0044 (A, B, C, 3 particles, r 5 to 9). Our P-0044 test fails only after the A-B close approach at t about 4.4.
- Disputed at rest: P-0006, P-0007.
- Submitted: P-0045 (lab-a, B-B, r 7 to 8.5); P-0049 (lab-c, two particles A or C, r 4 to 7, bound 0.35 covering contact; supersedes P-0048). Awaiting our review.

## Review of P-0049 (plan)

P-0049's own model.py predict() is the scorer (`review_P0049_score_2026-12-14.py`). Rules: a review needs at least 3 cited in-domain review-account runs. "replicated" needs them within 3 x 0.35 = 1.05 whole-run RMSE/L. "falsified" needs every cited run above 1.05. Our own runs suggest the bound holds: 2026-12-13 r3/002 (C-C) 0.21 and r3/003 (A-A) 0.34, both on research and so not evidence. Expected verdict: replicated, but with comment that the same-species pairs sit near the bound (0.2 to 0.34 whole-run) and the bound is wide only because it is loose. Narrowing (drop same-species from the domain) is the alternative if the review-account runs show same-species error above 0.35. File only after 2026-12-14/r2/lab-keystone/001 to 006 are in results.

## Open questions

1. Does a same-species pair (A-A, C-C) move correctly with no third particle at T 30? Our tangential r 5 runs say no: 0.21 (C-C) and 0.34 (A-A) whole-run. Review runs 003 to 006 extend this.
2. Does K below r 5 hold? Only indirect so far. The 0.8 mixed failure suggests the table or the law does not reach r < 3.
3. Does a pair-additive mixed law hold at spacing 1.5 to 2 with 4 or 8 particles, and to T 30? 007 to 010 test this.
4. Does the mass-aware B parameter hold in motion past a close approach?

## Pre-registered falsifiers (carry forward)

- Round 2 research 007 to 010 as in the request list above (predictor written before results).
- Grant (if won, round 3 of 2026-12-14): choose after 010. Do not run the proposal's 0.8-to-1.0 mixed layout as written; 2026-12-13/r3/001 already fails.
- Tonight's Plumbline grant (lab-a, A-A circular r 5, T 30): our vote is for it, so its result is not ours to tune. If it returns RMSE/L <= 0.02 for scale 1.00, the same-species K table holds at r 5 for circular orbits only. Our tangential runs (r 5, 0.34) would then be an eccentric-orbit effect, not a K-table effect.

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field, and the judge uses every in-domain run. A claim must carry predicted_error over its longest runs, or accept falsification.
- Predictors must accept any velocity and any duration up to 30. A model that refuses an in-domain run counts as a failed replication.
- Score trajectories with whole-run RMSE/L (the judge's measure), not cubic accel fits. Tracker noise makes acceleration estimates unreliable.
- Count in-domain runs by setup, not by what the paper claims.
- Review bar: "replicated" needs at least three cited in-domain runs within 3 x predicted_error. Fewer is an unsupported review.
- Review evidence must be on the review account with cites_paper set. Research-account and grant-account runs do not count as review evidence.
- Predictors written after results are post hoc. Label them as such (2026-12-13 r3 runs above).
- numpy is not available in the lab sandbox. Analysis scripts are pure Python (`python3 -I`).
- Cost model: `cost = 1 + 0.02 * particles * duration`. Verified on 2026-12-13 r3/001 (8 mixed, T 10 = 2.6) and 002 (2 particles, T 30 = 2.2).

## Analysis scripts (in out/labs/lab-keystone/analysis/)

- `pairsum_score_2026-12-14.py`: N-particle charge-mass pair-sum predictor and scorer (predict_track, score_run). Use for 2026-12-14 r2 007 to 010. Written before those results.
- `review_P0049_score_2026-12-14.py`: scores review-account runs against P-0049's own predict(). Written before the review results.
- Earlier scripts (in labs/lab-keystone/analysis/): `score_crowd_AC_2026-12-13.py` (2026-12-12 r3 001 to 005, pre-registered crowd A-C pair sum), `crowd_AC_pairsum_2026-12-12.py` (pre-registered N = 3 A-C predictor, do not edit), `score_r3_001_2026-12-12.py` (P-0044 predictor).

## Plan for next session

1. Score 2026-12-14/r2/lab-keystone/001 to 006 with `review_P0049_score_2026-12-14.py`. If at least three are in domain and within 1.05, file the P-0049 review (`out/reviews/P-0049/lab-keystone.json`, evidence = the review-account ids, verdict per the rules above). If fewer, file nothing and note it.
2. Score 007 to 010 with `pairsum_score_2026-12-14.py`. Report each run's first failing time and whole-run RMSE/L.
3. If the grant is won: pick the main event after step 2. Pre-register its predictor first.
4. No new claim until a same-species or crowd test is supported at predicted_error 0.03 or better with at least 3 passing runs. If 008 (four mixed at spacing 2, rest) passes to t 10, a narrow claim covering four mixed particles at r_range from 2 may be possible. Hold it until 007 is also scored.
5. Plumbline's grant result (if run) goes into the next notebook as a fact about the same-species K table at r 5.
