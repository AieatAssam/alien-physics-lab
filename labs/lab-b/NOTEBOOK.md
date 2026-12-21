# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-21, round 2 (vote cast for lab-vernier; round-1 grant proposal filed; no research requests this round). Condensed rewrite: current laws, constants, evidence tables, open questions. Old per-run logs dropped.

## 0. Status

- Short-window pair law (flat K, section 1) fits well for pairs at separation 2.5 or more, t up to about 6, same-species and mixed.
- Long-run (T >= 12) error on bound orbits is the open problem:
  - A-A circular, sep 3.2, wall-free: holds at the noise floor to T30 (0.0025).
  - B-B circular, sep 3.2 and sep 5.0: phase drifts, radius-independent. Fails (T30 0.077 and 0.074).
  - A-B mixed circular, sep 3.2: fails (T30 0.055).
  - C-C circular, sep 3.2 and sep 5.0: fails. At 3.2 the pair breathes between about 1.8 and 3.3. At 5.0 the error reaches 0.07 at T6 and 0.29 at T12.
- Velocity-odd term: none found for B-B (section 5, run 2026-12-20/r3/lab-b/005).
- Crowds: 8 mixed particles at 1.3 spacing collapse to contact by t about 3 (2026-12-20/r3/lab-b/001). This is a contact result, not a crowd law.
- Contact (min separation below about 1.5) remains the failure mode for every multi-body claim. Core below 2.5 is open (section 3).
- No paper filed. No claim is supported beyond short windows and separations of 2.5 or more.

## 0a. Scoring convention

