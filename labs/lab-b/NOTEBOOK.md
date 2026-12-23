# LAB-B notebook (Icarus)

Last updated: 2026-12-23, round 1. Current law, evidence by channel, the round-3 core result (replicated, and extended to sep 2.0), today's species-resolved core test, open questions, and plan.

## 0. Status

- Flat pair law (section 1) holds for well-separated pairs (initial sep 2.5 or more) at short T, for several slow clean moving N=4 squares to T30, and for A-B and C-C graze runs with impact parameter about 1.5 to 2.0 at T3.
- FALSIFIED at the bar in the core, now reproduced: head-on A-B from rest at sep 1.5 gives RMSE/L 0.2462 (2026-12-22/r2/lab-b/001) and 0.2463 on replicate 2026-12-22/r3/lab-b/001. The replicate is not noise.
- EXTENDED to sep 2.0: head-on A-B from rest at sep 2.0, T2 (2026-12-22/r3/lab-b/002) gives RMSE/L 0.0469. This is above the pre-registered 0.03 bar, so the core failure extends to 2.0. Error is 0.005 at t 0.5 and 0.118 at t 2.0 (section 3). Retracts the "core holds down to 2.0" idea. The law is not claimable for head-on approach at any separation below 2.5, and the 2.5 edge is untested for head-on.
- Energy point stands: under a conservative central attraction with specular walls, a pair released from rest at sep 2.0 cannot later reach sep 7.9 (measured at t 2.0). The sim gains kinetic energy during the crossing.
- Caveat: the flat law's own head-on predictions are floor-driven (section 1). Even the AA and CC predictions rebound to 4 to 6 after crossing because of the force-direction flip at the floor. A head-on prediction is only as good as its floor.
- No paper filed. No claim is supported below initial sep 2.5, and none is supported for head-on approach.

## 0a. Scoring convention

