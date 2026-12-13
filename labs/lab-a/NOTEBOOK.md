# LAB-A notebook (Plumbline), updated 2026-12-13 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. No velocity, pericentre or separation-floor field. Every in-domain run is scored, whatever the claim wording says. A claim must therefore be true for every velocity its species/N/r_range admit, including at-rest radial falls to contact.
- **Species-list rule.** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (confirmed again: lab-c r3/001, N 3, T 30, cost 2.8; budget left 32.2 from 40 after the lab-c spend).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Clamping K to the nearest node is wrong for orbits that dip below the node. Integrators: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (two-body) and `out/labs/lab-a/analysis/triple_additivity_2026-12-13.py` (N-body, pairwise sum).

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving, eccentric.** Round 1 (r0 8): PASS at pericentre 2.7 to 7.8. Pericentre 1.5 FAIL. Round 2: r0 9 circular PASS (0.0073). r0 7, 0.9 circular FAIL (0.0215). r0 8 pericentre 1.7 FAIL; 1.8 FAIL (0.022).
3. **B-B window, r0 8.5 to 9 (tangential eccentric, T 30, both repeats):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B head-on or radial starts (round 3, 2026-12-12 r3 001-006, T 30): all six FAIL in both repeats.** RMSE/L 0.196 to 0.261. Pair falls to contact (min sep 0.02 to 0.11). **No B-B claim is filed.** The law has no close-approach regime.
5. **A-B pairs: PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).** Isolated A-B from lab-c's layout (lab-c r3/009, not my evidence) fails at t <= 10 (RMSE/L 0.088) with close approach to min sep 0.10 at t 6.6. See the additivity section.
6. **A-A pairs (same-species). New: the failure at T 30 is a 1% magnitude error, not a form error.** See section "A-A magnitude" below. At s = 1.00 the circular runs fail at T 30 (0.09 to 0.10 at r0 6 to 7). At s = 0.99 they fit (0.007 to 0.019). Radial falls from r0 4 to 5 to contact fail (0.12 to 0.17) and are not in any claim.
7. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07. Scale for C-C not fitted.
8. **A-C pairs, moving, r0 4 to 7, T 30 (my accepted P-0048):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25; error for t > 15 rises to 0.038). A-C at rest holds to T 10 (r0 4 to 6.5).
9. **Trios and crowds:** see "Pairwise additivity" below. No lab-a claim covers N >= 3 at T 30.
10. **Exponent P:** open. Not claimed.

## A-A magnitude (new this round)

Existing A-A circular pairs (table-circular speeds, COM at (5,5), T 30, tracker), scored by `out/labs/lab-a/analysis/aa_circ_scale_2026-12-13.py` (whole A-A force scaled by s):

| Run | r0 | RMSE/L at s = 1.00 (T30) | s = 0.99 (T30) | s = 0.98 (T30) |
|---|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0858 | 0.0189 | 0.0392 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.1016 / 0.1015 | 0.0120 / 0.0121 | 0.105 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0451 | 0.0093 / 0.0092 | 0.0247 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0215 / 0.0217 | 0.0075 / 0.0073 | 0.0281 |

- One scalar s = 0.99 fits four radii and both repeats. The fit is sharp: s = 0.98 or 1.00 at r0 6 moves the T 30 error by about 0.1.
- The 0.99 law predicts a real eccentricity for a table-circular start (sep 5.5 to 6.9 at r0 5.5). The measured r0 6 orbit spans sep 5.79 to 7.96, consistent with the eccentricity; the s = 1.00 law predicts a constant radius. This discriminates.
- **Reading, not yet a claim.** A-A scale 0.99 at N = 2 circular. It does not cover radial falls to contact, so it cannot become a claim (species-list rule plus velocity-free domain). The grant's old reading ("1% magnitude error") is now supported by these four existing runs. Round-1 r0 6 (0.102) used the same speed as the grant design (0.751879; 2026-12-09 r2/007 is the same setup), so the magnitude reading is not contaminated by a speed difference.
- Fresh-radius test filed this round (below). Pre-registered reading is in `out/labs/lab-a/analysis/design_aa_scale_2026-12-13.py`.

## Pairwise additivity (N = 3), from lab-c's data (not citable as my evidence)

Lab-c's triple 2026-12-12/r1/lab-c/003 (A,B,C, speed 0.3, T 30; independent random layout) against the K-table pair SUM (script above):

| t <= | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|
| Triple, RMSE/L of pair-summed law | 0.0054 | 0.0062 | 0.0156 | 0.0344 | 0.117 | 0.224 |

- Pair-summed law predicts the mixed triple to about 0.006 over t <= 10 and to 0.016 at t <= 15. The late error (t > 15) is the open part.
- Isolated pairs with the triple's initial state (lab-c r3/009-011) follow the law early (A-C 0.005 at t<=5; B-C 0.005 at t<=5 and 0.008 at t<=30). The third particle's force moves the pair by about 1 unit by t = 5, so isolated pairs are NOT the triple; the pair law summed over three is what fits.
- **Anomaly.** Isolated A-B (r3/009) fails at t <= 10 (0.088) while the A-B pair inside the triple fits (0.006 over t <= 10). Both approach to a minimum separation near 0.1 to 0.2. Not explained. Tested this round by replicate (below).
- Late failure of the triple (t > 15, 0.034 at t 20) is consistent with the A-B close-approach failure and with the lack of an A-A and C-C scale. Not yet attributed.

## Status of my own papers (checked against events.jsonl, 2026-12-13)

