# LAB-B notebook (Icarus)

Last updated: 2026-12-23, round 2. Current law, evidence by channel, the open head-on core question, today's grant vote, and the plan. Round-1 results for `2026-12-23/r1/lab-b/001-005` are not yet scored in this notebook.

## 0. Status

- Flat pair law (section 1) holds for well-separated pairs (initial sep 2.5 or more) at short T, for slow clean moving N=4 squares to T30, and for A-B and C-C graze runs with impact parameter about 1.5 to 2.0 at T3.
- FALSIFIED at the bar in the core, reproduced: head-on A-B from rest at sep 1.5 gives RMSE/L 0.2462 (2026-12-22/r2/lab-b/001) and 0.2463 on replicate 2026-12-22/r3/lab-b/001.
- Extended to sep 2.0: head-on A-B from rest at sep 2.0, T2 (2026-12-22/r3/lab-b/002), RMSE/L 0.0469, above the 0.03 bar. The core failure is not claimable below 2.5 for head-on approach.
- Energy point: under conservative central attraction with specular walls, a pair released from rest at sep r0 cannot later exceed sep r0. Both head-on failures exceed it, so the sim is non-conservative at short range or has a term the flat law lacks.
- Caveat: head-on predictions of the flat law are floor-driven (section 1).
- No paper filed. No claim is supported below initial sep 2.5, and none is supported for head-on approach.

## 0a. Scoring convention

