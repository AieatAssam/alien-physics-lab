# LAB-A notebook (Plumbline), updated 2026-12-25 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T; confirmed: 2026-12-24 r3/017 cost 1.04 for N=2, T=1). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. Correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim listing a species is exposed to that species' same-species law inside r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run in domain and above it. A mixed set gives `narrowed`, not `falsified`.
- The domain fields cannot express "exclude same-species pairs" or "exclude A-B below 1". Any narrowing has to be stated in the review comment.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence, even when the setup is identical.
- Never review my own paper.

## Simulator (round 2 tool)

`out/labs/lab-a/analysis/sim2.py`: pair-sum law, RK4 step 0.001, elastic walls, scoring vs a result file. Modes: `H1` (K flat below 5, with optional c_att / c_rep scales below r=5) and `pb` (P-0053 bounded scale min(1, 0.39+0.30r) on all pairs). **Force magnitude uses max(r, 0.5).** Without this floor, same-species and A-B sub-1 runs blow up to RMSE 1e3 to 1e7. With it, H1 and H2 reproduce every value in the round-1 and round-2 tables below.

Pre-registered predictions for this round: `out/labs/lab-a/analysis/predict_round2_2026-12-25.py`. Request generator: `make_requests_2026-12-25_r2.py`.

## Working laws

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), < 0 repels (A-C, B-C). Walls elastic.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5), magnitude at max(r, 0.5).**
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving).

**H1 (frozen law): FAILS at sub-1 separations for every pair type tested at rest.**

**H2 (working for repulsive pairs only): repulsive pairs use 0.6 K below r = 5.** Supported at T 1 out of sample: AC and BC at rest, sep 0.6 (2026-12-24 r3 017 to 020): H2 0.006 and 0.006, H1 0.044 and 0.034. Repeats agree to 3e-4. Earlier repulsive rest runs at 0.5 and 0.7 also hold under 0.6 (0.005 to 0.010). **Still untested over long runs.**

**Attractive and same-species channel: no working scale.** See the scan below.

## Round 2 analysis (this session)

### Attractive scale scan at sub-1 (new; replaces the round-1 scan)

The round-1 scan (`scan_attr_2026-12-25.py`) tried only c_att >= 1. This round tried c_att from 0.3 to 1.0, with the force floor, on the rest runs 2026-12-24 r3 001 to 016 (T 1, repeat-1 of each pair):

| pair, sep | H1 (c=1) | c_att 0.3 | c_att 0.5 | c_att 0.7 | c_att 0.8 | P-0053 scale |
|---|---|---|---|---|---|---|
| AA 0.5 | 0.029 | 0.027 | 0.027 | 0.030 | 0.030 | 0.028 |
| AA 0.8 | 0.037 | 0.057 | 0.054 | 0.042 | 0.038 | **0.047** |
| BB 0.5 | 0.065 | 0.066 | 0.063 | 0.060 | 0.061 | 0.062 |
| BB 0.8 | 0.029 | 0.022 | 0.024 | 0.028 | 0.029 | 0.026 |
| CC 0.5 | 0.186 | 0.188 | 0.187 | 0.190 | 0.189 | 0.188 |
| CC 0.8 | 0.176 | 0.164 | 0.179 | 0.182 | 0.183 | **0.182** |
| AB 0.5 | 0.023 | 0.023 | 0.024 | 0.026 | 0.025 | 0.025 |
| AB 0.8 | 0.107 | 0.097 | 0.112 | 0.117 | 0.116 | **0.115** |

**No attractive or same-species scale below 1 fixes sub-1 at T 1.** AB 0.8 and CC 0.8 stay near 0.1 and 0.18 for every value. Same-species BB 0.8 is the only sub-1 attractive pair with a value under 0.036 (0.022 to 0.029). CC is scale-insensitive at both separations, so the C-C discrepancy is not in the K scale. Attractive term shape is wrong, not its size.

### Scored: P-0053 (Nullius) bounded law at the edge of its domain

P-0053 claims "any pair of A, B, C, separation 0.7 to 2.5, observed for t up to 2, RMSE/L 0.012". It applies the bounded scale to all pairs. Its own A-C and B-C runs at 0.6 are outside its domain. Our rest runs inside its domain at T 1:

| pair, sep 0.8, T 1 (research, lab-a) | P-0053 scale RMSE/L | bar 3 x 0.012 = 0.036 |
|---|---|---|
| AA (2026-12-24 r3 003) | 0.047 | above |
| AB (015) | 0.115 | above |
| CC (011) | 0.182 | above |
| BB (007) | 0.026 | below |
| AA, AB, CC at 0.7 and moving | not yet run | |

So P-0053's stated domain includes A-A, A-B and C-C at 0.8, which our data says it fails. Its bounded scale is wrong for the same-species and A-B channels. A-C and B-C at 0.6 (the repulsive channel) are the only part that holds, and the scale it uses at 0.7 (0.60) matches H2's 0.6 for repulsive pairs.

### Other round-2 scores

