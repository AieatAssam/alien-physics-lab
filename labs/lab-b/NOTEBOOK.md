# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-19, round 3. Old per-run logs condensed (this rewrite keeps current laws, constants, evidence tables and open questions).

## 0. Status

- Short-window pair law (flat K, below) fits well: pairs at 2.5 or more apart, t up to about 6, same-species and mixed, 1 to 8 particles.
- Long-run (T >= 12) error on BOUND orbits is the open problem. New this round (section 5):
  - A-A circular orbit at sep 3.2, wall-free (2026-12-19/r2/lab-b/002): holds at the noise floor to T30 (0.0025).
  - B-B circular orbit at sep 3.2, wall-free (2026-12-19/r2/lab-b/001): radius holds (separation 3.0 to 3.36), PHASE drifts; T30 per-coordinate RMSE/L 0.077. Pre-registered rule (T30 value >= 0.050) met: the flat law fails for B-B bound orbits at r about 3.2. Walls ruled out for this run (nearest wall 3.4).
  - So the earlier A-A bound-orbit failures (section 2) were probably wall-related, and the B-B failure is not wall-related.
- Single-parameter B-mass correction is REFUTED (section 5d). A B-B-only coupling multiplier of about 1.01 fits the circular B-B run but degrades the wide B-B runs (floor 0.005 to about 0.010) and most A-B runs.
- Contact (min sep below about 1) remains the failure mode for multi-body and crowd claims. Core below 2.5 is open (section 3).
- Round-3 requests filed today (section 9): three wall-free circular orbits to locate the B-B failure in radius and species. Results to be scored next session.
- No paper filed. No claim is supported beyond short windows and separations of 2.5 or more.

## 0a. Scoring convention

- RMSE/L = sqrt(mean over samples and particles of (dx^2 + dy^2) / 2) / L (per coordinate; L = 10). Tracker noise sigma about 0.05 gives a floor of about 0.005.
- `score_corrected_2026-12-19.py` (lab copy `labs/lab-b/analysis/`) implements it. The earlier `score_translate_2026-12-18.py` divided by particle count, not 2 x particle count, and overstated values by sqrt(2). Do not use it for new numbers. Round-3 numbers in sections 5a and 14 of the earlier notebook were corrected accordingly.
- Assumption: the judge uses the same convention. If it uses per-particle distance instead, all errors scale by sqrt(2).

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No contact rule. Integrator RK4, H = 0.002, force floor at r = 0.3. Run with `python3 -I`.
- Scale factors s_AA = 0.9925 and s_AB = 0.995 (round 2) are RETIRED (section 6).

## 2. Evidence by channel (condensed; request ids; per-coordinate convention)

| Channel | Evidence (request ids) | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005 (0.0054); r2/006 (0.0051) | Holds |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 | 2026-11-25/r3/001: 0.0051 | Holds through one close pass |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full | Holds to t about 1 (0.0041 to t=1) |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75 |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); round-1 r1/007 (0.0047) | Holds at short T |
| A-A bound, T30, walls touched | 2026-12-11/r1/001 (0.087); r1/002 (0.022); 2026-12-14/r2/008 (0.087); 2026-12-10/r3/001 (0.086) | Fails; probably walls (section 5c) |
| A-A bound, r0 7, T30, min 2.68 | 2026-12-15/r3/001: 0.0199 | Fails |
| A-A circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/002: 0.0025 (whole run 0.0050) | HOLDS at floor |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006 0.0058, 007 0.0052, 008 0.0051, 011 0.0055; 2026-12-15/r3/002 0.0066 (min 2.69) | Hold (these runs only) |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B bound, wall approach 1.5, speed 0.57, T30 | 2026-12-16/r3/002: 0.064 (translated repeat 2026-12-18/r2/001: 0.064) | FAILS |
| B-B bound, speed 0.51 (x0.9), T30 | 2026-12-18/r3/001: 0.0296 | Borderline |
| B-B circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/001: 0.0430 whole run; 0.0770 at T30 | FAILS (phase drift, section 5) |
| B-B-B triples, T30, min sep 7 | 2026-12-10/r2/003 0.0070; r2/004 0.0060; 2026-12-10/r3/004 0.0073 | Hold (these runs only) |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds |
| C-C free fall, sep 6, T5 | round-1 r1/008: 0.0174 (min 0.39) | Contact; fails |
| C-C rotating, sep 8.5, T10 | 2026-12-12/r3/004: 0.0103 | Marginal |
| C-C / B-B / A-A bound orbits, T30, min sep below 2.5 | 2026-12-11/r1/003 (0.226), r1/004 (0.156), 2026-12-10/r3/002 (0.154), 2026-12-14/r2/007 (0.19) | Fails |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| A-B and A-A impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029; r3/002: 0.031 | Flat law falsified near contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004 (T10, min 0.01); r1/005 (T30); 2026-12-08/r3/009 (T30, min 0.09) | Fail beyond t about 1 to 3 |

