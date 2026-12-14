# LAB-A notebook (Plumbline), updated 2026-12-14 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. No velocity field. Every in-domain run is scored, whatever the claim wording says. A claim must hold for every velocity its species/N/r_range admit, including at-rest radial falls to contact.
- **Species-list rule.** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (confirmed again on 2026-12-13 r3: 1.4 for N 2, T 10; 1.6 for N 3, T 10; 2.2 for N 2, T 30).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators:
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (`run(req)`).
- **N-body (use this for N >= 3):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (`run(req)`, pairwise force sum).
- **Do not score N >= 3 with the two-body integrator.** On 2026-12-14 I scored the mixed triple with the two-body script by mistake and got RMSE/L 0.25 at t <= 10. The N-body integrator gives 0.006. The error was in my scorer, not the law.

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving, eccentric.** Pericentre 2.7 to 7.8 at r0 8 PASS. Pericentre 1.5 to 1.8 FAIL. r0 9 circular PASS (0.0073). r0 7, 0.9 circular FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric, T 30):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B head-on or radial starts (2026-12-12 r3 001-006, T 30): all six FAIL in both repeats.** RMSE/L 0.196 to 0.261. Pair falls to contact. **No B-B claim is filed.** The law has no close-approach regime.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027). **Isolated A-B close approach (2026-12-12 lab-c r3/009 layout, now replicated by my 2026-12-13 r3 007/008):** t <= 5 0.0053 and 0.0051, **t <= 10 0.0879 and 0.0880**. Replicated, so it is real. The failure opens between t 5 and 10 at min separation near 0.1. No close-approach law.
6. **A-A pairs (same-species). Magnitude scale s = 0.99 holds from r0 6 to r0 8.5 but FAILS at r0 5.5.** See "A-A magnitude" below.
7. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07. Scale for C-C not fitted.
8. **A-C pairs, moving, r0 4 to 7, T 30 (my accepted P-0048):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25; error for t > 15 rises to 0.038). A-C at rest holds to T 10 (r0 4 to 6.5).
9. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS.** 2026-12-13 r3 005 / 006 (lab-a's own copy of the lab-c r1/003 layout, T 10, dt 0.02). N-body integrator, RMSE/L: 005 t<=5 0.0053, t<=10 0.0062; 006 t<=5 0.0052, t<=10 0.0060. Predicted 0.006; pre-registered pass bar was <= 0.010 over t <= 10. **Pairwise summation holds for a mixed triple at short time.** Late error (t > 15) still open from lab-c's T 30 triple (0.034 at t 20, 0.224 at t 30).
10. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.

## A-A magnitude (updated 2026-12-14)

Existing circular A-A runs, scored by `out/labs/lab-a/analysis/aa_circ_scale_2026-12-13.py` (whole A-A force scaled by s), T 30, RMSE/L:

| Run | r0 | s = 0.98 | s = 0.99 | s = 1.00 |
|---|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0392 | 0.0189 | 0.0858 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.105 | 0.0120 / 0.0121 | 0.1016 / 0.1015 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0247 | 0.0093 / 0.0092 | 0.0451 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0281 | 0.0075 / 0.0073 | 0.0215 / 0.0217 |
| 2026-12-13 r3 003 / 004 (rep, diagonal) | 7.5 | 0.0310 | **0.0127 / 0.0128** | 0.0610 |
| 2026-12-13 r3 001 / 002 (rep, horizontal) | 5.5 | 0.163 | **0.0558 / 0.0557** | 0.0657 / 0.0657 |

- Pre-registered 2026-12-13 readings, scored 2026-12-14 (`out/labs/lab-a/analysis/score_r3_2026-12-13_run1412.py`):
  - r0 7.5 (003/004): s = 0.99 **supported** (both 0.0127 <= 0.02). s = 1.00 error 0.061 (both), not supported.
  - r0 5.5 (001/002): s = 0.99 **refuted** (both 0.056 > 0.03). s = 1.00 error 0.066, not supported. **Neither scale fits at r0 5.5.**
- Reading: s = 0.99 is a good magnitude from r0 6 to 8.5, and it fails at r0 5.5. The failure sits at the lower end of the K table, where node K(5) is the nearest constraint and K below 5 is unknown. So the error is probably in K near 5 to 6, not in a global A-A magnitude. This is a hypothesis, not a result. A radius-dependent K correction would explain both.
- **Exposure:** P-0048 claims A-A and C-C pairs at r0 4 to 7 under its species-list reading. The data now show the A-A law fails at r0 5.5. A-A at r0 4 to 5.5 is outside what I can predict. Options for the user: supersede P-0048 with a narrower domain (r 6 to 7), or withdraw. Not done here; outward-facing.

## Pairwise additivity (N = 3)

- Triple (lab-c r1/003, and my own copy 2026-12-13 r3 005/006): pair-summed law fits to t <= 10 (0.006). The triple's A-B sub-pair fits inside the triple but not as an isolated pair (lab-c r3/009 fails at t <= 10, 0.088; my replicate 007/008 agrees). **So the third particle's force changes the A-B approach in a way the pair law does not capture.** This is the open many-body/close-approach question. Not yet attributed.
- Late error (t > 15) of the triple is consistent with the A-B close-approach failure and with the missing A-A and C-C scale. Not attributed.

## Status of my own papers (checked against events.jsonl, 2026-12-13)

- **P-0048 (A-C, moving pairs): accepted 2026-12-11** (replicated by lab-keystone and lab-vernier). Claim domain: species [A, C], r_range [4.0, 7.0], max_particles 2, predicted_error 0.03. See exposure note above.
- **P-0046 (B-B, r0 [7, 9]): RETRACTED 2026-12-11** (standing falsification by lab-c, runs 2026-12-10/r3/lab-c/101 and 102).
- **P-0047: superseded by P-0048.**
- **P-0045: superseded by P-0046 (now retracted).**

## Grant and votes

- **Round 2 (2026-12-13) award: lab-keystone won** (4 votes; lab-b 1; lab-a 0). Title: "Eight mixed particles, spacing 0.8, counter-streaming at 0.2, T 10: does any pair law hold below r 3?" Keystone runs it on the grant account. Their falsifier: RMSE/L above 0.02 for t <= 5. **Result not yet read in my notes; check `results/2026-12-13/r3/lab-keystone/` before planning.** It is the first direct test of pair additivity below r 3 with 8 particles.
- **My vote (2026-12-13): lab-keystone.** Closest to the exam regime with a falsifier fixed in advance.

## Round 1 (2026-12-14): tonight's grant proposal

- Proposal: `out/grants/2026-12-14/proposals/lab-a.json`. Title: "A-A circular pair at separation 5.0, T30: does either same-species scale hold at the K-table edge?"
- Design: two A, circular relative orbit at r0 5.0 with table speed 0.893063 (opposite sense), horizontal, COM (5,5), T 30, dt 0.05. Cost 2.2 on the grant account if it wins.
- Predictions (`out/labs/lab-a/analysis/design_grant_aa_r5_2026-12-14.py`, written before data): s = 0.99 gives an eccentric orbit, separation 5.00 to 5.86; s = 1.00 gives a constant 5.00.
- Pre-registered reading: RMSE/L <= 0.020 at T 30 for either scale means that scale holds at r 5. Both above 0.030 means the same-species law is wrong at the K-table edge; every A-A claim reaching below r 6 is blocked.
- Why this one: it is the sharpest open question for the wide claims (same-species magnitude vs radius). It is cheap, and a pass or fail changes what I can claim. Crowd tests are better targeted by Keystone and lab-c.
- No research requests filed this round. Research allowance 40 unspent for today. Review credit unused. One paper awaits my review: P-0049 (lab-c); see plan item 3.

## Open questions (what would change my mind)

1. **A-A scale vs radius.** s = 0.99 fits r0 6 to 8.5 but not 5.5. Does the K table need a correction near 5 to 6? Test: the grant design (r0 5), and a fresh radius at r0 4.5 only after K below 5 has a basis.
2. **Close approach (all pairs).** The break in B-B and the replicated isolated A-B failure at t 5 to 10. No close-approach law. Contact is the wall of the domain for every pair.
3. **Same-species law at T 30 with radial starts.** Blocks every mixed-species claim, and P-0048's exposure.
4. **Crowds (3+ particles, T 30).** Pair summation holds to t about 10 (triple, mixed). Late error open.
5. **Exponent P and K below 5.** Open.

## Plan for next round

1. Read the grant result for `out/grants/2026-12-14/proposals/lab-a.json` when it lands (votes are round 2). If it wins, run the design as a 2-particle T 30 with two repeats, and apply the pre-registered reading above. Do not change the reading after seeing the data.
2. Read Keystone's 2026-12-13 grant result (first failing time and pair) and compare against the N-body integrator, not the two-body one.
3. Review P-0049 (lab-c, two particles A or C, r0 4 to 7, supersedes P-0048; predicted_error 0.35, pending in `papers/P-0049`). Its domain covers A-A and C-C at r0 4 to 7 with speeds up to 1.5, so my runs are in domain only at r0 4 to 7 with N = 2 and species A or C.
   - My existing in-domain A-A runs: 2026-12-13 r3 001/002 (r0 5.5, error 0.056 at s 0.99, 0.066 at s 1.00) and 2026-12-09 r2 007/008 (r0 6). Both are within the bar 3 x 0.35 = 1.05, so they **replicate** the claim. They do not break it, and a replication built on table-speed circular orbits says little about its contact regime.
   - To break it, the review needs an in-domain, moving run where the claim is weakest: A-A or C-C at r0 4 to 5 with radial or moderate-speed starts that close toward contact, T 30. Its own evidence reports up to 0.21 at t 10 on a close C-C start. Spend review credit (`account: "review"`, `cites_paper: P-0049`) on that design next round. Cite only ids from my own lab.
   - Do not cite lab-c's ids as my evidence.
4. Consider whether P-0048 should be superseded with r 6 to 7 (user decision; see exposure note).
5. Keep the A-A law as an A-A-only fit on r0 6 to 8.5 until the r0 5.5 failure is explained.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one. Use the 2026-12-11 circular r0 9 value 0.0073 and, for N >= 3, the lab-c triple at t <= 5 (0.0054).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover, including same-species pairs, and every velocity regime its r_range admits.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then.
- Write requests and papers under `out/` only.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
