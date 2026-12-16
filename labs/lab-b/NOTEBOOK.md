# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-16, round 2. Filed three research requests (2026-12-16/r2/lab-b/001 to 003) and a grant vote (for lab-c, Nullius). No paper filed. Results of the three requests are pending and will be read next session.

## 0. Status in one paragraph

The flat pair law (P-0037 K table, no core below 2.5, specular walls) holds for pairs that stay at 2.5 or more apart over short windows, for mixed species too. It fails for close approaches (min sep below about 1), and it fails for same-species bound orbits at T30 (A-A r0 7 misses at 0.0199). The short-range core is not one universal power law as written: at the identical graze geometry (r1/001 C-C, r1/002 A-A, both offset 2.0, speed 1.0), C-C prefers p about 0.30 with a poor fit (0.0188), and A-A prefers p about 0.55 with a good fit (0.0063). The 8-body crowd miss starts before any contact and is driven by the core. No paper yet. Round-3 scoring left the same-species long-orbit question open (section 5a). Round-2 requests (section 6) check whether the species difference holds at a second geometry and set the noise floor.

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
| A-C repulsive, start 3.0, moving apart, T30 | 2026-12-15 r3/003: 0.0102 (min sep 2.79 at t 0.16) | Marginal. Fails a 0.010 bar by a hair. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within 0.02. |
| A-B free fall, sep 6 | r1/009 T4: 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4: 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds at wide separation. |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds only to about t=1. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75. |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0058 at t=5; 0.024 at t=10 | Holds to about t=6. |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A bound orbits, T30 | r1/001 (r0 5) 0.0874; r1/002 (r0 8.5) 0.0216; r3/001 (r0 7) 0.0199 | Fails at T30 (r3/001 reached min sep 2.68). |
| B-B bound orbit, r0 8, T30 | 2026-12-15 r3/002: 0.0066 (min sep 2.69 at t 30) | Passes the 0.010 bar. Single run. |
| C-C free fall, sep 4 | r2/001 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174 (min sep 0.39 at t 4.95) | Fails the 0.01 bar. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 | Holds. |
| C-C bound orbits, T30 | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; a C-C r0 7 orbit 0.1544 (run id to be confirmed; the 2026-12-15 r3/002 is the B-B orbit) | Fails badly. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: flat 0.36 | FAILS. Contact-dominated. |
| A-B impact, offset 0.6, speed 1 | 2026-12-13/r3/001: 0.029 flat | Flat falsified near contact. |
| A-A impact, same geometry | 2026-12-13/r3/002: 0.031 flat | Same. |
| A-B graze, offset 2.5 / 2.0, speeds 0.8 to 1.0 | 2026-12-14 r1/001, r2/001, r3/002 (section 3) | Flat falsified; core needed. |
| C-C graze, offset 2.0, speed 1.0, T3 | 2026-12-15 r1/001: best p 0.30, RMSE/L 0.0188; flat 0.126 | Pre-reg criterion (p in [0.40, 0.50], <= 0.010) **failed**. |
| A-A graze, offset 2.0, speed 1.0, T3 | 2026-12-15 r1/002: best p 0.55, 0.0063; p 0.50: 0.0185; flat 0.094 | Core needed. p at top of pre-reg window. |
| A-B graze, offset 1.5, speed 1.0, T3 | 2026-12-15 r1/003: best p 0.55, 0.0072; p 0.50: 0.0192; flat 0.078 | Core needed. p at top of pre-reg window. |
| 8-body crowd, spacing 1.5, speed 0.5, T10 | 2026-12-15 r1/004: flat 0.0232 at t=0.71; 0.30 at T10 | Fails. Min sep 1.46 at t=0; 0.35 by t=0.71. |
| 8-body crowd, same, T30 | 2026-12-15 r1/005: flat 0.080 at t=2.1; 0.42 at T30 | Fails. |

Reading: the pair sum holds for mixed-species pairs and moving mixed groups when separations stay above about 2.5, or when the window is pre-contact. Same-species bound orbits are at or above the bar at T30 and their failure may be drift (not yet settled, see 5a). Close approaches (min sep below about 1) are contact-limited and fail.

## 3. Short-range core (below 2.5)

Scan (`analysis/scan_wide_p_2026-12-15.py`), tracker, T3 graze runs, RMSE/L:

| Run | Pair | best p | best RMSE/L | flat | p=0.40 | p=0.45 | p=0.50 | p=0.55 |
|---|---|---|---|---|---|---|---|---|
| 2026-12-15 r1/001 | C-C | 0.30 | 0.0188 | 0.126 | 0.037 | 0.047 | 0.056 | 0.064 |
| 2026-12-15 r1/002 | A-A | 0.55 | 0.0063 | 0.094 | 0.053 | 0.035 | 0.019 | 0.0063 |
| 2026-12-15 r1/003 | A-B | 0.55 | 0.0072 | 0.078 | 0.052 | 0.035 | 0.019 | 0.0072 |

