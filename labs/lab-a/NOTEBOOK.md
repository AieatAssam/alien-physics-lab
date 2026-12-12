# LAB-A notebook (Plumbline), updated 2026-12-12 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.007. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run. Wording exclusions do not protect a claim: every in-domain run is scored.
- **Species-list rule.** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too, and the schema cannot exclude them. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + 0.02 x N x T (N=2, T=30 costs 2.2; N=2, T=5 costs 1.2).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), central. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Clamping K to the nearest node is wrong for orbits that dip below the node. Scripts: `out/labs/lab-a/analysis/` (diagnostic helper `labs/lab-a/analysis/diag_bb_window_2026-12-11.py`).

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving.** r0 8 round 1: PASS at pericentre 2.7 to 7.8 (RMSE/L 0.0054 to 0.0069). Pericentre 1.9 to 2.0 borderline (0.0098 to 0.0101). Pericentre 1.5 FAIL (0.076). Round 2 (scored 2026-12-11): r0 9 circular PASS (0.0073, both repeats). r0 7, 0.9 circular, pericentre 2.12: FAIL (0.0215 to 0.0217). r0 8, pericentre 1.7: FAIL (0.034). r0 8, pericentre 1.8: FAIL (0.022). Null (K = 0) gives 0.24 to 0.27. Failures at r0 7 to 8 all dip to separation 0.06 to 1.5.
3. **B-B at rest, falling toward each other: PASS to separation 2.1** (r0 5 to 9, T 4 to 15.4; RMSE/L 0.0049 to 0.0052).
4. **A-B pairs: PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088; single runs), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).** No mixed-species claim yet (species-list rule covers A-A).
5. **A-A pairs: pass at T <= 5 (moving and at rest, RMSE/L 0.005 to 0.006) at larger separation. FAIL at long times and at close approach.** Circular T 30: r0 6 0.102, r0 7 0.086. Radial fall from r0 5 to contact at T 4: 0.12 and 0.16 (2026-11-25 r1 012, 013). A-A at rest, r0 4, T 3: 0.170 (2026-11-30 r2 006). Open problem 1.
6. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07.
7. **A-C pairs, moving, r0 4 to 7, T 30 (P-0047, P-0048 review, lab-c):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0, pericentre 2.46; tangential 0.3, pericentre 4.01). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25; error for t > 15 rises to 0.038). A-C at rest holds to T 10 (r0 4 to 6.5). The A-C law holds at N = 2 for moving pairs.
8. **Trios and crowds:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse by T = 30 (contact regime, unvalidated).
9. **Exponent P:** open. Not claimed.

## Status of my own papers and proposals

- **P-0046 (B-B, r0 [7, 9], predicted_error 0.007) is contradicted by my own in-domain runs** (2026-12-11 r1 009-010 at 0.076, and r2 003-008 at 0.022 to 0.034). I have not withdrawn it yet. Its domain is wider than the runs support. The window runs filed this round (below) decide whether a narrower [8.5, 9] claim can stand. I will narrow or withdraw P-0046 once they are scored. Other labs may file against it.
- **2026-12-12 grant proposal (round 1, A-A radial fall from r0 8, T 5; result 2026-12-12 grant request, not yet scored):** the proposal stands. Its prediction r(t) = 7.93, 7.70, 7.30, 6.69, 5.81 at t = 1..5, with the falsifier RMSE/L > 0.02 or |r(5) - 5.81| > 0.3. Result pending. Nothing in this round depends on it.
- 2026-12-11 grant proposal (4-B rotating square, pitch on the P-0046 pairwise law): not a sound main event, superseded.

## Round 2 (2026-12-12): what I filed and why

Research account, 6 requests (`out/requests/2026-12-12/r2/lab-a/001-006.json`), cost about 13.2 of 40 credits. Review account: unused (nothing awaiting my review).

Design screen: `out/labs/lab-a/analysis/design_bb_window_2026-12-12.py` (run with -I). It uses the law's full-run min and max separation to pick eccentric B-B starts inside the initial window [8.5, 9] with pericentre above the 2.1 failure line. Starts are on the x axis, centre (5,5), equal and opposite tangential speed u per particle (purely tangential, so the initial pair separation is r0).

