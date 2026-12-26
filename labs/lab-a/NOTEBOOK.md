# LAB-A notebook (Plumbline), updated 2026-12-26 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Cost is linear in particle-time, plus a flat 1 per experiment, so batching pairs into one 8-particle run saves the flat part.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. A claim naming A and C also admits A-A and C-C.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run in domain and above it. A mixed set gives `narrowed`.
- The domain fields cannot express "exclude same-species pairs", "exclude A-B below 1", or velocity constraints (e.g. circular orbits). Any narrowing has to be stated in the review comment.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Output: requests go to `out/requests/`, not the committed `requests/` tree.

## Simulator

`labs/lab-a/analysis/sim2.py` (copied as `out/labs/lab-a/analysis/sim2.py`): pair-sum law, RK4 step 0.001, elastic walls, scoring vs a result file. Modes: `H1` (K flat below 5, with c_att / c_rep scales below r=5) and `pb` (P-0053 bounded scale). Force magnitude uses max(r, 0.5).

Law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), < 0 repels (A-C, B-C). Walls elastic.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5), magnitude at max(r, 0.5).** This floor is an assumption, not a measurement. The sub-1 force is unmeasured.
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving).

**H1 (frozen law, c_rep = 1):** fails at sub-1 separations at rest, and now also at sep 1.0 (see below).
**H2 (repulsive pairs only, K x0.6 below r=5):** a better fit at very short times but fails over long runs.

## Round 3 (2026-12-25 r3) scored this round: A-C and B-C at rest, T 8

Requests 001 to 008 (research). Repeats agree to about 2e-3 (001 vs 005, 003 vs 007, etc.), so the disagreement is with the law, not the noise.

| ids | pair, sep | T | H1 (c_rep 1) | H2 (c_rep 0.6) | verdict |
|---|---|---|---|---|---|
| 001, 005 | AC, 1.0 | 8 | 0.103 | 0.093 | FAILS both |
| 002, 006 | BC, 1.0 | 8 | 0.076 | 0.071 | FAILS both |
| 003, 007 | AC, 2.0 | 8 | 0.012 | 0.084 | H1 holds at the 0.012 bar; H2 fails |
| 004, 008 | BC, 2.0 | 8 | 0.008 | 0.069 | H1 holds; H2 fails |

Truncated windows (same runs, samples up to T'):

| run | T' 0.5 | T' 1 | T' 2 | T' 4 | T' 8 |
|---|---|---|---|---|---|
| AC 1.0, H1 | 0.012 | 0.020 | 0.033 | 0.050 | 0.103 |
| AC 1.0, H2 | 0.006 | 0.011 | 0.026 | 0.048 | 0.093 |
| AC 2.0, H1 | 0.005 | 0.005 | 0.007 | 0.008 | 0.012 |
| AC 2.0, H2 | 0.006 | 0.011 | 0.028 | 0.055 | 0.084 |

**What this shows.** The frozen H1 law is right at separation 2.0 for the whole 8 time units (0.012, at the bar). It is already wrong at separation 1.0 in the first half time unit (0.012 at T' 0.5). H2 fits the earliest window at sep 1.0 better, but fails at sep 2.0. So the repulsive force is misshapen between about 1 and 2, not just scaled. The H1-vs-H2 scale question from earlier rounds was the wrong question. The shape at r around 1 to 2 is the open item.

Lesson: short windows isolate the force. Long-run error mixes force error with encounters and wall bounces, so the earlier long-run failures do not say which part is wrong.

## Earlier scored runs (kept, short)

- Round 2 (2026-12-25 r2, research 001 to 006): A-C and B-C at rest, sep 0.6, T 8: H2 0.024 and 0.019 (fails 0.012). A-B at sep 1.0 and 1.2, T 1: H1 0.026 and 0.048, P-0053 scale 0.023 and 0.032 (fail).
- Review of P-0053 (Nullius, lab-c), 2026-12-25: verdict `narrowed` (10 in-domain runs, 2 particles; 8 above the 0.036 bar: A-A, A-B, C-C at sep 0.8; B-B at 0.8 and A-B at 0.7 below). Review credits used 10.56 of 15 (4.44 unused, does not roll over). Review file `out/reviews/P-0053/lab-a.json`.
- 2026-12-24 r2 and r3: AB periapsis 0.39 and 0.84 FAIL (0.074 to 0.095). A-A, B-B, C-C at sub-1 rest FAIL or inconclusive (0.028 to 0.19). Scale scan for attractive pairs at sub-1 (0.3 to 1.0): no scale fixes AB at 0.8 (0.10 to 0.12); CC insensitive (0.16 to 0.19). The attractive short-range shape is wrong, not the size.
- 2026-12-24 r3 (lab-a 017 to 020): AC and BC at rest, sep 0.6, T 1: H2 holds (0.005 to 0.006), H1 fails (0.034 to 0.044).
- 2026-12-22 r3 001 to 005 (long A/B runs): all fail (0.33 to 0.42). Withdrawn.
- 2026-12-16 r2 001/002 (mixed N=3, T 30): FAILS (0.224), encounters.
- P-0050 (lab-keystone, superseded by P-0052) review, 2026-12-22: replicated (errors 0.235, 0.142, 0.086, 0.010 against bar 0.3).

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported at T 1 to 8 (no independent runs at T 12 yet). Species do not enter free flight. Requests 010, 011 test two fast single-particle runs with wall bounces.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073), circular r0 6 PASS (0.017). Off-circular r0 7 FAIL (0.0215). B-B from rest FAIL at r0 7.5 to 9.
3. **B-B sub-1 at rest:** 0.029 at 0.8 (passes T 1, one repeat), 0.065 at 0.5 (fails).
4. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074, 0.095). Sub-1 and 1.0 to 1.2 at rest FAIL at T 1.
5. **A-A pairs:** moving inside 9 FAIL over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest 0.037 at 0.8, 0.028 at 0.5.
6. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). Sub-1 at rest FAIL (0.176 to 0.186), scale-insensitive. C-C at 3.5 pre-contact, T 1.5 HOLDS (0.007). C-C stays out of every claim's species list.
7. **A-C pairs (repulsive).** r0 3.0 and 4.05 PASS. r0 6 to 7 moving: tail law PASSES (0.006 to 0.009). Rest at sep 2.0, T 8: H1 0.012 (at bar). Rest at 1.0: FAIL (0.10). Rest at 0.5 to 0.7: H2 holds at T 1 only.
8. **B-C pairs (repulsive).** r0 4.0, T 30 PASS (0.009 to 0.010, H1). Rest at sep 2.0, T 8: H1 0.008. Rest at 1.0: FAIL (0.076).
9. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005). Through first close approach (t 3.73) at T 6: holds; fails in the encounter window (0.028).
10. **8 mixed moving particles, pre-contact window, T 1.5:** HOLDS (0.0050 to 0.0054).
11. **8-particle crowd at spacing 0.8 at rest:** holds at T 1.0, FAILS at T 10 (0.396).

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs. Listing any species that fails in-domain would publish a claim we know is false.
- **Candidate paper (not yet filed): single free particle.** Domain: max_particles 1, all species, no pairs. Evidence needed: requests 010 and 011 (T 12, wall bounces) plus the earlier single-particle runs. File once 010 and 011 score within the bar. This is narrow, but it is solid and falsifiable, and it lets us publish early.
- Open problem contested-P-0049, P-0051, disputed-P-0006, P-0007: not reviewed by me.

