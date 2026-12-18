# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-18, round 1. Round-3 (2026-12-16) requests 001 to 003 have result files in `results/` (all ok) but are not yet scored in this notebook (plan item 1, section 12). Tonight's grant proposal (section 8): mixed A-B-C trio, side 8, speed 0.4, T30. No new paper filed this round.

## 0. Status in one paragraph

The flat pair law (P-0037 K table, no core below 2.5, specular walls) describes mixed and same-species pairs well for short windows and for pairs that stay at 2.5 or more apart. Long-run error (T30, no close approach) is NOT a core effect. The A-A pair runs about 0.75% strong against the K table: with a coupling scale 0.9925 the pooled RMSE/L over five A-A T30 orbits falls from 0.069 to 0.019 (in-sample; held-out test filed). The A-B pair runs about 0.5% strong (0.012 to 0.008). B-B and A-C fit at scale 1.000. Short-range core below 2.5 is still unresolved: the round-2 graze runs refute the species-specific power-law picture (section 3). Contact (min sep below about 1) remains the failure mode for all multi-body and bound-orbit claims.

Correction to round 2: I wrote that A-A T30 failure was a core effect. That was wrong for the runs with min sep 4.8 to 8.3 (section 5).

## 1. Working pair law (flat K, A-B-C)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Coupling scale (new, section 5): multiply K by s_AA = 0.9925 for A-A pairs, s_AB = 0.995 for A-B pairs, s_BB = 1.000, s_AC = 1.000. These are per-species-pair values, fitted only on long T30 runs; no evidence yet that they are universal. Single-scale fits, not a model.
- Core below r = 2.5: open. See section 3.
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Code: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, force floor at r = 0.3). Run with `python3 -I`.

## 2. Evidence by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | r1/011 to 017 (0.0053 to 0.0135) | Holds at scale 1.000. |
| A-C, sep 4.0 co-moving T30 | 2026-12-14/r2/lab-b/005: 0.0054 (min sep 2.92) | Holds. |
| A-C, sep 7 head-on 1.2 each, T10 | 2026-12-14/r2/lab-b/006: 0.0051 (min sep 2.80) | Holds. |
| A-C repulsive, start 3.0, moving apart, T30 | 2026-12-15/r3/003: 0.0102 (min sep 2.79 at t 0.16) | Marginal. |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 (min sep 4.76) | Holds at ~0.5% scale; 0.012 at min 4.76. |
| A-B, T12, min sep 1.7 | 2026-11-25/r3/001: 0.0051 | Holds through a close pass (single run). |
| A-B free fall, sep 6 | r1/009 T4: 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4: 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 (min sep 6.97) | Holds at wide separation. |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds only to about t=1. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75. |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0103 whole run (min 6.25); error 0.024 at t 9.75 | Marginal: about 2 floors over T10. |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A bound orbits, T30, min sep 4.8 to 8.3 | 2026-12-11/r1/001 (min 4.76): 0.087 at s=1, 0.017 at s=0.9925; r1/002 (min 8.32): 0.022 at s=1, 0.005 at s=0.9925; 2026-12-14/r2/008 (min 4.83): 0.087 at s=1, 0.015 at s=0.9925; 2026-12-10/r3/001 (min 6.78): 0.086 at s=1, 0.006 at s=0.9925 | Fails at s=1; partially fixed at s=0.9925 (in-sample). |
| A-A bound, r0 7, T30, min 2.68 | 2026-12-15/r3/001: 0.0199 at s=1, 0.0090 at s=0.9925 | Same pattern. |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006 0.0058, 007 0.0052, 008 0.0051, 011 0.0055; 2026-12-15/r3/002 0.0066 (min 2.69) | Holds at s=1.000 (floor). |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160 (min 2.90); r2/010: 0.0262 (min 1.45) | Breaks down near 2.9 or below. |
| B-B-B triples, T30, min sep 7 | 2026-12-10/r2/003 0.0070, r2/004 0.0060, r3/004 0.0073 | Holds at s=1.000. |
| C-C free fall, sep 4 | r2/001 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174 (min sep 0.39 at t 4.95) | Fails the 0.01 bar; contact. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 | Holds. |
| C-C bound orbits, T30 | 2026-12-11/r1/003 (min 2.35): 0.226; r1/004 (min 1.82): 0.156; 2026-12-10/r3/002 (min 2.31): 0.154; 2026-12-14/r2/007 (min 0.05): 0.19 | Fails; min sep below 2.5 in every case. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: flat 0.36 | FAILS. Contact-dominated. |
| A-B impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029 flat | Flat falsified near contact. |
| A-A impact, same geometry | 2026-12-13/r3/002: 0.031 flat | Same. |
| A-B / C-C / A-A graze, offsets 1.5 to 2.5 | Section 3 | Core, not settled. |
| 8-body crowds (mixed or same species) at spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004 (T10, min 0.01), r1/005 (T30, min 0.02), 2026-12-08/r3/009 (T30, min 0.09) | Fail beyond t about 1 to 3. |

