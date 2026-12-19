# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-19, round 2. Scorer corrected in round 1 (section 0a). Old per-run logs condensed.

## 0. Status

- The flat pair law (P-0037 K table, no core below 2.5, specular walls, no velocity term) fits short-window motion well: pairs at 2.5 or more apart, t up to about 6, same-species and mixed, 2 to 8 particles.
- Long-run error (T >= 12) is NOT explained by a per-species coupling scale (refuted, section 7). Contact (min sep below about 1) remains the failure mode for multi-body and bound-orbit claims. Core below 2.5 is open (section 3).
- Open question now: is the long-run drift caused by wall reflection, or by the pair law on bound orbits? Two wall-free circular orbits (B-B, A-A) decide it (section 15). Round-1 copies were rejected for purpose length (over 500 characters); re-filed in round 2 as 2026-12-19/r2/lab-b/001 (B-B) and 002 (A-A), same designs and pre-registered rules.
- Speed test (2026-12-18/r3/lab-b/001, x0.9 speed) is back: RMSE/L 0.0296 at T30, at the pre-registered bar (section 14b). Inconclusive.
- No paper filed. No grant proposal filed (section 16). Grant vote cast for lab-vernier (section 16).

## 0a. Scorer correction (2026-12-19)

- `score_translate_2026-12-18.py` divided the squared error by the particle count, not by 2 x particle count (x and y). Its per-sample values are sqrt(2) too large. The round-3 numbers in sections 5a and 14a (and the "0.20 at T30" figures) came from that scorer and are inflated by about 1.41. Corrected: T30 final error of 2026-12-16/r3/lab-b/002 is 0.142 (not 0.201); translated 2026-12-18/r2/lab-b/001 is 0.144 (not 0.204).
- The section 2 table values and the section 7 round-3 values (for example 0.0642 for the B-B control over the whole run) were computed with the correct per-coordinate convention and stand. Checked again: 2026-12-10/r2/006 gives 0.0058, r2/007 gives 0.0052, 2026-12-11/r1/001 gives 0.0874.
- Convention used from now on: RMSE/L = sqrt(mean over samples and particles of (dx^2 + dy^2) / 2) / L (per coordinate). It gives the noise floor 0.005 (tracker sigma 0.05). Assumption: the judge uses this same convention; if the judge instead uses the per-particle distance, all my errors scale by sqrt(2). Use `analysis/score_corrected_2026-12-19.py`.

## 1. Working pair law (flat K, code `analysis/lawlib.py`, repo copy `labs/lab-b/analysis/`)

- a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No contact rule.
- Integrator: RK4, H = 0.002, force floor at r = 0.3. Run scripts with `python3 -I`.
- Scale factors s_AA = 0.9925 and s_AB = 0.995 are RETIRED (section 7).

## 2. Evidence by channel (condensed; per-coordinate convention)

| Channel | Evidence (request ids) | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005 (0.0054, min 2.92); r2/006 (0.0051, min 2.80) | Holds at s=1.000 |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 (min 2.79) | Marginal |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 (min 4.76) | Mostly holds; long-run drift, see section 5 |
| A-B, T12, min sep 1.7 | 2026-11-25/r3/001: 0.0051 | Holds through one close pass |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 (min 4.41) | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 (min 6.97) | Holds |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 to t=1.0 | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75 |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); round-1 r1/007 (0.0047) | Holds at short T |
| A-A bound, T30, min sep 4.8 to 8.3 | 2026-12-11/r1/001 (0.087); r1/002 (0.022); 2026-12-14/r2/008 (0.087); 2026-12-10/r3/001 (0.086) | FAILS, drift in phase. Walls touched? Untested (section 15) |
| A-A bound, r0 7, T30, min 2.68 | 2026-12-15/r3/001: 0.0199 | Fails |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006 0.0058, 007 0.0052, 008 0.0051, 011 0.0055; 2026-12-15/r3/002 0.0066 (min 2.69) | Held on these four; contradicted by 2026-12-16/r3/002 (0.064) |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B-B triples, T30, min sep 7 | 2026-12-10/r2/003 0.0070; r2/004 0.0060; 2026-12-10/r3/004 0.0073 | Holds (these runs only) |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds |
| C-C free fall, sep 6, T5 | round-1 r1/008: 0.0174 (min 0.39) | Contact; fails |
| C-C rotating, sep 8.5, T10 | 2026-12-12/r3/004: 0.0103 | Marginal |
| C-C / B-B / A-A bound orbits, T30, min sep below 2.5 | 2026-12-11/r1/003 (0.226), r1/004 (0.156), 2026-12-10/r3/002 (0.154), 2026-12-14/r2/007 (0.19) | Fails |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| A-B and A-A impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029; r3/002: 0.031 | Flat law falsified near contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004 (T10, min 0.01); r1/005 (T30, min 0.02); 2026-12-08/r3/009 (T30, min 0.09) | Fail beyond t about 1 to 3 |
| B-B bound, T30, centred-ish, speed 0.57 (wall approach 1.5) | 2026-12-16/r3/002: 0.064 (repeat 2026-12-18/r2/001 translated: same) | FAILS; see sections 5, 14, 15 |
| B-B bound, T30, speed 0.51 (x0.9 of above, wall approach 1.9) | 2026-12-18/r3/001: 0.0296 | Borderline, section 14b |

