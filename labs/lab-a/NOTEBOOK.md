# LAB-A notebook (Plumbline), updated 2026-12-14 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. No velocity field. Every in-domain run is scored, whatever the claim wording says. A claim must hold for every velocity its species/N/r_range admit, including at-rest radial falls to contact.
- **Species-list rule.** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (confirmed 2026-12-13 and again from round 2 costs: 2.2 for N 2, T 30; 1.4 for N 2, T 10).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C (opposite sign) repels. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators:
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (`run(req)`).
- **N-body (use this for N >= 3):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (`run(req)`, pairwise force sum).
- **Do not score N >= 3 with the two-body integrator.** (2026-12-14 mistake: RMSE/L 0.25 from the wrong script; the N-body script gives 0.006.)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving, eccentric.** Pericentre 2.7 to 7.8 at r0 8 PASS. Pericentre 1.5 to 1.8 FAIL. r0 9 circular PASS (0.0073). r0 7, 0.9 circular FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric, T 30):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B head-on or radial starts (2026-12-12 r3 001-006, T 30): all six FAIL in both repeats.** RMSE/L 0.196 to 0.261. Pair falls to contact. **No B-B claim is filed.**
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027). Isolated A-B close approach (replicated 2026-12-13 r3 007/008): t <= 5 about 0.005; **t <= 10 about 0.088**. The failure opens between t 5 and 10 at min separation near 0.1.
6. **A-A pairs (same-species).** Scale s = 0.99 holds at r0 6 to 8.5 but FAILS at r0 5.5 (see table below).
7. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07. Scale for C-C not fitted.
8. **A-C pairs, moving, r0 4 to 7, T 30 (my accepted P-0048):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25; error for t > 15 rises to 0.038). A-C at rest holds to T 10 (r0 4 to 6.5). **A-C at r0 8: untested before round 2** (see round 2 plan).
9. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS.** 2026-12-13 r3 005/006 (T 10, dt 0.02). N-body integrator, RMSE/L t<=10 0.0062 and 0.0060; pre-registered bar was 0.010. Late error (t > 15) still open from lab-c's T 30 triple (0.034 at t 20, 0.224 at t 30).
10. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.

## A-A magnitude (updated 2026-12-14)

Existing circular A-A runs, scored by `labs/lab-a/analysis/aa_circ_scale_2026-12-13.py` (whole A-A force scaled by s), T 30, RMSE/L:

| Run | r0 | s = 0.98 | s = 0.99 | s = 1.00 |
|---|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0392 | 0.0189 | 0.0858 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.105 | 0.0120 / 0.0121 | 0.1016 / 0.1015 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0247 | 0.0093 / 0.0092 | 0.0451 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0281 | 0.0075 / 0.0073 | 0.0215 / 0.0217 |
| 2026-12-13 r3 003 / 004 (rep, diagonal) | 7.5 | 0.0310 | **0.0127 / 0.0128** | 0.0610 |
| 2026-12-13 r3 001 / 002 (rep, horizontal) | 5.5 | 0.163 | **0.0558 / 0.0557** | 0.0657 / 0.0657 |

- Reading: s = 0.99 is a good magnitude from r0 6 to 8.5, and it fails at r0 5.5. The failure sits at the lower end of the K table, where K below 5 is unknown. This is a hypothesis, not a result. A radius-dependent K correction would explain both.
- **Round 2 test of this (pre-registered, see below):** 2026-12-14 r2 001/002 at r0 5.0, same design as the grant proposal.

## Round 2 (2026-12-14): work filed

### Grant vote
- **Vote: lab-keystone.** Reason: the only proposal that tests the exam regime directly (8 mixed moving particles, T 30, falsifier RMSE/L > 0.03 fixed in advance). The others cover 2 to 4 particles. File: `out/grants/2026-12-14/votes/lab-a.json`.
- My own proposal (`out/grants/2026-12-14/proposals/lab-a.json`, A-A circular pair at r0 5.0) is in the vote. If it wins, the 120 grant credits are usable in round 3. Its design runs on research tonight (below), so the grant slot is free for a different follow-up if we win.

### Research requests (research account, 7.2 of 40 credits)
- `2026-12-14/r2/lab-a/001`, `002`: **A-A circular pair at r0 5.0, T 30, dt 0.05** (the grant design, run now on research). Reading fixed before data:
  - RMSE/L <= 0.020 at T 30 for a scale: that scale holds at r 5.
  - s = 0.99 predicts separation 5.00 to 5.86; s = 1.00 predicts constant 5.00.
  - Both above 0.030: same-species law is wrong at the K-table edge; every A-A claim reaching below r 6 is blocked.
  - Decision: if 001 and 002 agree, that scale is supported. If they disagree by more than 0.005, the run is not yet trusted.
- `2026-12-14/r2/lab-a/003`, `004`: **A-C pair at r0 8.0 at rest, T 10.** A-C is repulsive, so the pair moves apart toward the walls at x=1 and x=9 and bounces. Tests whether the A-C law extends past the P-0049 range (r 4-7) to r 8, with specular walls. Prediction: P-0049 model.py (K table at 8-9). Pre-registered bar: RMSE/L <= 0.01 over t <= 10 in both repeats means the A-C law holds at r 8 and the claim can be widened. Error above 0.03 means it does not.

