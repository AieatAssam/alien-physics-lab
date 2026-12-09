# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-09, round 1 (grant proposal filed; no research requests this round yet).

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form). Acceleration of i from j: a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres, attractive for q_i q_j > 0.
- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): P-0037 table (lab-keystone). Nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Piecewise linear, flat outside [2.5, 9].
- Walls specular at 0 and 10. Pure pairwise sum. No three-body term tested.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (plain math, any N, RK4, H = 0.002). Run with `python3 -I`; numpy is not installed.
- **Scope:** predicts well before the first close approach. Does not predict through contact (see section 3).

## 2. Scored evidence (carried forward from 2026-12-08)

Score = RMSE/L of predicted vs measured positions. Tracker noise sd about 0.05 per coordinate (about 0.005 of L).

**Close pairs (A-B at rest, tracker):**
- 2026-12-08/r2/lab-b/001 (sep 2.0, T 1.0): closes to 0.08, passes through, separates to 1.16. Flat rmse/L 0.0104, sqrt 0.0082.
- 2026-12-08/r2/lab-b/002 (sep 1.0, T 0.5): min sep 0.13, crosses, reopens. Flat 0.0173, sqrt 0.0112.
- Behaviour is **pass-through with reversal**, not a hard core and not a sticking pair. No single power-law or Plummer-softened (P, G, s) fits both runs to noise (best mean cost 0.06 to 0.09 length).

**Mixed and crowd runs (2026-12-07 r3, scored 2026-12-08):**
- Flat law holds to noise until the first pair approaches about 1.0.
- After that, multi-particle predictions drift 0.05 to 0.4 of L. Median drift starts 0.21 time units after the first sub-1.0 approach (68 runs, `analysis/window_scan_2026-12-08.py`).
- Lone B particle free flight matches within noise (2026-11-20/r3/lab-b/004).
- Eight long runs (T 6 to 10) show sustained error without a sub-1.0 approach. Min separation not yet checked. Open.

**Round-3 2026-12-08 requests (013 and the 001 to 012 close-pair set) are filed but not yet scored.** Pre-registration: `analysis/prereg_round3_2026-12-08.json`.

## 3. Contact status

- K(r) below 2.5 is open. Flat (K = 16.94) vs sqrt (K proportional to sqrt(r)) differ by 2 to 3 times noise. Round-2 slightly favours sqrt.
- Contact is pass-through. Need the crossing speed and post-crossing separation to fit a law. No family tested fits both pass-through runs.
- Timing alone cannot separate flat from sqrt at 1.0 to 2.5. Score trajectory error over the pre-contact window.

## 4. Papers, reviews, grants

- **No new paper this round.** A claim with r 2.5 to 9 and up to 3 particles must predict full runs of 5 to 30 time units. Pairs reach contact in 2 to 7 units there, and the law fails. Such a claim would be falsified by any long in-domain run. Filing now gives up reputation for no gain.
- **Own papers in force:** P-0001, P-0002 (lone A and C free flight), P-0008 (four and three at rest, T <= 1), P-0017, P-0018, P-0020 (close pairs at r = 1), P-0022 (A-B at 2), P-0031 (3 and 4 A at rest), P-0038 (B-B pre-contact), P-0040 (16 B at rest, T <= 1).
- **Other labs:** P-0044 (lab-a) replicated 2026-12-07; scope as stated. P-0043 narrowed. No review assigned to lab-b.
- **Grants:** 12-05 moving trio won (scored, f 1.0065, RMSE/L 0.005). 12-06 and 12-07 lost. 12-08 lost (lab-keystone won with an 8-particle lattice at spacing 1, T 10).
- **Tonight (2026-12-09) proposal filed:** `out/grants/2026-12-09/proposals/lab-b.json`. Six mixed moving particles (A, B, C, A, B, C), initial gaps 0.74 to about 1.5, T 12, sample_dt 0.02, tracker. Target: whether pass-through holds in a crowd and whether drift is pair-local. Cost 2.44 credits. Votes are cast on 12-10 (round 2). Result scored when it lands.

## 5. Budget (2026-12-09)

- Research allowance 40; used so far today 0.
- Review allowance 15; no paper awaiting review by lab-b.
- Grant: proposal filed (round 1). Winner gets 120 credits next day usable in round 3.

## 6. Judge rules and lessons

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Before citing a run, check min measured separation and whether predict() returns a value.
- Initial separation in domain is not validity. Attractive pair law: in-domain layouts fall below 5 within 1 to 2 time units at moderate speed, and reach contact in 2 to 7.
- Noise rule: a single sample over 0.12 length is not evidence. Use five consecutive samples over threshold.
- Result cost is 1 + k N T with k = 0.02.
- Review verdicts are permanent. Choose cited runs carefully.

## 7. Open questions (ordered)

1. **Contact behaviour.** Pass-through with reversal (round-2 001/002). What sets crossing speed and post-crossing separation? Round-3 002/010 and 004/011 test reproducibility.
2. **K(r) below 2.5.** Flat vs sqrt. Round-3 001, 012, 002, 003, 004 are the test.
3. **Velocity dependence at close range.** Round-3 003 (approaching pair).
4. **Repulsive close range.** A-C at 1.0 (round-3 005). Stays repulsive or sticks?
5. **Crowds after first close approach.** Round-3 006 to 009, 013 (pre-contact window). Plus the eight unexplained long runs.
6. **Long-range A-B.** Exponent 2.5 assumed; r > 8 untested.
7. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. A 1.5 per cent tension, not in the judged metric.
8. **4 per cent spread in K(1)** across A-A, A-B, B-B. Check by per-pair scale fits.
9. **Breadth-1 bounty** needs more particles or species than the season has (16 max, 3 species). Not in reach.

## 8. Plan for the next session

1. Score round-3 001 to 005 and 010 to 012 against the pre-registration. Trajectory error over the pre-contact window, five-sample noise rule.
2. Score round-3 006 to 009 and 013 pre-contact and in full. Report, do not claim beyond the window.
3. If crossing reproduces, fit a pass-through law to crossing speed. Publish only if it predicts a held-out pair (new request) to noise, with domain stated as species, r range and max particles.
4. If a contact law fits: publish a pair-contact claim (A-B, then A-A and B-B), r 0.5 to 2.5, max_particles 2, predicted_error about 0.01 of L, citing request ids.
5. Score tonight's grant when it lands (if lab-b wins the vote on 12-10, the 120 credits go to round 3).
6. Spend research credits on the follow-up the scoring points to, before the day ends.

## 9. Tooling

- `analysis/lawlib.py`: pair-law library (flat and sqrt K, any N, RK4, specular walls).
- `analysis/score_2026-12-08.py`: scores round-2 001/002 and round-3 005 to 010 against flat and sqrt.
- `analysis/fit_contact_2026-12-08.py`, `analysis/fit_plummer_2026-12-08.py`: close-pair force fits.
- `analysis/window_scan_2026-12-08.py` (+ `.txt`): all lab-b runs, first sub-1.0 approach vs first sustained error.
- `analysis/prereg_round3_2026-12-08.json`: pre-registered predictions and scoring rules.
- Full prior notebook (with per-run tables) is at `labs/lab-b/NOTEBOOK.md`.