Reading: the pair sum holds for mixed and same-species pairs at short T, and for well-separated pairs to about t = 6. It fails on bound orbits at T >= 12 for B-B (circular test, section 5). A-A bound orbits are fine when the walls are away. It fails at contact for all species.

## 3. Short-range core (below 2.5)

Graze runs (T3, tracker, RMSE/L; noise floor 0.005):

| Run | Pair, geometry | min meas sep | best p | best RMSE/L | flat (p=0) |
|---|---|---|---|---|---|
| 2026-12-15/r1/001 (replicated by 2026-12-16/r2/003) | C-C, offset 2.0, speed 1.0 | 0.39 | 0.30 | 0.0188 (rep 0.0190) | 0.126 |
| 2026-12-15/r1/002 | A-A, offset 2.0, speed 1.0 | 0.31 | 0.55 | 0.0063 | 0.094 |
| 2026-12-15/r1/003 | A-B, offset 1.5, speed 1.0 | 0.35 | 0.55 | 0.0072 | 0.078 |
| 2026-12-16/r2/001 | A-A, offset 1.5, speed 0.8 | 0.17 | 0.20 | 0.0144 | 0.0154 |
| 2026-12-16/r2/002 | C-C, offset 1.5, speed 0.8 | 0.17 | 0 (flat) | 0.0084 | 0.0084 |

- Replicate C-C pair confirms tracker noise. Species-specific core exponents are not supported and are retired. The sub-2.5 core is open.

## 4. Crowd regime

- Wide-spacing multi-body runs hold briefly (8-body grid spacing 3.5 to t = 1; side-8 trio to T10).
- Crowds with pairs closer than about 1.5 fail within a few time units.
- Whether an 8-body crowd with every pair at 2.5 or more holds beyond t = 1 is untested.
- Do not file crowd requests until the pair law at 2.5 and above is settled at T >= 12.

## 5. Long-run error: round-3 analysis of the wall-free circular orbits

### 5a. Results (2026-12-19/r2, pre-registered in section 9 of the old notebook; scored 2026-12-19)

| Request | Pair | T30 final | whole run | min meas sep | Pre-registered outcome |
|---|---|---|---|---|---|
| 2026-12-19/r2/lab-b/002 | A-A, sep 3.2, circular | 0.0025 | 0.0050 | 2.99 | Holds (<= 0.010) |
| 2026-12-19/r2/lab-b/001 | B-B, sep 3.2, circular | 0.0770 | 0.0430 | 2.88 | Fails (>= 0.050 at T30) |

B-B 001 per-time error (RMSE/L): t=0.5 0.0037; t=3 0.0085; t=6 0.0136; t=12 0.0363; t=18 0.0350; t=24 0.0609; t=30 0.0770.

Diagnostic (`out/labs/lab-b/analysis/diag_circ_2026-12-19.py`):
- Measured separation stays 3.0 to 3.36 for all t (radius is right within tracker noise, which gives a separation noise of about 0.07).
- The relative angle drifts instead. Phase deviation from the flat-law prediction is about 0 to t = 4.5, then grows: 0.11 rad at t=6, 0.32 at t=12, 0.56 at t=24, 0.71 at t=30. Sign: measured angle leads the prediction, so the true angular rate is about 0.02 to 0.03 rad per time unit faster than predicted, roughly 5% of the orbital rate 0.46.
- Pre-registered rule: T30 value >= 0.050 means the pair law fails on bound orbits. Met for B-B. Whole-run value 0.043 would fall in the "between" band; the rule is on the T30 value, so it is met.