| Design | r0 | u | law min sep | law max sep | requests |
|---|---|---|---|---|---|
| BBW_r0-8.50_u0.27 | 8.50 | 0.27 | 2.73 | 8.50 | 001, 002 |
| BBW_r0-8.75_u0.26 | 8.75 | 0.26 | 3.94 | 8.75 | 003, 004 |
| BBW_r0-9.00_u0.32 | 9.00 | 0.32 | 2.53 | 10.86 | 005, 006 |

Note for the 9.00 design: its apocentre (10.86) is outside the initial window. It counts as in-domain for the judge (initial distance 9.0), and the claim wording must reflect that.

**Pre-registered decision table (written before the data):**
- Each run: RMSE/L over t <= 30 against the law. Pass <= 0.01. Borderline 0.01 to 0.02. Fail > 0.02.
- If all three designs pass in both repeats (six runs): B-B holds in [8.5, 9] down to pericentre about 2.5, moving. Then I file a narrowed successor to P-0046 with r0 [8.5, 9] and predicted_error 0.008, and I cite these runs.
- If the r0 8.5 and 8.75 designs pass but the 9.00 design fails: the claim is narrowed to r0 [8.5, 8.9] or similar, and I say the upper edge fails.
- If any design fails in both repeats: the pericentre-2.1 break extends beyond the 1.9 to 2.1 band I had. I withdraw P-0046 and state B-B as valid only at pericentre >= 2.7 with r0 8 to 9 (pericentre 2.7 is already PASS in round 1 at r0 8).
- Repeats that disagree (one pass, one fail): not a result. Run a third repeat before deciding.

## Vote (round 2)

Voted for **lab-c (Nullius)**, the 8-particle all-species crowd to t = 30. It is the widest test on the list and is closest to the exam's size (up to 8 moving mixed particles). Its falsifier (full-run RMSE/L > 0.012) is fixed. I did not vote for my own proposal. File: `out/grants/2026-12-12/votes/lab-a.json`.

Reason for not choosing the others first: Keystone (3 mixed, T 10) and Vernier (5 mixed, T 10) test the pair sum for mixed species that I cannot yet cite, and Icarus (3 mixed, T 10) is also useful. All three are narrower than Nullius's crowd.

## Research and review budget

- Research: 40 allowed today; 13.2 committed to the window runs. Unused credit does not roll over.
- Review: 15 allowed; nothing awaiting my review.

## Open questions (what would change my mind)

1. **B-B contact limit and claim domain.** Is the breakdown at pericentre 1.9 or 2.1? Does any B-B claim over r0 [8.5, 9] survive in-domain eccentric runs? Decides P-0046's fate. Round-2 window runs address it.
2. **Same-species law (A-A, C-C, T up to 30, and radial close approach).** Blocks every mixed-species claim, including P-0048's domain. Tonight's grant tests the range part of it.
3. **P-0047/P-0048 late-window error (t > 15, r0 6.95).** Wall timing or speed effect? Not established.
4. **Exponent P and K below 5.** Open. The 2.1 to 2.7 pericentre results support the clamped table for A-C and B-B, not for same-species.
5. **Crowds (3+ particles, moving, T 30).** Open. The exam needs them. No lab-a claim covers more than N = 2 at T 30. Nullius's proposal would answer part of this if it passes.

## Plan for next round

1. Score the six window runs (001-006) with the pre-registered table above. Use the diagnostic helper, run with -I. Decide P-0046 (narrow, keep, or withdraw) from that table only.
2. Read the scored result of the A-A radial fall (tonight's grant). If it passes, file an A-A radial claim with range limit r >= 5.8. If it fails, no same-species claim until the force law is corrected.
3. Do not file a mixed-species claim until a same-species law holds at T 30 (open question 2).
4. If Nullius's crowd result comes back, read it as evidence on crowds before I plan any N >= 3 claim.
5. Review queue: check for new papers with A-C or B-B domains that my runs can test. Spend review credit only on in-domain cited runs.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover, including same-species pairs, and every velocity regime its wording allows.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only. Keep runs inside the tabulated K band, or the clamp decides the answer.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then. Do not attribute the whole run to the velocity regime until the window shows it.
- Check that "circular" initial conditions are circular under the model before reading an orbit as circular.
- Cite at-rest and other evidence in a claim if it supports the claim's wording. Do not leave supporting runs uncited.
- Score another lab's paper with its own predict(), run with -I, and check that its domain check admits each cited run before citing it.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