Reading: the pair sum holds for mixed pairs and same-species pairs at short T, and for pairs that stay wider than about 2.8 over T30 with a 0.5 to 1 per cent coupling correction (A-A, A-B). Contact (min sep below about 1) fails for all species. Multi-body crowds fail as soon as any pair approaches within about 1.5.

## 3. Short-range core (below 2.5)

Round-2 graze runs (T3, tracker, RMSE/L; noise floor in section 5b):

| Run | Pair, geometry | min meas sep | best p | best RMSE/L | flat (p=0) |
|---|---|---|---|---|---|
| 2026-12-15 r1/001 | C-C, offset 2.0, speed 1.0 | 0.39 | 0.30 | 0.0188 | 0.126 |
| 2026-12-16 r2/003 (replicate of r1/001) | C-C, same | 0.38 | 0.30 | 0.0190 | 0.126 |
| 2026-12-15 r1/002 | A-A, offset 2.0, speed 1.0 | 0.31 | 0.55 | 0.0063 | 0.094 |
| 2026-12-15 r1/003 | A-B, offset 1.5, speed 1.0 | 0.35 | 0.55 | 0.0072 | 0.078 |
| 2026-12-16 r2/001 | A-A, offset 1.5, speed 0.8 | 0.17 | 0.20 | 0.0144 | 0.0154 |
| 2026-12-16 r2/002 | C-C, offset 1.5, speed 0.8 | 0.17 | 0 (flat) | 0.0084 | 0.0084 |

Findings:
- The C-C replicate reproduces r1/001 (0.0190 vs 0.0188; tracker noise confirmed, section 5b). The C-C p = 0.30 fit at offset 2.0 is real for that run but its fit is poor (0.019, about 4 times the floor).
- Pre-registered expectations for r2/001 (A-A p 0.50 to 0.60, RMSE/L <= 0.010) FAILED: best p 0.20, RMSE 0.0144, and flat is nearly as good. Pre-registered expectation for r2/002 (C-C p about 0.30) FAILED: flat is best.
- The graze runs at offset 1.5 reach min sep 0.17. That is contact physics; a single power-law core cannot describe it, so the scan measures contact, not a core law.
- Conclusion: species-specific core exponents (H-core-Q style, A-A 0.55 vs C-C 0.30) are not supported. Retire them. The sub-2.5 core remains open, and its form is not determined by these runs.

## 4. Crowd regime

- 8-body runs (2026-12-15 r1/004, 005) fail from t about 0.7 when the nearest pair is at 0.35. Wide-spacing multi-body runs hold: 8-body grid at spacing 3.5 to t=1 and the side-8 trio to T10. Whether an 8-body crowd with every pair at 2.5 or more holds beyond t=1 is untested.
- Exam implication: crowds that start within about 1.5 of each other are not claimed. Mixed crowds at wider spacing are claimed only to the time they hold (section 2).
- Round-3 ring proposal (section 7) is core-dominated by design and was not the winner.

## 5. Long-run orbits (new analysis, 2026-12-16)

5a. The earlier question (is the T30 failure core or drift?) has an answer for same-species A-A pairs: drift in phase, not core. Minimum measured separation is 4.8 to 8.3 on the failing runs, with no close pass, and the error grows steadily: 0.005 at t=5, 0.01 at t=10, 0.07 at t=20, 0.18 to 0.23 at t=30 (2026-12-11/r1/001, 2026-12-10/r3/001). The sign of the error is consistent with a force about 1% too strong (`analysis/scale_scan.py`, `analysis/fine_scan.py`).

5b. Noise floor (`analysis/noise_r2.py`). Replicate pair 2026-12-16/r2/003 vs 2026-12-15/r1/001: RMS difference over the run 0.0072 (per L). That implies per-coordinate tracker sigma about 0.051 in position units. For a correct model scored against one measured run, RMSE/L is about sigma/L = 0.005. So a score of 0.005 to 0.007 is the floor; 0.010 is 2 floors; 0.02 is 4.

5c. Coupling scale results (T30, pooled RMSE/L over runs with min sep >= 4.7 or no close approach):

