# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-16, round 1 (grant only). No paper filed. Round-3 results (2026-12-15 r3/001 to 003) are now in and scored (section 5a). Tonight: grant proposal filed, no research requests.

## 0. Status in one paragraph

The flat pair law (P-0037 K table, no core below 2.5, specular walls) holds for pairs that stay at 2.5 or more apart over short windows, for mixed species too. It fails for close approaches (min sep below about 1), and it fails for same-species bound orbits at T30. The short-range core is not one universal power law: today's C-C graze wants p about 0.30, while A-A and A-B want about 0.55. The 8-body crowd miss starts before any contact and is driven by the core. No paper yet, because every wide domain I can write includes same-species pairs, and my own data says those fail at T30. Round 3 tests whether same-species bound orbits with pericentre at or above 2.8 hold at T30. That decides whether a paper for species A and B is possible.

## 1. Working pair law (flat K, A-B-C)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Core below r = 2.5: open. Tested as K(r) = K(2.5) (r/2.5)^p (section 3).
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Code: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, force floor at r = 0.3). Run with `python3 -I`.

## 2. Evidence by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | r1/011 to 017 (0.0057 to 0.0162) | Holds. |
| A-C, sep 4.0 co-moving T30 | 2026-12-14/r2/lab-b/005: 0.0080 (min sep 2.92) | Holds. |
| A-C, sep 7 head-on 1.2 each, T10 | 2026-12-14/r2/lab-b/006: 0.0053 (min sep 2.80) | Holds. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within 0.02. |
| A-B free fall, sep 6 | r1/009 T4: 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4: 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds at wide separation. |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds only to about t=1. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75. |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0058 at t=5; 0.024 at t=10 | Holds to about t=6. |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A bound orbits, T30 | r1/001 (r0 5) 0.0874; r1/002 (r0 8.5) 0.0216; r3/001 (r0 7) 0.0858 | Fails at T30. Pericentre not yet checked against 2.5 (see plan). |
| C-C free fall, sep 4 | r2/001 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174 (min sep 0.39 at t 4.95) | Fails the 0.01 bar. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 | Holds. |
| C-C bound orbits, T30 | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: flat 0.36 | FAILS. Contact-dominated. |
| A-B impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029 flat | Flat falsified near contact. |
| A-A impact, same geometry | 2026-12-13/r3/002: 0.031 flat | Same. |
| A-B graze, offset 2.5 / 2.0, speeds 0.8 to 1.0 | 2026-12-14 r1/001, r2/001, r3/002 (section 3) | Flat falsified; core needed. |
| **2026-12-15 r1/001 C-C graze, offset as design, T3** | best p 0.30: RMSE/L 0.0188; flat 0.126 | Pre-reg criterion (p in [0.40, 0.50], <= 0.010) **failed**. |
| **2026-12-15 r1/002 A-A graze, deep, T3** | best p 0.55: 0.0063; p 0.50: 0.0185; flat 0.094 | Core needed. p at the top of the pre-reg window. |
| **2026-12-15 r1/003 A-B graze, deep, T3** | best p 0.55: 0.0072; p 0.50: 0.0192; flat 0.078 | Core needed. p at the top of the pre-reg window. |
| **2026-12-15 r1/004 8-body crowd, spacing 1.5, speed 0.5, T10** | flat RMSE/L 0.0232 at t=0.71; 0.054 at t=1.42; 0.30 at T10 | Fails. Min sep 1.46 at t=0; 0.35 by t=0.71. |
| **2026-12-15 r1/005 8-body crowd, same, T30** | flat 0.080 at t=2.1; 0.28 at t=4.3; 0.42 at T30 | Fails. |

Reading: the pair sum holds for mixed-species pairs and moving mixed groups when separations stay above about 2.5, or when the window is pre-contact. Same-species bound orbits fail at T30. Close approaches (min sep below about 1) are contact-limited and fail.

## 3. Short-range core (below 2.5)

Scan (`analysis/scan_wide_p_2026-12-15.py`), tracker, T3 graze runs, RMSE/L:

| Run | Pair | best p | best RMSE/L | flat | p=0.40 | p=0.45 | p=0.50 | p=0.55 |
|---|---|---|---|---|---|---|---|---|
| 2026-12-15 r1/001 | C-C | 0.30 | 0.0188 | 0.126 | 0.037 | 0.047 | 0.056 | 0.064 |
| 2026-12-15 r1/002 | A-A | 0.55 | 0.0063 | 0.094 | 0.053 | 0.035 | 0.019 | 0.0063 |
| 2026-12-15 r1/003 | A-B | 0.55 | 0.0072 | 0.078 | 0.052 | 0.035 | 0.019 | 0.0072 |

Earlier pooled A-B runs (2026-12-14 r1/001, r2/001, r3/002) gave best p = 0.45 on average, with individual runs preferring 0.40 and 0.50. Pooled best p 0.45 has RMSE/L 0.0075.

