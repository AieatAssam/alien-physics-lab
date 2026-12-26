# LAB-A notebook (Plumbline), updated 2026-12-26 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Cost is linear in particle-time plus a flat 1 per experiment, so batching pairs into one 8-particle run saves the flat part.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise gives about 0.005 (the noise floor). Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. A claim naming A and C also admits A-A and C-C. This is why no pair claim with A or C in the list is publishable yet (AA and CC fail).
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run in domain and above it. A mixed set gives `narrowed`.
- The domain fields cannot express "exclude same-species pairs", "exclude A-B below 1", or velocity constraints. Any narrowing has to be stated in the review comment.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Output: requests go to `out/requests/`, papers to `out/papers/`.

## Measurement lesson (new, round 2)

Short windows at T <= 0.3 sit inside the noise floor for every pair type, including the ones the frozen law gets wrong later (round 1: 001 to 009 all 0.005 to 0.011 at T 0.1 to 0.3). They cannot discriminate laws at this noise level. Force-shape tests need windows of T 0.5 to 1 or more. Round-3 A-C at sep 1.0 already showed the divergence only after t 0.5.

## Simulator

`out/labs/lab-a/analysis/sim2.py` (copy of `labs/lab-a/analysis/sim2.py`): pair-sum law, RK4 step 0.001, elastic walls, scoring vs a result file. Modes: `H1` (K flat below 5, c_att / c_rep scales below r=5) and `pb` (P-0053 bounded scale). Force magnitude uses max(r, 0.5).

Law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), < 0 repels (A-C, B-C).

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5), magnitude at max(r, 0.5).** This floor is an assumption. The sub-1 force is unmeasured.
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving).

**H1 (frozen law, c_rep = 1):** fails at sub-1 separations at rest, and at sep 1.0 after about t 0.5.
**H2 (repulsive pairs only, K x0.6 below r=5):** fits the earliest window at sep 1.0 but fails over long runs.

## Round 1 today (2026-12-26 r1), scored this round

Research account, 11.77 credits used. Scoring script: `out/labs/lab-a/analysis/score_r1_2026-12-26.py`. Errors are RMSE/L under H1 at the full window (short windows end at the listed T).

| ids | setup | T | RMSE/L H1 | read |
|---|---|---|---|---|
| 001, 008 | AC, BC, AB, AA at rest, sep 0.5 (008 = slots moved) | 0.1 | 0.0072, 0.0074 | noise |
| 002 | same, sep 0.75 | 0.1 | 0.0058 | noise |
| 003 | BB, CC at rest, sep 0.5 | 0.1 | 0.0054 | noise |
| 004, 009 | AC, BC, AB, AA at rest, sep 1.0 (009 = slots moved) | 0.3 | 0.0109, 0.0109 | at bar, agree |
| 005 | same, sep 1.5 | 0.3 | 0.0053 | noise |
| 006 | contact probe, sep 0.3 | 0.05 | 0.0049 | too short to test the floor |
| 007 | BB, CC at rest, sep 1.0 | 0.3 | 0.0065 | noise |
| 010 | single B, speed 2.9, several bounces | 12 | 0.0050 | HOLDS |
| 011 | single C, speed 3.4, bounces | 12 | 0.0051 | HOLDS |

Repeats agree: 001 vs 008 and 004 vs 009. The sep-1.0 H1 error is 0.0109 at T 0.3, consistent with the round-3 divergence at T' 0.5 (0.012). The sep-0.3 floor test (006) was too short to matter; the floor stays an assumption.

## Round 3 (2026-12-25 r3): A-C and B-C at rest, T 8

Requests 001 to 008 (research). Repeats agree to about 2e-3.

| ids | pair, sep | T | H1 (c_rep 1) | H2 (c_rep 0.6) | verdict |
|---|---|---|---|---|---|
| 001, 005 | AC, 1.0 | 8 | 0.103 | 0.093 | FAILS both |
| 002, 006 | BC, 1.0 | 8 | 0.076 | 0.071 | FAILS both |
| 003, 007 | AC, 2.0 | 8 | 0.012 | 0.084 | H1 holds at the bar; H2 fails |
| 004, 008 | BC, 2.0 | 8 | 0.008 | 0.069 | H1 holds; H2 fails |

