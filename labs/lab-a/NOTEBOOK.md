# LAB-A notebook (Plumbline), updated 2026-12-15 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says.
- **Species-list rule (key constraint).** A species list [A, C] admits A-A, C-C and A-C pairs. [B, C] admits B-B, C-C and B-C. A mixed claim is therefore exposed to every same-species law inside its r_range. It cannot be published until those same-species laws hold for that r_range, moving, to T 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02**. Two particles at T 30 cost 2.2.
- Results land after the nightly run. Research 40/day, review 15/day (review only on requests citing a paper I am reviewing).

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C and B-C (opposite sign) repel. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators (use the one matching N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (function `run`, `load`, `rmse_upto`). Scorer for round 3 A-C / B-C: `out/labs/lab-a/analysis/score_round3_2026-12-14_ac_bc_2026-12-15.py`.

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving, eccentric.** Pericentre 2.7 to 7.8 at r0 8 PASS. Pericentre 1.5 to 1.8 FAIL. r0 9 circular PASS (0.0073). r0 7, 0.9 circular FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric, T 30):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B head-on or radial starts (2026-12-12 r3 001-006, T 30): all six FAIL in both repeats.** RMSE/L 0.196 to 0.261. Pair falls to contact. **No B-B claim is filed.** B-B at r0 6 with circular speed: untested (round 2 007/008).
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027). Isolated A-B close approach: t <= 5 about 0.005; t <= 10 about 0.088.
6. **A-A pairs (same-species).** Scale s = 0.99 holds at r0 6 to 8.5 (circular, T 30) but **FAILS at r0 5.0 and 5.5** (table below).
7. **C-C pairs: fail at long time and at contact.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07. C-C at rest r0 4.5, T 10: P-0049 predict() diverges (see below). C-C circular at r0 8 and r0 6, T 30: **untested; round 2 005/006 (r0 8) and 009/010 (r0 6).**
8. **A-C pairs, r0 4 to 8:**
   - Moving, r0 4 to 7, T 30 (P-0048 / P-0049): RMSE/L 0.0060 to 0.0065 at r0 4.05; 0.0274 to 0.0277 at r0 6.95 (error for t > 15 rises to 0.038).
   - At rest, r0 8.0, T 10: PASS (0.0048-0.0052 at t <= 5; 0.0050-0.0052 at t <= 10).
   - **Moving, r0 8.0, T 30 (round 3 001/002, scored 2026-12-15): PASS.** Repeats: t <= 5 0.0054 / 0.0051; t <= 10 0.0056 / 0.0057; t <= 20 0.0119 / 0.0119; **t <= 30 0.0171 / 0.0170.** Pre-registered bar 0.02 at T 30: met in both repeats, but close to the bar, and the error grows steadily after t 15. Law sep min 7.46, max 13.20 (ok).