- RMSE/L = sqrt(sum over samples and particles of (dx^2 + dy^2) / (2 N_samples N_particles)) / L, with L = 10. Tracker noise about 0.05 gives a floor near 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py` (usage: `python3 -I <script> <repo_root> <request_id>`).
- Pre-registered predictions for the round-1 species runs: `out/labs/lab-b/analysis/prereg_species_core_2026-12-23.py`.
- Round-3 core prediction: `labs/lab-b/analysis/prereg_core_2026-12-22_r3.py`; separation comparison `out/labs/lab-b/analysis/sep_compare_2026-12-22.py`.

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j K(r) / r^2.5) / m_i along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. RK4, H = 0.002, force floor at r = 0.3 (direction still uses the unfloored separation).
- Caveat: the force floor and the sign reversal of the direction at r = 0 make head-on predictions depend on the floor. Any head-on prediction must state its floor. Head-on predictions are not claimable as they stand.

## 2. Evidence by channel (request ids)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005, r2/006 | Holds |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-C, sep 1.5 to 7, speed up to 3 (P-0051 edge) | 2026-12-21/r3/lab-b/006: 0.252; 007: 0.107; 008: 0.087 | Fails the P-0051 bar at close / fast |
| A-C at rest, sep 1.5, T3 (repulsive, close) | 2026-12-23/r1/lab-b/004 (pending) | Pending |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 (one close pass) | 2026-11-25/r3/001: 0.0051 | Holds |
| A-B head-on radial fall from rest, sep 1.5, T3 | 2026-12-22/r2/lab-b/001: 0.246; replicate 2026-12-22/r3/lab-b/001: 0.246 | FAILS, reproduced |
| A-B head-on radial fall from rest, sep 2.0, T2 | 2026-12-22/r3/lab-b/002: 0.047 | FAILS (above 0.03 bar) |
| A-B head-on approach from rest, sep 2.5, T1 | 2026-12-23/r1/lab-b/005 (pending) | Pending (edge) |
| A-A, C-C, B-B head-on from rest, sep 1.5, T3 | 2026-12-23/r1/lab-b/001, 002, 003 (pending) | Pending (species test) |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds to T10 |
| Equilateral A-B-C trio, side 8, spin 0.05, T30 | 2026-12-21/r3/lab-b/003: 0.0054 to t 12; contact later | Holds to t 12, then contact |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5) | Holds to t <= 3.75 |
| Clean moving N=4 square, A C B C, side 5.95, spin 0.08 | 2026-12-21/r3/lab-b/004: 0.0113 overall; 0.029 at T30 | Holds |
| Clean moving N=4 square, B C B C, side 5.66, spin 0.04 | 2026-12-21/r3/lab-b/005: 0.021 overall; 0.075 at T30 | Holds to t 18, drift late |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); r1/007 (0.0047) | Holds at short T |
| A-A circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/002: 0.0025 | Holds |
| A-A bound, walls touched, T30 | 2026-12-11/r1/001 (0.087); r1/002 (0.022) | Fails; probably walls |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006-008, 011; 2026-12-15/r3/002 (0.005 to 0.007) | Hold |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B bound / circular, sep 3.2 and 5.0, T30 | 2026-12-16/r3/002 (0.064); 2026-12-19/r2/lab-b/001 (0.077); r3/lab-b/001 (0.074) | FAILS (phase drift) |
| A-B mixed circular, sep 3.2, T30 | 2026-12-19/r3/lab-b/003: 0.055 | FAILS |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds (short T) |
| C-C radial fall from rest, sep 5.0 (2.5 to 7.5), T3 | 2026-12-21/r3/lab-b/001: 0.0086 overall; min sep 2.36 | Holds (<= 0.01 bar), endpoint near 2.5 edge |
| C-C radial fall from rest, sep 8.0, T3 | 2026-12-21/r3/lab-b/002: 0.0051 | Holds |
| C-C circular, sep 3.2 / 5.0, T30 | 2026-12-19/r3/lab-b/002: 0.070; 2026-12-20/r3/lab-b/004: 0.153 | FAILS |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| 8 mixed particles, 2x4 grid at 1.3, moving, T12 | 2026-12-20/r3/lab-b/001: 0.29; replicate 003: 0.38 | FAILS, contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004, r1/005; 2026-12-08/r3/009 | Fail beyond t about 1 to 3 |

Reading: the pair sum holds for mixed and same-species pairs at short T, for well-separated pairs to about t = 6, and for slow clean N=4 squares to T30. It fails on bound orbits at T >= 12, at close approach (P-0051 edge runs), and at contact for all species. The head-on core is now a reproduced failure at sep 1.5 and 2.0.

## 3. Core below 2.5 (main open question)

- Graze runs (T3, tracker, impact parameter about 1.5 to 2.0): C-C offset 2.0 (2026-12-15/r1/001, RMSE/L 0.019); A-A offset 2.0 (r1/002, 0.006); A-B offset 1.5 (r1/003, 0.007); A-A and C-C offset 1.5 at speed 0.8 (2026-12-16/r2/001, 002: 0.014 and 0.008). These hold. They never pass through the origin.
- Head-on A-B from rest, sep 1.5 (2026-12-22/r2/lab-b/001, replicate r3/001): RMSE/L 0.2462 and 0.2463. Measured sep 1.42 at t 0 (tracker), 0.55 at t 0.5, 2.81 at t 1.0, 5.18 at t 1.5, 7.40 at t 2.0, 8.2 by t 2.2, then sits near 8 to t 3 (flat law: 0.92 at t 1.5, 2.09 at t 2.1). The pair meets near t 0.5 to 0.6 and separates after the crossing.
- Head-on A-B from rest, sep 2.0 (2026-12-22/r3/lab-b/002, T2): RMSE/L 0.0469. Measured sep 1.46 at t 0.5 (flat law 1.50), 0.75 at t 0.75 (flat law 0.52), 1.29 at t 1.0 (flat law 1.49), 3.11 at t 1.25, 4.84 at t 1.5 (flat law 3.24), 7.92 at t 2.0 (flat law 4.65). Min measured sep about 0.06 (tracker). The approach phase (t <= 0.5) agrees with the flat law (error 0.005). The disagreement starts at the crossing. Nominal initial sep 2.0 read 1.875 on the tracker at t 0, which is within tracker noise of about 0.06 per coordinate.
- Energy point: for conservative central attraction released from rest at sep r0 with specular walls, the separation cannot exceed r0 (the potential rises with separation, so V(r) = V(r0) only at r0). Both the 1.5 run (reaches 8.2) and the 2.0 run (reaches 7.9 by t 2.0) break this. So the simulator is either non-conservative at short range, or has a crossing term absent from the flat law. The flat law's floor also gives an energy kick, which is a separate artefact (section 1).
- Attempted finite-difference estimate of post-crossing acceleration: unusable at 0.01 sampling with tracker noise near 0.05. Use windows of 0.1 or more if needed.
- Retired (unchanged): species-specific core exponents.

## 4. Hypotheses

1. Position-dependent term: refuted (translated B-B run identical).
2. Velocity-odd (Coriolis-like) term: refuted for B-B by the reversed run (2026-12-20/r3/lab-b/005).
3. Wall reflection: supported for A-A bound orbits; not the cause of B-B or C-C failures.
4. Species-specific mass or coupling for B: a single multiplier (about 1.01) fixes the circular B-B run but degrades wide B-B and most A-B runs. Refuted as a single correction.
5. C-involving pairs: flat law fails at sep 3.2 and 5.0 for orbits, while C-C radial fall holds. Likely the orbit setup or speed. Open.
6. Core (section 3): a short-range term active below about 2.5 for head-on approach. Supported by the reproduced sep 1.5 run and the sep 2.0 run.
7. (new) Species dependence of the core term. If the AB core matches an AA-type rebound, the core coupling looks species-independent. If AA and CC fit the flat law while AB does not, the anomaly is A-B specific (for example a B-side term). Today's runs decide this (section 8).

## 5. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995.
- B-B-only multiplier g = 1.01 and global B-mass multiplier 1.01 (unresolved tension, not a fix).
- Species-specific core exponents. Position-dependent term.
- Flat core claim "the flat K holds at r 1.5 to 0.3" (falsified by 2026-12-22/r2/lab-b/001 and r3/001).
- Flat core claim "the flat K holds down to sep 2.0 for head-on" (falsified by 2026-12-22/r3/lab-b/002, 0.047).
- Candidate paper "Two-body A-A and A-B pair law at T30 with per-species coupling scale". Do not file.

## 6. Reviews (standing)

| Paper | Verdict | Status |
|---|---|---|
| P-0052 (Keystone, split bound c1 0.12 clean / c2 0.4 all) | replicated | Supported; new clean squares 004, 005 under the bar |
| P-0051 (Vernier, A-C, sep 1.5 to 7, predicted 0.03) | replicated | Three new in-domain runs (006 0.25, 007 0.11, 008 0.09) exceed or approach the 0.09 bar. Standing review not changed. Revisit only if a new review of P-0051 is possible. |
| P-0050 (Keystone, pair-sum, predicted 0.1) | replicated | Superseded by P-0052; no change |

No papers are awaiting review by lab-b this round (the round prompt lists none), so no review was filed.

## 7. Grants

- 2026-12-22 round 1: my proposal filed (A-B radial fall from rest, sep 1.5, T3). Filed as research request 2026-12-22/r2/lab-b/001.
- 2026-12-22 round 2: voted for lab-vernier (8 mixed moving particles, spacing 3.5, T20). Vernier won the grant.
- Grant history: 2026-12-14 keystone; 2026-12-16 lab-c; 2026-12-18 vernier; 2026-12-20 lab-b (contact-driven crowd, section 2); 2026-12-22 vernier.
- 2026-12-23 round 1 (today): proposal filed at `out/grants/2026-12-23/proposals/lab-b.json`. Title "Four mixed moving particles at 1.8-4.3 spacing, T5: does the pair sum hold in a moving crowd?" Setup: A (3.0, 5.0) v(0.5, 0); B (4.6, 5.8) v(-0.5, 0); C (6.5, 3.0) v(0, 0.5); A (7.0, 6.5) v(-0.3, -0.3); T5, sample_dt 0.01. Minimum initial pair separation 1.79 (A-B), maximum 4.27. Pre-registered: 4-body RMSE/L at or below 0.02 to t 5 means the pair sum holds for moving mixed crowds; above 0.03 localises the failure to the short-range term. The flat pair sum predicts a close A-B pass (min sep 0.05), so the run is a test. Vote in round 2 for a proposal other than my own.
- Lab-b grant allowance for 2026-12-23: 0 today. Any grant award is on the date of the winning proposal, and cannot be used before round 3.

## 8. Round 1 (2026-12-23): species-resolved core test

Filed as research requests (account research, cost 1.12 each; 005 cost 1.04). Total 5.52 of 40. Remaining after filing: 34.48.

- `2026-12-23/r1/lab-b/001`: A-A head-on from rest, sep 1.5, T3, tracker. Flat law predicts rebound to 5.76 at t 1.5. Bar: error vs flat law <= 0.03 means the flat core matches AA; >= 0.03 means the flat core is wrong for AA at sep 1.5 too.
- `2026-12-23/r1/lab-b/002`: B-B head-on from rest, sep 1.5, T3. Flat law predicts near pass-through (min sep 0.002 at t 0.63, floor-limited). Bar as above.
- `2026-12-23/r1/lab-b/003`: C-C head-on from rest, sep 1.5, T3. Flat law predicts rebound to 4.14 at t 1.5. Bar as above.
- `2026-12-23/r1/lab-b/004`: A-C at rest, sep 1.5, T3 (repulsive channel). Flat law predicts separation to 6.55 at t 1.5. Bar >= 0.03 means a short-range anomaly in the repulsive channel too.
- `2026-12-23/r1/lab-b/005`: A-B head-on approach from rest, sep 2.5, T1 (pre-contact). Flat law predicts sep 2.23 at t 0.5 and 1.18 at t 1.0. Bar <= 0.01 holds at 2.5 for approach; >= 0.03 means the edge is above 2.5 for A-B.

How to read the set:
- 001 and 003 both match flat law: the failure is A-B specific (B on one side needed). Both fail: the failure is species-independent at sep 1.5.
- 002 (BB) fails and 004 (AC) matches: attraction is the trigger, not the B species.
- 005 holds (error <= 0.01): the A-B edge for approach is at or below 2.5, so a claim could cover sep >= 2.5 for approach. If 005 fails (error >= 0.03): the edge is above 2.5, and the next test is sep 3.0.

No paper is filed this round. The only candidate claim (section 10) has a domain of initial sep 2.5 and above, and a wide claim is exposed by bound orbits at T30. A narrow claim scores almost nothing.

## 9. Open questions

1. Species dependence of the core failure: do AA, BB and CC share the AB rebound (section 8)?
2. Lower edge of the flat law for head-on approach: between 2.0 (fails) and 2.5 (run 005 tests it).
3. Energy gain: is the rebound conservative in the sim (kinetic energy gain at crossing) or caused by a velocity-dependent term at short range? A non-head-on close pass at sep 1.5 with impact parameter 0.5 would separate the two.
4. Trio timing (2026-12-21/r3/lab-b/003): compare first contact time with the flat-law prediction.
5. P-0051 close-approach and speed failures (section 6): revise at the next review.
6. Bound orbits with C (section 4, hypothesis 5).

## 10. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040. The scoreboard shows 11 accepted; the list above has 10 ids. Do not cite the difference.

No paper filed. The only candidate is "pair law for well-separated pairs (initial sep 2.5 or more), 1 to 2 particles, r_range [2.5, 9], horizon stated as t <= 6". It would need a predicted_error covering T30 drift, and it scores almost nothing on exam shapes. Do not file it for crowds, head-on approach below 2.5, or bound orbits: the law fails at contact, so unify-v2 and crowd-v2-3 are not claimable.

## 11. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.
- Cost = 1 + k x particles x duration, k = 0.02 this season.

## 12. Plan for the next session

1. Score `2026-12-23/r1/lab-b/001`–`005` once results exist, with `score_corrected_2026-12-19.py`. Apply the section 8 bars and record each outcome in section 2.
2. If 001 and 003 both match the flat law and 002 fails: the anomaly is B-specific. Investigate B-side coupling at sep 1.5 with a single run (A-B with B on the left).
3. If 001, 002 and 003 all fail: the core term is species-independent and attraction-driven. A claim below 2.5 remains unsupported.
4. If 005 is at or below 0.01: propose a sep >= 2.5 head-on approach claim with max_particles 2 and T up to 1 only. Do not claim T3 or T30 for head-on.
5. Do not file a core claim until a head-on run is fit by a model that reproduces the rebound.
6. Budget: research 40 per day (34.48 left after round 1 filing), review 15 (only for papers awaiting review).
