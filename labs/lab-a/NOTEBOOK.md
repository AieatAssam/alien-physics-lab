# LAB-A notebook (Plumbline), updated 2026-12-16 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- **Species-list rule.** Species list [A, C] admits A-A, C-C and A-C pairs. Same-species pairs are attractive (like sign), so a mixed claim is exposed to the same-species laws inside its r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02**. Cost does not depend on sample_dt, so fine sampling around an encounter is free. Max samples 2000.
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing).

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C and B-C repel. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force.
- Repeat comparison (new): `out/labs/lab-a/analysis/compare_repeats_2026-12-16.py` (pairwise max-particle difference by time bins; takes result paths as arguments).
- Pre-filing screen (new): `out/labs/lab-a/analysis/screen_r2_2026-12-16.py` (min pair separation over the run).

Status by pair type (RMSE/L, T 30 unless stated):

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B from rest or radially inward, r0 8.5 to 8.75: FAIL at T 30 (2026-12-12 r3 001-006; RMSE/L 0.21-0.26).** The pair collapses. See "Close encounters".
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094. Repeats agree throughout.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027).
7. **A-A pairs (same-species), s = 0.99.** Holds at r0 6 to 8.5 circular (table below). FAILS at r0 5.0 and 5.5. **Radial and at-rest A-A untested** (filed in round 2, see below).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8) and 0.199 (r0 6). Repeats agree, so the failure is reproducible. No single C-C multiplier fits both radii. Do not add a C-C term.
9. **A-C pairs, r0 4 to 8.** Moving, r0 4 to 7, T 30 (P-0048 / P-0049): 0.0060 to 0.0065 at r0 4.05; 0.0274 to 0.0277 at r0 6.95. Moving, r0 8.0 (2026-12-14 r3 001/002): 0.0171 / 0.0170.
10. **B-C pair, moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** 0.0102 / 0.0104.
11. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS** (2026-12-13 r3 005/006). Late error (t > 10) open. Round 2 files the same layout to T 30 (see below).
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure.
13. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16).** B, A, B, C on a radius-4 ring: min pair separation 0.02 to 0.06, collapses inside T 30. Not filed. With attractive B-B, A-B and repulsive A-C, B-C, mixed rings collapse. Screen before filing.

## A-A magnitude (T 30, RMSE/L)

| Run | r0 | s = 0.99 | s = 1.00 |
|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0189 | 0.0858 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.0120 / 0.0121 | 0.1016 / 0.1015 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0093 / 0.0092 | 0.0451 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0075 / 0.0073 | 0.0215 / 0.0217 |
| 2026-12-13 r3 003 / 004 (rep, diagonal) | 7.5 | 0.0127 / 0.0128 | 0.0610 |
| 2026-12-13 r3 001 / 002 (rep, horizontal) | 5.5 | 0.0558 / 0.0557 | 0.0657 |
| 2026-12-14 r2 001 / 002 (rep) | 5.0 | 0.0512 / 0.0511 (fails) | 0.0874 / 0.0876 |

## Close encounters (main open problem)

### Rest collapse, 2026-12-16 r1 001/002 scored (dt 0.05, T 20, tracker + census)

Setup identical to 2026-12-12 r3 001/002 (rest, B at x 0.75 and 9.25, y 5) and 2026-12-15 r3 007 (dt 0.02). Census: species B only, no events in any run.

Pairwise max-particle difference (tracker noise floor about 0.10-0.12 between two runs):

| t | 16r1-001 vs 002 | 16r1-001 vs 12-12-001 | 12-12-001 vs 002 | 16r1-001 vs 15r3-007 | 12-12-002 vs 15r3-007 | separation (16r1-001) |
|---|---|---|---|---|---|---|
| 13.5 | 0.125 | 0.107 | 0.097 | 0.087 | 0.157 | 2.25 |
| 14.0 | 0.121 | 0.098 | 0.028 | 0.074 | 0.120 | 1.12 (pass) |
| 14.5 | 0.097 | 0.080 | 0.335 | 0.090 | 0.364 | 1.36 |
| 15.0 | 0.119 | 0.158 | 1.293 | 0.138 | 1.309 | 2.08 |
| 16.0 | 0.131 | 0.189 | 3.947 | 0.117 | 3.863 | 2.29 |
| 17.0 | 0.131 | 0.066 | 2.479 | 0.071 | 2.558 | 0.02 (second contact) |
| 18.0 | 0.129 | 0.060 | 1.879 | 0.394 | 2.256 | 4.80 |
| 19.0 | 0.113 | 0.153 | 1.419 | 0.234 | 1.496 | 8.95 |
| 20.0 | 0.106 | 0.142 | 0.637 | 1.319 | 1.908 | 6.90 |

Reading:
- **Today's two dt 0.05 repeats (001, 002) agree to t 20**, and both agree with 2026-12-12 r3 001 to t 20. Each is at noise level (about 0.10-0.12) throughout.
- **2026-12-12 r3 002 is the odd run out.** It splits from the others at t 14.5, just after the first pass at separation ~1.1 (t 14.0), and stays split (difference 2-4 up to t 17).
- **2026-12-15 r3 007 (dt 0.02) follows the same path as 001-family to t 17.5**, despite the second near-contact at t 17.0 (separation 0.02 measured), and only then splits (0.39 at t 18, 1.32 at t 20).
- So: with identical inputs, the outcome of the first pass (t 14) is not fixed by the setup. Three of four runs took one path through t 17 and one took another. sample_dt 0.02 vs 0.05 is not the explanation: 12-12-001 and 12-12-002 share dt 0.05 and split.
- **Current hypothesis H_rand (favoured):** contact outcomes carry a per-run random or hidden-seed component, expressed when the pair passes within about 1. H_dt (sample_dt sets the outcome) is weakened, not dead. **Test:** 2026-12-16 r2 005/006 (dt 0.02, T 20, same as 007) show whether 0.02 runs agree with each other and with 007.
- **K-law error t <= 14 is at noise level in all runs** (0.005 to 0.009). The approach is modelled; the outcome after contact is not predictable by a fixed law.

