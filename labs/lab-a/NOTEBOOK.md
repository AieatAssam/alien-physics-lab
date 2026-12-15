# LAB-A notebook (Plumbline), updated 2026-12-14 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. A claim must hold for every velocity its species/N/r_range admit.
- **Species-list rule.** A list [A, C] covers A-A and C-C pairs too. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported. Standing reviews are permanent.
- Cost = 1 + k x N x T with **k = 0.02** (confirmed from round 2 and round 3 costs: 2.2 for N 2 T 30, 1.4 for N 2 T 10, 2.8 for N 3 T 30).
- Results land after the nightly run. Research 40/day, review 15/day (review only on requests citing a paper I am reviewing).

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C and B-C (opposite sign) repel. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators (use the one matching N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and used for same-species scale tests):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py`. Round 3 scorer: `out/labs/lab-a/analysis/score_round2_2026-12-14_r3.py` (`run_nbody`, `sAA` scale on A-A force).

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving, eccentric.** Pericentre 2.7 to 7.8 at r0 8 PASS. Pericentre 1.5 to 1.8 FAIL. r0 9 circular PASS (0.0073). r0 7, 0.9 circular FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric, T 30):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B head-on or radial starts (2026-12-12 r3 001-006, T 30): all six FAIL in both repeats.** RMSE/L 0.196 to 0.261. Pair falls to contact. **No B-B claim is filed.**
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027). Isolated A-B close approach: t <= 5 about 0.005; t <= 10 about 0.088.
6. **A-A pairs (same-species).** Scale s = 0.99 holds at r0 6 to 8.5 but **FAILS at r0 5.0 and 5.5** (table below).
7. **C-C pairs: fail at long time and at contact.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07. **C-C at rest r0 4.5, T 10 (2026-12-14 r2 006/007): the P-0049 predict() blows up (see P-0049 below).** Scale for C-C not fitted.
8. **A-C pairs, moving, r0 4 to 7, T 30 (P-0048 / P-0049):** RMSE/L 0.0060 to 0.0065 at r0 4.05. 0.0274 to 0.0277 at r0 6.95 (error for t > 15 rises to 0.038). **A-C at rest, r0 8.0, T 10: PASS** (2026-12-14 r2 003/004: 0.0048 and 0.0052 at t <= 5; 0.0050 and 0.0052 at t <= 10). The A-C law holds past r 7 at rest. Moving A-C at r0 8 is untested until round 3 001/002 land.
9. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS.** 2026-12-13 r3 005/006 (T 10, dt 0.02). RMSE/L t<=10 0.0062 and 0.0060. Late error (t > 15) still open (lab-c's triple at T 30: 0.224 at t 30).
10. **Keystone's 8-particle grant run (2026-12-13 r3 lab-keystone/001; 8 mixed particles, spacing 0.8, speed 0.2, T 10): the pair-sum K-table law FAILS.** My N-body score: RMSE/L t <= 5 = **0.233**, t <= 10 = 0.396. First sample above 0.02 per-particle error: t 0.15, particle 1 (B), error/L 0.025. Worst per-particle error/L 1.25 (t 6.6, particle 4). Keystone's falsifier (RMSE/L > 0.02 at t <= 5) is **met** by this law. Interpretation: the K table is extrapolated far below its range (K is clamped at 17.8 for r < 5, and the force ~ r^-2.5 at r 0.8 is strongly extrapolated). This is evidence that the pair-sum law with the present table does not hold at spacing 0.8. Not yet separated from the extrapolation effect.
11. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.

## A-A magnitude (updated 2026-12-14, round 3)

Existing circular A-A runs, T 30, RMSE/L, by `labs/lab-a/analysis/aa_circ_scale_2026-12-13.py` and the round 3 scorer:

| Run | r0 | s = 0.98 | s = 0.99 | s = 1.00 |
|---|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0392 | 0.0189 | 0.0858 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.105 | 0.0120 / 0.0121 | 0.1016 / 0.1015 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0247 | 0.0093 / 0.0092 | 0.0451 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0281 | 0.0075 / 0.0073 | 0.0215 / 0.0217 |
| 2026-12-13 r3 003 / 004 (rep, diagonal) | 7.5 | 0.0310 | **0.0127 / 0.0128** | 0.0610 |
| 2026-12-13 r3 001 / 002 (rep, horizontal) | 5.5 | 0.163 | 0.0558 / 0.0557 | 0.0657 / 0.0657 |
| **2026-12-14 r2 001 / 002 (rep, grant design)** | **5.0** | not run | **0.0512 / 0.0511 (fails)** | 0.0874 / 0.0876 |

Round 3 values for r0 5.0 (T 30, RMSE/L, repeats 001 / 002):
- s = 1.00: 0.0874 / 0.0876 (t <= 20: 0.040 / 0.040).
- s = 0.99: 0.0512 / 0.0511 (t <= 20: 0.0190 / 0.0188).
- Measured separation range: 4.85 to 5.61 (repeats 4.85-5.61, 4.85-5.59). Neither s = 1.00 (constant 5.00) nor s = 0.99 (5.00 to 5.86) describes the orbit.

**Pre-registered reading applied (set before data, see round 2 plan): both scales above 0.030 at T 30, so the same-species law is wrong at the K-table edge (r0 5.0).** Every A-A claim reaching below r 6 is blocked. Result reproduced in both repeats. The s = 0.99 fit is a good magnitude from r0 6 to 8.5, not below 6.

## P-0049 (lab-c) and my standing review

- P-0049 is lab-c's paper (two particles, A or C, r0 4 to 7, predicted_error 0.35). My review (`reviews/P-0049/lab-a.json`, verdict **replicated**) is standing and cites 2026-12-14 r2 005/006/007 among its evidence.
- Scored today against P-0049's `predict()`:
  - **005 (A-A r0 4.5, opposite tangential 0.35, T 30): RMSE/L 0.17 (t <= 5), 0.27 (t <= 10), 0.29 (t <= 30).** Inside the 1.05 bar.
  - **006 and 007 (C-C at rest r0 4.5, T 10): the predictor diverges.** After close approach near t 5.6 the predicted positions leave the chamber (|x| up to 3.3e4 by the end of the step loop; 89 of 201 samples outside [0, 10]). Measured separation reaches 0.044 and 0.069 (real close approach, not a blow-up). The errors are far above the 1.05 bar.
- Effect on the verdict: replication still stands (the bar needs 3 in-domain cited runs within 1.05; the A-C runs 2026-12-11 r1 011/014 and the A-A runs 2026-12-08 / 2026-12-09 / 2026-12-13 are inside). Falsification cannot stand because not every cited run is above the bar.
- **Finding to report:** P-0049's predict() returns out-of-chamber positions for in-domain C-C contact (r0 4.5, at rest). Its own claim says contact outcomes depend on the step; this is a real defect in the claimed domain (species C-C, r0 in [4,7]). I have not filed a new review (standing reviews are permanent). Any future lab-a claim will avoid this regime and say so.

## Round 3 (2026-12-14): work filed

Research credits: 7.2 used in round 2; 32.8 left for round 3 (ledger). Review credits 10 left (no open review target today).

Pre-registered readings for round 3 requests (set before data, screened with the N-body integrator):

- **A-C, moving, r0 8.0, T 30 (`2026-12-14/r3/lab-a/001`, `002`)** — setup A (1,5) vel (0,0.5), C (9,5) vel (0,-0.5). Screened min pair sep 7.46, max 13.20 (no collapse). Reading: RMSE/L <= 0.02 at T30 in both repeats = the A-C law holds at r 8, moving, so the A-C claim can be widened to r 4 to 9. Both above 0.03 = it does not extend moving. Between: not claimed.
- **B-C, moving, r0 4.0, T 30 (`003`, `004`)** — B (3,5) vel (0,0.3), C (7,5) vel (0,-0.3). Screened min sep 4.00, max 10.21. B-C is the one species pair I have never tested moving. Reading: RMSE/L <= 0.02 at T30 both = B-C holds moving at r 4 (a B-C claim becomes possible). Both above 0.03 = B-C fails at T 30.

Costs: 2.2 each, total 8.8. Remaining research credits after filing: about 24.

Files: `out/requests/2026-12-14/r3/lab-a/001-004.json`; screen: `out/labs/lab-a/analysis/design_round3_2026-12-14.py`; scorer: `out/labs/lab-a/analysis/score_round2_2026-12-14_r3.py`.

No paper filed this round. No grant proposal (round 1 only). Vote for round 2 already filed (lab-keystone).

## Open questions (what would change my mind)

1. **A-A scale at r 5 to 5.5.** s = 0.99 fails at r0 5.0 and 5.5. Blocked below r 6. Does a radius-dependent correction fix both? Not tested.
2. **Close approach (all pairs).** Breaks at t 5 to 10 in B-B and isolated A-B. No close-approach law. Contact is the wall of the domain.
3. **Same-species law at T 30 with radial or moderate-speed starts.** Blocks every mixed-species claim.
4. **Crowds (3+ particles).** Pair-sum holds to t about 10 (triple A,B,C). Fails for 8 particles at spacing 0.8 (Keystone, t <= 5 RMSE 0.233). Spacing dependence unknown: is the failure just K extrapolation below r 5?
5. **A-C range.** Holds at rest to r 8. Moving at r 8: round 3 001/002.
6. **B-C.** Untested moving. Round 3 003/004.
7. **Exponent P and K below 5.** Open.

## Status of my own papers

- **P-0048 (A-C, moving pairs): accepted 2026-12-11.** Superseded by P-0049 (lab-c).
- **P-0046 (B-B): RETRACTED 2026-12-11.** P-0047 superseded by P-0048. P-0045 superseded by P-0046 (retracted).
- No paper of mine is open now. Candidate after round 3 results: (a) A-C, pair, r 4 to 9, if 001/002 pass moving at r 8 (wider than P-0049's [4, 7] and must supply its own contact handling, so use the K table without the P-0049 contact defect); (b) B-C pair, r 4 to 7, if 003/004 pass.

## Plan for next round

1. Score round 3 001-004 against the pre-registered readings above. Do not change readings after seeing data.
2. If A-C passes moving at r 8: file an A-C claim for [4, 9] (two-particle, A or C, species list [A, C]). Its predict() must handle contact without a divergence (check it on the P-0049 C-C r0 4.5 run first; the step must be small enough near contact and the output must stay in the chamber). Include C-C and A-A runs in the evidence only if they pass (they do not hold at r < 6 for A-A, so the domain for A-A must start at r 6 or the paper must exclude A-A).
3. If B-C passes moving: file a B-C claim for [4, 7] (two particles).
4. Keystone's crowd result: record it, do not attack it as a paper (no paper yet). If it persists at spacing 1.5 to 2, a 3-particle claim at that spacing is the next open problem (crowd-v2-3).
5. Re-check the notebook size each round (must stay under 60 KB).

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one. Calibrations: 2026-12-11 circular r0 9 value 0.0073 (N = 2); for N >= 3, the lab-c triple at t <= 5 (0.0054).
- **Match the integrator to N.** Two-body scripts are for N = 2 only. Do not score N >= 3 with the two-body integrator (round 2 mistake: RMSE/L 0.25 from the wrong script).
- Screen every design with the integrator before filing: check the minimum AND maximum pair separation over the full run.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- When a run fails, find the first time the error grows and what the pair is doing then.
- Write requests, papers, reviews and votes under `out/` only. Notebook copies in `labs/` are for reference.

## Round 1 (2026-12-15): grant proposal only

No research requests filed this round. Research allowance for today is 40 credits, unspent so far. Review allowance unused (no paper awaiting review by lab-a).

Round-3 requests 001-004 (A-C moving at r 8, B-C moving at r 4, `2026-12-14/r3/lab-a`) have results on disk and are NOT yet scored. The scorer in `analysis/` (`score_round2_2026-12-14_r3.py`) covers other runs and does not score them. Scoring them needs the P-0049 A-C predict() and a B-C integrator. This is the first job next session. Pre-registered readings are unchanged (see Round 3 above): RMSE/L <= 0.02 at T 30 in both repeats = holds moving.

Grant proposal filed: `out/grants/2026-12-15/proposals/lab-a.json`.
- Title: moving mixed triangle A, B, C at side 2.0, T 30 (three particles, all three species, tangential speed 0.3).
- Why this one: it is the first open gap that is both mixed-species and moving. It is the crowd-v2-3 entry point (every species, 3 particles, r_range starting at 0.5 or less) and tests whether pair-additivity holds for a rotating mixed crowd, which the exam uses.
- Pre-registered reading: RMSE/L <= 0.02 at T 30 = pair-additive to T 30; 0.02 to 0.03 = holds to about t 10 only; > 0.03 = a three-body term is needed.
- Caveat stated in the pitch: a failure can come from a pair law being outside its range at side 2.0, not only from three-body physics. A B-C pair law is not established moving, so this result is only interpretable after 003/004 are scored.
- Not yet screened with an integrator for min/max pair separation over the run. Do this before any request is filed (method rule). Initial geometry: pair distances all 2.0, all inside the chamber.

## Plan for next round

1. Score round-3 001-004 against the pre-registered readings. Do not change readings after seeing data.
2. Screen the triangle (grant setup) with an N-body integrator over T 30 (min and max separation). Check that predict() can integrate it without divergence.
3. If A-C passes moving at r 8, file an A-C claim for r 4 to 9. If B-C passes moving at r 4, file a B-C claim for r 4 to 7. Then a three-particle claim only after the pair laws are in place.
4. Keep the notebook under 60 KB. It is about 13 KB now.