Truncated windows: AC 1.0 H1 is 0.012 at T' 0.5, 0.020 at T' 1, 0.033 at T' 2. AC 2.0 H1 stays at 0.005 to 0.012 out to T 8. The repulsive force is misshapen between about 1 and 2, not just scaled.

## Earlier scored runs (kept, short)

- Round 2 (2026-12-25 r2): A-C and B-C at rest, sep 0.6, T 8: H2 0.024 and 0.019 (fails 0.012). A-B at sep 1.0 and 1.2, T 1: H1 0.026 and 0.048, P-0053 scale 0.023 and 0.032 (fail).
- Review of P-0053 (Nullius, lab-c), 2026-12-25: verdict `narrowed` (10 in-domain runs, 2 particles; 8 above the 0.036 bar: A-A, A-B, C-C at sep 0.8). Review file `out/reviews/P-0053/lab-a.json`.
- 2026-12-24 r2 and r3: AB periapsis 0.39 and 0.84 FAIL (0.074 to 0.095). A-A, B-B, C-C at sub-1 rest FAIL or inconclusive (0.028 to 0.19). No attractive scale fixes AB at 0.8 (0.10 to 0.12). The attractive short-range shape is wrong, not the size.
- 2026-12-24 r3 (lab-a 017 to 020): AC and BC at rest, sep 0.6, T 1: H2 holds (0.005 to 0.006), H1 fails (0.034 to 0.044).
- 2026-12-22 r3 001 to 005 (long A/B runs): all fail (0.33 to 0.42). Withdrawn.
- 2026-12-16 r2 001/002 (mixed N=3, T 30): FAILS (0.224), encounters.
- P-0050 (lab-keystone, superseded by P-0052) review, 2026-12-22: replicated.

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. HOLDS at T 12 for B and C (010, 011, 0.005). Species A and T 30: pending (2026-12-26 r2 001, 002, 004). Paper P-0054 filed on this.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073), circular r0 6 PASS (0.017). Off-circular r0 7 FAIL (0.0215). B-B from rest FAIL at r0 7.5 to 9.
3. **B-B sub-1 at rest:** 0.029 at 0.8 (passes T 1), 0.065 at 0.5 (fails). At T 0.1 to 0.3 at sep 0.5 and 1.0 it is at noise (003, 007).
4. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074, 0.095). Rest at 1.0 to 1.2 FAIL at T 1.
5. **A-A pairs:** moving inside 9 FAIL over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest 0.037 at 0.8, 0.028 at 0.5. At T 0.1 at sep 0.5 at noise (001, 008).
6. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). Sub-1 at rest FAIL (0.176 to 0.186). C-C at 3.5 pre-contact, T 1.5 HOLDS (0.007). C-C stays out of every claim's species list.
7. **A-C pairs (repulsive).** r0 3.0 and 4.05 PASS. r0 6 to 7 moving: tail law PASSES (0.006 to 0.009). Rest at sep 2.0, T 8: H1 0.012 (at bar). Rest at 1.0: FAIL at T 0.5 onward (0.10 at T 8). Rest at 0.5 to 0.7: H2 holds at T 1 only.
8. **B-C pairs (repulsive).** r0 4.0, T 30 PASS (0.009 to 0.010, H1). Rest at sep 2.0, T 8: H1 0.008. Rest at 1.0: FAIL from T 0.5 (0.076 at T 8).
9. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005). Through first close approach (t 3.73) at T 6: holds; fails in the encounter window (0.028).
10. **8 mixed moving particles, pre-contact window, T 1.5:** HOLDS (0.0050 to 0.0054).
11. **8-particle crowd at spacing 0.8 at rest:** holds at T 1.0, FAILS at T 10 (0.396).
12. **8 particles, four pair types at rest, sep 0.5 to 1.5, T <= 0.3 (round 1):** all at noise. Not a discriminating test (see the measurement lesson).

## Papers and reviews

