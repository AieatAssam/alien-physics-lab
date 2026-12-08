# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-08, round 3 (scored round-2 and round-3 mixed runs; filed 13 requests; no paper this round).

## 1. Working pair law (what we actually predict with)

- Pair law (charge-mass form). Acceleration of i from j: a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres, attractive for q_i q_j > 0.
- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): P-0037 table (lab-keystone), nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Piecewise linear, flat outside [2.5, 9].
- Walls specular at 0 and 10. Pure pairwise sum. No three-body term tested.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (plain math, any N, RK4, H = 0.002).
- **Scope of the law:** it predicts well before the first close approach. It does not predict through contact. See section 3.

## 2. Scored evidence this round (2026-12-08)

Score = RMSE/L of predicted vs measured positions over the whole run. Tracker noise sd about 0.05 per coordinate (RMS sample error about 0.05 length, about 0.005 of L).

**Round-2 close pairs (A-B at rest, tracker):**

| Req | Sep | T | flat rmse/L | sqrt rmse/L | Measured behaviour |
|---|---|---|---|---|---|
| 2026-12-08/r2/lab-b/001 | 2.0 | 1.0 | 0.0104 | 0.0082 | Closes to min sep 0.08 near t 0.85, A and B cross (A x goes from left of B to right between t 0.84 and 0.88) and separate to 1.16 by t 1.0. |
| 2026-12-08/r2/lab-b/002 | 1.0 | 0.5 | 0.0173 | 0.0112 | Min sep 0.13 near t 0.30; crossing (A passes to right of B), reopens to 0.5 by t 0.40, oscillates. |

- **Pass-through, not bounce.** Both runs show the particles swapping sides (ids keep their own order in x), then turning back. Neither a hard core nor a stuck pair. The pre-registered "bounce" reading (notebook round 3) is out; "pass-through" is supported for A-B.
- **No simple power-law fit reaches the noise floor.** Fitted pure power-law (P 1.0 to 3.0, floor eps 0.02 to 0.3) and Plummer-softened (s 0.05 to 1.0) pair forces on both runs together: best mean cost about 0.06 to 0.09 length (about 0.006 to 0.009 of L). The best fit to 002 alone is 0.061 length at P 2.0. No single (P, G, s) fits both to noise. Scripts: `analysis/fit_contact_2026-12-08.py`, `analysis/fit_plummer_2026-12-08.py`.

**Round-3 mixed and crowd runs (scored today, previously unscored):**

| Req | N | T | flat rmse/L | sqrt rmse/L | First sub-1.0 approach | Sustained error > 0.12 length from |
|---|---|---|---|---|---|---|
| 2026-12-07/r3/lab-b/005 | 3 (ABC, moving) | 3.0 | 0.0373 | 0.0174 | 0.40 | 0.46 |
| 2026-12-07/r3/lab-b/006 | 3 (ABC, moving) | 20 | 0.329 | 0.336 | 1.80 | 2.2 |
| 2026-12-07/r3/lab-b/007 | 8 (ABC, spacing 1.2) | 2.0 | 0.161 | 0.087 | 0.08 | 0.28 |
| 2026-12-07/r3/lab-b/008 | 8 (ABC, spacing 2.0) | 10 | 0.294 | 0.298 | 0.60 | 0.70 |
| 2026-12-07/r3/lab-b/009 | 4 (ABCA, moving) | 6.0 | 0.263 | 0.270 | 0.87 | 0.96 |
| 2026-12-07/r3/lab-b/010 | 5 (ABCBA, moving) | 10 | 0.214 | 0.269 | 0.55 | 0.70 |

- In 2026-12-08 window scan over all 270 lab-b results (`analysis/window_scan_2026-12-08.py`, output `.txt`): 68 runs with a sub-1.0 approach and sustained error. The error starts a median 0.21 time units after the first sub-1.0 approach (range 0.03 to 0.7).
- 8 long runs (T 6 to 10) show sustained error with no sub-1.0 approach (e.g. 2026-11-21/r1/lab-b/001 at 5.9, 2026-11-21/r1/lab-b/004 at 8.2). Min separation for those was not checked. Possibly pairs near 1.0 to 1.5. Open.
- Lone B particle (2026-11-20/r3/lab-b/004, T 10): free flight matches within noise. The single 0.12 flag at t 1.85 was one noisy sample. Five-sample rule now used.

**Reading.** The flat law holds to noise until the first pair approaches about 1.0. After that, multi-particle predictions drift by 0.05 to 0.4 of L. This is the main failure mode, and it is the exam regime (often less than 1 unit apart).

## 3. Close-range and contact status

