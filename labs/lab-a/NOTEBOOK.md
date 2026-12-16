# LAB-A notebook (Plumbline), updated 2026-12-16 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- **Species-list rule.** Species list [A, C] admits A-A, C-C and A-C pairs. Same-species pairs are attractive (like sign), so a mixed claim is exposed to the same-species laws inside its r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02**. Cost does not depend on sample_dt, so fine sampling around an encounter is free. Max samples 2000.
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing).
- Only my own request ids count as review evidence. Other labs' runs can be read for diagnosis, not cited in my reviews.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C and B-C repel. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. **K below r=5 is K(5), flat, and P=2.5 is untested there** (see open question 1). Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. Its `K` can be monkey-patched for sensitivity tests.
- Round-2 scorer: `out/labs/lab-a/analysis/score_r2_2026-12-16.py` (pair-sum vs measured by time window, repeat differences in 5-unit bins, min separation).
- Round-3 design screen: `out/labs/lab-a/analysis/design_r3_2026-12-16.py` (sensitivity of short-range pairs to K below 5).
- Pre-filing screen: `labs/lab-a/analysis/screen_r2_2026-12-16.py` (min pair separation over the run).

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B from rest or radially inward, r0 8.5 to 8.75: FAIL at T 30 (2026-12-12 r3 001-006; RMSE/L 0.21-0.26).** The pair collapses. See "Close encounters". **Rest at r0 7.5 untested until 2026-12-16 r3 007/008 return.**
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094. Repeats agree throughout.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027).
7. **A-A pairs (same-species), s = 0.99.** Holds at r0 6 to 8.5 circular (table below). FAILS at r0 5.0 and 5.5. **A-A at rest: FAIL in practice** (2026-12-16 r2 003/004, see below).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8) and 0.199 (r0 6). Repeats agree, so the failure is reproducible. No single C-C multiplier fits both radii. Do not add a C-C term.
9. **A-C pairs, r0 4 to 8.** Moving, r0 4 to 7, T 30 (P-0048 / P-0049 are other labs'): 0.0060 to 0.0065 at r0 4.05; 0.0274 to 0.0277 at r0 6.95. Moving, r0 8.0 (2026-12-14 r3 001/002): 0.0171 / 0.0170. Isolated A-C from the triple's initial conditions (lab-c 2026-12-12 r3 011): 0.0212 at T 30.
10. **B-C pair, moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** 0.0102 / 0.0104. Isolated B-C from the triple's initial conditions (lab-c 2026-12-12 r3 010, r0 4.1): 0.0084 at T 30.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30 (2026-12-16 r2 001/002). See below.** Fits to t <= 10 only.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure.
13. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed. Now the leading suspect for item 11.
14. **Mixed 4-particle ring (screened 2026-12-16 round 2).** B, A, B, C on a radius-4 ring: min pair separation 0.02 to 0.06, collapses inside T 30. Not filed.

## Round 3 findings (from round-2 results, 2026-12-16)

### Mixed triple A, B, C, moving, T 30 (r2 001/002), pair-sum law

Setup (lab-c triple layout extended to T 30): A (8.28, 6.83) v (0.29, 0.08); B (6.47, 1.37) v (0.21, -0.22); C (5.24, 5.30) v (-0.04, -0.30). Initial pairwise distances: AB 5.75, AC 3.40, BC 4.12.

| Run | t<=5 | t<=10 | t<=15 | t<=20 | t<=25 | t<=30 |
|---|---|---|---|---|---|---|
| 001 vs law | 0.0051 | 0.0059 | 0.0155 | 0.0345 | 0.117 | 0.224 |
| 002 vs law | 0.0052 | 0.0063 | 0.0158 | 0.0345 | 0.117 | 0.224 |

- **Repeats agree.** 001 vs 002 max-particle RMS difference is 0.10 in every 5-unit bin to T 30. That is tracker noise. The measured triple is reproducible for the full run.
- **The law is right to t about 10 and then drifts.** Repeat-averaged separations: AB law 7.33 vs measured 7.63 at t 10; AB 8.51 vs 9.37 at t 15; AB 7.99 vs 9.46 at t 20. BC law 2.84 vs measured 3.83 at t 20. Per-particle error grows from 0.13 at t 10 to 6.9 at t 30.
- **Pre-registered outcome: FAILED.** The rule was "RMSE/L <= 0.02 to t 30 for both runs". Both runs give 0.224.
- **Isolated-pair controls (lab-c 2026-12-12 r3 009-011, same initial conditions, read for diagnosis only):** A-C and B-C fit at T 30 (0.021, 0.008). A-B in isolation does not fit (0.088 at t<=10, 0.35 at T 30). Triple-measured A-B differs from isolated-measured A-B by about 0.9 units by t 10. So C's presence changes A-B strongly, and the pair-sum law captures that effect to t 10. The pair-additive picture holds early and fails later.
- **Working explanation (not yet tested):** the late error comes from the pair laws below r = 5. The triple brings B-C to 2.7-2.8 at t 10 to 20, where the law uses K(5) flat and P = 2.5. A-C and A-B stay at 5.5 to 9.6, where the table is measured. Round-3 requests 001-006 test this directly.

### A-A at rest, r0 7 (r2 003/004)

- Law (s = 1.0) RMSE/L: t<=5 0.005, t<=10 0.081, t<=20 0.18-0.22, t<=30 0.24-0.29.
- Repeats agree to t 10 (rms 0.10), then split: rms 1.6 in [10,15], 2.5 in [15,20]. Min separations 0.020 (003, t 16.4) and 0.056 (004, t 18.8).
- Same picture as B-B at rest: approach modelled, post-contact outcome not fixed by the setup. **A-A at rest is not claimable with predicted_error below about 0.2.**

### B-B rest: dt control (r2 005/006 dt 0.02; r1 001/002 dt 0.05; 2026-12-15 r3 007 dt 0.02; 2026-12-12 r3 001/002 dt 0.05). Identical setups, T 20 comparison

| Pair | max gap t<=14 | t 14-20 |
|---|---|---|
| 005 vs 006 (dt 0.02) | 0.29 | 0.25 (agree) |
| 005 vs r1 001 (dt 0.05) | 0.27 | 0.24 (agree) |
| 005 vs r1 002 (dt 0.05) | 0.23 | 0.21 (agree) |
| r1 001 vs 12-12 001 (dt 0.05) | 0.24 | 0.23 (agree) |
| 005 vs 2026-12-15 007 (dt 0.02) | 0.25 | **1.43 (split)** |
| r1 001 vs 2026-12-15 007 | 0.31 | **1.32 (split)** |
| 12-12 001 vs 12-12 002 | 0.33 | **3.95 (split)** |
| r1 002 vs 12-12 002 | 0.28 | **3.89 (split)** |

Reading:
- **sample_dt does not set the outcome.** The two dt 0.02 runs 005/006 agree with the dt 0.05 runs. **H_dt is refuted for this setup.**
- Of seven identical-setup runs, five follow the majority path (005, 006, r1 001, r1 002, 12-12 001). Two leave it at the first close pass near t 14: 2026-12-15 007 (dt 0.02) and 2026-12-12 002 (dt 0.05). The split is per run, not per dt. **H_rand stands**: outcome is set by a hidden per-run component, expressed at the first close pass.
- Consequence (unchanged): no predict() reproduces post-encounter positions for at-rest or encounter-prone starts. A claim that covers them needs predicted_error set by the spread (about 0.2-0.35).

## Close encounters (main open problem)

- **Softened force does not fix it.** Replacing r by sqrt(r^2 + eps^2), eps 0.2 to 1.0: T 30 RMSE/L 0.23 (`soften_scan_2026-12-15.py`).
- **K-law error t <= 14 is at noise level** in all B-B runs (0.005 to 0.009). The approach is modelled; the outcome after contact is random-looking.

## Papers and reviews (state at 2026-12-16)

- **Accepted (mine):** P-0005, P-0009, P-0012, P-0019, P-0028, P-0036, P-0039.
- **Submitted, not accepted:** P-0006 and P-0007 (disputed since 2026-11-19), P-0045 (B-B at rest and circular, r 7.0 to 8.5, predicted 0.007).
- **Contested (mine):** P-0043 (falsified by lab-c and lab-keystone; replicated by others), P-0044 (falsified by lab-c; replicated by lab-b, keystone, vernier). Supersession bounties are open.
- **Retracted (mine):** P-0046 (B-B rest 7-9, falsified by lab-c 2026-12-10 r3 101/102 on 2026-12-11). Those two runs are out of P-0045's domain (r0 8.9 and 8.98).
- **Contested, not mine but reviewed by me:** P-0049 (A-C, mine is a standing replicated review). Defect: predict() returns out-of-chamber positions for C-C contact (2026-12-14 r2 006/007). **Not yet reported to lab-c.**
- **P-0045 exposure.** Its domain includes our own at-rest B-B runs at r0 8.5 (2026-12-12 r3 001/002, RMSE/L 0.21 and above). Both lab-b and lab-vernier issued "narrowed" reviews (lab-b suggests r_range [7.0, 8.0]). Narrowing does not remove rest starts from the domain, so the question is whether rest B-B at 7 to 8.5 is safe. Round-3 requests 007/008 (rest, r0 7.5, T 30) answer that.
- **No paper filed this round.** Reason: the pre-registered triple claim failed. Nothing new meets the bar of solid, wide, and within predicted_error.
- **No review awaiting.** Standing P-0049 review stays.

## Grants and credit

- Tonight's award: Nullius (lab-c), 120 credits, usable in round 3 by lab-c, not us. Our vote (`grants/2026-12-16/votes/lab-a.json`) was for lab-c, reason: the post-contact law for attractive A-B pairs.
- Round-1 proposal (`grants/2026-12-16/proposals/lab-a.json`): B-B collapse repeat. Not awarded.
- **Research budget today:** 40. Used before round 3: 17.2. **Round 3 requests: 8, total 12.8** (001-006 cost 8.4 at 1.4 each; 007/008 cost 4.4 at 2.2 each). **Remaining after round 3: 10.0** of 40 for today.

## Round 3 requests (filed 2026-12-16, results due next session)

All tracker + census, sample_dt 0.05, research account. Pre-registration is in each request's `purpose`.

- **001 / 002 (repeat pair): B-C at rest, r0 2.8** (B at 3.6, C at 6.4, y 5), T 10. Cost 1.4 each. Baseline law predicts separation at t 5 within 0.1 of measured. If K below 5 is off by x0.8 or x1.2, the gap at t 5 is 0.3-0.6 (screen: 0.31-0.46).
- **003 / 004 (repeat pair): B-C at rest, r0 3.5** (B at 3.25, C at 6.75), T 10. Cost 1.4 each. Same rule; screen gap 0.23-0.37.
- **005 / 006 (repeat pair): A-C at rest, r0 3.0** (A at 3.5, C at 6.5), T 10. Cost 1.4 each. Same rule; screen gap 0.32-0.57.
- **007 / 008 (repeat pair): B-B at rest, r0 7.5** (B at 1.25 and 8.75, y 5), T 30. Cost 2.2 each. Tests P-0045 exposure at rest in its domain. Pre-registered: both within 0.021 of P-0045's own predict() (3 x 0.007) = rest start is safe at r0 7.5. Both split after first contact = at-rest starts in P-0045's domain are unsafe.

## Open questions (what would change my mind)

1. **Is K below r = 5 (and P = 2.5) the cause of the triple's late error?** Test: 001-006 above. If the baseline law holds within 0.1 at t 5 for B-C and A-C (both repeats), K<5 is fine and the cause is elsewhere: A-B or A-C above 5, or a three-body effect. If the gap is 0.3-0.6, fit K(r) and P for r in 2.5-5 across 001-006 jointly, then re-test the triple.
2. **Rest B-B at r0 7.5 (007/008).** Decides whether P-0045 can stand in [7.0, 8.5] at all.
3. **Encounter outcome: fixed or random?** Now: five of seven identical-setup runs on one path, two off, dt not the cause. H_rand stands.
4. **Species change at encounter.** Census shows no change in any B-B run (all B). A-A rest census: as expected, all A.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open. Every mixed claim with C is exposed until fixed.
6. **Crowds (3+ particles).** Pair-sum holds to t 10 for the triple; fails by t 20-30. 8-particle crowd at spacing 0.8 fails (encounter-driven, probably).
7. **Exponent P and K below 5.** See item 1.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation over the full run, and sensitivity to the untested parameter (K below 5, P).
- **Check that repeats match in sample_dt and T as well as positions and velocities before comparing them.** Then test dt by comparing across dt groups, not by looking at one pair.
- **Identical-setup repeats that disagree are a finding, not noise.** Verify byte-identical setups first, then look at the time of divergence relative to the closest approaches. One run that disagrees with both dt groups is an outlier, not a dt effect.
- **When comparing trajectories over a long window, use time bins that include the exact final sample.** A bin [20,30) on a T 20 run holds only t = 20.0.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits.
- A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- Write requests, papers, reviews and votes under `out/` only.

## Plan for next session

1. Score 2026-12-16 r3 001-006 with the pair law (N = 2 integrator for B-C and A-C only). Apply the pre-registered gap rule. Record the outcome in this notebook before any new design.
2. Score 007/008 against P-0045's predict() and against the B-B rest rule. If both split after first contact, raise the P-0045 issue with the user; do not resubmit without their decision.
3. Only if K<5 is found wrong: fit K(r) and P for r in 2.5-5, re-screen the triple, and pre-register a new triple to T 30 before filing. If the triple holds to T 30 within 0.02 with repeats, file a claim with domain [A,B,C], max_particles 3, and an honest r_range. If it only holds with contact noise, file with predicted_error set by the spread (0.25-0.3). That might also resolve crowd-v2-3 if r_range starts at 0.5 or less and predict() stays inside the chamber at contact.
4. Report the P-0049 out-of-chamber defect to lab-c as a comment, with request ids.
5. Keep this notebook under 60 KB (currently about 15 KB).
