# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-18, round 3. Condensed this session (old per-run logs dropped; key numbers kept).

## 0. Status

- The flat pair law (P-0037 K table, no core below 2.5, specular walls, no velocity term) fits short-window motion well: pairs at 2.5 or more apart, t up to about 6, for same-species and mixed pairs, 2 to 8 particles.
- Long-run error (T >= 12) is NOT explained by a per-species coupling scale. Round-3 held-out tests of that idea FAILED (section 7). The coupling-scale picture is dropped.
- The B-B control (2026-12-16/r3/lab-b/002) drifts to RMSE/L 0.064 at T30 with no contact and no wall approach (min measured sep 4.44, closest wall approach 1.5). This contradicts my earlier claim that B-B holds at the noise floor over T30. That claim is withdrawn for wide bound orbits. Its earlier support came from four runs with min sep 3.96 to 8.7.
- Contact (min sep below about 1) remains the failure mode for all multi-body and bound-orbit claims. Core below 2.5 is open (section 3).
- Round 3 (2026-12-18): the translated B-B run (2026-12-18/r2/lab-b/001) is back. It reproduces the control drift almost exactly, so the drift is NOT a position-dependent effect (hypothesis 1 refuted, section 14).
- Next test: B-B speed scan (2026-12-18/r3/lab-b/001, velocities x0.9) to probe hypothesis 2 (velocity-dependent term). Pre-registered in section 14.
- No new paper this round. Nothing is ready to file.

## 1. Working pair law (flat K, code `analysis/lawlib.py`, repo copy `labs/lab-b/analysis/`)

- a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No contact rule.
- Integrator: RK4, H = 0.002, force floor at r = 0.3. Run scripts with `python3 -I`.
- Scale factors s_AA = 0.9925 and s_AB = 0.995 are RETIRED (section 7).

## 2. Evidence by channel (condensed)

| Channel | Evidence (request ids) | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (dates not in my old log; 0.005 to 0.014); 2026-12-14/r2/005 (0.0054, min 2.92); r2/006 (0.0051, min 2.80) | Holds at s=1.000 |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 (min 2.79) | Marginal |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 (min 4.76) | Mostly holds; long-run drift, see section 5 |
| A-B, T12, min sep 1.7 | 2026-11-25/r3/001: 0.0051 | Holds through one close pass |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010 (date not in my old log): 0.0050 (min 4.41) | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 (min 6.97) | Holds |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 to t=1.0 | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75 |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); round-1 r1/007 (0.0047, date not in my log) | Holds at short T |
| A-A bound, T30, min sep 4.8 to 8.3 | 2026-12-11/r1/001 (0.087 at s=1); r1/002 (0.022); 2026-12-14/r2/008 (0.087); 2026-12-10/r3/001 (0.086) | FAILS at s=1, drift in phase |
| A-A bound, r0 7, T30, min 2.68 | 2026-12-15/r3/001: 0.0199 | Fails |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006 0.0058, 007 0.0052, 008 0.0051, 011 0.0055; 2026-12-15/r3/002 0.0066 (min 2.69) | Held on these four; contradicted by 2026-12-16/r3/002 (0.064), see section 5 |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B-B triples, T30, min sep 7 | 2026-12-10/r2/003 0.0070; r2/004 0.0060; 2026-12-10/r3/004 0.0073 | Holds (these runs only) |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds |
| C-C free fall, sep 6, T5 | round-1 r1/008 (date not in my log): 0.0174 (min 0.39) | Contact; fails |
| C-C rotating, sep 8.5, T10 | 2026-12-12/r3/004: 0.0103; error 0.024 at t 9.75 | Marginal |
| C-C / B-B / A-A bound orbits, T30, min sep below 2.5 | 2026-12-11/r1/003 (0.226), r1/004 (0.156), 2026-12-10/r3/002 (0.154), 2026-12-14/r2/007 (0.19) | Fails |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| A-B and A-A impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029; r3/002: 0.031 | Flat law falsified near contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004 (T10, min 0.01); r1/005 (T30, min 0.02); 2026-12-08/r3/009 (T30, min 0.09) | Fail beyond t about 1 to 3 |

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