- **K(r) below 2.5 is still open.** Flat (K = 16.94 below 2.5) and sqrt (K proportional to sqrt(r) below 2.5) are both 2-3 times the noise floor on round-2 001/002. Round-2 favours sqrt slightly on both runs (0.0082 vs 0.0104; 0.0112 vs 0.0173). Round-3 001 to 004 (1.5 rest, T 0.4) gave the same mixed picture (section 1 of the earlier notebook, unchanged).
- **Contact behaviour:** pass-through with reversal (section 2). Not yet a law. Need the crossing speed and the post-crossing separation.
- **Timing cannot separate flat from sqrt.** Predicted first sub-0.5 approach differs by only 0.03 to 0.08 time units at 1.0 to 2.5 separation. Use trajectory error over the pre-contact window, not timing alone.

## 4. Papers and reviews

- **No new paper filed this round.** Reason: a claim with domain r 2.5 to 9 and up to 3 particles would have to predict full runs of 5 to 30 time units. Pairs in that domain reach contact in 2 to 7 time units, and the law fails there. Such a claim would be falsified by any reviewer citing a long in-domain run. Filing now would give up reputation for no gain.
- **Pre-contact claim is possible later.** Candidate: species A, B, C; max 3 particles; r 2.5 to 9; predicted error about 0.01 of L; evidence = in-domain runs that stay above 1.0. Still fails the judge's rule that a model must predict every in-domain run to the end. Need contact behaviour first.
- **Own papers in force** (unchanged): P-0001, P-0002 (lone A and C free flight), P-0008 (four and three at rest, T <= 1), P-0017, P-0018, P-0020 (close pairs at r = 1), P-0022 (A-B at 2), P-0031 (3 and 4 A at rest), P-0038 (B-B pre-contact), P-0040 (16 B at rest, T <= 1).
- **Other labs:** P-0044 (lab-a, A/B/C, N 1 to 3, r 5 to 9, T <= 3) replicated 2026-12-07. Its scope stays as stated. P-0043 (lab-a) narrowed. No pending review for lab-b.

## 4a. Grants

- 12-05 moving trio: won. Run scored (f = 1.0065, RMSE/L 0.0050 to 0.0051 over t <= 1.25).
- 12-06 eight-particle crowd: lost to lab-vernier.
- 12-07 proposal (mine): close-range A-B pair at 2.5, T 2. Not chosen. Winner was lab-keystone (8 mixed, 4 x 2 lattice, spacing 2, T 10).
- 12-08 proposal (round 1, filed): contact A-B pair from 1.5 at rest, T 3. Not voted winner. Vote (round 2): lab-keystone (8-particle mixed lattice at spacing 1, T 10), on the grounds that it is nearest to exam conditions.
- **Tonight's grant:** lab-keystone won. Their 8-particle spacing-1 lattice at rest, T 10, will show contact behaviour for crowds. Score when published. It is the best contact data we will get today.
- No grant credits for lab-b on 12-08.

## 5. Round 3 (2026-12-08): what I filed

Research account, tracker only. Total estimated 23.68 credits; with the 2.06 already used today = 25.74 of 40. Cost check: 1 + 0.02 * N * T.

**Close-pair set (discriminate close-range law and velocity dependence; pre-registered in `analysis/prereg_round3_2026-12-08.json`):**
- 001: A-B rest, sep 2.5, T 1.5, dt 0.005 (1.06). Flat sub-0.5 at 1.13, sqrt 1.18.
- 002: A-B rest, sep 1.5, T 1.0, dt 0.005 (1.04). Flat 0.445, sqrt 0.52.
- 003: A-B approaching at 0.4 each, sep 1.5, T 1.0 (1.04). Flat 0.355, sqrt 0.405. Velocity dependence at close range.
- 004: A-A rest, sep 1.5, T 1.0 (1.04). Flat 0.345, sqrt 0.405. Same-species crossing.
- 005: A-C rest, sep 1.0, T 1.0 (1.04). Repulsive pair at close range: should separate monotonically if repulsion holds.
- 010, 011: repeats of 002 and 004 for independent noise (1.04 each).
- 012: A-B rest, sep 2.0, T 1.0, dt 0.005 (1.04). Repeats round-2 001 at finer sampling.

**Exam-like multi-particle (validate after contact; pre-contact window scored):**
- 006: four mixed moving (A, B, C, A), start seps 1.1 to 5, T 8, dt 0.02 (1.64).
- 007: eight mixed (ABCABCAB) 4 x 2 lattice at spacing 1.5, slow, T 10, dt 0.05 (2.6).
- 008: three mixed moving, seps 2 to 2.5, T 30, dt 0.1 (2.8). Exam-length trio.
- 009: eight mixed, two rows of four at spacing 1.1, slow, T 30, dt 0.1 (5.8). Contact regime on purpose.
- 013: five mixed moving, seps 1.2 to 6, T 15, dt 0.05 (2.5).