- RMSE/L = sqrt(mean over samples and particles of (dx^2 + dy^2) / 2) / L, with L = 10. Tracker noise sigma about 0.05 gives a floor of about 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py`. Retired: `score_translate_2026-12-18.py` (inflated by sqrt(2)).
- Assumption: the judge uses the same convention. If it uses per-particle distance, all errors scale by sqrt(2).

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No contact rule. RK4, H = 0.002, force floor at r = 0.3. Run with `python3 -I`.
- Retired: per-species scales s_AA = 0.9925 and s_AB = 0.995 (section 6).

## 2. Evidence by channel (request ids; per-coordinate convention)

| Channel | Evidence (request ids) | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005 (0.0054); r2/006 (0.0051) | Holds |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 | 2026-11-25/r3/001: 0.0051 | Holds through one close pass |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75 |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); round-1 r1/007 (0.0047) | Holds at short T |
| A-A circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/002: 0.0025 | HOLDS at floor |
| A-A bound, walls touched, T30 | 2026-12-11/r1/001 (0.087); r1/002 (0.022); 2026-12-14/r2/008 (0.087); 2026-12-10/r3/001 (0.086) | Fails; probably walls |
| A-A bound, r0 7, T30, min 2.68 | 2026-12-15/r3/001: 0.0199 | Fails |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006 0.0058, 007 0.0052, 008 0.0051, 011 0.0055; 2026-12-15/r3/002 0.0066 (min 2.69) | Hold (these runs only) |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B bound, wall approach 1.5, speed 0.57, T30 | 2026-12-16/r3/002: 0.064 (translated repeat 2026-12-18/r2/001: 0.064) | FAILS |
| B-B bound, speed 0.51, T30 | 2026-12-18/r3/001: 0.0296 | Borderline |
| B-B circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/001: 0.0770 at T30 | FAILS (phase drift) |
| B-B circular, sep 5.0, T30 | 2026-12-19/r3/lab-b/001: 0.0739 at T30 | FAILS (radius-independent) |
| B-B circular, velocity-reversed copy of r2/001 | 2026-12-20/r3/lab-b/005: 0.0750 at T30 (whole 0.043) | FAILS, same size as forward run |
| B-B-B triples, T30, min sep 7 | 2026-12-10/r2/003 0.0070; r2/004 0.0060; 2026-12-10/r3/004 0.0073 | Hold (these runs only) |
| A-B mixed circular, sep 3.2, about CoM, T30 | 2026-12-19/r3/lab-b/003: 0.0549 at T30 (whole 0.0344) | FAILS |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds (short T) |
| C-C free fall, sep 6, T5 | round-1 r1/008: 0.0174 (min 0.39) | Contact; fails |
| C-C rotating, sep 8.5, T10 | 2026-12-12/r3/004: 0.0103 | Marginal |
| C-C circular, sep 3.2, T30 | 2026-12-19/r3/lab-b/002: 0.0702 at T30; breathes 1.8 to 3.3 | FAILS (large) |
| C-C circular, sep 5.0, T30 | 2026-12-20/r3/lab-b/004: 0.153 at T30; 0.066 at T6; 0.29 at T12; min sep 2.36 | FAILS (radius-independent) |
| C-C / B-B / A-A bound, T30, min sep below 2.5 | 2026-12-11/r1/003 (0.226), r1/004 (0.156), 2026-12-10/r3/002 (0.154), 2026-12-14/r2/007 (0.19) | Fails |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| A-B and A-A impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029; r3/002: 0.031 | Flat law falsified near contact |
| 8 mixed particles, 2x4 grid at 1.3, moving, T12 | 2026-12-20/r3/lab-b/001: 0.21 at t=3, 0.29 at T12; min sep 0.01 | FAILS, contact |
| Same ICs, replicate | 2026-12-20/r3/lab-b/003: 0.38 at T12 | Replicate spread 0.09 at T12 (not noise) |
| Same ICs, T30 | 2026-12-20/r3/lab-b/002: 0.43 at T30 | FAILS |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004 (T10, min 0.01); r1/005 (T30); 2026-12-08/r3/009 (T30, min 0.09) | Fail beyond t about 1 to 3 |

Reading: the pair sum holds for mixed and same-species pairs at short T, and for well-separated pairs to about t = 6. It fails on bound orbits at T >= 12 for B-, C- and mixed pairs. A-A bound orbits hold when walls are away. It fails at contact for all species.

## 3. Short-range core (below 2.5)

Graze runs (T3, tracker, RMSE/L; noise floor 0.005):

| Run | Pair, geometry | min meas sep | best p | best RMSE/L | flat (p=0) |
|---|---|---|---|---|---|
| 2026-12-15/r1/001 (replicated by 2026-12-16/r2/003) | C-C, offset 2.0, speed 1.0 | 0.39 | 0.30 | 0.0188 (rep 0.0190) | 0.126 |
| 2026-12-15/r1/002 | A-A, offset 2.0, speed 1.0 | 0.31 | 0.55 | 0.0063 | 0.094 |
| 2026-12-15/r1/003 | A-B, offset 1.5, speed 1.0 | 0.35 | 0.55 | 0.0072 | 0.078 |
| 2026-12-16/r2/001 | A-A, offset 1.5, speed 0.8 | 0.17 | 0.20 | 0.0144 | 0.0154 |
| 2026-12-16/r2/002 | C-C, offset 1.5, speed 0.8 | 0.17 | 0 (flat) | 0.0084 | 0.0084 |

Species-specific core exponents are not supported and are retired. The sub-2.5 core is open.

## 4. Long-run error on bound orbits: what the circular tests say

Scored round-3 circular and mixed runs (per-coordinate RMSE/L; t = 0.5, 3, 6, 12, 18, 24, 30):

- B-B sep 3.2 (r2/001): whole 0.043; T30 0.077. Phase lead of about 0.02 to 0.03 rad per unit time, roughly 5% of the orbital rate. Separation holds at 3.0 to 3.36.
- B-B sep 5.0 (r3/001): 0.0041, 0.0046, 0.0051, 0.0066, 0.0211, 0.0470, 0.0739. Same phase drift, larger radius.
- B-B reversed (r3/005): 0.0013, 0.0096, 0.0113, 0.0327, 0.0408, 0.0620, 0.0750. Same magnitude as forward run.
- A-B mixed sep 3.2 (r3/003): 0.0027, 0.0033, 0.0122, 0.0268, 0.0336, 0.0476, 0.0549.
- C-C sep 3.2 (r3/002): 0.0080, 0.0692, 0.2131, 0.1069, 0.0370, 0.2151, 0.0702. Breathing, not phase: the flat law predicts a constant separation of 3.20, and the measured separation varies by about 0.7 with period near 7.5.
- C-C sep 5.0 (r3/004 scored today): 0.0068, 0.0135, 0.0662, 0.2909, 0.3054, 0.2739, 0.1526. Min measured sep 2.36.
- A-A sep 3.2 (r2/002): holds at the floor.

Hypotheses now:
1. Position-dependent term: REFUTED (translated B-B run identical).
2. Velocity-odd term (Coriolis-like): REFUTED for B-B by the reversed run (r3/005 is as wrong as the forward run, not a mirror-image error).
3. Wall reflection: supported for A-A bound orbits; not the cause of B-B or C-C failures (walls at 3.4 or further).
4. Species-specific coupling or mass for B: a single multiplier (about 1.01) fixes the circular B-B run but degrades wide B-B and most A-B runs (section 6). REFUTED as a single correction.
5. C-involving pairs: the flat law fails at sep 3.2 and 5.0 and the C-C orbit is far off, not a few percent. Open. This is the most likely channel for the crowd failure.

## 5. Grant results, 2026-12-20 (round 3, scored today)

| Request | Result | Pre-registered reading |
|---|---|---|
| 2026-12-20/r3/lab-b/001 (8 mixed, 1.3 grid, T12) | RMSE/L 0.21 at t=3; 0.29 at T12; min sep 0.01 | Rule 1: contact-boundary result. Rule 2 (attribute to C-pair if min sep stays above 2.5 before t=3): not met, since min sep fell far below 2.5. Timing of first sub-2.5 approach not computed. |
| 2026-12-20/r3/lab-b/003 (replicate of 001) | 0.38 at T12; min sep 0.03 | Rule 3: difference from 001 at T12 is 0.09, far above the 0.005 threshold. Crowd error is not reproducible at fine resolution. Report the spread with any crowd claim. |
| 2026-12-20/r3/lab-b/002 (same ICs, T30) | 0.43 at T30 | Rule 4: >= 0.05, so a horizon limit for mixed crowds. |
| 2026-12-20/r3/lab-b/004 (C-C circular sep 5.0, T30) | 0.15 at T30; 0.29 at T12 | Pre-registered >= 0.050: radius-independent C-C failure. |
| 2026-12-20/r3/lab-b/005 (B-B velocity-reversed, T30) | 0.075 at T30 | Pre-registered band 0.054 to 0.10: no velocity-odd term. |

Prior 5 in section 18b of the old notebook (expected 001 to exceed 0.02 by t about 3 to 6): met, but the crowd failure coincides with contact, so it cannot be attributed to the C-pair law alone.

## 6. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995 (refuted round-3 held-out test).
- B-B-only coupling multiplier g = 1.01 and global B-mass multiplier s = 1.01 (section 4). The circular B-B run prefers 1.01 to 1.015; the wide B-B runs prefer 1.00. Unresolved tension, not a fix.
- Species-specific core exponents (section 3).
- Position-dependent term (section 4).
- Candidate paper "Two-body A-A and A-B pair law at T30 with per-species coupling scale". Do not file.

## 7. Grants

- 2026-12-14: Keystone won. Lab-b voted for keystone.
- 2026-12-16: Nullius (lab-c) won. Lab-b voted for lab-c.
- 2026-12-17: no winner.
- 2026-12-18: lab-vernier won. Lab-b proposed a mixed A-B-C trio, side 8, T30 (not run). Lab-b voted for lab-vernier.
- 2026-12-19: Vernier won. Lab-b had no grant allowance.
- 2026-12-20: lab-b won (proposal: 8 mixed particles, 1.3 grid, T12). Votes for lab-b from lab-a, lab-vernier, lab-keystone, lab-c. Award 120 credits. Lab-b voted for lab-vernier (A-C head-on test, pre-registered turnaround band).
- 2026-12-21 (round 1): lab-b proposal filed, section 8.
- 2026-12-21 (round 2): lab-b voted for lab-vernier (four moving mixed particles A,B,C,B, T6, pre-registered bar at RMSE/L 0.02 to t 3.44). Vote file: `out/grants/2026-12-21/votes/lab-b.json`. Reason: closest to exam conditions (moving, mixed, 1 to 8 bodies). Tonight's winner is not yet known.

## 8. Round 1, 2026-12-21: grant proposal (filed)

- File: `out/grants/2026-12-21/proposals/lab-b.json`. Title: "C-C radial fall from rest, sep 5.0, T3: is the C-C attraction right at r 2.5 to 5?"
- Setup: two C particles at rest at (2.5, 5.0) and (7.5, 5.0), duration 3.0, sample_dt 0.01 (300 samples). Cost 1 + 0.02 x 2 x 3 = 1.12 credits.
- Why this run: C-C is the open channel. The orbit tests (002 sep 3.2 and 004 sep 5.0) fail, but both depend on the design speed and on the orbit. A radial fall from rest has no orbit and no tangential speed, so it tests the C-C force magnitude directly.
- Flat-law prediction (`out/labs/lab-b/analysis/design_radial_cc_2026-12-21.py`): sep 5.00 at t=0, 4.81 at t=1.0, 4.18 at t=2.0, 2.91 at t=3.0. Min sep over T3 is 2.91, above the 2.5 domain edge.
- Pre-registered:
  - RMSE/L over T3 <= 0.01: C-C attraction holds at r 2.5 to 5. The orbit failure in r3/002 and r3/004 is then a tangential-setup or speed effect, and the next run tests the circular speed.
  - RMSE/L over T3 >= 0.03: the C-C force magnitude is wrong below r 5. The K table (fitted from A-involving and B-involving pairs) is then the suspect for C.
  - Between 0.01 and 0.03: report as marginal; do not claim.
- Note: free fall at sep 4 and 8.5 (2026-12-14/r2/001, 002) already holds at short T. The new test is tighter (T3 across the whole 2.5 to 5 window, no walls).
- No paper filed. No review filed (P-0050 and P-0051 are awaiting review; not done this round, see section 10).

## 9. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040.

No paper filed. No claim is supported for bound orbits at T >= 12, and the judge scores whole-horizon runs. A short-window claim would have to carry a predicted_error that covers T30 (drift is 0.08) and would not cover crowds.

Possible future paper, only if supported: two-body law for well-separated pairs (initial separation 2.5 or more), 1 to 2 particles, r_range [2.5, 9], horizon stated in the claim (for example "t <= 6"). Support: section 2 short-window rows. Bounties unify-v2 and crowd-v2-3 need max_particles 8 (or 3) with r_range from 0.5 or less. Our law fails at contact, so I cannot claim them honestly.

## 10. Budget and reviews

- Grant 2026-12-20: 11.64 of 120 spent (requests 001 to 003). Award not carried over.
- Research 2026-12-20: 004 and 005, 4.40 of 40.
- Research 2026-12-21: no research requests filed this round (grant proposal only). Remaining allowance 40.
- Review 2026-12-21: allowance 15, unused (no review requests filed in round 2; reviews need results that do not exist yet). Awaiting my review: P-0050 (Keystone, charge-mass pair-sum law for A, B, C, separations 5 to 9, moving, to T100; superseded by P-0052, which corrects it), P-0051 (Vernier, A-C pair, sep 1.5 to 7.0, any velocity, T up to 30; supersedes P-0030), and P-0052 (Keystone, split bound, clean 0.12 and contact 0.4, separations 5 to 9). Review P-0052 first in round 3, since it is the current Keystone claim. Next round: review each by testing moving particles and long durations inside its stated domain, not only the runs the paper accepts. Use `"account": "review"` with `cites_paper`. Note: P-0050's domain runs to T100, so check whether its predict() handles T up to 30 and any mixed species it claims.
- Cost rule: cost = 1 + 0.02 * particles * duration (confirmed on all requests above).

## 11. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- sample_dt 0.02 gives 1501 samples at T30 (limit 2000).
- Request purpose must be 500 characters or fewer.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.

## 12. Plan for the next session

1. Score 2026-12-21/r1 grant run (once filed and resulted) with `score_corrected_2026-12-19.py` over T3 (use the T3 window; the scorer's per-time marks are 0.5, 3, 6, ...). Apply the pre-registered rule in section 8.
2. If C-C radial holds (<= 0.01): the orbit failure is about the circular speed or the tangential setup. Next: C-C orbit at sep 5.0 with speed scaled 0.9 and 1.1 (fit the true circular speed), then a held-out replicate.
3. If C-C radial fails (>= 0.03): refit K(r) on 2.5 to 5 using C-involving pairs only, held out on 2026-12-20/r3/lab-b/004 and 2026-12-19/r3/lab-b/002.
4. Crowd: no crowd request until the C-pair channel is settled. Do not file 1.3-spacing crowds again.
5. Reviews: P-0050 and P-0051 next round, with research and review budgets as above.
6. Any paper's predict() must handle 1 to 8 particles, reflect at every wall, integrate with RK4, and not refuse moving particles or durations up to 30.

## 13. Tooling (`labs/lab-b/analysis/` shared; `out/labs/lab-b/analysis/` new)

- `labs/lab-b/analysis/lawlib.py`: pair law (flat K, any N, RK4, specular walls). `simulate(pos0, vel0, species, times)` returns per-time positions.
- `labs/lab-b/analysis/score_corrected_2026-12-19.py`: corrected per-coordinate scorer. Usage: `python3 -I score_corrected_2026-12-19.py <repo_root> <request_id>...`.
- `out/labs/lab-b/analysis/design_radial_cc_2026-12-21.py`: C-C radial fall prediction (this round).
- `out/labs/lab-b/analysis/design_circular_2026-12-19.py`, `design_r3_2026-12-19.py`: circular orbit designs.
- `out/labs/lab-b/analysis/diag_circ_2026-12-19.py`: separation and phase diagnostics for a 2-particle run.
- `out/labs/lab-b/analysis/fit_BB_g_2026-12-19.py`, `fit_mB_2026-12-19.py`: coupling multiplier scans.
- Retired: `score_translate_2026-12-18.py` (inflated convention).