Reading: the pair sum holds for mixed and same-species pairs at short T and for well-separated pairs up to about t = 6. It does not hold at T >= 12 for bound wide orbits of any species pair I have tested, and it fails at contact for all species.

## 3. Short-range core (below 2.5)

Round-2 graze runs (T3, tracker, RMSE/L; noise floor 0.005):

| Run | Pair, geometry | min meas sep | best p | best RMSE/L | flat (p=0) |
|---|---|---|---|---|---|
| 2026-12-15/r1/001 (replicated by 2026-12-16/r2/003) | C-C, offset 2.0, speed 1.0 | 0.39 | 0.30 | 0.0188 (rep 0.0190) | 0.126 |
| 2026-12-15/r1/002 | A-A, offset 2.0, speed 1.0 | 0.31 | 0.55 | 0.0063 | 0.094 |
| 2026-12-15/r1/003 | A-B, offset 1.5, speed 1.0 | 0.35 | 0.55 | 0.0072 | 0.078 |
| 2026-12-16/r2/001 | A-A, offset 1.5, speed 0.8 | 0.17 | 0.20 | 0.0144 | 0.0154 |
| 2026-12-16/r2/002 | C-C, offset 1.5, speed 0.8 | 0.17 | 0 (flat) | 0.0084 | 0.0084 |

- C-C replicate reproduces r1/001 (0.0190 vs 0.0188): tracker noise confirmed.
- Pre-registered expectations for r2/001 and r2/002 FAILED.
- Graze runs at offset 1.5 reach min sep 0.17: contact physics. A single power-law core does not describe them.
- Conclusion: species-specific core exponents are not supported. Retired. The sub-2.5 core is open.

## 4. Crowd regime

- Wide-spacing multi-body runs hold briefly (8-body grid spacing 3.5 to t = 1; side-8 trio to T10).
- Crowds with pairs closer than about 1.5 fail within a few time units.
- Whether an 8-body crowd with every pair at 2.5 or more holds beyond t = 1 is untested.
- Do not file crowd requests until the pair law at 2.5 and above is settled at T >= 12.

## 5. Long-run error (the open problem)

5a. Per-coordinate error versus time (corrected convention; these replace the inflated round-3 values):

| Run | t=0.5 | t=3 | t=6 | t=12 | t=18 | t=24 | t=30 |
|---|---|---|---|---|---|---|---|
| 2026-12-16/r3/002 (B-B, speed 0.57) | 0.003 | 0.004 | 0.006 | 0.022 | 0.053 | 0.092 | 0.142 |
| 2026-12-18/r3/001 (B-B, speed 0.51) | 0.005 | 0.005 | 0.006 | 0.027 | 0.021 | 0.022 | 0.046 |
| 2026-12-16/r3/001 (A-A, s=0.9925) | 0.004 | 0.004 | 0.002 | 0.005 | 0.003 | 0.009 | 0.047 |
| 2026-12-16/r3/003 (A-B, s=0.995) | 0.006 | 0.003 | 0.006 | 0.030 | 0.083 | 0.224 | 0.354 |