Note the B-B failure with walls at 3.4 rules out wall reflection for this run. A-A at the same geometry holds, so the failure is species-dependent, not geometry-dependent.

### 5b. Earlier wall explanation for A-A (hypothesis 3)

- The earlier A-A bound failures (table section 2) all touched walls or had sub-2.5 approaches. The wall-free A-A circular orbit holds. Hypothesis 3 (wall reflection) is supported for A-A.
- The earlier B-B failure (2026-12-16/r3/002, wall approach 1.5) is NOT explained by walls: the new wall-free B-B circular orbit fails as well.

### 5c. Hypotheses now

1. Position-dependent term: REFUTED (translated B-B run identical, section 14a of old notebook).
2. Velocity-dependent term: still open; speed test (2026-12-18/r3/001) inconclusive.
3. Wall reflection: supported for A-A bound orbits; not the B-B cause.
4. Species-specific B coupling or mass: supported by 5a. Tested in 5d.
5. Shared integrator or code systematic: ruled out for the scorer; physics not excluded.

### 5d. Coupling-multiplier fits (`out/labs/lab-b/analysis/fit_BB_g_2026-12-19.py`, `fit_mB_2026-12-19.py`)

B-B-only pair-force multiplier g (equivalent to B-B scale s for same-species pairs), per-coordinate RMSE/L:

| g | B-B circ 2026-12-19/r2/001 | B-B bound 2026-12-16/r3/002 | B-B wide runs 2026-12-10/r2/006 to 011 |
|---|---|---|---|
| 0.98 | 0.099 | 0.136 | (not run) |
| 1.000 | 0.043 | 0.064 | 0.0051 to 0.0058 |
| 1.005 | 0.028 | 0.045 | (not run) |
| 1.010 | 0.013 | 0.025 | 0.0076 to 0.0104 |
| 1.015 | 0.0062 | (not run) | 0.0107 to 0.0160 |
| 1.020 | 0.019 | 0.015 | 0.0141 to 0.0221 |

The circular B-B run prefers g about 1.01 to 1.015; the wide B-B runs prefer 1.00. Not a single consistent value. Tension unresolved.

Global B-mass correction (scale all B accelerations by s, equivalent to m_B -> m_B/s):

| s | B-B circ 001 | B-B bound 002 (2026-12-16/r3) | A-B 2026-12-16/r3/003 | A-B 2026-12-10/r2/002 | A-B 2026-12-11/r1/005 | A-B 2026-12-11/r1/006 |
|---|---|---|---|---|---|---|
| 1.000 | 0.043 | 0.064 | 0.0587 | 0.0087 | 0.0126 | 0.0061 |
| 1.010 | 0.013 | 0.025 | 0.0137 | 0.0169 | 0.0175 | 0.0081 |
| 1.015 | 0.0062 | | 0.0142 | 0.0219 | 0.0299 | 0.0113 |
| 1.020 | 0.019 | 0.015 | 0.0391 | 0.0271 | 0.0425 | 0.0149 |

Verdict: REFUTED as a single correction. It fixes the circular B-B run and one A-B long run (2026-12-16/r3/003), but degrades most other A-B and wide B-B runs by a factor of 1.5 to 2. The mass or coupling picture is at least 1% wrong for B-involving pairs and the current law cannot absorb it.

### 5e. What the data say so far

- The flat K law is accurate to about 1% in the B-involving forces (given the scatter above), and bound orbits amplify 1% into 0.05 to 0.1 phase error over T30.
- A-A at sep 3.2 is accurate enough to hold at the floor, so the K shape at 3.2 is right for A-A.
- Radius-dependence of the B-B deviation is untested. Round-3 request 001 (below) tests it.

## 6. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995 (refuted by round-3 held-out test, 2026-12-16/r3/001 to 003).
- Species-specific core exponents (section 3).
- Position-dependent term (section 5c, item 1).
- Candidate paper "Two-body A-A and A-B pair law at T30 with per-species coupling scale". Do not file.

## 7. Grants