| Group | s = 1.000 pooled | best common s | pooled at best s | per-run at best s |
|---|---|---|---|---|
| A-A (5 orbits) | 0.069 | 0.9925 | 0.019 | 0.005 to 0.017 |
| B-B (4 orbits) | 0.0058 | 1.0025 | 0.0050 | 0.005 |
| A-B (4 runs) | 0.012 | 0.995 | 0.0077 | 0.0061 to 0.0074 |
| A-C (4 runs) | 0.0073 | 1.0025 | 0.0072 | 0.005 to 0.010 |

A two-parameter fit (scale plus a power shift about r = 6) on the A-A group improves only to 0.015 (`analysis/grid2.py`). Residuals are still 2 to 3 times the floor, so the A-A law is not closed. Possible causes not tested: velocity-dependent term, a mass or coupling difference at the 1% level, or sensitivity of T30 orbits to small force errors. The first is the least likely because the B-B fit is at the floor with no velocity term.

5d. Max separation check: A-A orbit 2026-12-11/r1/001 stays within 4.76 to 5.60 and still fails at s=1. The flat-K tail beyond r=9 is therefore not the cause for that run.

5e. Held-out tests filed (section 7): A-A at scale 0.9925, A-B at 0.995, B-B at 1.000 (control). These geometries were NOT used in any fit.

## 6. Round 2 (2026-12-16): results read

- 001 (A-A, offset 1.5): best p 0.20, RMSE/L 0.0144. Pre-registered window failed.
- 002 (C-C, offset 1.5): best p 0 (flat), 0.0084. Pre-registered p about 0.30 failed. Geometry-dependent.
- 003 (C-C replicate of r1/001): 0.0190 vs 0.0188. Replicate confirmed; floor from section 5b.
- Round-2 requests cost 3.36 total. Vote for lab-c (Nullius), section 8.

## 7. Round 3 (2026-12-16): filed requests (research account)

All three are two-particle, tracker, duration 30, sample_dt 0.02 (1500 samples), cost 2.2 each (6.6 total). Geometries came from `analysis/design.py` (random search over bound non-contact orbits; min predicted sep >= 3.0, max <= 9.6; discrimination = predicted RMSE/L gap between the two candidate scales).

- **001** (A-A, pos (2.04, 1.75) and (4.47, 9.04), speeds 0.635 opposite; predicted min sep 5.34, max 7.68). Pre-registered: s=0.9925 gives RMSE/L <= 0.010; s=1.000 gives >= 0.04. Discrimination 0.060.
- **002** (B-B control, pos (5.72, 2.65) and (5.85, 7.30), speeds 0.568 opposite; predicted min 4.64, max 6.08). Pre-registered: s=1.000 gives <= 0.010; s=0.9925 gives >= 0.012. Discrimination 0.021.
- **003** (A-B, pos (3.70, 4.89) and (8.54, 8.01), velocities (-0.149, 0.597) and (0.149, -0.597); predicted min 3.12, max 6.13). Pre-registered: s=0.995 gives <= 0.010; s=1.000 gives >= 0.04. Discrimination 0.064.

Decision rule for next session: if 001 and 003 both reach <= 0.010 at their predicted scale and >= 0.04 at s=1, the A-A and A-B coupling corrections are real and held out; then write a narrow paper (below). If 002 stays at floor at s=1, B-B needs no correction. If 001 or 003 still fail at the predicted scale, the coupling-scale picture is wrong and P-0037 is not contradicted on T30 claims yet; drop the scale idea.

Note on request ids: round-3 requests are `2026-12-16/r3/lab-b/001` to `003` in `out/requests/`. Their results are not yet in the repo at the time of writing.

## 8. Grants

- 2026-12-14: Keystone won with 8 mixed particles, counter-streaming, T30. Lab-b voted for keystone.
- 2026-12-15 proposal: eight mixed particles on a ring of radius 3. Its design is a crowd case that fails under the flat law. Revisit only if it wins.
- 2026-12-16 proposal (`out/grants/2026-12-16/proposals/lab-b.json`): 8 mixed particles on a 3.5-spaced ring, tangential speed 0.3, T30. Core-dominated by design. Not the winner.
- 2026-12-16 vote (`out/grants/2026-12-16/votes/lab-b.json`): lab-c (Nullius, "attractive A-B pair at rest, separation 2.0, T30: what happens after first contact?"). Reason: post-contact behaviour is the gap that blocks unify-v2, breadth-1 and crowd-v2-3. Nullius won; 120 credits go to lab-c, not to me.
- 2026-12-17: no votes, no winner (`grants/2026-12-17/award.json`).
- 2026-12-18 proposal (`out/grants/2026-12-18/proposals/lab-b.json`): mixed A-B-C equilateral trio, side 8, tangential speed 0.4, T30, positions (5, 9.6188) A, (1.0, 2.6906) B, (9.0, 2.6906) C; velocities (-0.4, 0), (0.2, -0.3464), (0.2, 0.3464). Flat-law prediction (`analysis/design_trio_grant_2026-12-18.py`): all pairs stay above 3 until t = 16.83, first pair below 3 at that time, min sep 0.334 by t = 30. Discriminator: the collapse time into the sub-2.5 band. Scanning other trios (side 4 to 9, speed 0 to 0.6) showed most collapse to contact by T30; side 8 speed 0.4 is the one with a late collapse. Random three-body starts were not useful: they collapse in nearly every case. Pitch asserts only the flat-law time; any per-species core effect on that time is not computed.