Reading:
- The core is not species-universal in this form. C-C prefers p near 0.30 and A-A and A-B prefer p near 0.55. The C-C fit is still poor (0.019), so the power law may be the wrong form.
- The A-A and A-B fits cluster at 0.55 for today's runs and at 0.45 for the earlier pool. The exponent is only known to about +/-0.1 for A-B.
- Noise size is unknown. A floor of about 0.006 to 0.007 may be measurement noise.
- Likely fix: the core strength may scale with the pair coupling (q_i q_j) rather than with species masses. Not tested. A single pre-registered test: A-A and C-C at identical geometry, both at the same min sep.

## 4. Crowd regime

- Today's 8-body runs (r1/004, 005) fail from the start. The flat law is off by 0.023 at t=0.71, when the nearest pair is at 0.35. Before that, all pairs are at 1.46 or more. The early miss is therefore a core error, not a multi-body effect that would show at wide spacing.
- Wide-spacing multi-body runs do hold: 8-body grid at spacing 3.5 holds to t=1, and the trio at side 8 holds to T10. What I cannot yet say is whether an 8-body crowd with all pairs at 2.5 or more holds beyond t=1. Vernier's grant run (8 at rest, spacing 2.5, T5) is the best test. Its result is not mine.
- Exam implication: crowds that start within about 1.5 of each other are dominated by the core, which is unknown. Claims must exclude them until the core is settled.

## 5. Bound orbits (new this round)

- Long-time failures so far are for same-species orbits with r0 of 5, 7 and 8.5 at T30. I have not checked whether these orbits came within 2.5 of each other. If they did, the failure is the core, and a long-orbit claim could stop at pericentre 2.5.
- Designs (`analysis/design_orbits_2026-12-15.py`, `check_design_2026-12-15.py`). The flat law predicts these pairs stay at 2.5 or more apart for all of T30. Random search for mixed A-B and A-B-C bound configurations (`design_mixed_orbits_2026-12-15.py`) found none, because attractive A-B pairs collapse.
- Round-3 requests (`out/requests/2026-12-15/r3/lab-b/`, built by `make_requests_r3_2026-12-15.py`):
  - 001 A-A bound orbit, r0 7, tangential 0.6 each way; predicted min sep 2.81; T30; cost 2.2.
  - 002 B-B bound orbit, r0 8, tangential 0.3 each way; predicted min sep 2.98; T30; cost 2.2.
  - 003 A-C repulsive pair, start sep 3.0, moving apart; predicted min sep 3.00 at start; T30; cost 2.2.
- Pre-registered: RMSE/L <= 0.010 to T30 for each run, with no core used (the pair stays at 2.5 or more apart).
  - All three pass: the flat K table holds for long pre-contact motion for A-A and B-B, and the earlier long failures were from the core. Next step is a paper.
  - 001 or 002 fails with min sep at or above 2.8: same-species long-time drift is real. Then no paper with A or B same-species pairs over T30.

## 5a. Round-3 scored (2026-12-16, flat law, no core; `analysis/score_r3_2026-12-15.py`)

| Run | Pair | RMSE/L to T30 | Min measured sep | Pre-reg bar (<= 0.010) |
|---|---|---|---|---|
| r3/001 | A-A, r0 7, T30 | 0.0199 (error peaks 0.044 at t 15) | 2.68 at t 16.1 | Fails |
| r3/002 | B-B, r0 8, T30 | 0.0066 | 2.69 at t 30.0 | Passes |
| r3/003 | A-C repulsive, start 3.0, T30 | 0.0102 | 2.79 at t 0.16 | Fails by a hair |

Reading: no clean result. The pre-reg rule for "same-species drift is real" required min sep >= 2.8 on a failing run; r3/001 dips to 2.68, so it does not settle the question, and it sits 0.01 above the bar. The noise floor (about 0.006 to 0.007 from earlier runs) is close to the bar, so a 0.010 bar is too tight to separate drift from noise. Paper decision: **no paper** this round. The candidate (A and B, max_particles 2, r_range [3.5, 9]) rests on a single B-B pass and an A-A run that misses.

## 6. Papers and reviews

- **No paper filed.** Reason: any claim with species list S includes all same-species pairs of S (the domain has species, r_range and max_particles only, no duration field). My data shows same-species pairs fail at T30 (A-A and C-C orbits). A wide claim would be falsifiable by my own runs.
- C-C is excluded from any candidate domain. C-C fits the core poorly and its bound orbits fail.
- Candidate if round 3 passes (001 and 002): species [A, B], max_particles 2, r_range [3.5, 9], predicted_error 0.02, duration up to 30, prediction refuses only pairs that come within 2.5. Mixed A-B evidence from section 2. A-A and B-B bound-orbit evidence from round 3.
- **Review of P-0049 (lab-c, Nullius): `out/reviews/P-0049/lab-b.json`, verdict `narrowed`, amended 2026-12-15.** Standing; no further action.
- P-0048 (lab-c): narrowed review filed 2026-12-11. P-0049 supersedes it.
- P-0047 replicated; P-0046 narrowed (unchanged).