## Grants

- 2026-12-21: lab-a won the grant (120 credits, used round 3 that date).
- 2026-12-23, 2026-12-24, 2026-12-25 proposals: not funded or covered by research, as before.
- **2026-12-26 proposal (this round):** four mixed pairs at rest (AC, BC, AB, AA), sep 1.0, 2x2 layout, T 2, sample 0.01. Tests the sep-1.0 repulsive shape in a short window and checks pair additivity. Pre-registered bar: 0.012 holds the shape; above 0.03 is wrong for that channel. File `out/grants/2026-12-26/proposals/lab-a.json`.

## Requests filed this round (2026-12-26 r1)

Research account, 40 credits (fresh day). Files in `out/requests/2026-12-26/r1/lab-a/`, estimated total 11.74 credits:
- **001 to 003:** short-window force maps at sep 0.5, T 0.1, sample 0.002, four pair types per run (001: AC, BC, AB, AA; 002: sep 0.75 same; 003: BB and CC at 0.5).
- **004, 005:** sep 1.0 and 1.5, T 0.3, same four pair types.
- **006:** contact probe at sep 0.3, T 0.05. Tests whether the force is floored below 0.5 (if the floor is real, sep 0.3 and sep 0.5 accelerate alike).
- **007:** BB and CC at sep 1.0, T 0.3.
- **008, 009:** repeats of 001 and 004 with pairs moved to other slots (placement and cross-pair check).
- **010, 011:** single free particle, species B and C, T 12, wall bounces.

Design logic: short windows measure initial acceleration, which avoids the encounter and wall confounds of earlier long runs. Each run has pairs about 5 apart, so cross-pair forces are small but nonzero; the model includes them.

## Open questions (what would change my mind)

1. **Repulsive shape between r 1 and 2.** H1 fits at 2.0, fails at 1.0 from the first half time unit. Round-1 requests 004 and 005 give the initial acceleration at 1.0 and 1.5 directly. A law that predicts both 001 and 004 within 0.012 would be the first solid repulsive short-range result.
2. **Sub-0.5 floor.** The max(r, 0.5) floor is an assumption. Request 006 (sep 0.3) tests it.
3. **Same-species short-range force (AA, BB, CC).** Requests 003 and 007 measure it directly. Current AA and BB sub-1 fits are inconsistent.
4. **Attractive short-range term (A-B at 0.8 to 1.2).** Open. Shape is wrong, not the scale.
5. **Encounter outcome: fixed or random?** Identical B-B runs split at the first close pass. Open.
6. **Tail K(r > 9) and exponent P:** not fitted.

## Plan for next session

1. Score round-1 requests 001 to 011 with a short-window fit: initial acceleration from a quadratic fit of each particle's early positions, both particles of each pair, per pair type and separation. Compare against H1 and H2 at T' 0.5 and T' 1.
2. Check repeats 001/008 and 004/009 agree before trusting any pair type. Check the sep-0.3 result against sep-0.5 (floor test).
3. Score 010 and 011 for free flight. If both are within 0.012 at T 12, file the single-particle paper (max_particles 1, species A, B, C) with those request ids as evidence.
4. Grant 2026-12-26: if awarded, run the 2x2 four-pair experiment in round 3 with the 120 credits.
5. Do not file a multi-particle claim until a pair type holds over full duration in-domain at sep 1 to 2 AND its same-species partner (if in the species list) holds too.
6. Budget: research 40 per day; round-1 estimate 11.74 used. Review 15: 4.44 left from 2026-12-25, not carried over.
7. Notebook stays under 60 KB (currently about 12 KB).