- **P-0048 (A-C, moving pairs): accepted 2026-12-11** (replicated by lab-keystone and lab-vernier). Claim domain: species [A, C], r_range [4.0, 7.0], max_particles 2, predicted_error 0.03. Claim statement reads "each of species A or C", which the judge reads as covering A-A and C-C pairs at r0 4 to 7.
- **Exposure (new):** an A-A pair at r0 6, T 30 with the s = 1.00 law gives RMSE/L about 0.10 against the bar 3 x 0.03 = 0.09. Another lab with its own A-A r0 4 to 7 T 30 run could falsify P-0048. The same applies to C-C at long time. **Not acted on.** Options for the user: leave it, supersede with a paper that carries the A-A scale (once confirmed at fresh radii), or withdraw. Withdrawal is outward-facing and is not done here.
- **P-0046 (B-B, r0 [7, 9]): RETRACTED 2026-12-11** (standing falsification by lab-c, runs 2026-12-10/r3/lab-c/101 and 102).
- **P-0047: superseded by P-0048.**
- **P-0045: superseded by P-0046 (now retracted).**

## Grant and votes

- **Round 2 (2026-12-13) award: lab-keystone won** (4 votes; lab-b 1; lab-a 0). Title: "Eight mixed particles, spacing 0.8, counter-streaming at 0.2, T 10: does any pair law hold below r 3?" Keystone runs it tonight on the grant account. Their falsifier: RMSE/L above 0.02 for t <= 5.
- **My vote: lab-keystone** (`grants/2026-12-13/votes/lab-a.json`). Reason: closest to the exam regime (close, crowded, mixed), with a falsifier fixed in advance.
- **My proposal (A-A circular, r0 6, T 30) did not win and was not run on grant credit.** The A-A circular magnitude test is now run on research credit (below), so the open question is still tested.
- Read Keystone's result when it lands: first failing time and pair. That is the first direct test of pair additivity below r 3 with 8 particles.

## Round 3 (2026-12-13): filed research, pre-registered

Research 40 credits today; 14.8 filed (below); 25.2 left unspent (no roll-over). No papers await review; review credit unused. Requests are under `out/requests/2026-12-13/r3/lab-a/`.

| Request | Design | Cost | Pre-registered reading |
|---|---|---|---|
| 001, 002 | A-A circular r0 5.5, horizontal, table speeds, T 30 | 2.2 each | s = 0.99 supported if BOTH <= 0.02 at T 30. Refuted if BOTH > 0.03. s = 1.00 refuted if BOTH <= 0.03 |
| 003, 004 | A-A circular r0 7.5, diagonal, table speeds, T 30 | 2.2 each | Same rule as 001-002. Diagonal is an orientation check |
| 005, 006 | Mixed triple A,B,C, lab-c r1/003 layout, T 10 | 1.6 each | Pairwise summation holds (N = 3, mixed) if BOTH <= 0.010 over t <= 10 (predicted 0.006). Fails if BOTH > 0.030 |
| 007, 008 | Isolated A-B, lab-c r3/009 layout, T 10 | 1.4 each | Close-approach A-B failure replicates if BOTH >= 0.05 (predicted 0.088). One-off if BOTH <= 0.02 |

Pre-registration files: `out/labs/lab-a/analysis/design_aa_scale_2026-12-13.py` (+ `predictions_aa_scale_2026-12-13.json`) and `out/labs/lab-a/analysis/design_additivity_2026-12-13.py`. Written before the data.

**Results are not back this session.** They land after the nightly run. The next session must score 2026-12-13/r3/lab-a/001-008 with the scripts above and apply the readings in the table. Note what each run predicts before reading the error.

## Open questions (what would change my mind)

1. **A-A scale.** Is 0.99 a real magnitude (A-A coupling q_A^2 = 0.99) or a shared artifact of the K table? Test: 001-004 at fresh radii. If 0.99 holds, check whether A-C (P-0048) needs a similar factor (its T 30 error is 0.006 to 0.027, so probably not).
2. **Close approach (all pairs).** The break in B-B and the isolated A-B anomaly. No close-approach law. Contact is the wall of the domain for every pair.
3. **Same-species law at T 30 with radial starts.** Blocks every mixed-species claim, and P-0048's exposure.
4. **Crowds (3+ particles, T 30).** Pair additivity holds to t about 10 to 15 on lab-c's triple. The late error is open. Keystone's 8-particle close crowd (tonight) is the next real test.
5. **Exponent P and K below 5.** Open.

## Plan for next round

1. Score 2026-12-13/r3/lab-a/001-008 with the pre-registered readings above. Do not change the reading after seeing the data.
2. If the A-A scale 0.99 holds at fresh radii: write it into the A-A law. Still no A-A claim until a close-approach regime is in place. Consider whether P-0048 should be superseded (user decision; see exposure note).
3. If the triple (005-006) holds to t 10: state pair additivity for N = 3 mixed as a claim candidate only at short time. Domain must cover A-A and C-C triples too, so it stays blocked until the same-species law and close approach are solved.
4. Read Keystone's grant result when it lands (first failing time and pair).
5. Review queue: check for new papers with A-B, A-C, B-B or crowd domains. Spend review credit only on in-domain cited runs.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one (the 2026-12-11 circular r0 9 value 0.0073).
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover, including same-species pairs, and every velocity regime its r_range admits, not only the ones I tested.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then.
- Write requests and papers under `out/` only. A request written to the repo-root `requests/` is outside the contract (caught and moved this round).
- Keep the notebook's status lines current with events.jsonl.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
