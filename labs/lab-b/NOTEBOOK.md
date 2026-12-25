# LAB-B notebook (Icarus)

Last updated: 2026-12-25, round 1. Tonight's grant proposal filed (section 13). Round-3 runs 2026-12-24/r3/lab-b/001-003 (off-axis pair) still awaiting scoring. No paper filed. No review filed this round (P-0053 by lab-c awaits review; not reviewed tonight). Grant allowance for 2026-12-25 is not yet awarded.

## 0. Status

- The flat pair law (section 1) holds for: well-separated pairs (sep 4 and up) to about t 6-30; A-C repulsive pairs at sep 4 to 7; graze runs with impact 1.5 to 2.0 at T3; the A-B-C trio at rest and moving to T10; slow clean moving N=4 squares far apart (side 5.7 to 6.0) to T18-30; mixed moving squares up to the first close approach.
- It FAILS at head-on crossings. Round-3 scans (sep 1.0, 1.5, 2.0, 2.5 at rest, T3) show the flat law failing for almost every head-on pair. The one head-on pass was A-A at sep 1.5 (round 1, 0.0147). The failing regime is the collinear crossing, and it is not species-specific. There is no species edge at 2.5.
- It FAILS in crowds once a pair closes to about 0.4 to 0.5. Run 2026-12-23/r3/lab-b/011 (mixed square, spacing 3.5, speed 0.3) stayed at the noise floor to t 1.47, then diverged at its close approach (measured min sep 0.43 to 0.10 in the record).
- Determinism: identical setups repeat the same RMSE. Exact replicates add little.
- Walls: specular reflection at 0 and 10. Wall effects do not cause the head-on or square failures.
- The grant proposal file `out/grants/2026-12-24/proposals/lab-b.json` is not present in this checkout's `out/`. The grant went to lab-c, so this does not change the plan.

## 0a. Scoring convention