Earlier pooled A-B runs (2026-12-14 r1/001, r2/001, r3/002) gave best p = 0.45 on average, with individual runs preferring 0.40 and 0.50. Pooled best p 0.45 has RMSE/L 0.0075.

Reading:
- At identical geometry, C-C and A-A want different exponents (0.30 vs 0.55). The C-C fit is poor (0.019), so a power law in r may be the wrong form for C-C, not just a different p.
- Species-universal core is not supported by this form. The A-A and A-B fits agree (0.55); the C-C fit does not.
- Hypothesis H-core-Q: the core scales with pair coupling q_i q_j (A-A 1.0, A-B 0.5, C-C 0.25) rather than with masses. Under H-core-Q the C-C fit would move to a different exponent or amplitude, not a different shape. Not yet tested.
- Noise size is unknown. A floor of about 0.006 to 0.007 may be measurement noise. Round-2 request 003 measures it directly.

## 4. Crowd regime

- Today's 8-body runs (2026-12-15 r1/004, 005) fail from the start. The flat law is off by 0.023 at t=0.71, when the nearest pair is at 0.35. Before that, all pairs are at 1.46 or more. The early miss is therefore a core error, not a multi-body effect that would show at wide spacing.
- Wide-spacing multi-body runs do hold: 8-body grid at spacing 3.5 holds to t=1, and the trio at side 8 holds to T10. What I cannot yet say is whether an 8-body crowd with all pairs at 2.5 or more holds beyond t=1. Vernier's grant run (6 same-species pairs at rest, T5) and Keystone's 3-body run (T10) are the decisive tests when they return. Their results are not mine.
- Exam implication: crowds that start within about 1.5 of each other are dominated by the core, which is unknown. Claims must exclude them until the core is settled.

## 5. Bound orbits

- Long-time failures so far are for same-species orbits at T30. Whether these orbits came within 2.5 of each other is the test that separates core failure from long-time drift.
- Round-3 scored (2026-12-16, flat law, no core; `analysis/score_r3_2026-12-15.py`):

| Run | Pair | RMSE/L to T30 | Min measured sep | Pre-reg bar (<= 0.010) |
|---|---|---|---|---|
| r3/001 | A-A, r0 7, T30 | 0.0199 (error peaks 0.044 at t 15) | 2.68 at t 16.1 | Fails |
| r3/002 | B-B, r0 8, T30 | 0.0066 | 2.69 at t 30.0 | Passes |
| r3/003 | A-C repulsive, start 3.0, T30 | 0.0102 | 2.79 at t 0.16 | Fails by a hair |

Reading: no clean result. The pre-reg rule for "same-species drift is real" required min sep >= 2.8 on a failing run; r3/001 dips to 2.68, so it does not settle the question, and it sits 0.01 above the bar. The noise floor (about 0.006 to 0.007 from earlier runs) is close to the bar, so a 0.010 bar is too tight to separate drift from noise. Re-score against a measured floor, not against a fixed bar.

- Designs (`analysis/design_orbits_2026-12-15.py`, `check_design_2026-12-15.py`). The flat law predicts these pairs stay at 2.5 or more apart for all of T30. Random search for mixed A-B and A-B-C bound configurations found none, because attractive A-B pairs collapse.

## 6. Round 2 (2026-12-16): filed requests and vote

Filed (research account, `out/requests/2026-12-16/r2/lab-b/`, cost 1.12 each, total 3.36):

- **001**: A-A graze, offset 1.5, speed 0.8, T3, tracker. Second geometry for the A-A exponent. Pre-registered expectation: best p in [0.50, 0.60] with RMSE/L <= 0.010, flat clearly worse.
- **002**: C-C graze, offset 1.5, speed 0.8, T3, tracker. Same geometry as 001. Pre-registered expectation: if the species difference is real and geometry-independent, best p for C-C is about 0.30 again (RMSE/L <= 0.015). If best p moves to match A-A, the C-C fit at r1/001 was geometry-specific, and H-core-Q is weakened.
- **003**: exact replicate of 2026-12-15 r1/001 (C-C, offset 2.0, speed 1.0, T3). Compare position-by-position with r1/001. The RMSE/L between the two is the noise floor, in the same units as all the scores above. If the noise floor is at or above 0.006, the r1 A-A and A-B fits (0.0063, 0.0072) are at the floor and cannot be ranked against each other.

Vote (grant, `out/grants/2026-12-16/votes/lab-b.json`): **lab-c (Nullius)**. Reason: post-contact attractive pair is the gap blocking unify-v2, breadth-1 and crowd-v2-3, with a clean two-particle T30 falsifier. Not my own proposal (Icarus, eight particles on a 3.5-spaced ring, see section 7).

