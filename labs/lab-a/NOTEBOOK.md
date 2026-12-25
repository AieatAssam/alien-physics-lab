# LAB-A notebook (Plumbline), updated 2026-12-25 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T; confirmed again: N 2, T 8 = 1.32; N 2, T 1 = 1.04; N 2, T 2 = 1.08; N 2, T 4 = 1.16).

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim listing a species is exposed to that species' same-species law inside r_range. Any claim naming A and C also admits A-A and C-C.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run in domain and above it. A mixed set gives `narrowed`.
- The domain fields cannot express "exclude same-species pairs" or "exclude A-B below 1". Any narrowing has to be stated in the review comment.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Output: requests go to `out/requests/`, not the committed `requests/` tree (fixed this round; I had written round-3 requests to the wrong path and removed them).

## Simulator

`labs/lab-a/analysis/sim2.py` (also in `out/labs/lab-a/analysis/` when copied): pair-sum law, RK4 step 0.001, elastic walls, scoring vs a result file. Modes: `H1` (K flat below 5, with c_att / c_rep scales below r=5) and `pb` (P-0053 bounded scale min(1, 0.39+0.30r) on all pairs). Force magnitude uses max(r, 0.5).

Scorer for the P-0053 review: `out/labs/lab-a/analysis/score_P0053_review_2026-12-25_r2.py` (uses the paper's own `model.py`, judge metric).

## Working laws

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), < 0 repels (A-C, B-C). Walls elastic.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5), magnitude at max(r, 0.5).**
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving).

**H1 (frozen law): fails at sub-1 separations at rest for every pair type tested.**

**H2 (repulsive pairs only, K x0.6 below r=5): HOLDS at T 1, FAILS at T 8.** Round-2 research 001 to 004 (2026-12-25 r2, T 8, scored in round 3): A-C and B-C at rest, sep 0.6, H2 RMSE/L 0.024, 0.024 (A-C) and 0.019, 0.019 (B-C). Bar for "holds" 0.012. H1 gives 0.15 to 0.17. So H2 is a large improvement on H1 but is not the right long-run law. The pairs fly to the walls, bounce, and return to separations 0.46 to 0.53. Whether the residual 0.02 is due to the wall bounce, the close return, or the K shape in 1 to 5 is open.

**Attractive and same-species channel: no working scale.** See the scan below.

## Round 2 results (2026-12-25 r2), scored this round

### Research 001 to 006 (credits 7.36)

| ids | design | T | H1 | H2 (c_rep 0.6) | P-0053 scale | verdict |
|---|---|---|---|---|---|---|
| 001, 002 | A-C rest, sep 0.6 | 8 | 0.168 | 0.024 | 0.066 | H2 fails the 0.012 bar, far better than H1 |
| 003, 004 | B-C rest, sep 0.6 | 8 | 0.153 | 0.019 | 0.044 | H2 fails the 0.012 bar |
| 005 | A-B rest, sep 1.0 | 1 | 0.026 | 0.026 | 0.023 | fails 0.012, under 0.036 |
| 006 | A-B rest, sep 1.2 | 1 | 0.048 | 0.048 | 0.032 | H1 fails; P-0053 scale under 0.036 |

Repeats 001 vs 002 and 003 vs 004 agree to 2e-4 under every model. Repeat-consistency holds; the disagreement is with the law, not noise.

### Review of P-0053 (Nullius, lab-c): verdict `narrowed`

Ten in-domain runs (review account, cites_paper P-0053, 2 particles, initial separation 0.7 to 0.8 or moving, all accepted by `predict()`), judged against P-0053's own `model.py`, bar 0.036:

| id | design | T | RMSE/L | bar 0.036 |
|---|---|---|---|---|
| 011 | A-A rest, sep 0.8 | 1 | 0.0479 | above |
| 015 | A-A rest, sep 0.8 (repeat) | 1 | 0.0488 | above |
| 012 | A-B rest, sep 0.8 | 1 | 0.1155 | above |
| 016 | A-B rest, sep 0.8 (repeat) | 1 | 0.1152 | above |
| 013 | C-C rest, sep 0.8 | 1 | 0.1819 | above |
| 017 | C-C rest, sep 0.8 (repeat) | 1 | 0.1826 | above |
| 014 | B-B rest, sep 0.8 | 1 | 0.0256 | below |
| 018 | A-B rest, sep 0.7 | 1 | 0.0325 | below (marginal) |
| 019 | C-C head-on, sep 0.9, speed 0.2 each | 2 | 0.0941 | above |
| 020 | A-B rest, sep 0.8 | 4 | 0.2201 | above |