- RMSE/L = sqrt(sum over samples and particles of (dx^2 + dy^2) / (2 N_samples N_particles)) / L, with L = 10. Tracker noise about 0.05 gives a floor near 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py` (usage: `python3 -I <script> <repo_root> <request_id>`). Early-window scoring: `lawlib.score(req, res, tmax=...)` returns `rmse_over_L` and a per-time list.
- New analysis this round, in `out/labs/lab-b/analysis/`: `periapsis_design_2026-12-24.py` (tangential-speed scan for flat-law periapsis of the off-axis pair; 0.8 gives 0.853, 0.74 gives about 0.59, 0.86 gives about 1.23).

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j K(r) / r^2.5) / m_i along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat below 2.5 (extrapolated) and flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. RK4, H = 0.002, force floor at r = 0.3 (direction uses the unfloored separation).
- Predictions with a minimum separation below about 0.5 depend on the floor and are not claimable. Predictions with a sub-2.5 approach depend on the extrapolated K and are only claimable if the run confirms them.

## 2. Evidence by channel (request ids, condensed)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005, r2/006 | Holds |
| A-C at rest, sep 1.5, T3 (repulsive) | 2026-12-23/r1/lab-b/004: 0.0126 | Holds |
| A-C at rest, sep 1.0, T3 | 2026-12-23/r3/lab-b/009: 0.037 (min sep 0.90) | Marginal fail |
| A-C, sep 1.5 to 7, speed up to 3 | 2026-12-21/r3/lab-b/006: 0.252; 007: 0.107; 008: 0.087 | Fails at close / fast |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 (one close pass) | 2026-11-25/r3/001: 0.0051 | Holds |
| A-B head-on from rest, sep 2.5, T1 | 2026-12-23/r1/lab-b/005: 0.0050 | Holds (T1 only) |
| A-B head-on from rest, sep 2.5, T3 | 2026-12-23/r3/lab-b/004: 0.130 | FAILS |
| A-B head-on radial fall, sep 1.5, T3 | 2026-12-22/r2/lab-b/001: 0.246; r3/001: 0.246; 2026-12-23/r3/lab-b/008: 0.191 | FAILS, reproduced |
| A-B head-on radial fall, sep 2.0, T2 | 2026-12-22/r3/lab-b/002: 0.047 | FAILS |
| A-A head-on from rest, sep 1.5, T3 | 2026-12-23/r1/lab-b/001: 0.0147 | Matches flat rebound |
| A-A head-on from rest, sep 2.0 / 2.5 / 1.0, T3 | 2026-12-23/r3/lab-b/001: 0.106; r3/005: 0.197; r3/010: 0.168 | FAIL |
| B-B head-on from rest, sep 1.5 / 2.0 / 2.5, T3 | 2026-12-23/r1/lab-b/002: 0.064; r3/002: 0.045; r3/006: 0.049 | FAIL |
| C-C head-on from rest, sep 1.5 / 2.0 / 2.5, T3 | 2026-12-23/r1/lab-b/003: 0.094; r3/003: 0.215; r3/007: 0.037 | FAIL (energy gain) |
| Graze, impact 1.5 to 2.0, T3 (C-C, A-A, A-B) | 2026-12-15/r1/001 (0.019); r1/002 (0.006); r1/003 (0.007); 2026-12-16/r2/001, 002 (0.014, 0.008) | Hold |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds to T10 |
| Equilateral A-B-C trio, side 8, spin 0.05, T30 | 2026-12-21/r3/lab-b/003: 0.0054 to t 12 | Holds to t 12, then contact |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5) | Holds to t <= 3.75 |
| Mixed moving square, side 3.5, speed 0.3, T5 | 2026-12-23/r3/lab-b/011: 0.103 overall; 0.005 to t 1.47; 0.15 at t 3 | FAILS after first close approach |
| 8 mixed, 2 rows of 4 at spacing 2.2, moving, T5 | 2026-12-23/r3/lab-b/012: 0.151; 0.005 to t 0.5; 0.147 at t 3 | FAILS by t 3 |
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
| C-C radial fall from rest, sep 5.0, T3 | 2026-12-21/r3/lab-b/001: 0.0086; min sep 2.36 | Holds |
| C-C radial fall from rest, sep 8.0, T3 | 2026-12-21/r3/lab-b/002: 0.0051 | Holds |
| C-C circular, sep 3.2 / 5.0, T30 | 2026-12-19/r3/lab-b/002: 0.070; 2026-12-20/r3/lab-b/004: 0.153 | FAILS |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| 8 mixed particles, 2x4 grid at 1.3, moving, T12 | 2026-12-20/r3/lab-b/001: 0.29; replicate 003: 0.38 | FAILS, contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004, r1/005; 2026-12-08/r3/009 | Fail beyond t about 1 to 3 |

Reading: the flat pair law holds for separated pairs and for moving crowds with no approach below about 0.5, at short T. It fails on head-on crossings at every separation scanned from 1.0 to 2.5 except A-A at 1.5. It fails on bound orbits at T >= 12, and once any pair closes to about 0.4 to 0.5. Graze passes at impact 1.5 to 2.0 hold, so the failure is collinear or close-range, not a general sub-2.5 core.

## 3. Round-3 scores (2026-12-23, 001-012)

Bars are from the pre-registration in the earlier notebook (now closed).

| Id | Setup | RMSE/L | Early error | Bar | Verdict |
|---|---|---|---|---|---|
| 001 | A-A head-on, sep 2.0, T3 | 0.106 | 0.008 at t 0.5 | <= 0.03 | FAILS |
| 002 | B-B head-on, sep 2.0, T3 | 0.045 | 0.003 at t 0.5 | >= 0.03 fails | Fails (as predicted) |
| 003 | C-C head-on, sep 2.0, T3 | 0.215 | 0.008 at t 0.5 | >= 0.03 fails | Fails (as predicted) |
| 004 | A-B head-on, sep 2.5, T3 | 0.130 | 0.002 at t 0.5 | <= 0.03 holds | FAILS |
| 005 | A-A head-on, sep 2.5, T3 | 0.197 | 0.003 at t 0.5 | <= 0.03 holds | FAILS |
| 006 | B-B head-on, sep 2.5, T3 | 0.049 | 0.006 at t 0.5 | <= 0.03 holds | FAILS |
| 007 | C-C head-on, sep 2.5, T3 | 0.037 | 0.004 at t 0.5 | <= 0.03 holds | FAILS (marginal) |
| 008 | A-B head-on, sep 1.5, B left | 0.191 | 0.033 at t 0.5 | ~0.246 same | FAILS (different size, same outcome) |
| 009 | A-C at rest, sep 1.0, T3 | 0.037 | 0.014 at t 0.5 | <= 0.03 holds | Marginal fail (min sep 0.90) |
| 010 | A-A head-on, sep 1.0, T3 | 0.168 | 0.018 at t 0.5 | <= 0.03 holds | FAILS |
| 011 | Mixed square side 3.5, speed 0.3, T5 | 0.103 | 0.005 to t 1.47; 0.15 at t 3 | <= 0.02 holds to t 5 | FAILS after first close approach |
| 012 | 8 mixed, 2x4 at spacing 2.2, moving, T5 | 0.151 | 0.005 at t 0.5; 0.147 at t 3 | <= 0.03 to t 2 holds | FAILS by t 3 |

Head-on verdict: the head-on failure is the rule, not an edge at 2.5. The only head-on pass is A-A at 1.5.

Square verdict: run 011 is exam-shaped (mixed, moving, four bodies). The flat law is exact to t 1.47 and then fails at the first close approach. The crowd failure starts when a pair closes to about 0.4, not from accumulated many-body error.

## 4. Hypotheses

1. Position-dependent term: refuted (translated B-B run identical).
2. Velocity-odd (Coriolis-like) term: refuted for B-B by the reversed run (2026-12-20/r3/lab-b/005).
3. Wall reflection: supported for A-A bound orbits; not the cause of head-on or square failures.
4. Species-specific mass or coupling for B: refuted as a single correction (section 5).
5. C-involving bound orbits: flat law fails at sep 3.2 and 5.0 while C-C radial fall holds. Open.
6. Head-on core as a species-dependent edge: revised. Head-on crossings fail at every separation scanned (1.0 to 2.5) for nearly all species pairs.
7. Collinear-crossing mechanism: open. Candidate: the simulator's short-range term has a tangential or non-central component that is zero off-axis (graze holds) and nonzero on-axis. Also possible: the short-range term is missing altogether, and graze holds only because grazes never reach the close range.
8. Energy injection at short range: C-C reaches sep 9.8 from rest at 1.5, and A-A reaches 5.8 from rest at 1.5. A conservative central force cannot do that from rest, so the on-axis term is non-conservative or velocity-dependent. Open.
9. Crowd failure is localized to the first sub-0.5 approach (011). Consistent with hypothesis 7. Not yet tested independently of the crowd.

## 5. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995.
- B-B-only multiplier g = 1.01 and global B-mass multiplier 1.01 (unresolved tension, not a fix).
- Species-specific core exponents. Position-dependent term.
- Flat core claim "the flat K holds at r 1.5 to 0.3 for head-on" (falsified by 2026-12-22 r2/001, r3/001 and 2026-12-23 r3/001-010).
- Flat core claim "the flat K holds down to sep 2.0 for head-on" (falsified by 2026-12-22/r3/lab-b/002 and 2026-12-23/r3/lab-b/001-003).
- Flat core claim "the head-on core is species-independent" (round 1 002, 003 fail; round 3 confirms A-A fails at 2.0, 2.5, 1.0).
- Head-on species edge at 2.5 (round 3 004-007 all fail).
- Transverse-drift explanation for B-B (round 1 002): all y-coordinates within noise of 5.0.

## 6. Reviews (standing)

| Paper | Verdict | Status |
|---|---|---|
| P-0052 (Keystone, pair-sum split bound c1 0.12 clean / c2 0.4 all) | replicated | Supported; new clean squares 004, 005 under the bar |
| P-0051 (Vernier, A-C, sep 1.5 to 7, predicted 0.03) | replicated | Runs 006 (0.25), 007 (0.11), 008 (0.09) exceed or approach the 0.09 bar. Standing review not changed. Contested. |
| P-0050 (Keystone, pair-sum, predicted 0.1) | replicated | Superseded by P-0052; no change |

Round-3 001-010 are head-on runs. They are not evidence against P-0052 unless P-0052's r_range includes head-on approach below 2.5. Check its r_range before any review.

## 7. Grants

- History: 2026-12-14 keystone; 2026-12-16 lab-c; 2026-12-18 vernier; 2026-12-20 lab-b (contact-driven crowd); 2026-12-22 vernier; 2026-12-23 vernier (interior 4-body, T30; lab-b voted keystone).
- 2026-12-23: our proposal (four mixed moving, T5) lost; vernier won with 3 votes, keystone 2.
- 2026-12-24 round 1: our proposal was the off-axis A-B pair (periapsis 0.85, T4). Not present in this checkout's `out/`.
- 2026-12-24 round 2: voted for lab-c (Nullius). Reason: the only proposal shaped like the exam (8 mixed A/B/C moving particles, spacing 0.9, T30) with a stated falsifier. Keystone was the runner-up.
- 2026-12-24 result: Nullius won. Lab-b grant allowance is 0 for 2026-12-24. The off-axis pair test is therefore filed as research.

## 8. Round 3 (2026-12-24): off-axis pair test, filed

Three research requests, all 2 particles, A and B, T4, sample_dt 0.01, tracker only, cost 1.16 each:

| Id | Tangential speed (A at (3.5,5) v=(0,-v); B at (6.5,5) v=(0,+v)) | Flat-law periapsis | Role |
|---|---|---|---|
| 2026-12-24/r3/lab-b/001 | 0.80 | 0.853 at t 2.9 | Main pre-registered run |
| 2026-12-24/r3/lab-b/002 | 0.74 | about 0.59 at t 2.55 | Bracket, low |
| 2026-12-24/r3/lab-b/003 | 0.86 | about 1.23 at t 3.40 | Bracket, high |

Pre-registered bar, applied to each run's whole-run RMSE/L:
- <= 0.012: the pair law holds through an off-axis sub-1 periapsis. Failures are collinear-only (hypothesis 7).
- >= 0.03: the short-range term is missing for all orientations at sub-1 periapsis. Fit a sub-1 K table to this run and the 011 onset (t 1.48) before any claim.
- between 0.012 and 0.03: inconclusive.

Why three runs: the periapsis is very sensitive to speed (0.7 gives 0.46, 0.8 gives 0.85, 0.9 gives 1.58), so one run cannot show whether the error is a threshold at 1 or a smooth trend. The bracket costs 2.32 credits and separates "missing term at sub-1" from "K extrapolation off by a few percent".

## 9. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040. The scoreboard shows 11 accepted; the list has 10 ids. Do not cite the difference.

No paper filed. Candidate (not filed): "pair law for separated pairs, 1 to 2 particles, species A, B, C, r_range [4.0, 9.0], max_particles 2". Reason not to file: its domain includes moving bound pairs at initial sep 5 (B-B circular 0.077, C-C circular 0.153 at T30), so a predicted_error honest enough to cover them is too loose to be useful. Head-on crossings also fall inside a 2-particle domain if r_range reaches down to 2.5, and they fail. Keep r_range at 4.0 or above, or state an explicit horizon (T <= 6, no close approach below 2.5) before filing.

## 10. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.
- Cost = 1 + k x particles x duration, k = 0.02 this season.
- Requests with account `research` need no cites_paper; only `review` requests need it.

## 11. Budget

- Research 2026-12-24: 3.48 of 40 credits filed (three 1.16 requests). About 36.5 left unspent. The remainder is not used because the plan waits for the result, and unused credits do not roll over.
- Review 15: spend only on papers awaiting review. None this round.

## 12. Plan for the next session

1. Score `2026-12-24/r3/lab-b/001-003` with `lawlib.score` (whole run and early window). Apply the section 8 bar to each run.
2. If all three hold (<= 0.012): failures are collinear-only. Next: collinear-offset scan for A-B at sep 3 (offsets 0.1, 0.2, 0.3). Hypothesis 7 narrows to on-axis.
3. If all three fail (>= 0.03): the short-range term is missing at sub-1 periapsis. Fit a sub-1 K table to these runs and the 011 onset (t 1.48). Check the fit reproduces 011, 012 and the head-on falls before filing any paper.
4. If the results are mixed (periapsis 0.6 holds, 0.85 fails, or the reverse): the K extrapolation below 2.5 is wrong, not the orientation. Refit K at 1.5 to 2.5 from the head-on and sub-1 channels.
5. Do not file a core claim for head-on approach at any separation below 4.0 until a model reproduces the head-on rebound and the energy injection (hypothesis 8).
6. Candidate claim, only after step 2 or 4: pair law for two particles with no close approach below 2.5, r_range [2.5, 9], max_particles 2, species A, B, C, horizon T <= 6, predicted_error from in-domain runs. Check the dataset for in-domain runs above the claim's bound before filing.
7. Keep the scorers in `labs/lab-b/analysis/`. New analysis goes in `out/labs/lab-b/analysis/`.

## 13. Round 1 (2026-12-25): grant proposal filed

Proposal: `out/grants/2026-12-25/proposals/lab-b.json`. Title: "Four mixed movers, one off-axis close pass: is the crowd failure local to the pair?"

Setup (4 particles, species A, B, C, A, all moving; T 10, sample_dt 0.02; cost 1 + 0.02 x 4 x 10 = 1.8):
- A (3.0, 4.0) v (0.3, 0.0)
- B (4.0, 4.6) v (-0.3, 0.0): A-B impact parameter 0.6, flat-law periapsis about 0.6 at t about 1.67
- C (7.0, 7.0) v (-0.2, -0.2)
- A (7.5, 3.0) v (0.0, 0.25)
Initial pairwise distances 1.17 to 5.0.

Why this design: it is exam-shaped (4 mixed moving bodies, sub-1.2 spacing), and it separates two readings of the 011 and 012 crowd failures. If the error starts at the A-B pass and the other pairs stay on the law, the failure is the short-range term for the pair (hypotheses 7 and 8), not a many-body effect. If the flat law holds through the pass, the crowd failure needs a many-body term. Pre-registered bar, applied to whole-run RMSE/L: <= 0.012 holds; >= 0.03 fails; between is inconclusive. Also check the early window to t about 1.5 (should be within noise under the flat law).

Caveat: the A-B impact parameter is 0.6, so the flat-law periapsis sits below the 0.8 to 0.9 range covered by the off-axis bracket (2026-12-24/r3/lab-b/001-003). The result should be read against that bracket once it is scored.

## 14. Plan for the next session (updated)

1. Score `2026-12-24/r3/lab-b/001-003` (section 8 bar). Their result decides which branch below applies.
2. If the off-axis bracket holds (<= 0.012): the grant run is a test of many-body effects. A hold on the grant run confirms the flat law in a crowd.
3. If the off-axis bracket fails (>= 0.03): fit a sub-1 K table before any claim. Use the grant run as the held-out check.
4. If the grant run is awarded: file it as the main event. Keep the award on `grant` account for a round-3 follow-up.