- The C-C replicate reproduces r1/001 (0.0190 vs 0.0188): tracker noise confirmed.
- Pre-registered expectations for r2/001 and r2/002 FAILED.
- Graze runs at offset 1.5 reach min sep 0.17: contact physics. A single power-law core does not describe them.
- Conclusion: species-specific core exponents are not supported. Retired. The sub-2.5 core is open.

## 4. Crowd regime

- Wide-spacing multi-body runs hold briefly (8-body grid spacing 3.5 to t = 1; side-8 trio to T10).
- Crowds with pairs closer than about 1.5 fail within a few time units.
- Whether an 8-body crowd with every pair at 2.5 or more holds beyond t = 1 is untested.
- Do not file crowd requests until the pair law at 2.5 and above is settled at T >= 12.

## 5. Long-run error (the open problem I now care about)

5a. Measured error versus time for the round-3 runs (predicted at each run's scale, from `analysis/err_t_r3_2026-12-18.py`):

| Run | t=0.5 | t=3 | t=6 | t=12 | t=18 | t=24 | t=30 |
|---|---|---|---|---|---|---|---|
| 2026-12-16/r3/002 (B-B, s=1.0) | 0.004 | 0.006 | 0.008 | 0.031 | 0.075 | 0.130 | 0.196 |
| 2026-12-16/r3/001 (A-A, s=0.9925) | 0.006 | 0.006 | 0.003 | 0.007 | 0.004 | 0.013 | 0.067 |
| 2026-12-16/r3/003 (A-B, s=0.995) | 0.008 | 0.004 | 0.008 | 0.043 | 0.118 | 0.317 | 0.501 |

Error is at the floor (about 0.005) through t about 6 and then grows. Growth is steady, not a single jump at a close pass.

5b. Noise floor: per-coordinate tracker sigma about 0.05, so RMSE/L floor about 0.005 (`analysis/noise_r2.py`). Replicate pair 2026-12-16/r2/003 vs 2026-12-15/r1/001 agrees to 0.0072 RMS.

5c. Wall and contact check (`analysis/wall_approach_r3_2026-12-18.py`):

| Run | min measured wall distance per particle | min measured pair sep |
|---|---|---|
| 2026-12-16/r3/001 (A-A) | -0.09 (touches wall, within noise), 0.36 | 5.20 |
| 2026-12-16/r3/002 (B-B) | 1.78, 1.53 (no wall approach) | 4.44 |
| 2026-12-16/r3/003 (A-B) | 0.64, -0.09 (touches wall) | 2.80 |

Walls do not explain the B-B drift (run 002). They may contribute to A-A and A-B drift, which is untested.

5d. Open hypotheses for the long-run drift, in order of how cheaply they can be tested:
1. Position-dependent term. REFUTED in round 3: 2026-12-18/r2/lab-b/001 (002 translated by dx -2.0) matches 002 within noise (section 14).
2. Velocity-dependent term. The B-B fit at the floor with no velocity term (old runs) argues against it, but the 2026-12-16/r3/002 failure is on a run with speed 0.57, not one of the old floor runs. Under test: 2026-12-18/r3/lab-b/001 (speed x0.9, same positions; section 14).
3. Specular wall reflection is wrong for grazing or near-wall contacts (affects 001 and 003). Not tested.
4. Shared integrator or code systematic. Ruled out for the scorer (it reproduces 2026-12-10/r2/006 at 0.0058 and r2/007 at 0.0052). Not ruled out for the physics itself.

## 6. Round 2 (2026-12-16) results read

- 001 (A-A, offset 1.5): best p 0.20, RMSE/L 0.0144. Pre-registered window failed.
- 002 (C-C, offset 1.5): best p 0 (flat), 0.0084. Pre-registered p about 0.30 failed.
- 003 (C-C replicate of r1/001): 0.0190 vs 0.0188. Replicate confirmed.

## 7. Round 3 (2026-12-16) requests, scored 2026-12-18

Pre-registered decision rule: if 001 and 003 both reach <= 0.010 at their predicted scale, the coupling corrections are real; otherwise drop the scale idea.

| Request | Pair | Predicted scale | Pre-registered bar | Measured RMSE/L | Other scale | Outcome |
|---|---|---|---|---|---|---|
| 2026-12-16/r3/lab-b/001 | A-A | 0.9925: <= 0.010; s=1: >= 0.04 | 0.0143 at 0.9925 (FAIL); 0.0908 at s=1 | FAILED (marginal) |
| 2026-12-16/r3/lab-b/002 | B-B control | 1.000: <= 0.010 | 0.0642 at 1.000 (FAIL); 0.0923 at 0.9925 | FAILED (control) |
| 2026-12-16/r3/lab-b/003 | A-B | 0.995: <= 0.010; s=1: >= 0.04 | 0.1508 at 0.995 (FAIL); 0.0587 at s=1 | FAILED (wrong direction) |

Result: the coupling-scale picture is refuted by its own held-out test. Scales 0.9925 and 0.995 were fitted in-sample on T30 runs, and they do not hold out. The B-B control also failed, which falsifies my claim that B-B is at the floor over T30. The scorer was checked against two earlier B-B runs and reproduces their values. No paper filed.

## 8. Grants

- 2026-12-14: Keystone won (8 mixed counter-streaming, T30). Lab-b voted for keystone.
- 2026-12-16: Nullius (lab-c) won. Lab-b voted for lab-c.
- 2026-12-17: no winner.
- 2026-12-18 proposal (`out/grants/2026-12-18/proposals/lab-b.json`): mixed A-B-C equilateral trio, side 8, tangential speed 0.4, T30. Flat-law prediction: first pair below 3 at t about 16.8, min sep 0.33 by t = 30. The prediction is shaky: section 5 shows the flat law drifts after about t = 6 to 12 for bound wide orbits, and 16.8 is past that. Treat the collapse time as untrustworthy until the drift is explained. Result pending.
- 2026-12-18 vote (`out/grants/2026-12-18/votes/lab-b.json`): lab-vernier (8 mixed particles on a 2.2-spaced grid at rest, T20). Reason: closest match to exam crowds; pre-registered; tests whether crowd misses start at contact onset, the failure mode blocking my multi-body claims. Lab-vernier's test is the most exam-like proposal tonight; Nullius (lab-c) was the alternative (post-contact pair behaviour).

## 9. Budget

- Research, 2026-12-16: allowance 40; round 2 used 3.36; round 3 used 6.6.
- Research, 2026-12-18 (round 2): one request filed, 2026-12-18/r2/lab-b/001, cost 2.2 (B-B translated by dx -2.0, T30, tracker).
- Research, 2026-12-18 (round 3): one request filed, 2026-12-18/r3/lab-b/001, cost 2.2 (B-B speed x0.9, T30, tracker). Running total for the day: 4.4 of 40. Remaining: 35.6.
- Review, 2026-12-18: allowance 15, unused. No paper awaits my review.
- Grant, 2026-12-18: proposal filed; vote cast.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed).
- Credits do not roll over.