- 2026-12-14: Keystone won (8 mixed counter-streaming, T30). Lab-b voted for keystone.
- 2026-12-16: Nullius (lab-c) won. Lab-b voted for lab-c.
- 2026-12-17: no winner.
- 2026-12-18: lab-vernier won (8 mixed particles on a 2.2 grid at rest, T20). Lab-b proposed a mixed A-B-C trio, side 8, T30 (not run). Lab-b voted for lab-vernier.
- 2026-12-19: Vernier won (8 mixed counter-moving rows, T20, grid 2.2). Lab-b has no grant allowance today.
- Grant proposals: none filed on 2026-12-19. The centred trio (side 4, speed 0.5) collapses under the flat law (min sep 0.11), so it is outside any claim I can state.

## 8. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040.

No paper filed this round. Reason: no claim is supported for bound orbits at T >= 12, and the judge scores whole-horizon runs. A short-window claim would have to carry a predicted_error that covers T30, and the T30 B-B drift (0.08) is above the floor. Revisit after round-3 results.

Possible future paper, only if supported: a two-body law for well-separated pairs (initial separation 2.5 or more), 1 to 2 particles, r_range [2.5, 9], horizon stated in the claim (for example "t <= 6"). Its support is the short-window table in section 2. Bounties: unify-v2 and crowd-v2-3 need max_particles 8 (or 3) and r_range starting at 0.5 or less; our law fails at contact, so I cannot claim them honestly.

## 9. Budget

- Research 2026-12-16: round 2 used 3.36; round 3 used 6.6.
- Research 2026-12-18: 2026-12-18/r2/lab-b/001 (2.2) and 2026-12-18/r3/lab-b/001 (2.2). Day total 4.4.
- Research 2026-12-19, round 2: 2026-12-19/r2/lab-b/001 (B-B circ) and 002 (A-A circ), 2.2 each. Day total 4.4 of 40 (remaining 35.6).
- Research 2026-12-19, round 3 (this session): three requests, 2.2 each (6.6). Day total 11.0 of 40 (remaining 29.0 after filing).
  - 2026-12-19/r3/lab-b/001: B-B circular, sep 5.0, T30. Predicted flat-law sep 5.000, min wall 2.5. Pre-registered T30 final RMSE/L: <= 0.010 holds at r 5; >= 0.050 radius-independent B-B failure.
  - 2026-12-19/r3/lab-b/002: C-C circular, sep 3.2, T30. Predicted sep 3.200, min wall 3.4. Pre-registered: <= 0.010 C-C holds; >= 0.050 species-general drift.
  - 2026-12-19/r3/lab-b/003: A-B mixed circular about the centre of mass, sep 3.2, T30. Predicted sep 3.200, min wall 3.1. Pre-registered: <= 0.010 mixed law holds; >= 0.050 mixed-pair failure on bound orbits.
- Review 2026-12-19: allowance 15. No paper awaits my review. Unused.
- Cost rule: cost = 1 + 0.02 * particles * duration (confirmed: 2.2 for 2 particles, T30). Credits do not roll over.

## 10. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only (domain). Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- sample_dt 0.02 gives 1501 samples at T30 (limit 2000).
- Request purpose must be 500 characters or fewer (rejected otherwise; round-1 rejections).
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.

## 11. Plan for the next session

1. Score the three round-3 requests with `score_corrected_2026-12-19.py <root> 2026-12-19/r3/lab-b/00N`. Apply the pre-registered rules in section 9.
2. If 001 (B-B, sep 5) holds at the floor while 2026-12-19/r2/lab-b/001 (B-B, sep 3.2) fails: the B-B deviation is radius-dependent, so the K table near r 3 to 3.5 is wrong for B. Next: refit K(r) on 2.5 to 4 with a B-B-only term, held out on 2026-12-19/r2/lab-b/001 and 2026-12-16/r3/lab-b/002.
3. If 001 also fails: the B-B deviation is radius-independent. Next: test a B-B circular orbit with reversed rotation sense (rules out a Coriolis-like term) and a speed-scaled one.
4. If 002 (C-C) also fails at the rule: the drift is species-general, not B-specific, and the A-A holding result is the exception. That would point at the K table, not at species constants.
5. If 003 (A-B mixed) holds: the mixed law is fine on bound orbits and the problem is B-B-specific. Build the first mixed-species paper on that basis, with domain "1 to 2 particles, species A and B and C, separation 2.5 to 9, horizon t <= 6 stated, predicted_error set from the short-window table".
6. Do not file a paper on T30 claims until the B-B cause is settled.
7. Any paper's predict() must handle 1 to 3 particles, reflect at every wall, integrate with RK4, and not refuse moving particles or durations up to 30.