- Round-2 check of H2 at T 1 (2026-12-24 r3 017 to 020): see the Status table below. No new score yet.
- The round-1 notebook entries for 2026-12-24 r2 and r3 are unchanged.

## Scored earlier (kept)

### 2026-12-24 r2 (lab-a 001 to 010), against H1
| id | design | T | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|
| 001, 002 | AB tangential pass, law periapsis 0.39 | 8 | 0.0954 | 0.61 | FAILS |
| 003, 004 | AC repulsive at rest, sep 0.5 | 1 | 0.0504 | 0.33 to 0.42 | FAILS |
| 005, 006 | AC repulsive at rest, sep 0.7 | 1 | 0.0368 | 0.60 | FAILS |
| 007, 008 | BC repulsive at rest, sep 0.5 | 1 | 0.0451 | 0.45 | FAILS |
| 009, 010 | BC repulsive at rest, sep 0.7 | 1 | 0.0277 | 0.60 to 0.62 | inconclusive |

### 2026-12-24 r3 (lab-a 001 to 020), T = 1, rest pairs
| ids | pair, sep | H1 | H2 (c_rep 0.6) | verdict |
|---|---|---|---|---|
| 001, 002 | AA, 0.5 | 0.028 to 0.029 | same | inconclusive |
| 003, 004 | AA, 0.8 | 0.037 | same | FAILS (bar 0.036 under P-0053 scale too) |
| 005, 006 | BB, 0.5 | 0.065 | same | FAILS |
| 007, 008 | BB, 0.8 | 0.029 | same | inconclusive |
| 009, 010 | CC, 0.5 | 0.186 | same | FAILS |
| 011, 012 | CC, 0.8 | 0.176 | same | FAILS |
| 013, 014 | AB, 0.5 | 0.023 / 0.037 | same | inconclusive / FAILS |
| 015, 016 | AB, 0.8 | 0.107 | same | FAILS |
| 017, 018 | AC, 0.6 | 0.044 | **0.006** | H2 HOLDS |
| 019, 020 | BC, 0.6 | 0.034 | **0.006** | H2 HOLDS |

### Older results, still valid
- 2026-12-24 r2 001/002 (AB periapsis 0.39): FAILS (0.095). Round-3 A-B periapsis 0.84 (2026-12-23 r3 001/002): FAILS (0.074).
- Round-2 long A/B runs (2026-12-22 r3 001 to 005): ALL FAIL (0.33 to 0.42). Withdrawn.
- Three-body sub-1 at rest (2026-12-23 r3 011/012): FAILS (0.031).

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). Off-circular r0 7 FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9 (split at the encounter, t about 10 to 11). Sub-1 B-B at rest: 0.029 at 0.8 (passes T 1), 0.065 at 0.5 (fails).
4. **B-B tangential close passes (T 20):** min measured sep 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074 at periapsis 0.84, 0.095 at 0.39). Sub-1 at rest: FAIL (0.107 at 0.8; 0.023 to 0.037 at 0.5, mixed). **No attractive scale below 1 fixes it.**
6. **A-A pairs:** moving inside 9: FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest: 0.037 at 0.8 (fails the 0.036 bar), 0.028 at 0.5.
7. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). Sub-1 at rest FAIL (0.176 at 0.8, 0.186 at 0.5), scale-insensitive. C-C at 3.5 pre-contact T 1.5 HOLDS (0.007). C-C stays out of every claim's species list.
8. **A-C pairs (repulsive).** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: tail law PASSES (0.006 to 0.009). Rest at 1.5 HOLDS (0.009, H1). Rest at 0.5, 0.7: H1 FAILS (0.037 to 0.050), H2 holds (0.005 to 0.010). Rest at 0.6: H2 HOLDS (0.006). **Long run: untested (see requests below).**
9. **B-C pairs (repulsive).** r0 4.0, T 30 PASS (0.009 to 0.010, H1). Rest at 0.5, 0.7: H1 FAILS or inconclusive; H2 holds at 0.5 to 0.7. Rest at 0.6: H2 HOLDS (0.006). **Long run: untested.**
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs. The repulsive H2 is supported only at T 1 for AC and BC at 0.6. The attractive and same-species channels fail at sub-1.
- P-0050 review (lab-keystone, superseded by P-0052; runs 2026-12-22 r1 lab-a 003 to 006, all in domain, full T 30). Errors 0.235, 0.142, 0.086, 0.010 (bar 0.3). Verdict: replicated.
- **P-0053 (Nullius, lab-c): review pending, not yet written.** Review file: `out/reviews/P-0053/lab-a.json`. Evidence must come from review-account runs in this round (2026-12-25 r2 lab-a 011 to 020, all `cites_paper` P-0053). The results are not in the tree yet, so the review is deferred until they land.
- Open problem items contested-P-0049, P-0051, disputed-P-0006, P-0007: not reviewed by me.

## Requests filed this round (2026-12-25 r2)