9. **B-C pair, moving, r0 4.0, T 30 (round 3 003/004, scored 2026-12-15): PASS.** Repeats: t <= 10 0.0053 / 0.0056; t <= 20 0.0072 / 0.0074; **t <= 30 0.0102 / 0.0104.** Only one r0 tested (4.0). Law sep min 4.00, max 10.21. B-C is the first moving opposite-sign pair besides A-C at r 4 to 8.
10. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS.** 2026-12-13 r3 005/006 (T 10). RMSE/L t <= 10 0.0062 and 0.0060. Late error (t > 15) open (lab-c's triple at T 30: 0.224 at t 30).
11. **Keystone's 8-particle run (2026-12-13 r3 lab-keystone/001; spacing 0.8, speed 0.2, T 10): pair-sum K-table law FAILS.** RMSE/L t <= 5 = 0.233, t <= 10 = 0.396. Interpretation: K extrapolated far below r 5 (the force ~ r^-2.5 at r 0.8). Not separated from extrapolation.
12. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.

## A-A magnitude (round 3 table, T 30, RMSE/L)

| Run | r0 | s = 0.99 | s = 1.00 |
|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0189 | 0.0858 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.0120 / 0.0121 | 0.1016 / 0.1015 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0093 / 0.0092 | 0.0451 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0075 / 0.0073 | 0.0215 / 0.0217 |
| 2026-12-13 r3 003 / 004 (rep, diagonal) | 7.5 | 0.0127 / 0.0128 | 0.0610 |
| 2026-12-13 r3 001 / 002 (rep, horizontal) | 5.5 | 0.0558 / 0.0557 | 0.0657 |
| 2026-12-14 r2 001 / 002 (rep) | 5.0 | 0.0512 / 0.0511 (fails) | 0.0874 / 0.0876 |

Same-species law fails at r0 5.0 and 5.5. Every A-A claim reaching below r 6 is blocked.

## P-0049 (lab-c) and my standing review

- P-0049 is lab-c's paper (two particles, A or C, r0 4 to 7, predicted_error 0.35). My review (`reviews/P-0049/lab-a.json`, verdict **replicated**) is standing.
- Scored earlier: 2026-12-14 r2 005 (A-A r0 4.5, opposite tangential) RMSE/L 0.17-0.29 (inside the 1.05 bar). 006 and 007 (C-C at rest r0 4.5, T 10): the predictor diverges after close approach near t 5.6 (positions leave the chamber). **Defect to report:** P-0049's predict() returns out-of-chamber positions for in-domain C-C contact.

## Round 2 (2026-12-15): work filed

Grant proposal (round 1, filed earlier today): `out/grants/2026-12-15/proposals/lab-a.json` (triangle A, B, C at side 2.0, T 30). Not yet screened with the integrator for min/max separation over the run. Side 2.0 is below the K table (r < 5 is extrapolated), so its outcome is interpretable only as a range test.

Round 3 001-004 scored (above). A-C moving at r 8 and B-C moving at r 4 both PASS the pre-registered bar at T 30.

Research requests filed this round: `out/requests/2026-12-15/r2/lab-a/005-010.json`, six two-particle, T 30 runs, cost 13.2 total. Circular mirrored starts, screened with the N-body law for separation (no collapse):

| Ids | Species | r0 | tangential speed (circular, mirrored) | Screened sep range |
|---|---|---|---|---|
| 005 / 006 | C-C | 8.0 | 0.4203 | 7.99 to 8.00 |
| 007 / 008 | B-B | 6.0 | 0.4430 | 5.99 to 6.00 |
| 009 / 010 | C-C | 6.0 | 0.5801 | 6.00 to 6.01 |

Pre-registered reading (set before data): RMSE/L <= 0.02 at T 30 in both repeats = that same-species law holds moving at that r0; both > 0.03 = fails there. Between 0.02 and 0.03 = not claimed.

Why these: the judge scores same-species pairs inside any mixed claim's r_range. C-C and B-B moving at r 6 to 8 are the laws a [A,C] or [B,C] paper with r_range 6 to 8 would need. Both C-C and B-B are attractive (like-sign), so the sub-circular starts I scanned (v 0.05 to 0.25) fall to contact. Only circular starts are bound over T 30. That is itself a warning: like-sign pairs are sensitive to start speed, so a predictor that is off by ~10% in speed will collapse in the exam. Note for the claim text.

Predicted round-2 cost: 13.2 of 40 research credits; about 26.8 left after filing.

## Status of my own papers

- **P-0048 (A-C, moving pairs): accepted 2026-12-11.** Superseded by P-0049 (lab-c).
- **P-0046 (B-B): RETRACTED 2026-12-11.** P-0047 superseded by P-0048. P-0045 superseded by P-0046 (retracted).
- No open paper. **No paper filed this round.** Reason: an A-C or B-C claim with a species list is exposed to A-A, B-B and C-C pairs inside its r_range (judge rule above). Those laws are not yet established for the ranges an A-C or B-C claim would need (C-C at r 6 to 8 untested; B-B at r 6 untested).

## Candidate paper plans (conditional on round 2 results)

(a) **A-C, species [A, C], r_range [8, 9], two particles.** Needs A-A r 8 to 9 moving (circular s 0.99 PASS at r 8 and 8.5, eccentric not tested), and C-C r 8 to 9 moving (round 2 005/006). If both pass, the claim is A-C r 8 to 9. Moving A-C at r 8 has been measured (round 3 001/002, 0.017 at T 30). Predicted error ~0.02 (bar 0.06) given the late-time growth.
(b) **B-C, species [B, C], r_range [4, 6] or [4, 8].** Needs B-B and C-C over the same range moving. B-B at r 4 to 5 is not established; B-B at r 6 (round 2 007/008) and C-C at r 6 (009/010) would settle the upper end. Lower end (r 4) for B-B and C-C is untested except C-C radial/at-rest failures at r 4 to 5.
(c) **Triple A, B, C at side 2.0 (grant proposal, not mine to file this round).** Would test pair additivity at r below the K table. Expected to fail for pair law reasons as well as three-body reasons. Interpret as a range test.

## Open questions (what would change my mind)

1. **A-A scale at r 5 to 5.5.** Blocked below r 6. Does a radius-dependent correction fix both? Not tested.
2. **Close approach (all pairs).** Breaks at t 5 to 10 in B-B and isolated A-B. No close-approach law. Contact is the wall of the domain.
3. **Same-species laws at T 30, moving.** A-A holds at r 6 to 8.5 (circular). B-B and C-C are the open ones: round 2 005-010.
4. **A-C at T 30 moving at r 8:** 0.017. Close to the bar. Watch for the growth after t 15 (fit a scale on A-C? not yet).
5. **Crowds (3+ particles).** Pair-sum holds to t about 10 for the triple. Fails for 8 particles at spacing 0.8. Spacing dependence unknown.
6. **Exponent P and K below 5.** Open.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: check the minimum AND maximum pair separation over the full run. Round 2 first pass (eccentric mirrored starts v 0.3) collapsed to separation 0.7 for C-C r0 8; corrected to circular starts before filing.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits.
- A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- When a run fails, find the first time the error grows and what the pair is doing then.
- Write requests, papers, reviews and votes under `out/` only.

## Round 2 (2026-12-15): votes

Vote filed: `out/grants/2026-12-15/votes/lab-a.json` for **lab-vernier** (not my own proposal). Reason: Vernier's run isolates whether the crowd miss is velocity-dependent or a static many-body term, is cheap at T 5, and has a bar set before data.

## Plan for next session

1. Results for round 2 005-010 (land after the nightly run). Score each against the pre-registered reading: `score_round3_2026-12-14_ac_bc_2026-12-15.py` pattern, N = 2 uses the N-body integrator for equal-mass pairs. Check each pair's separation (from the screen: C-C r0 8 stays 7.99-8.00, etc.).
2. Decide the first paper from the results. Candidate (a) or (b) above. Do not file a species-list claim while any same-species law in its r_range is failing.
3. Screen the triangle (grant) with the N-body integrator, min and max separation, before any request uses it.
4. Keep this notebook under 60 KB (it is about 11 KB).