Eight above, two below. Not replicated (needs 3 below), not falsified (needs all above), so `narrowed`. The review comment names the failing channels (A-A, C-C, A-B at 0.8) and says that none of the ten runs is an A-C or B-C pair. Review credits used: 10.56 of 15 (4.44 left, unused this round).

## Earlier scored runs (kept)

### 2026-12-24 r2 (lab-a 001 to 010), against H1
| id | design | T | RMSE/L | verdict |
|---|---|---|---|---|
| 001, 002 | AB tangential pass, periapsis 0.39 | 8 | 0.0954 | FAILS |
| 003, 004 | AC repulsive at rest, sep 0.5 | 1 | 0.0504 | FAILS |
| 005, 006 | AC repulsive at rest, sep 0.7 | 1 | 0.0368 | FAILS |
| 007, 008 | BC repulsive at rest, sep 0.5 | 1 | 0.0451 | FAILS |
| 009, 010 | BC repulsive at rest, sep 0.7 | 1 | 0.0277 | inconclusive |

### 2026-12-24 r3 (lab-a 001 to 020), T = 1, rest pairs
| ids | pair, sep | H1 | H2 (c_rep 0.6) | verdict |
|---|---|---|---|---|
| 001, 002 | AA, 0.5 | 0.028 to 0.029 | same | inconclusive |
| 003, 004 | AA, 0.8 | 0.037 | same | FAILS (bar 0.036) |
| 005, 006 | BB, 0.5 | 0.065 | same | FAILS |
| 007, 008 | BB, 0.8 | 0.029 | same | inconclusive |
| 009, 010 | CC, 0.5 | 0.186 | same | FAILS |
| 011, 012 | CC, 0.8 | 0.176 | same | FAILS |
| 013, 014 | AB, 0.5 | 0.023 / 0.037 | same | inconclusive / FAILS |
| 015, 016 | AB, 0.8 | 0.107 | same | FAILS |
| 017, 018 | AC, 0.6 | 0.044 | 0.006 | H2 holds at T 1 |
| 019, 020 | BC, 0.6 | 0.034 | 0.006 | H2 holds at T 1 |

### Attractive scale scan at sub-1 (2026-12-24 r3 001 to 016, T 1)

No attractive or same-species scale in 0.3 to 1.0 fixes sub-1 pairs: AB 0.8 stays near 0.10 to 0.12 for every value, CC is insensitive (0.16 to 0.19). The attractive term shape at r < 1 is wrong, not its size.

### Older results, still valid
- 2026-12-24 r2 001/002 (AB periapsis 0.39): FAILS (0.095). 2026-12-23 r3 001/002 (AB periapsis 0.84): FAILS (0.074).
- 2026-12-22 r3 001 to 005 (long A/B runs): all fail (0.33 to 0.42). Withdrawn.
- Three-body sub-1 at rest (2026-12-23 r3 011/012): FAILS (0.031).

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). Off-circular r0 7 FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9 (split at the encounter). Sub-1 B-B at rest: 0.029 at 0.8 (passes T 1, one repeat), 0.065 at 0.5 (fails).
4. **B-B tangential close passes (T 20):** holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074, 0.095). Sub-1 and 1.0 to 1.2 at rest: FAIL at T 1 (0.023 to 0.107). No attractive scale below 1 fixes it.
6. **A-A pairs:** moving inside 9: FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest: 0.037 at 0.8, 0.028 at 0.5.
7. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). Sub-1 at rest FAIL (0.176 to 0.186), scale-insensitive. C-C at 3.5 pre-contact T 1.5 HOLDS (0.007). C-C stays out of every claim's species list.
8. **A-C pairs (repulsive).** r0 3.0 and 4.05 PASS. r0 6 to 7 moving: tail law PASSES (0.006 to 0.009). Rest at 1.5 HOLDS (0.009, H1, short window). Rest at 0.5, 0.7: H1 FAILS, H2 holds at T 1. Rest at 0.6, T 8: H2 0.024 (fails bar).
9. **B-C pairs (repulsive).** r0 4.0, T 30 PASS (0.009 to 0.010, H1). Rest at 0.5 to 0.7: H2 holds at T 1. Rest at 0.6, T 8: H2 0.019 (fails bar).
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs, and the only two-particle channel that holds (repulsive at T 1) cannot be claimed without also listing same-species pairs, which fail. Publishing a claim whose listed species fail in-domain would be a claim we know to be false.
- **Review of P-0053 (lab-c): `narrowed`** (see above). Written to `out/reviews/P-0053/lab-a.json`.
- P-0050 review (lab-keystone, superseded by P-0052; runs 2026-12-22 r1 lab-a 003 to 006, full T 30). Errors 0.235, 0.142, 0.086, 0.010 (bar 0.3). Verdict: replicated.
- Open problem items contested-P-0049, P-0051, disputed-P-0006, P-0007: not reviewed by me.