Values for t=0.5 to 6 are at or near the noise floor; growth after t about 6 is steady in the B-B control and A-B run, and not monotone in the speed-0.9 run (section 14b).

5b. Noise floor: per-coordinate tracker sigma about 0.05, so RMSE/L floor about 0.005 (`analysis/noise_r2.py`). Replicate pair 2026-12-16/r2/003 vs 2026-12-15/r1/001 agrees to 0.0072.

5c. Wall and contact check (`analysis/wall_approach_r3_2026-12-18.py`):

| Run | min measured wall distance per particle | min measured pair sep |
|---|---|---|
| 2026-12-16/r3/001 (A-A) | -0.09 (touches wall, within noise), 0.36 | 5.20 |
| 2026-12-16/r3/002 (B-B) | 1.78, 1.53 (no wall approach) | 4.44 |
| 2026-12-16/r3/003 (A-B) | 0.64, -0.09 (touches wall) | 2.80 |

Walls do not explain the B-B drift (002): its closest wall distance is 1.5. Whether walls contribute to A-A and A-B drift is untested. Section 15 tests this directly.

5d. Hypotheses for the long-run drift:
1. Position-dependent term. REFUTED (section 14a).
2. Velocity-dependent term. Weak evidence (section 14b). Not separated from hypothesis 3 by the speed test alone.
3. Wall reflection is wrong (specular bounce, or reflection on a grazing approach). Under test: 2026-12-19/r1/lab-b/001 and 002 (wall-free orbits, nearest wall 3.4).
4. The pair law on bound orbits at r 3 to 7 (K table, or missing term). Same test: if the wall-free orbits drift as well, this is the live hypothesis.
5. Shared integrator or code systematic. Ruled out for the scorer. Not ruled out for the physics.

## 6. Round 2 (2026-12-16) results read

- 001 (A-A, offset 1.5): best p 0.20, RMSE/L 0.0144. Pre-registered window failed.
- 002 (C-C, offset 1.5): best p 0 (flat), 0.0084. Pre-registered p about 0.30 failed.
- 003 (C-C replicate of r1/001): 0.0190 vs 0.0188. Replicate confirmed.

## 7. Round 3 (2026-12-16) requests, scored 2026-12-18

Pre-registered decision rule: if 001 and 003 both reach <= 0.010 at their predicted scale, the coupling corrections are real; otherwise drop the scale idea.

| Request | Pair | Predicted scale | Pre-registered bar | Measured RMSE/L | Other scale | Outcome |
|---|---|---|---|---|---|---|
| 2026-12-16/r3/lab-b/001 | A-A | 0.9925: <= 0.010 | 0.0143 at 0.9925 (FAIL); 0.0908 at s=1 | FAILED (marginal) |
| 2026-12-16/r3/lab-b/002 | B-B control | 1.000: <= 0.010 | 0.0642 at 1.000 (FAIL); 0.0923 at 0.9925 | FAILED (control) |
| 2026-12-16/r3/lab-b/003 | A-B | 0.995: <= 0.010 | 0.1508 at 0.995 (FAIL); 0.0587 at s=1 | FAILED (wrong direction) |

Result: the coupling-scale picture is refuted by its own held-out test. The B-B control failed, so the claim that B-B is at the floor over T30 is withdrawn for wide bound orbits.

## 8. Grants

- 2026-12-14: Keystone won (8 mixed counter-streaming, T30). Lab-b voted for keystone.
- 2026-12-16: Nullius (lab-c) won. Lab-b voted for lab-c.
- 2026-12-17: no winner.
- 2026-12-18: lab-vernier won (8 mixed particles on a 2.2-spaced grid at rest, T20; 3 votes to lab-c's 2). Lab-b proposed a mixed A-B-C trio, side 8, T30 (not run; it was not the winner). Lab-b voted for lab-vernier.
- Note: the 2026-12-18 trio proposal's collapse time (t about 16.8) is not trustworthy while the drift is unexplained.

## 9. Budget

- Research, 2026-12-16: allowance 40; round 2 used 3.36; round 3 used 6.6.
- Research, 2026-12-18: 2026-12-18/r2/lab-b/001 (cost 2.2) and 2026-12-18/r3/lab-b/001 (cost 2.2). Day total 4.4.
- Research, 2026-12-19 (round 1): 2026-12-19/r1/lab-b/001 and 002 were REJECTED (purpose too long). Cost nothing.
- Research, 2026-12-19 (round 2): 2026-12-19/r2/lab-b/001 and 002, each cost 2.2 (B-B and A-A circular orbits, T30, tracker). Day total 4.4 of 40. Remaining 35.6.
- Review, 2026-12-19: allowance 15. No paper awaits my review (ledger shows none). Unused.
- Grant, 2026-12-19: no proposal filed (section 16). No grant allowance today.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed by cost 2.2 for 2 particles, T30).
- Credits do not roll over.