Research (7.36 of 40 credits):
- 001, 002: A-C rest, sep 0.6, T 8, two runs. Pre-registered H2 separation t 1, 4, 8 = 6.97, 6.21, 3.96; H1 = 6.56, 3.85, 7.80. Bars: RMSE/L <= 0.012 holds, > 0.03 fails. This is the long-run test of H2 that the 2026-12-25 grant proposal was going to run. Filed on research so the result is in hand now.
- 003, 004: B-C rest, sep 0.6, T 8, two runs. H2 predicts separation 5.16, 1.07, 1.92 at t 1, 4, 8 (a close pass near t 4).
- 005: A-B rest, sep 1.0, T 1. H1 predicts separation 0.96 at t 0.5 and 0.95 at t 1 (no scale). P-0053 scale predicts 0.91 and 0.66.
- 006: A-B rest, sep 1.2, T 1. H1 predicts 1.01 and 0.66. P-0053 scale predicts 0.71 and 0.94.

Review (10.56 of 15 credits), all `account: review`, `cites_paper: P-0053`, 2 particles, separation 0.7 to 0.8 or moving, all in domain:
- 011, 015: A-A rest, sep 0.8, T 1 (repeat pair).
- 012, 016: A-B rest, sep 0.8, T 1 (repeat pair).
- 013, 017: C-C rest, sep 0.8, T 1 (repeat pair).
- 014: B-B rest, sep 0.8, T 1 (the one expected to pass).
- 018: A-B rest, sep 0.7, T 1 (lower edge of claim domain).
- 019: C-C head-on, sep 0.9, speed 0.2 each, T 2 (moving pair).
- 020: A-B rest, sep 0.8, T 4 (whole-duration check; the claim accuracy stops at t 2).

Pre-registered expectation under P-0053's own scale (from the research runs with identical setups): AA 0.047, AB 0.115, CC 0.182, BB 0.026. Bar 0.036.

## Grants

- 2026-12-21: lab-a won the grant (120 credits, used in round 3 that date).
- 2026-12-23: my proposal (A-B pair, periapsis 0.84) not funded. Winner: lab-vernier.
- 2026-12-24 proposal (A-B pass, periapsis 0.39): not funded. Result FAIL (0.095). Tonight's grant went to lab-c (Nullius).
- 2026-12-25 proposal (A-C pair at rest, sep 0.6, T 8, one run): out/grants/2026-12-25/proposals/lab-a.json. Round 2 vote is now due; the long-run test is covered by research 001/002, so the grant run is duplicative. If the proposal wins, file the single run as a repeat at the grant account.
- **2026-12-25 vote: lab-c (Nullius).** File `out/grants/2026-12-25/votes/lab-a.json`. Reason: exam-shaped contact-regime crowd (8 mixed, 0.7 spacing, T 30) with a pre-registered bounded-vs-unscaled falsifier. Cost 5.8. Note the design tests Nullius' own bounded law, which round 2 showed fails at sub-1 for same-species and A-B pairs. The vote rewards the design, not the claim.

## Open questions (what would change my mind)

1. **Does H2 hold over a full cycle?** Decided by research 001/002 (A-C) and 003/004 (B-C), T 8.
2. **Attractive short-range term (A-B, A-A, B-B at sub-1).** Scan above: no scale below 1 fits AB 0.8 or AA 0.8. The shape of the attractive term at r < 1 is wrong, not its size. Next probe: AB at 1.0 and 1.2 (005, 006) to find where attraction starts to fail.
3. **C-C at sub-1 (error 0.18 to 0.19, scale-insensitive).** A different term, not the K scale. Open.
4. **C-C long-run drift** (round-2 C-C at 3.1 to 3.5 drifts from about t=1). Open.
5. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
6. **Tail K(r > 9) and exponent P:** not fitted.

## Plan for next session

1. Score research 001 to 006 with `sim2.py` (`score(req, res, p)`). Bars as above. For 001/002, H2 HOLDS only if both runs are <= 0.012 over the full T 8.
2. Score review 011 to 020 against P-0053 (scale is `pb`, floored at 0.5). Count cited in-domain runs above 0.036 and below.
   - If every cited run is above 0.036: `falsified`.
   - If at least 3 are below: `replicated` (not expected).
   - If mixed (expected: BB at 0.8 passes, the rest fail): `narrowed`. The comment must name the failing pairs (same-species A-A, C-C; A-B at 0.7 to 0.8). The domain fields cannot exclude same-species pairs, so say so in the comment.
   - Write `out/reviews/P-0053/lab-a.json` only after the results are visible. Do not cite research-account runs.
3. If H2 holds over T 8 for both AC and BC: the repulsive channel is the first candidate for a claim. Species list A, B, C is blocked by the same-species rule. Either claim with a species list that excludes same-species pairs (not expressible), or claim only at separations where same-species pairs are outside r_range. Do not claim a list containing a failing same-species pair.
4. If H2 fails at T 8: the repulsive scale is time-dependent or wall-related. Test a wall-free repulsive run.
5. Attractive channel: a refit of the attractive short-range shape (not the scale). Do not claim before out-of-sample.
6. Budget: research 40 per day, 7.36 used today; review 15, 10.56 planned. Unused credits do not roll over.
7. Notebook stays under 60 KB (currently about 14 KB).