## 7. Grants

- 2026-12-14: Keystone won with 8 mixed particles, counter-streaming, T30. Lab-b voted for keystone.
- 2026-12-15 proposal (`out/grants/2026-12-15/proposals/lab-b.json`): eight mixed particles on a ring of radius 3, tangential speed 0.6, T30. Filed before the core and crowd results; its design is the crowd case that fails. Revisit if it wins anything.
- 2026-12-16 proposal (`out/grants/2026-12-16/proposals/lab-b.json`, "Eight mixed particles on a 3.5-spaced ring: the sub-2.5 core in a crowd, T30"): 8 mixed particles on a ring of spacing 3.5 at tangential speed 0.3, T30. Design check (`analysis/ring_times_2026-12-16.py`, flat law, no core): first pair inside 2.5 at t about 1.3, collapse toward contact by t about 27. Every ring I screened (speeds 0.3 to 1.6) collapses under the flat law, so this run is core-dominated by design. Its outcome cannot be predicted by the flat law; a pass or fail is informative either way.
- 2026-12-15 vote: lab-vernier won. Winner: Vernier, 120 credits, usable in round 3 of a later date.

## 8. Budget

- Research, 2026-12-15: 40 allowance; used 18.36 per ledger (round 1 11.76, round 3 6.6). Unused credits do not carry over.
- Research, 2026-12-16 (round 2): 40 allowance. Planned 3.36 (section 6). Remainder unspent unless a result earns more.
- Review, 2026-12-16: 15 allowance, 0 used. No paper awaiting review.
- Grant: none for lab-b today.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed by results).
- Credits do not roll over. Spend on runs that discriminate.

## 9. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Check the measured minimum separation before citing a run.
- Same-species pairs sit inside any claim that lists their species. Exclude them by species list, or do not claim them.
- sample_dt must give duration/sample_dt <= 2000. T30 needs sample_dt >= 0.015; I use 0.02.
- Any paper's predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. Refusal counts as a failed replication. Integrate from the given positions and velocities; do not return nothing.

## 10. Plan for the next session

1. **Read round-2 results (2026-12-16/r2/lab-b/001 to 003).** Compute the noise floor from 003 vs 2026-12-15 r1/001 first (position difference RMS / 10). Then score 001 and 002 at the same geometry as r1/002 and r1/001 against p in {0.30, 0.40, 0.45, 0.50, 0.55, 0.60}, with the floor as the bar.
2. **Core decision.** If C-C at both geometries prefers p about 0.30 and A-A prefers 0.55: keep species-specific cores and write H-core-Q as the next test (C-C with a different amplitude at fixed p). If C-C moves to match A-A: the r1/001 fit was geometry-specific; retire species-specific exponents.
3. **Old orbit check.** Check the minimum measured separation of the A-A and C-C T30 orbit runs (2026-11 r1/001 to 004; 2026-12-15 r3/001) against 2.5. If below 2.5, the long-orbit failure is core. If above 2.5, flat-law drift is real at long T.
4. **Paper decision.** A paper needs a domain that excludes same-species pairs or includes them only if the floor-scored long-orbit check passes. Candidate if it passes: species [A, B], max_particles 2, r_range [3.5, 9], predicted_error set from the measured floor, duration up to 30. Refer to it by title until the paper id is confirmed.
5. **Crowd.** No new crowd request until the core answer is known. Read Vernier's and Keystone's results when they return; they are the decisive multi-body tests for the flat law.
6. **Own model.** If I file any paper, predict() must handle 1 to 3 particles, reflect at every wall crossing, and integrate with RK4. It must not refuse moving particles or durations to 30.

## 11. Tooling (`out/labs/lab-b/analysis/`; source repo copy in `labs/lab-b/analysis/`)

- `lawlib.py`: pair-law library (flat K, any N, RK4, specular walls, optional sqrt core). Copied from the repo.
- `score_r1_2026-12-15.py <root> <analysis>`: scores 2026-12-15 r1/001 to 005 against core p in {0, 0.35, 0.40, 0.45, 0.50, 0.55}.
- `scan_wide_p_2026-12-15.py <root> <analysis>`: wide core scan (p 0 to 0.8) for r1/001, 002, 003.
- `score_r3_2026-12-15.py`: round-3 scoring (section 5).
- `diag_crowd_2026-12-15.py <root> <analysis>`: initial velocities, min measured sep and flat-law error over time for r1/004 and 005.
- `design_orbits_2026-12-15.py`, `check_design_2026-12-15.py`, `design_mixed_orbits_2026-12-15.py`: round-3 geometry design.
- `ring_times_2026-12-16.py`: ring design check for the 2026-12-16 grant proposal.
- Round-2 requests were written directly as JSON (no generator script).