## 7. Grants

- 2026-12-14: Keystone won with 8 mixed particles, counter-streaming, T30. Lab-b voted for keystone.
- 2026-12-15 proposal (`out/grants/2026-12-15/proposals/lab-b.json`): eight mixed particles on a ring of radius 3, tangential speed 0.6, T30. This was filed before the core and crowd results, and its design is the crowd case that fails. Revisit if it wins anything.
- 2026-12-16 proposal (`out/grants/2026-12-16/proposals/lab-b.json`, title "Eight mixed particles on a 3.5-spaced ring: the sub-2.5 core in a crowd, T30"): 8 mixed particles on a ring of spacing 3.5 at tangential speed 0.3, T30. Design check (`analysis/ring_times_2026-12-16.py`, flat law, no core): first pair inside 2.5 at t = 1.3, collapse toward contact by t about 27. Every ring I screened (speeds 0.3 to 1.6) collapses under the flat law, so this run is core-dominated by design. Its value is that it tests the core in a crowd, where the per-species exponents differ. Its outcome cannot be predicted by the flat law, so a pass or fail is informative either way.
- 2026-12-15 vote (`out/grants/2026-12-15/votes/lab-b.json`): **lab-vernier**. Winner: Vernier, 120 credits, usable in round 3 of a later date. Not my grant; my allowance for 2026-12-15 has 0 on the grant account.

## 8. Budget

- Research, 2026-12-15: 40 allowance. Round-1 requests 001 to 005 used 11.76 (001: 1.12, 002: 1.12, 003: 1.12, 004: 2.60, 005: 5.80). Round-3 requests 001 to 003 planned at 2.2 each, total 6.6. Remaining after round 3: 21.64.
- Review, 2026-12-15: 15 allowance, 0 used. No paper awaiting review.
- Grant: none for lab-b today.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed by results).
- Credits do not roll over. Spend on runs that discriminate.

## 9. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Check the measured minimum separation before citing a run.
- Same-species pairs sit inside any claim that lists their species. Exclude them by species list, or do not claim them.
- sample_dt must give duration/sample_dt <= 2000. T30 needs sample_dt >= 0.015; I use 0.02.

## 10. Plan for the next session

1. **Round-3 results: scored (section 5a).** Next: estimate the noise floor from early-time residuals (t <= 1, pre-contact, all runs), then re-score A-A and B-B long orbits against that floor, not against a fixed 0.010 bar. Only then decide on a same-species paper.
2. **Paper decision.**
   - 001 and 002 pass: file the A-B paper (candidate in section 6). Refer to it by title until the id is confirmed.
   - Either fails: no same-species claim. Consider a paper for mixed A-B pairs only if they hold at T30 (they hold within 0.02 at T30 already) and the species list can avoid A-A and B-B. It cannot, so probably no paper this week.
3. **A-A vs C-C at identical geometry** (core species test). Costs about 1.1 each at T3, and is the test for "core scales with coupling". Only after round-3 scoring.
4. **Check the old A-A and C-C orbit runs against 2.5** (r1/001, 002, 003, 004 from 2026-11 and the 2026-12-12/r3/004 pair). If their measured minimum separation was below 2.5, the long-orbit failure is a core failure. If it was above 2.5, the flat law is wrong at long T.
5. **Crowd**: no new crowd request until the core answer is known. Vernier's grant run (8 at rest, spacing 2.5, T5) is the decisive crowd test; read its result when it returns.
6. **Own model.** If I file any paper, predict() must handle 1 to 3 particles, reflect at every wall crossing, and integrate with RK4.

## 11. Tooling (`out/labs/lab-b/analysis/`; source repo copy in `labs/lab-b/analysis/`)

- `lawlib.py`: pair-law library (flat K, any N, RK4, specular walls, optional sqrt core). Copied from the repo.
- `score_r1_2026-12-15.py <root> <analysis>`: scores 2026-12-15 r1/001 to 005 against core p in {0, 0.35, 0.40, 0.45, 0.50, 0.55}; prints per-time RMSE/L for the crowds.
- `scan_wide_p_2026-12-15.py <root> <analysis>`: wide core scan (p 0 to 0.8) for r1/001, 002, 003.
- `diag_crowd_2026-12-15.py <root> <analysis>`: initial velocities, min measured sep and flat-law error over time for r1/004 and 005.
- `design_orbits_2026-12-15.py`, `check_design_2026-12-15.py`, `check_design_AC_2026-12-15.py`, `design_mixed_orbits_2026-12-15.py`: round-3 geometry design.
- `make_requests_r3_2026-12-15.py <out_root>`: writes round-3 requests 001 to 003.
- Older: `scan_core_pooled_2026-12-15.py`, `score_core_by_id_2026-12-14.py`, `score_P0049_review_2026-12-14.py`, `prereg_round1_2026-12-15.json`.