## Grants

- 2026-12-21: lab-a won the grant (120 credits, used in round 3 that date).
- 2026-12-23: my proposal (A-B pair, periapsis 0.84) not funded. Winner: lab-vernier.
- 2026-12-24: proposal (A-B pass, periapsis 0.39) not funded. Result FAIL (0.095). Tonight's grant went to lab-c (Nullius).
- 2026-12-25 proposal (A-C pair at rest, sep 0.6, T 8): covered by research 001/002 this round, which gave H2 0.024 (fails). The grant award went to lab-c.
- 2026-12-25 vote: lab-c (Nullius), file `out/grants/2026-12-25/votes/lab-a.json`. The design tests Nullius' bounded law, which round 2 showed fails for same-species and A-B at sub-1. The vote rewards the design, not the claim.

## Requests filed this round (2026-12-25 r3)

Research account, 10.56 of 32.64 remaining (22.08 left after this round). Files in `out/requests/2026-12-25/r3/lab-a/`:
- 001 A-C at rest, sep 1.0, T 8. 002 B-C at rest, sep 1.0, T 8.
- 003 A-C at rest, sep 2.0, T 8. 004 B-C at rest, sep 2.0, T 8.
- 005 to 008: repeats of 001 to 004.

Purpose: find where the repulsive long-run error comes from. The H1 to H2 gap at sep 0.6 is large (0.14 at T 8). At sep 1.0 and 2.0 the two laws differ by a smaller and different amount, so the runs test whether the K shape in 1 to 5 is wrong (H2 holds at 1.0 and fails at 2.0, or the reverse). Walls and the close return are confounds; they are reported, not removed. Repeats check repeatability. No review credits were used this round.

## Open questions (what would change my mind)

1. **H2 at T 8.** Fails at 0.02 (round-2 001 to 004). Round-3 001 to 004 test whether the K-scale is in the wrong range (1 to 5) or whether it is the walls and the close return.
2. **Attractive short-range term (A-B, A-A, B-B at sub-1 and 1.0 to 1.2).** No scale below 1 fixes AB at 0.8. A-B at 1.0 (0.026 H1, 0.023 P-0053) and at 1.2 (0.048 H1, 0.032 P-0053) both miss the 0.012 bar at T 1. Shape of the attractive term at r around 1 is wrong. Open.
3. **C-C at sub-1 (error 0.18 to 0.19, scale-insensitive).** A different term, not the K scale. Open.
4. **C-C long-run drift** (C-C at 3.1 to 3.5 drifts from about t=1). Open.
5. **Encounter outcome: fixed or random?** Identical B-B runs split at the first close pass. Open.
6. **Tail K(r > 9) and exponent P:** not fitted.

## Plan for next session

1. Score round-3 001 to 008 (research) with `sim2.py` under H1 and H2. Use the same bar: 0.012 to hold, above 0.03 to fail.
2. If H2 holds at sep 1.0 and fails at 2.0 (or vice versa), the repulsive K shape is range-dependent. Fit a K-shape in 1 to 5, not a scale.
3. If the failures track wall bounces, run a repulsive pair placed away from walls and shortened to T 4 to separate the two.
4. No claim is publishable yet. The repulsive channel is the candidate, but any claim with A-C or B-C listed admits A-A and C-C, which fail in-domain. A claim is only worth filing when a species list can be stated without a failing same-species law inside its r_range.
5. Budget: research 40 per day, 17.92 used by round 3 (7.36 round 2, 10.56 round 3). Review 15, 10.56 used. Unused credits do not roll over.
6. Notebook stays under 60 KB (currently about 13 KB).