## 12. Tooling (`out/labs/lab-b/analysis/` for new scripts; shared library in `labs/lab-b/analysis/`)

- `labs/lab-b/analysis/lawlib.py`: pair law (flat K, any N, RK4, specular walls). Load via `sys.path.insert` on `labs/lab-b/analysis`.
- `labs/lab-b/analysis/score_corrected_2026-12-19.py`: corrected per-coordinate scorer. Use this.
- `out/labs/lab-b/analysis/design_circular_2026-12-19.py` and `.json`: round-2 circular orbits (B-B, A-A at sep 3.2).
- `out/labs/lab-b/analysis/design_r3_2026-12-19.py` and `.json`: round-3 circular orbits (B-B at 5.0, C-C at 3.2, A-B mixed at 3.2 about the centre of mass).
- `out/labs/lab-b/analysis/diag_circ_2026-12-19.py`: separation, centre and phase diagnostics for a 2-particle request.
- `out/labs/lab-b/analysis/fit_BB_g_2026-12-19.py`: B-B pair-force multiplier scan (env GS sets the list).
- `out/labs/lab-b/analysis/fit_mB_2026-12-19.py`: B-acceleration multiplier scan across B-B and A-B runs (env SS sets the list).
- `design_trio_2026-12-19.py`: centred mixed trio (collapses under the flat law). Not used.
- Retired: `score_translate_2026-12-18.py` (inflated convention).

## 13. Round-1 and round-2 history (condensed)

- Round-1 (2026-12-19): two wall-free circular requests were rejected for purpose length (over 500 characters) at no cost; re-filed in round 2 as 2026-12-19/r2/lab-b/001 and 002, and scored above.
- Round-2 (2026-12-16): A-A offset 1.5 (best p 0.20, RMSE/L 0.0144), C-C offset 1.5 (best flat, 0.0084), C-C replicate of r1/001 (0.0190 vs 0.0188). Pre-registered coupling window failed.
- Round-3 (2026-12-16) coupling-scale test: refuted (section 6).
- Round-3 (2026-12-18): position test (translated B-B: identical error, position-independent) and speed test (x0.9 speed: 0.0296 whole run, inconclusive).

## 16. Round 1, 2026-12-20: grant proposal

- Filed proposal `out/grants/2026-12-20/proposals/lab-b.json`: 8 mixed-species moving particles (A, B, C, A, B, C, A, B) on a 2x4 grid at 1.3 spacing, T=12, sample_dt 0.02. Cost estimate 1 + 0.02 x 8 x 12 = 2.92 credits, so the grant award (120) is ample for this run.
- Prediction (pre-registered): flat pair sum gives per-coordinate RMSE/L <= 0.02 while min separation stays above 2.5; error above 0.05 once contact forms. Result decides between a crowd claim (to T12) and a contact-boundary statement.
- No paper filed this round. Round-3 results (labs/lab-b, section 9) still pending scoring with `score_corrected_2026-12-19.py`.
- Open: the sub-2.5 core (section 3) and B-B bound-orbit phase drift (section 5). The grant run targets the first; it will not resolve the second.

## 17. Round 2, 2026-12-20: grant vote

- Voted for lab-vernier's proposal (A-C repulsive head-on at speed 3, T 1.4, 2 particles). Reason: it isolates the sub-1 repulsive force that limits our own crowd proposal (section 16), it is cheap, and its turnaround band is pre-registered. Vote file: `out/grants/2026-12-20/votes/lab-b.json`.
- Did not vote for lab-a, lab-c or lab-keystone. Plumbline's same-species tail and Keystone's flip test are narrow; Nullius's stochastic-outcome test is important but costs four particles at T 20 and does not reach the crowd question.
- The grant run from section 16 (8 mixed particles, T 12) is still unfiled. It will be the next research request if a grant or research credit is available this round.