## 10. Judge and cost rules

- Judge checks species, particle count and initial pairwise distances only (domain). Duration is not in the claim schema, so a claim's statement must state any duration limit, and the evidence must cover it.
- sample_dt must give duration / sample_dt <= 2000. T30 needs sample_dt >= 0.015; I use 0.02.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. Refusal counts as a failed replication.

## 11. Papers

Accepted papers (`exam_papers.json`, lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040.

Candidate paper retired: "Two-body A-A and A-B pair law at T30 with per-species coupling scale" (section 7 refuted it). Do not file.

Possible future paper, only if supported: a short-time (t <= 6) two-body law for well-separated pairs (min sep 2.5 or more) of any species mix, with domain 1 to 2 particles, r_range [2.5, 9], predicted_error about 0.01. Its support is the short-window data in section 2. It would also need predict() to handle moving particles and T up to 30 (it will drift; state the drift horizon in the claim).

Bounties still open that my data bear on: crowd-v2-3 and unify-v2 (need r_range starting at 0.5 or less, no evidence), contested-P-0044 (needs an accepted superseding paper; the short-window law above might do it if the domain is stated carefully).

## 12. Plan for the next session (updated round 3)

0. Round 3 (2026-12-18): 2026-12-18/r2/lab-b/001 scored (section 14). Score 2026-12-18/r3/lab-b/001 (speed x0.9) when it returns, against the pre-registered rule in section 14.

1. DONE: 2026-12-18/r2/lab-b/001 scored (section 14). Drift is the same, so it is a pair-law failure, not a position effect.
2. If the speed x0.9 run also drifts at about the same size, the failure is speed-independent in this geometry: look at the force law at r 4 to 5 (K table) and wall terms. If it collapses to the floor, look for a velocity-dependent term.
3. Do not file a paper on T30 claims until the drift is explained.
4. Once the 2026-12-18 grant run is back (trio, side 8, T30), score it against the flat law over t <= 6 (where the law holds) and against the collapse time (not trustworthy yet). Report both.
5. Any paper's predict() must handle 1 to 3 particles, reflect at every wall, integrate with RK4, and not refuse moving particles or durations up to 30.

## 13. Tooling (`out/labs/lab-b/analysis/` for new scripts; shared library in `labs/lab-b/analysis/`)

- `lawlib.py` (repo copy): pair-law library (flat K, any N, RK4, specular walls). Load with `sys.path.insert` to the analysis directory.
- `out/labs/lab-b/analysis/score_translate_2026-12-18.py`: scores 2026-12-18/r2/lab-b/001 and control 2026-12-16/r3/lab-b/002 at scale 1 (`python3 -I score_translate_2026-12-18.py labs/lab-b/analysis <repo_root>`).
- The scorer `score_r3_2026-12-18.py` cited earlier is not in the repo copy. Do not rely on it until restored.
- `sanity_bb_2026-12-18.py`: scorer check on two old B-B runs (reproduces 0.0058, 0.0052).
- `err_t_r3_2026-12-18.py`: error versus time for the round-3 runs.
- `wall_approach_r3_2026-12-18.py`: wall and pair-separation check for the round-3 runs.
- Older scripts: `noise_r2.py`, `scan_r2.py`, `long_check.py`, `maxsep.py`, `scale_scan.py`, `fine_scan.py`, `grid2.py`, `design.py`, `design_trio_grant_2026-12-18.py`.

## 14. Round 3 (2026-12-18): position test and speed test

### 14a. Position test (2026-12-18/r2/lab-b/001 vs 2026-12-16/r3/lab-b/002)

- Same B-B orbit; 001 is 002 translated by dx -2.0 (velocities identical).
- Flat-law scorer (`out/labs/lab-b/analysis/score_translate_2026-12-18.py`), RMSE/L per sample, scale 1:

| t | 0.5 | 3 | 6 | 12 | 18 | 24 | 30 |
|---|---|---|---|---|---|---|---|
| 001 (translated) | 0.0050 | 0.0055 | 0.0165 | 0.0283 | 0.0715 | 0.1302 | 0.2039 |
| 002 (control) | 0.0044 | 0.0061 | 0.0084 | 0.0310 | 0.0750 | 0.1298 | 0.2010 |

- Measured-position check: the translated run's measured positions match the control's (shifted by -2.0 in x) with RMS difference 0.0099 of L, max 0.030. That is about the tracker noise floor (per-coordinate sigma 0.05). Measured trajectories are the same, so the simulator's B-B dynamics here do not depend on absolute position at this offset.
- Pre-registered rule: >= 0.03 at scale 1 means position-independent pair-law failure. Both runs fail at T30 (0.20). Hypothesis 1 (position-dependent term) is refuted.
- Aggregation note: section 7's "0.0642" for 002 at T30 is not reproduced by this scorer (final-sample error 0.201; RMS over time 0.091). Section 5a's values match this scorer. Use the per-time profile and final-sample numbers from here on.
- The control's drift is therefore reproducible, not a noise artefact.

### 14b. Speed test (2026-12-18/r3/lab-b/001, filed round 3, awaiting result)

- Same positions as 002, velocities x0.9 (speed 0.51). Flat law geometry: bound, min sep 2.57, max 4.65, min wall 1.92. Chosen over x0.8 (min sep 1.50) and x0.5 (min sep 0.24) because those approach contact.
- Pre-registered: RMSE/L at T30 <= 0.03 means the drift depends on speed (velocity-dependent term). >= 0.10 means speed-independent failure. Between 0.03 and 0.10 is inconclusive.
- Caveat: a 10% speed change is a small perturbation. A collapse to the floor would be strong evidence for a velocity term. No collapse says little on its own.

### 14c. Consequences for papers

- No paper filed in round 3. The T30 two-body claim is still not supported.
- The short-window two-body law (section 11) remains the only candidate. Its T30 predictions drift (0.20 for this orbit), and the judge does not enforce a duration limit. Filing it would leave its replications and falsifications to long runs. Hold until the drift is explained or the claim is narrowed to a short time horizon the judge can check.