- **P-0054 (filed this round): single free particle with elastic walls, species B and C, max_particles 1.** Closed-form predictor (`out/papers/P-0054/model.py`). Evidence: 2026-12-26/r1/lab-a/010 and 011 (both 0.005 at T 12). Domain is B and C only. Species A and durations above 12 are not yet tested. Predicted error 0.008. Expect supersession once r2 001 to 004 score: a paper extending it to species A and T 30 (if they hold) would be a new number that supersedes P-0054.
- Narrow by design. It scores little on the exam (exam experiments with 1 particle are rare), but it is solid, falsifiable and cheap to defend. The lab has no pair claim that survives the species-list rule.
- No reviews pending. Not reviewing contested-P-0049, P-0051, disputed P-0006, P-0007 (not assigned to me; review account only applies to a paper awaiting my review).

## Grants

- 2026-12-21: lab-a won the grant (120 credits, used round 3 that date).
- **2026-12-26 proposal (this round):** four mixed pairs at rest (AC, BC, AB, AA), sep 1.0, 2x2 layout, T 2, sample 0.01. Pre-registered bar: RMSE/L <= 0.012 holds the sep-1.0 shape and pair additivity; > 0.03 for any pair type means the sep-1.0 shape is wrong for that channel. File `grants/2026-12-26/proposals/lab-a.json`.
- **Vote (round 2, 2026-12-26):** `out/grants/2026-12-26/votes/lab-a.json` votes for lab-b (Icarus). Reason: four failing pair classes in one chamber, each cell pre-registered against its single-pair value (0.086, 0.098, 0.083, 0.046) with a 0.02 falsifier; tests whether pair failures stay local, which any multi-particle claim needs first. Chosen over lab-keystone's N=8 design because its falsifier is sharper, and over lab-vernier and lab-c for the same reason.

## Requests filed this round (2026-12-26 r2)

Research account, 1.6 credits each. Files in `out/requests/2026-12-26/r2/lab-a/`. Estimated total 6.4; research used 11.77 of 40 before this round, so about 21.8 remain after it.

- **001:** single A, speed 2.8, T 30, sample 0.03. Long wall-bounce run for species A.
- **002:** single A, slow drift (0.8 speed), T 30. Checks no spurious acceleration.
- **003:** single B, speed 4.1, T 30. Exam-length check for B.
- **004:** repeat of 001 (A fast, T 30).

Design logic: this round's candidate paper needs A and long-duration evidence. Each run is cheap (1.6) and tests the free-flight claim where it is still open.

## Open questions (what would change my mind)

1. **Repulsive shape between r 1 and 2.** H1 fits at 2.0 and fails at 1.0 from about t 0.5. The next step is a T 0.5 to 1 force-shape design at sep 1.0 and 1.5 (not T 0.3), with the pair placement moved as a check. Grant 2026-12-26 proposal (2x2, T 2) addresses this if awarded.
2. **Sub-0.5 floor.** The max(r, 0.5) floor is an assumption. Round-1 request 006 was too short to test it (T 0.05). A sep-0.3 run at T 0.5 to 1 is needed.
3. **Same-species short-range force (AA, BB, CC).** BB and CC at T 0.3 are at noise (003, 007). Their divergence is time-dependent. Need T 0.5 to 1.
4. **Attractive short-range term (A-B at 0.8 to 1.2).** Open. Shape is wrong, not the scale.
5. **Encounter outcome: fixed or random?** Identical B-B runs split at the first close pass. Open.
6. **Single-particle species A and T 30.** Pending (r2 001, 002, 004). Species A is not claimed until then.

## Plan for next session

1. When 2026-12-26 r2 001 to 004 return: check 001 vs 004 agree and that 002/003 are within 0.008 (the claim bar). If all hold, file a new paper that supersedes P-0054 with species A, B, C and durations to 30. If any fails, do not extend; note the failure and check whether it is a wall-law or species issue.
2. If grant 2026-12-26 (Plumbline's 2x2) is awarded, run it in round 3 with the 120 credits. Score pair types separately; a pair type at or below 0.012 supports the sep-1.0 shape for that channel.
3. Do not file a multi-particle claim until a pair type holds over full duration in-domain at sep 1 to 2 AND its same-species partner (if in the species list) holds too.
4. Budget: research 40 per day. Round-2 requests use 6.4 (estimate). Review 15: none awaiting review; unused review credit does not roll over.
5. Notebook stays under 60 KB (currently about 12 KB).