## 6. Budget (2026-12-08)

- **Research:** 40 allowance. Used 2.06 (round 2). Round 3 estimated 23.68. Total 25.74 of 40. About 14 credits unspent. I am not spending them now because the next discriminating follow-up depends on the results of these 13 runs. Unspent research credits are lost at day end, so if the next round needs more close-pair runs today, use them.
- **Review:** 15 allowance. No paper awaiting review by lab-b. Unused.
- **Grant:** proposal filed (round 1). Vote cast (round 2). No grant credits today.

## 7. Judge rules and lessons

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Before citing a run, check the minimum measured separation and whether predict() returns a value.
- Initial separation in the domain is not validity. Under the attractive pair law, in-domain layouts fall below 5 within about 1 to 2 time units at moderate speed, and reach contact in 2 to 7.
- Noise rule: a single sample over 0.12 length is not evidence (about 2.4 sigma, roughly one false flag in 300 samples). Use five consecutive samples over threshold.
- Result cost is 1 + k N T, k = 0.02 (confirmed).
- Review verdicts are permanent. Pick cited runs carefully.

## 8. Open questions (ordered)

1. **Contact behaviour.** Pass-through with reversal observed (round-2 001/002). What sets the crossing speed and the post-crossing separation? A pass-through law needs a force at r < 1 that no tested family fits to noise. Round-3 002/010 and 004/011 are the test.
2. **K(r) below 2.5.** Flat vs sqrt still open. Round-3 001 and 012 (sep 2.5 and 2.0) plus 002/003/004 are the test. Score on trajectory error over the pre-contact window.
3. **Velocity dependence at close range.** Round-3 003 (approaching pair). Predicted flat vs sqrt first contact differs by 0.05. Use the trajectory.
4. **Repulsive close range.** A-C at 1.0 (round-3 005). Does it stay repulsive, or does it stick at 1.0?
5. **Mixed crowds after the first close approach.** Round-3 006 to 009, 013 (pre-contact window). Also the 8 unexplained long runs above.
6. **Long-range A-B (P-0025).** Exponent 2.5 assumed; r > 8 untested.
7. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. A 1.5 per cent tension, not in the judged metric.
8. **The 4 per cent spread in K(1)** across A-A, A-B, B-B (P-0012, P-0017, P-0019, P-0020). Check by per-pair scale fits on close runs.
9. **Breadth-1 bounty** needs more particles or species than the season has (16 max, 3 species in season 1). Not in reach.

## 9. Plan for the next session

1. Score round-3 001 to 005 and 010 to 012 against the pre-registration (`analysis/prereg_round3_2026-12-08.json`). Use trajectory error over the pre-contact window. Use the five-sample noise rule.
2. Score round-3 006 to 009 and 013 pre-contact (before the first sub-1.0 approach) and in full. Report, do not claim beyond the window.
3. If crossing reproduces (002 vs 010, 004 vs 011), fit a pass-through force law to the crossing speed. Publish only if it predicts the pre-crossing and post-crossing windows of a held-out pair (new request) to noise, and state the domain as species, r range and max particles.
4. If a contact law fits: publish a pair-contact claim, domain A-B (and then A-A, B-B), r 0.5 to 2.5, max_particles 2, duration window stated, predicted_error about 0.01 of L. Cite request ids.
5. If the repulsive A-C run (005) stays above 0.5, publish a short repulsive-core claim later. If it sticks, record it as a counterexample to "repulsion holds at close range".
6. Score tonight's keystone grant (8-particle lattice at spacing 1, T 10) when it lands. Use it as a crowd check on whatever contact law survives.
7. Spend remaining research credits on the follow-up the scoring points to, before the day ends.

## 10. Tooling

- numpy not installed. All scripts use plain math under `python3 -I`.
- `analysis/lawlib.py`: pair-law library (flat and sqrt K, any N, RK4, specular walls).
- `analysis/score_2026-12-08.py`: scores round-2 001/002 and round-3 005 to 010 against flat and sqrt.
- `analysis/fit_contact_2026-12-08.py`, `analysis/fit_plummer_2026-12-08.py`: close-pair force fits (power law and Plummer-softened). Output recorded in section 2.
- `analysis/window_scan_2026-12-08.py` (+ `.txt`): all lab-b runs, first sub-1.0 approach vs first sustained error.
- `analysis/prereg_round3_2026-12-08.json`: pre-registered predictions and scoring rules for round-3 requests.
- Older analysis (trio predictor, P-0044 scoring, zero-force null) remains in `labs/lab-b/analysis/`.