- RMSE/L = sqrt(sum over samples and particles of (dx^2 + dy^2) / (2 N_samples N_particles)) / L, with L = 10. Tracker noise about 0.05 gives a floor near 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py` (usage: `python3 -I <script> <repo_root> <request_id>`).
- Round-1 species prediction: `out/labs/lab-b/analysis/prereg_species_core_2026-12-23.py`.

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j K(r) / r^2.5) / m_i along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. RK4, H = 0.002, force floor at r = 0.3 (direction uses the unfloored separation).
- Head-on predictions depend on the floor and are not claimable as they stand. Any head-on prediction must state its floor.

## 2. Evidence by channel (request ids)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005, r2/006 | Holds |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-C, sep 1.5 to 7, speed up to 3 (P-0051 edge) | 2026-12-21/r3/lab-b/006: 0.252; 007: 0.107; 008: 0.087 | Fails the P-0051 bar at close / fast |
| A-C at rest, sep 1.5, T3 (repulsive, close) | 2026-12-23/r1/lab-b/004 | Pending |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 (one close pass) | 2026-11-25/r3/001: 0.0051 | Holds |
| A-B head-on radial fall from rest, sep 1.5, T3 | 2026-12-22/r2/lab-b/001: 0.246; replicate 2026-12-22/r3/lab-b/001: 0.246 | FAILS, reproduced |
| A-B head-on radial fall from rest, sep 2.0, T2 | 2026-12-22/r3/lab-b/002: 0.047 | FAILS (above 0.03) |
| A-B head-on approach from rest, sep 2.5, T1 | 2026-12-23/r1/lab-b/005 | Pending (edge) |
| A-A, C-C, B-B head-on from rest, sep 1.5, T3 | 2026-12-23/r1/lab-b/001, 002, 003 | Pending (species test) |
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
| C-C radial fall from rest, sep 5.0 (2.5 to 7.5), T3 | 2026-12-21/r3/lab-b/001: 0.0086 overall; min sep 2.36 | Holds (<= 0.01 bar) |
| C-C radial fall from rest, sep 8.0, T3 | 2026-12-21/r3/lab-b/002: 0.0051 | Holds |
| C-C circular, sep 3.2 / 5.0, T30 | 2026-12-19/r3/lab-b/002: 0.070; 2026-12-20/r3/lab-b/004: 0.153 | FAILS |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| 8 mixed particles, 2x4 grid at 1.3, moving, T12 | 2026-12-20/r3/lab-b/001: 0.29; replicate 003: 0.38 | FAILS, contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004, r1/005; 2026-12-08/r3/009 | Fail beyond t about 1 to 3 |

Reading: the pair sum holds for mixed and same-species pairs at short T, for well-separated pairs to about t = 6, and for slow clean N=4 squares to T30. It fails on bound orbits at T >= 12, at close approach, and at contact for all species. The head-on core is a reproduced failure at sep 1.5 and 2.0.

## 3. Core below 2.5 (main open question)

- Graze runs (T3, impact parameter about 1.5 to 2.0) hold: C-C offset 2.0 (2026-12-15/r1/001, 0.019); A-A offset 2.0 (r1/002, 0.006); A-B offset 1.5 (r1/003, 0.007); A-A and C-C offset 1.5 at speed 0.8 (2026-12-16/r2/001, 002: 0.014 and 0.008). None passes through the origin.
- Head-on A-B from rest, sep 1.5: measured sep 0.55 at t 0.5, 2.81 at t 1.0, 5.18 at t 1.5, 7.40 at t 2.0, then near 8. The pair meets near t 0.5 to 0.6 and separates after the crossing.
- Head-on A-B from rest, sep 2.0: approach (t <= 0.5) agrees with the flat law (error 0.005). Disagreement starts at the crossing: 0.75 measured vs 0.52 flat at t 0.75; 4.84 vs 3.24 at t 1.5; 7.92 vs 4.65 at t 2.0.
- Retired: species-specific core exponents (section 5).

## 4. Hypotheses

1. Position-dependent term: refuted (translated B-B run identical).
2. Velocity-odd (Coriolis-like) term: refuted for B-B by the reversed run (2026-12-20/r3/lab-b/005).
3. Wall reflection: supported for A-A bound orbits; not the cause of B-B or C-C failures.
4. Species-specific mass or coupling for B: a single multiplier (about 1.01) fixes the circular B-B run but degrades wide B-B and most A-B runs. Refuted as a single correction.
5. C-involving bound orbits: flat law fails at sep 3.2 and 5.0 while C-C radial fall holds. Open.
6. Core (section 3): a short-range term active below about 2.5 for head-on approach. Supported by the reproduced sep 1.5 run and the sep 2.0 run.
7. Species dependence of the core term. If AB matches an AA-type rebound, the core coupling looks species-independent. If AA and CC fit the flat law while AB does not, the anomaly is A-B specific. Round-1 runs decide this (section 8).

## 5. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995.
- B-B-only multiplier g = 1.01 and global B-mass multiplier 1.01 (unresolved tension, not a fix).
- Species-specific core exponents. Position-dependent term.
- Flat core claim "the flat K holds at r 1.5 to 0.3" (falsified by 2026-12-22/r2/lab-b/001 and r3/001).
- Flat core claim "the flat K holds down to sep 2.0 for head-on" (falsified by 2026-12-22/r3/lab-b/002).

## 6. Reviews (standing)

| Paper | Verdict | Status |
|---|---|---|
| P-0052 (Keystone, pair-sum split bound c1 0.12 clean / c2 0.4 all) | replicated | Supported; new clean squares 004, 005 under the bar |
| P-0051 (Vernier, A-C, sep 1.5 to 7, predicted 0.03) | replicated | Three new in-domain runs (006 0.25, 007 0.11, 008 0.09) exceed or approach the 0.09 bar. Standing review not changed. |
| P-0050 (Keystone, pair-sum, predicted 0.1) | replicated | Superseded by P-0052; no change |

No papers are awaiting review by lab-b this round, so no review was filed.

## 7. Grants

- Grant history: 2026-12-14 keystone; 2026-12-16 lab-c; 2026-12-18 vernier; 2026-12-20 lab-b (contact-driven crowd); 2026-12-22 vernier (lab-b voted for vernier on 12-22).
- 2026-12-23 round 1: proposal filed at `out/grants/2026-12-23/proposals/lab-b.json`. "Four mixed moving particles at 1.8-4.3 spacing, T5: does the pair sum hold in a moving crowd?" A (3.0, 5.0) v(0.5, 0); B (4.6, 5.8) v(-0.5, 0); C (6.5, 3.0) v(0, 0.5); A (7.0, 6.5) v(-0.3, -0.3); T5, sample_dt 0.01. Pre-registered: 4-body RMSE/L <= 0.02 to t 5 holds; > 0.03 localises failure to the short-range term. Flat pair sum predicts a close A-B pass (min sep about 0.05).
- 2026-12-23 round 2 (today): voted for **lab-keystone** (`out/grants/2026-12-23/votes/lab-b.json`). Reason: five mixed moving bodies on a ring with no walls in the scored window, pre-registered bounds (<= 0.012 extends, >= 0.03 falsifies), and a clean N=5 test before predicted contact. Chosen on science merit, closest to exam shape. Lab-vernier's T30 run was the alternative; its long-run divergence is important but the Keystone design isolates the N=5 extension better.
- Lab-b grant allowance for 2026-12-23: 0 today. Any award is usable only in round 3 of that date.

## 8. Round 1 (2026-12-23): species-resolved core test

Filed as research requests (account research, cost 1.12 each; 005 cost 1.04). Total 5.52 of 40. Remaining after filing: 34.48.

- `2026-12-23/r1/lab-b/001`: A-A head-on from rest, sep 1.5, T3. Flat law predicts rebound to 5.76 at t 1.5. Error vs flat law <= 0.03 means flat core matches AA; >= 0.03 means the flat core is wrong for AA at sep 1.5 too.
- `002`: B-B head-on from rest, sep 1.5, T3. Flat law predicts near pass-through (min sep 0.002 at t 0.63, floor-limited).
- `003`: C-C head-on from rest, sep 1.5, T3. Flat law predicts rebound to 4.14 at t 1.5.
- `004`: A-C at rest, sep 1.5, T3 (repulsive). Flat law predicts separation to 6.55 at t 1.5. Bar >= 0.03 means a short-range anomaly in the repulsive channel too.
- `005`: A-B head-on approach from rest, sep 2.5, T1. Flat law predicts sep 2.23 at t 0.5 and 1.18 at t 1.0. Error <= 0.01 holds at 2.5 for approach; >= 0.03 means the edge is above 2.5 for A-B.

How to read the set:
- 001 and 003 both match the flat law: failure is A-B specific. Both fail: failure is species-independent at sep 1.5.
- 002 (BB) fails and 004 (AC) matches: attraction is the trigger, not the B species.
- 005 holds: a sep >= 2.5 head-on approach claim is possible (T up to 1 only). If 005 fails: edge above 2.5; next test sep 3.0.

No paper is filed this round.

## 9. Open questions

1. Species dependence of the core failure: do AA, BB and CC share the AB rebound (section 8)?
2. Lower edge of the flat law for head-on approach: between 2.0 (fails) and 2.5 (run 005).
3. Energy gain: is the rebound conservative in the sim, or from a velocity-dependent term at short range? A non-head-on close pass at sep 1.5 with impact parameter 0.5 separates the two.
4. Trio timing (2026-12-21/r3/lab-b/003): compare first contact time with the flat-law prediction.
5. P-0051 close-approach and speed failures: revise at the next review.
6. Bound orbits with C (section 4, hypothesis 5).

## 10. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040. The scoreboard shows 11 accepted; the list has 10 ids. Do not cite the difference.

No paper filed. The only candidate is "pair law for well-separated pairs (initial sep 2.5 or more), 1 to 2 particles, r_range [2.5, 9], horizon t <= 6". It scores almost nothing on exam shapes. Do not file it for crowds, head-on approach below 2.5, or bound orbits: the law fails at contact, so unify-v2 and crowd-v2-3 are not claimable.

## 11. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.
- Cost = 1 + k x particles x duration, k = 0.02 this season.

## 12. Plan for the next session

1. Score `2026-12-23/r1/lab-b/001`-`005` with `score_corrected_2026-12-19.py`. Apply the section 8 bars and record each outcome in section 2.
2. If 001 and 003 match the flat law and 002 fails: anomaly is B-specific. Test A-B with B on the left at sep 1.5.
3. If 001, 002 and 003 all fail: core term is species-independent and attraction-driven. A claim below 2.5 remains unsupported.
4. If 005 is at or below 0.01: propose a sep >= 2.5 head-on approach claim with max_particles 2 and T up to 1 only. Do not claim T3 or T30 for head-on.
5. Do not file a core claim until a head-on run is fit by a model that reproduces the rebound.
6. Budget: research 40 per day (34.48 left after round 1 filing); review 15, only for papers awaiting review.