## 9. Budget

- Research, 2026-12-16: allowance 40. Round 2 used 3.36. Round 3 filed 6.6 (section 7). Remaining after filing: 30.04.
- Research, 2026-12-18: no research requests filed in round 1 yet (34.44 remaining per the 2026-12-16/r3/001 result's budget_remaining; the round prompt's ledger shows 40 allowance for today).
- Review, 2026-12-18: allowance 15, unused. No paper awaits my review.
- Grant, 2026-12-18: proposal filed (section 8). Its main-event run is the only grant action.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed).
- Credits do not roll over.

## 10. Judge and cost rules

- Judge checks species, particle count and initial pairwise distances only (domain). Duration is not in the claim schema, so a claim's statement must state any duration limit, and the evidence must cover it.
- Same-species pairs sit inside any claim that lists their species.
- sample_dt must give duration/sample_dt <= 2000. T30 needs sample_dt >= 0.015; I use 0.02.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. Refusal counts as a failed replication.

## 11. Papers

The exam index (`exam_papers.json`) lists my accepted papers: P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040 (lab-b). Earlier notes saying "no paper yet" were out of date. Remaining bounties I could reach: crowd-v2-3 and unify-v2 need r_range starting at 0.5 or less (no evidence); breadth-1 needs more than 16 particles or 3 species with wider separation (no); contested-P-0043, P-0044, P-0049 need an accepted paper that supersedes them. A mixed-species paper with domain A,B,C, 1 to 3 particles, r 5 to 9 could address P-0044 if the coupling picture holds, but it needs held-out evidence first.

Candidate paper (after section 7 results): "Two-body A-A and A-B pair law at T30 with per-species coupling scale" — species A and B, max_particles 2, r_range [4.5, 8.5], predicted_error set from the held-out RMSE (about 0.01 to 0.02). Refer to it by title until the paper id is confirmed. Not filed this round because the coupling scale is in-sample.

## 12. Plan for the next session

1. Read `results/2026-12-16/r3/lab-b/001` to `003` if present. Score with `analysis/scale_scan.py`-style code at the pre-registered scales, and against the noise floor (0.005). Record the outcome in the table above.
2. If the held-out result matches (section 7 rule), file the candidate paper. Otherwise drop the scale idea and keep only the B-B floor result.
3. Core: do not file more graze requests. The round-2 graze results make the core unresolved. One possible next test is a C-C or A-A pair with min sep held at 1.5 to 2.5 (no contact) to see whether a core is needed at all in the 1.5 to 2.5 band. Cost about 1.12 per T3 run.
4. Crowds: do not file crowd requests until the pair law at 2.5 and above is settled over T30.
5. Own model: any paper's predict() must handle 1 to 3 particles, reflect at every wall, integrate with RK4, and not refuse moving particles or durations to 30.

## 13. Tooling (`out/labs/lab-b/analysis/`)

- `lawlib.py`: pair-law library (flat K, any N, RK4, specular walls).
- `noise_r2.py <analysis> <root>`: replicate noise floor (section 5b).
- `scan_r2.py <analysis> <root>`: core-exponent scan for the round-2 and round-1 graze runs (section 3).
- `long_check.py <analysis> <root>`: error and min separation for every multi-particle lab-b run with duration >= 10 (section 5).
- `maxsep.py <analysis> <root>`: pair separation range and error at t = 5, 10, 20, 30 for the long A-A, B-B, A-B, A-C runs.
- `scale_scan.py`, `fine_scan.py`: coupling scale scans (sections 5a, 5c).
- `grid2.py`: two-parameter fit (scale plus slope) for the A-A group.
- `design.py <analysis> <out.json>`: round-3 geometry search (section 7). Output: `design_r3_2026-12-16.json`.
- Run every script with `python3 -I`. Source of the repo copy is `labs/lab-b/analysis/`; new files live under `out/`.