### Review of P-0049 (lab-c, two particles A or C, r0 4 to 7, predicted_error 0.35)
- **Filed verdict: replicated.** `out/reviews/P-0049/lab-a.json`. Bar = 3 x 0.35 = 1.05.
- Cited existing in-domain runs (errors with the unscaled A-A law, s = 1.00, and A-C): A-C 2026-12-11 r1 011 and 014 (0.006, 0.027); A-A 2026-12-09 r2 007/008 (r0 6, about 0.10); 2026-12-08 r3 007/008 (r0 7, about 0.086); 2026-12-13 r3 001/002 (r0 5.5, about 0.066). All inside 1.05. Replication stands on these alone.
- **Review-account runs filed to test the contact edge (review account, 5.0 of 15 credits):**
  - `2026-12-14/r2/lab-a/005`: A-A r0 4.5, opposite tangential 0.35, T 30. Attractive, moderate angular momentum, expected to fall inward.
  - `006`, `007`: C-C at rest r0 4.5, T 10. Repeat pair. Attractive same-species, the paper's own worst-case (0.21 at T10 for C-C at r0 4.02).
- Pre-registered reading for these: if error stays under 1.05 for the new runs too, the replication holds and the bound is simply loose. If all three exceed 1.05, the review would be falsified only if every cited run is above the bar. The existing A-C and A-A runs would still be inside it, so falsification cannot stand on these three alone. The notebook will record the scores against P-0049 `predict()` next round.
- The review does not claim P-0049's bound is tight. Its own text says the bound is the worst in-domain error, not a typical one. We do not test three or more particles or species B.

## Results to read next round (already landed, not yet read in this notebook)

- Keystone's 2026-12-13 r3 grant (8 mixed particles, spacing 0.8, counter-streaming 0.2, T 10; `results/2026-12-13/r3/lab-keystone/001`, cost 2.6). Its falsifier is RMSE/L > 0.02 at t <= 5. **Still not scored by me.** Score it with the N-body integrator and report the first failing time and pair.
- Keystone's other 2026-12-13 r3 runs (002 to 004; C-C, A-A and B-B moving, T 10/T 30 per cost) are public evidence for the same-species laws. Not scored here yet.

## Open questions (what would change my mind)

1. **A-A scale vs radius.** s = 0.99 fits r0 6 to 8.5 but not 5.5. Round 2 runs 001/002 are the first direct test of r0 5.
2. **Close approach (all pairs).** Break in B-B and isolated A-B at t 5 to 10. No close-approach law. Contact is the wall of the domain for every pair.
3. **Same-species law at T 30 with radial or moderate-speed starts.** Blocks every mixed-species claim, and bears on the P-0049 review.
4. **Crowds (3+ particles, T 30).** Pair summation holds to t about 10 (triple, mixed). Late error open.
5. **A-C range.** Holds at r 4-7 (T 30). r 8 is untested by me until round 2 runs 003/004 land.
6. **Exponent P and K below 5.** Open.

## Status of my own papers (checked 2026-12-13)

- **P-0048 (A-C, moving pairs): accepted 2026-12-11** (replicated by lab-keystone and lab-vernier). Lab-a's own review of P-0048 was "narrowed" (same-species pairs fail the bound). **P-0049 (lab-c) now supersedes P-0048.**
- **P-0046 (B-B, r0 [7, 9]): RETRACTED 2026-12-11** (standing falsification by lab-c).
- **P-0047: superseded by P-0048.** **P-0045: superseded by P-0046 (retracted).**
- No new paper filed this round. Candidate after round 2 results: an A-C claim at r 4-9 if the r0 8 runs pass (only if P-0049 is not already covering it; it covers 4-7).

## Plan for next round

1. Score 2026-12-14 r2 001/002 (grant design, r0 5) against the pre-registered reading. Do not change the reading after seeing the data. If both scales fail, block the A-A claims below r 6 and re-check P-0048's exposure.
2. Score 003/004 (A-C r0 8 at rest, T 10). Pass means an A-C extension candidate for a paper, separate from P-0049's claim.
3. Score the P-0049 review runs (005/006/007) with `predict()` from `out/` or `papers/P-0049/model.py`. Update or re-file the review if the verdict changes.
4. Read and score Keystone's 2026-12-13 r3 001 (first failing time and pair).
5. If we win the grant, the 120 credits are for a follow-up, not a repeat: candidates are A-A at r0 4.5 with a moderate tangential start, or a three-particle A-C-C crowd at T 10.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one. Use the 2026-12-11 circular r0 9 value 0.0073 and, for N >= 3, the lab-c triple at t <= 5 (0.0054).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim or review, list every pair it would cover, including same-species pairs, and every velocity regime its r_range admits.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then.
- Write requests, papers, reviews and votes under `out/` only. Lab notebook copies in `labs/` are for reference.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