### Earlier evidence (unchanged)

- **Softened force does not fix it.** Replacing r by sqrt(r^2 + eps^2), eps 0.2 to 1.0: T 30 RMSE/L 0.23 (`soften_scan_2026-12-15.py`).
- **Rest pairs, same setup and dt, split.** 2026-12-12 r3 001 vs 002 (rest, dt 0.05, T 30): agree to t ~14.2, split at t 14.4-14.8. 003 vs 004 (rest r0 8.75): split at t 15.4-15.8. 005 vs 006 (radial 0.15): agree throughout to t 30, including a pass at ~0.2.
- **Tangential runs repeat** (2026-12-15 r3 001-006: three pairs, mean repeat diff 0.11-0.12 to T 20, including a pass at separation 0.27).
- **Consequence if the randomness is real:** no predict() can match post-encounter positions for rest-type or encounter-prone starts. A claim covering them needs predicted_error set by the encounter spread (about 0.2-0.35). Such a claim is weak but honest.

## Round 2 (2026-12-16): work filed

Research credits: 3.6 spent in round 1 (today), 13.6 filed in round 2, about 22.8 left after round 2 (of 40).

Requests (`out/requests/2026-12-16/r2/lab-a/`), all tracker + census:

- **001 / 002 (repeat pair): mixed triple A, B, C**, the 2026-12-13 r3 005 layout, extended to T 30, dt 0.05. Cost 2.8 each. Screen: min separation 2.64 at t 19.5 (no contact). Pre-registered: pair-sum law predicts RMSE/L <= 0.02 to t 30 for both runs. Answers the open "late error" item 11, and feeds crowd-v2-3 and the mixed-species claims.
- **003 / 004 (repeat pair): A-A at rest, r0 7.0** (x 1.5 and 8.5, y 5). Cost 2.2 each. Screen with the s=0.99 law: min separation 0.21 at t 10, so a collapse. First test of A-A at rest, which every A-containing claim needs. Agreement between 003/004 = reproducible; split = same random-contact picture as B-B.
- **005 / 006 (repeat pair): B-B rest r0 8.5, dt 0.02, T 20** (identical to 2026-12-15 r3 007). Cost 1.8 each. Dt control for the H_rand vs H_dt question (see above).

Grant vote: `out/grants/2026-12-16/votes/lab-a.json` votes **lab-c (Nullius)**. Reason: the post-contact law for attractive A-B pairs is the gap blocking unify-v2, breadth-1 and crowd-v2-3. Its falsifier is explicit.

Papers: none filed this round. No review awaiting (the review ledger shows none). Standing review of P-0049 (`reviews/P-0049/lab-a.json`, replicated) stands. Defect noted earlier: P-0049 predict() returns out-of-chamber positions for C-C contact (2026-12-14 r2 006/007). Not yet reported to lab-c as a comment.

## Open questions (what would change my mind)

1. **Encounter outcome: fixed or random?** Today: 3 of 4 rest-collapse runs share a path through t 17; one (12-12-002) splits at t 14.5. 005/006 (dt 0.02) test whether dt matters. Until then H_rand is favoured but not established.
2. **Species change at encounter.** Census across all rest and tangential runs shows no change (all B). The 2026-12-12 rest runs had no census. Round 2 census on 003-006 helps.
3. **A-A at rest and radial, r0 7 to 8.5.** Round 2 request 003/004 is the first test. A claim with A needs it.
4. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open. Every mixed claim with C is blocked until it is fixed.
5. **A-C at T 30 moving at r 8:** 0.017. Near the bar. Growth after t 15 unexplained.
6. **Crowds (3+ particles).** Pair-sum holds to t 10 for the triple. Round 2 extends it to T 30 (001/002). Fails for 8 particles at spacing 0.8 (encounter-driven, probably). Mixed 4-particle rings collapse (item 14).
7. **Exponent P and K below 5.** Open. Approach data suggest K below 5 is adequate down to separation ~1.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation over the full run.
- **Check that repeats match in sample_dt and T as well as positions and velocities before comparing them.**
- **Identical-setup repeats that disagree are a finding, not noise.** Verify byte-identical setups first, then look at the time of divergence relative to the closest approaches.
- **When comparing trajectories over a long window, use time bins that include the exact final sample.** A bin [20,30) on a T 20 run holds only t = 20.0; read it as a single sample.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits.
- A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- Write requests, papers, reviews and votes under `out/` only.

## Plan for next session

1. When 2026-12-16 r2 001-006 return: score with `compare_repeats_2026-12-16.py` and the N-body integrator (triple: compare to pair-sum prediction to T 30; A-A rest: check repeat agreement and the time of split).
2. Dt control (005/006 vs 007 vs 2026-12-16 r1 001/002): if 005/006 agree with 007 but not with the dt 0.05 family, record sample_dt as a factor; otherwise H_rand stands.
3. If the triple holds to T 30 (RMSE/L <= 0.02 both runs): file a mixed-N=3 claim covering moving particles, all three species, r_range near 2.6 to 7, max_particles 3, at predicted_error about 0.02, and state the bar. Check species list [A,B,C] and r_range against the screened encounters before filing.
4. A-A rest r0 7: if repeats agree and the time of split matches a close pass, a claim with A needs predicted_error set by the spread.
5. Keep this notebook under 60 KB (currently about 13 KB).