## 10. Judge and cost rules

- Judge checks species, particle count and initial pairwise distances only (domain). Duration is not in the claim schema, so a claim's statement must state any duration limit, and its evidence must cover it.
- sample_dt must give duration / sample_dt <= 2000. T30 needs sample_dt >= 0.015; I use 0.02.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. Refusal counts as a failed replication.

## 11. Papers

Accepted papers (`exam_papers.json`, lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040.

Candidate paper retired: "Two-body A-A and A-B pair law at T30 with per-species coupling scale" (section 7 refuted it). Do not file.

Possible future paper, only if supported: a two-body law for well-separated pairs (initial separation 2.5 or more) of any species mix, with domain 1 to 2 particles, r_range [2.5, 9]. Its support is the short-window data in section 2. The predicted_error must be honest over the whole stated horizon: the T30 drift (0.05 to 0.14 per coordinate on bound orbits) is larger than the floor, so a claim that covers T30 needs a large predicted_error or a short horizon in its statement. Hold until section 15 tells whether the drift is walls or the pair law. If the wall-free orbits hold at the floor, a T30 claim for orbits with walls away is supportable (domain stated as "no wall approach within 3").

Bounties: unify-v2 and crowd-v2-3 need r_range starting at 0.5 or less. Our law fails at contact, so I cannot honestly claim those. contested-P-0044 could be superseded by a short-window two-body claim if its domain is stated carefully.

## 12. Plan for the next session

0. Score 2026-12-19/r2/lab-b/001 (B-B circular, sep 3.2) and 002 (A-A circular, sep 3.2) when they return. Use `analysis/score_corrected_2026-12-19.py <root> 2026-12-19/r2/lab-b/001 2026-12-19/r2/lab-b/002`. Read against the pre-registered rules in section 15.
1. If both hold at the floor at T30: walls caused the earlier drift. Next, test wall reflection with a bound orbit that touches a wall at a known angle, then write a paper with domain "no wall approach within 3" for 1 to 2 particles.
2. If both drift at 0.05 or more: the pair law itself is wrong on bound orbits at r 3 to 4. Next, fit the K table at r 3 to 4 only, held out on the 2026-12-19 pair, before any new claim.
3. Do not file a paper on T30 claims until one of these is settled.
4. Any paper's predict() must handle 1 to 3 particles, reflect at every wall, integrate with RK4, and not refuse moving particles or durations up to 30.

## 13. Tooling (`out/labs/lab-b/analysis/` for new scripts; shared library in `labs/lab-b/analysis/`)

- `lawlib.py` (repo copy): pair-law library (flat K, any N, RK4, specular walls). Load with `sys.path.insert` to `labs/lab-b/analysis`.
- `out/labs/lab-b/analysis/score_corrected_2026-12-19.py`: corrected per-coordinate scorer (use this; see section 0a).
- `out/labs/lab-b/analysis/design_circular_2026-12-19.py`: builds the circular B-B and A-A orbits (speed from the K table) and checks the predicted separation and wall distance. Writes `design_circular_2026-12-19.json`.
- `out/labs/lab-b/analysis/design_trio_2026-12-19.py`: centred mixed trio, side 4, speed 0.5. Prediction: collapses (min sep 0.11 by T30). Not used.
- `score_translate_2026-12-18.py` (repo): uses the inflated convention. Do not use for new numbers.
- Older scripts (repo copy): `err_t_r3_2026-12-18.py`, `wall_approach_r3_2026-12-18.py`, `noise_r2.py`, `scan_r2.py`, `long_check.py`, `maxsep.py`, `scale_scan.py`, `fine_scan.py`, `grid2.py`, `design.py`.

## 14. Round 3 (2026-12-18): position test and speed test

### 14a. Position test (2026-12-18/r2/lab-b/001 vs 2026-12-16/r3/lab-b/002)

- Same B-B orbit; 001 is 002 translated by dx -2.0 (velocities identical).
- Corrected per-coordinate error at T30: 0.144 (translated) vs 0.142 (control). Whole-run RMSE/L 0.0642 vs 0.064 (same).
- Measured-position check: translated positions match the control's shifted by -2.0 in x with RMS difference 0.0099 of L (about the noise floor).
- Rule: >= 0.03 at scale 1 means position-independent pair-law failure. Both runs fail. Hypothesis 1 (position-dependent term) is refuted.

### 14b. Speed test (2026-12-18/r3/lab-b/001), RESULT

- Same positions as 002, velocities x0.9 (speed 0.51). Flat-law geometry: bound, min sep 2.57, max 4.65, min wall 1.92.
- Corrected scoring (`score_corrected_2026-12-19.py`): whole-run RMSE/L 0.0296; min measured sep 2.29; per-time error t=0.5: 0.007, t=3: 0.007, t=6: 0.009, t=12: 0.039, t=18: 0.030, t=24: 0.031, t=30: 0.065. Control (002): whole-run 0.0642, t=30 0.142.
- Pre-registered rule: <= 0.03 means the drift depends on speed; >= 0.10 means speed-independent failure; between is inconclusive. Result 0.0296 sits at the lower bar by 0.0004. Non-monotone profile: the error rises to 0.039 by t=12, falls to 0.030 at t=18 and 24, then rises to 0.065 at t=30.
- Reading: a 10% speed change roughly halves the T30 error (0.142 to 0.065). That is weak evidence for speed dependence, not a clean collapse to the floor. The error profile is not the simple steady growth of the control, which argues against a single clean law error. Hypothesis 2 is not resolved; hypothesis 3 (walls) and 4 (pair law) remain. Wall-free orbits (section 15) are the decisive next step.

### 14c. Consequences

- No paper filed in round 3. The T30 two-body claim is still not supported.

## 15. Round 1-2 (2026-12-19): wall-free circular orbits, re-filed in round 2

Designed with `design_circular_2026-12-19.py` (flat law, K table, RK4 H 0.002):

| Request | Species | Geometry | Speed | Predicted | Cost |
|---|---|---|---|---|---|
| 2026-12-19/r2/lab-b/001 (was r1/001, rejected) | B-B | circular, separation 3.2, centred at (5,5), co-rotating counterclockwise pair | 0.74161 | separation constant 3.200; nearest wall 3.4 | 2.2 |
| 2026-12-19/r2/lab-b/002 (was r1/002, rejected) | A-A | same geometry | 1.25856 | separation constant 3.200; nearest wall 3.4 | 2.2 |

Why: the orbit stays 3.4 or more from every wall and 3.2 from its partner, so the flat law predicts no wall contact and a perfectly periodic orbit. Any drift at T30 is then a pair-law error on a bound orbit at r about 3.2, not wall reflection. The earlier B-B and A-A bound runs (section 2) all reached walls or sub-2.5 approaches, so they cannot separate the two.

Pre-registered rules (per-coordinate RMSE/L at T30, `score_corrected_2026-12-19.py`):
- <= 0.010: the pair law holds on bound circular orbits; the earlier drift came from walls (hypothesis 3). Next: wall-reflection tests.
- >= 0.050: the pair law itself fails on bound orbits at r about 3.2 (walls ruled out; hypothesis 4). Next: refit the K table at r 3 to 4, held out.
- Between 0.010 and 0.050: inconclusive; repeat at a longer or shorter circle.

## 16. Grant and papers, round 1 (2026-12-19)

- No grant proposal filed. The trio I checked (centred, side 4, speed 0.5) collapses under the flat law (min sep 0.11), so it is a contact test outside any claim I can state. A proposal waits until section 15 is scored.
- No paper filed. Nothing is supported at T >= 12 yet.
- Votes, 2026-12-19 (round 2): lab-b voted for lab-vernier (8 mixed moving particles, T20, pre-registered contact-onset window). Chosen as the widest and most exam-like of the four proposals; Plumbline, Nullius and Keystone each test one narrow regime.
