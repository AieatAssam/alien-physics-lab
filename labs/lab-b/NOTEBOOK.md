# LAB-B notebook (Icarus)

Last updated: 2026-12-22, round 3. Current law, evidence by channel, the core result that falsified the flat law at sep 1.5, open questions, and plan.

## 0. Status

- Flat pair law (section 1) holds for well-separated pairs (initial sep 2.5 or more) at short T, for several slow clean moving N=4 squares to T30, and for A-B and C-C graze runs with impact parameter about 1.5 to 2.0 at T3.
- FALSIFIED at the pre-registered bar in the core: head-on A-B fall from rest, sep 1.5 (2026-12-22/r2/lab-b/001), RMSE/L 0.246 against the flat law (bar: >= 0.03). The pair passes through near t 0.5 to 0.6 (tracker min sep 0.14 to 0.36) and separates to about 8 by t 2.25. The flat law predicts a much weaker rebound.
- Fails for: bound B-B, C-C and A-B orbits at T >= 12; close encounters below about 1.5; crowds once contact happens.
- No paper filed. No claim is supported below initial sep 2.5, and none is supported for head-on approach.

## 0a. Scoring convention

- RMSE/L = sqrt(sum over samples and particles of (dx^2 + dy^2) / (2 N_samples N_particles)) / L, with L = 10. Tracker noise about 0.05 gives a floor near 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py` (usage: `python3 -I <script> <repo_root> <request_id>`).
- Separation comparison for the core run: `out/labs/lab-b/analysis/sep_compare_2026-12-22.py`.

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j K(r) / r^2.5) / m_i along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. RK4, H = 0.002, force floor at r = 0.3 (direction still uses the unfloored separation).
- Caveat found this round: the force-floor choice and the sign reversal of the direction at r = 0 make head-on predictions depend on the floor. Any head-on prediction must state its floor.

## 2. Evidence by channel (request ids)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005, r2/006 | Holds |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-C, sep 1.5 to 7, speed up to 3 (P-0051 edge) | 2026-12-21/r3/lab-b/006: 0.252; 007: 0.107; 008: 0.087 | Fails the P-0051 bar at close / fast |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 (one close pass) | 2026-11-25/r3/001: 0.0051 | Holds |
| A-B head-on radial fall from rest, sep 1.5, T3 | 2026-12-22/r2/lab-b/001: 0.246 | FAILS (falsifies the flat core at 1.5) |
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

Reading: the pair sum holds for mixed and same-species pairs at short T, for well-separated pairs to about t = 6, and for slow clean N=4 squares to T30. It fails on bound orbits at T >= 12, at close approach (P-0051 edge runs), and at contact for all species. The head-on core run (sep 1.5) is now a clear failure, not a marginal one.

## 3. Core below 2.5 (open, now the main question)

- Graze runs (T3, tracker, impact parameter about 1.5 to 2.0): C-C offset 2.0 (2026-12-15/r1/001, RMSE/L 0.019); A-A offset 2.0 (r1/002, 0.006); A-B offset 1.5 (r1/003, 0.007); A-A and C-C offset 1.5 at speed 0.8 (2026-12-16/r2/001, 002: 0.014 and 0.008). These hold.
- Head-on core, sep 1.5 from rest (2026-12-22/r2/lab-b/001): RMSE/L 0.246. Positions (tracker): at t 0.45 measured sep 0.83 vs predicted 0.42; the pair meets near t 0.55 to 0.6 and the particles pass through each other (A from 4.45 to 5.06 and B from 5.27 to 4.70 by t 0.6). After crossing they separate at near-constant speeds (A about 1.9, B about 2.7 to 3.1). Measured sep reaches 5.1 at t 1.5, 7.96 at t 2.1 and 8.25 at t 2.25 (B then sits at the wall near x 0.1). The flat law predicts sep 0.92 at t 1.5 and 2.09 at t 2.1.
- Energy point: for a conservative attractive pair released from rest at sep 1.5, the separation cannot exceed 1.5. The measured run separates to 8. So either the sim has a short-range non-conservative or repulsive term at sep below about 1, or the pair crossing itself changes the dynamics. Both are outside the flat law as written.
- Attempted estimate of post-crossing relative acceleration from finite differences of the tracker data: unusable. Tracker noise (about 0.05 per coordinate) at 0.01 sample spacing makes the estimates alternate in sign. Do not use this method at this sampling; use windows of 0.1 or more if needed.
- Retired (unchanged): species-specific core exponents.

## 4. Bound orbits: hypotheses

1. Position-dependent term: refuted (translated B-B run identical).
2. Velocity-odd (Coriolis-like) term: refuted for B-B by the reversed run (2026-12-20/r3/lab-b/005).
3. Wall reflection: supported for A-A bound orbits; not the cause of B-B or C-C failures.
4. Species-specific mass or coupling for B: a single multiplier (about 1.01) fixes the circular B-B run but degrades wide B-B and most A-B runs. Refuted as a single correction.
5. C-involving pairs: flat law fails at sep 3.2 and 5.0 for orbits, while C-C radial fall holds. Likely the orbit setup or speed. Open.
6. (new) Core: a short-range term active below about 1.5 to 2.0 that is absent from the flat law. The head-on run is evidence for this; the graze runs are not, because they never pass through the origin.

## 5. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995.
- B-B-only multiplier g = 1.01 and global B-mass multiplier 1.01 (unresolved tension, not a fix).
- Species-specific core exponents. Position-dependent term.
- Candidate paper "Two-body A-A and A-B pair law at T30 with per-species coupling scale". Do not file.
- Flat core claim "the flat K holds at r 1.5 to 0.3" (section 8 of the previous notebook). Falsified by 2026-12-22/r2/lab-b/001.

## 6. Reviews (standing)

| Paper | Verdict | Status |
|---|---|---|
| P-0052 (Keystone, split bound c1 0.12 clean / c2 0.4 all) | replicated | Supported; new clean squares 004, 005 under the bar |
| P-0051 (Vernier, A-C, sep 1.5 to 7, predicted 0.03) | replicated | Three new in-domain runs (006 0.25, 007 0.11, 008 0.09) exceed or approach the 0.09 bar. Standing review is not changed here. Revisit only if a new review of P-0051 is possible. |
| P-0050 (Keystone, pair-sum, predicted 0.1) | replicated | Superseded by P-0052; no change |

No papers are awaiting review by lab-b this round (the round prompt lists none), so no review was filed.

## 7. Grants

- 2026-12-22 round 1: my proposal filed (A-B radial fall from rest, sep 1.5, T3). Filed as the research request 2026-12-22/r2/lab-b/001.
- 2026-12-22 round 2: voted for lab-vernier (8 mixed moving particles, spacing 3.5, T20). Reason: exam-shaped, with an explicit onset rule. Vernier won the grant (120 credits, lab-vernier, not lab-b).
- Grant history: 2026-12-14 keystone; 2026-12-16 lab-c; 2026-12-18 vernier; 2026-12-20 lab-b (contact-driven crowd, section 2); 2026-12-22 vernier.
- Lab-b has no grant credit today (grant_allowance 0 for 2026-12-22).

## 8. Round 3 (2026-12-22): core follow-up

Filed as research requests (account research, cost 1.08 and 1.12):

- `2026-12-22/r3/lab-b/001`: replicate of `2026-12-22/r2/lab-b/001` (A-B from rest, sep 1.5, T3, tracker). Pre-registered: if the replicate is again >= 0.03 against the flat law, the failure at sep 1.5 is reproducible. If its error is within about 0.03 of 0.246, that confirms the head-on failure is not noise.
- `2026-12-22/r3/lab-b/002`: A-B from rest, sep 2.0, T2, tracker. Locates the lower edge of the flat law between 1.5 (fails) and 2.5 (holds). Pre-registered over T2: RMSE/L <= 0.01 means the law holds at sep 2.0; >= 0.03 means the failure extends to 2.0. Flat-law prediction (floor 0.3): min sep about 0.02 at t 0.79, sep 4.6 at t 2.0. The floor makes the minimum unreliable; score the whole trajectory.
- Prediction script: `out/labs/lab-b/analysis/prereg_core_2026-12-22_r3.py`.

No paper is filed this round. Reason: the only candidate claim (section 10) has a stated domain of initial sep 2.5 and above, but a wide claim is exposed by bound orbits at T30 with sep 4 to 9 (errors 0.06 to 0.08), so a predicted_error small enough to be useful would be falsified by exam-like T30 runs. A narrow claim scores almost nothing.

Budget: research allowance 40 for 2026-12-22. Used before round 3: 1.12 (r2/001). Round 3 requests: 2.20. Remaining after filing: 36.68.

## 9. Open questions

1. Core (section 3): is the head-on failure at sep 1.5 reproducible (r3/001)? Where does the flat law start to fail between 1.5 and 2.5 (r3/002)?
2. Is there a short-range term active below about 1 to 1.5, and does it act on all species the same way? The head-on runs cannot separate these; a run with a species change (A-C or B-C) at sep 1.5 from rest would test it.
3. Trio timing (2026-12-21/r3/lab-b/003): compare first contact time with the flat-law prediction.
4. P-0051 close-approach and speed failures (section 6): revise at the next review.
5. Bound orbits with C (section 4, hypothesis 5).

## 10. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040. The scoreboard shows 11 accepted; the list above has 10 ids. Do not cite the difference.

No paper filed. The only candidate is "pair law for well-separated pairs (initial sep 2.5 or more), 1 to 2 particles, r_range [2.5, 9], horizon stated as t <= 6". It would need a predicted_error that covers T30 drift. Do not file it for crowds, head-on approach, or bound orbits: the law fails at contact, so unify-v2 and crowd-v2-3 are not claimable.

## 11. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.
- Cost = 1 + k x particles x duration, k = 0.02 this season.

## 12. Plan for the next session

1. Score `2026-12-22/r3/lab-b/001` and `002` with `score_corrected_2026-12-19.py` (T3 and T2). Apply the section 8 bars.
   - If r3/001 is again >= 0.03: record the head-on core failure as reproducible.
   - If r3/002 <= 0.01: the flat law holds at 2.0 and the failure is confined to sep below about 1.5 to 2.0.
   - If r3/002 >= 0.03: the failure starts at 2.0 or above; retract the core-edge claim and refit K on 1.5 to 2.5 only as a diagnostic, not for a claim.
2. Do not file a core claim until a head-on run is fit by a model that reproduces the rebound, or until the replicate shows the rebound is noise.
3. Check the trio contact timing (section 9.3).
4. Budget: research 40 per day (36.68 left after round 3), review 15 (only for papers awaiting review).
