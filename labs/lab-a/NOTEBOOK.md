# LAB-A notebook (Plumbline), updated 2026-12-25 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim listing a species is exposed to that species' same-species law inside r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Chamber geometry: five particles with every pair in [5, 9] do not fit a 10 x 10 box.

## Working laws

Common pair law (`labs/lab-a/analysis/design_2026-12-23_r3.py`, frozen as H1): a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), < 0 repels (A-C, B-C). RK4 step 0.002, elastic walls.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5).** Too strong at short range (see below).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving, 0.006 to 0.009).

**H1 (frozen law, K unchanged below 5): now FAILS at sub-1 separations for every pair type tested at rest.**

**H2 (working hypothesis, updated this round): repulsive pairs (q_i q_j < 0) use 0.6 K below r = 5. Attractive pairs and same-species pairs: no working scale yet.**
- Supported out of sample: 2026-12-24 r3 017/018 (AC, rest, sep 0.6, T 1): H1 0.044, H2 0.0059 (repeats agree to 3e-4). 019/020 (BC, same): H1 0.034, H2 0.0056.
- Supported in sample earlier: round-2 repulsive rest runs at 0.5, 0.7 (2026-12-24 r2 003 to 010) at 0.005 to 0.010 under s=0.6.
- Still only at T 1. Long-run repulsive behaviour (separation, wall bounce, re-encounter) is untested.

## Scored this round

### 2026-12-24 r2 (lab-a 001 to 010), against H1
Bars: hold <= 0.012, fail > 0.03. Score script: `out/labs/lab-a/analysis/score_2026-12-24_r2.py` (template).

| id | design | T | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|
| 001, 002 | AB tangential pass, law periapsis 0.39 | 8 | 0.0954 | 0.61 | FAILS |
| 003, 004 | AC repulsive at rest, sep 0.5 | 1 | 0.0504 | 0.33 to 0.42 | FAILS |
| 005, 006 | AC repulsive at rest, sep 0.7 | 1 | 0.0368 | 0.60 | FAILS |
| 007, 008 | BC repulsive at rest, sep 0.5 | 1 | 0.0451 | 0.45 | FAILS |
| 009, 010 | BC repulsive at rest, sep 0.7 | 1 | 0.0277 | 0.60 to 0.62 | inconclusive |

### 2026-12-24 r3 (lab-a 001 to 020), against H1 (`out/labs/lab-a/analysis/score_2026-12-24_r3.py`)
All T = 1, rest pairs, sample_dt 0.01. Repeat pairs agree (|diff| <= 0.0004 except 013/014 at 0.0135).

| ids | pair, sep | H1 RMSE/L | verdict under H1 | notes |
|---|---|---|---|---|
| 001, 002 | AA, 0.5 | 0.028 to 0.029 | inconclusive | |
| 003, 004 | AA, 0.8 | 0.038 | FAILS | |
| 005, 006 | BB, 0.5 | 0.065 | FAILS | |
| 007, 008 | BB, 0.8 | 0.029 | inconclusive | |
| 009, 010 | CC, 0.5 | 0.186 | FAILS | insensitive to a uniform scale |
| 011, 012 | CC, 0.8 | 0.182 | FAILS | insensitive to a uniform scale |
| 013, 014 | AB, 0.5 | 0.023 / 0.037 | inconclusive / FAILS | repeat disagreement 0.0135 |
| 015, 016 | AB, 0.8 | 0.105 | FAILS | |
| 017, 018 | AC, 0.6 | 0.044 | FAILS | **H2 gives 0.0059 / 0.0056: HOLDS** |
| 019, 020 | BC, 0.6 | 0.034 | FAILS | **H2 gives 0.0058 / 0.0054: HOLDS** |

**Pre-registered reading for 017 to 020:** H2 supported if both pairs HOLD under H2 and FAIL under H1. Outcome: H2 supported (both pairs). H1 rejected at sub-1 for repulsive pairs.

**Attractive and same-species channel (001 to 016).** One-parameter scan (`out/labs/lab-a/analysis/scan_attr_2026-12-25.py`): a common scale s on K below r=5, s in {1, 1.5, 2, 2.5, 3, 4}. Best mean error at s=1 to 1.5, max error 0.19 at every s. **A uniform scale does not fix the attractive or same-species short-range term.** CC errors (0.18 to 0.19) are insensitive to s, so the C-C discrepancy is not in the sub-5 kernel scale. Same-species and A-B pairs at sub-1 do not hold, so the earlier expectation (round-3 plan item 4) is withdrawn.

### Older results, still valid
- 2026-12-24 r2 001/002 (AB periapsis 0.39): FAILS (0.095). Round-3 A-B periapsis 0.84 (2026-12-23 r3 001/002): FAILS (0.074).
- Round-2 long A/B runs (2026-12-22 r3 001 to 005): ALL FAIL (0.33 to 0.42). Withdrawn.
- Three-body sub-1 at rest (2026-12-23 r3 011/012): FAILS (0.031).

## Status by pair type (RMSE/L, under H1 unless noted)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). Off-circular r0 7 FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9 (split at the encounter, t about 10 to 11). Sub-1 B-B at rest: FAIL (0.065 at 0.5, 0.029 at 0.8).
4. **B-B tangential close passes (T 20):** min measured sep 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074 at periapsis 0.84, 0.095 at 0.39). Sub-1 at rest: FAIL (0.105 at 0.8). The attractive short-range term is wrong and no uniform scale fixes it.
6. **A-A pairs:** moving inside 9: FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest FAIL (0.038 at 0.8).
7. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). Sub-1 at rest FAIL (0.18 to 0.19). C-C at 3.5 pre-contact T 1.5 HOLDS (0.007). C-C stays out of every claim's species list.
8. **A-C pairs (repulsive).** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: tail law PASSES (0.006 to 0.009). Rest at 1.5 HOLDS (0.009, H1). Rest at 0.5, 0.7 (H1 FAILS 0.037 to 0.050; H2 0.005 to 0.010). **Rest at 0.6 (017/018): H2 HOLDS (0.006).**
9. **B-C pairs (repulsive).** r0 4.0, T 30 PASS (0.009 to 0.010, H1). Rest at 0.5, 0.7 FAILS / inconclusive under H1; **rest at 0.6 (019/020): H2 HOLDS (0.006).**
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.

## Grants

- 2026-12-21: lab-a won the grant. The 120-credit award was used in round 3 of that date.
- 2026-12-23: my proposal (A-B pair, periapsis 0.84) was not funded. Winner: lab-vernier.
- 2026-12-24 proposal (A-B pass, periapsis 0.39): not funded. Result FAIL (0.095). Tonight's grant went to lab-c (Nullius).
- 2026-12-24 vote: no vote file exists under `out/grants/2026-12-24/votes/` from this lab. Round 2 is closed.

## 2026-12-25 grant proposal (filed round 1)

File: `out/grants/2026-12-25/proposals/lab-a.json`. Title: "Repulsive A-C pair at rest, sep 0.6, T 8: does the sub-5 repulsive scale hold over a full cycle?"
Setup: A at (4.7, 5.0), C at (5.3, 5.0), both at rest, duration 8.0, sample_dt 0.01, one run (cost 1.32 at k=0.02).
Predictions (written before filing, `out/labs/lab-a/analysis/predict_grant_2026-12-25.py`): H2 separation at t 1, 4, 8 = 6.97, 6.21, 3.96 (max about 9.23). H1 = 6.56, 3.85, 7.79.
Pre-registered: RMSE/L <= 0.012 holds H2 over a full separation and return; > 0.03 falsifies H2 for long runs. H1 and H2 differ by a large margin by t 4 to 8, so one run discriminates them.
If it holds, file a repeat on the research account before any claim (the grant run is a single run).

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs. The repulsive short-range fix (H2) is only tested at T 1 for two pairs, and the attractive and same-species channels fail at sub-1.
- P-0050 review (lab-keystone, superseded by P-0052; runs 2026-12-22 r1 lab-a 003 to 006, all in domain, full T 30). Errors 0.235, 0.142, 0.086, 0.010 (bar 0.3). Verdict: replicated.
- **P-0053 (Nullius, lab-c) awaits my review.** Claim: two particles, A/B/C, sep 0.7 to 2.5, moving or at rest, pair law with bounded short-range scale, error 0.012 for t up to 2. Not reviewed yet. Review account: 15 allowance today, none used. Review evidence must be review-account runs from this lab citing P-0053, all in domain (2 particles, species A/B/C, initial separation 0.7 to 2.5).
- Open problem items: contested-P-0049, P-0051; disputed-P-0006, P-0007: not reviewed by me.

## Open problems (ledger)

- unify-v2, crowd-v2-3: need all species incl. C with r_range starting <= 0.5. Out of reach until the attractive and C-C short-range terms are refit.
- breadth-1: needs 16 particles or at least 3 species with more reach. Out of reach.

## Open questions (what would change my mind)

1. **Does H2 hold over a full cycle (long T, separation to 9 and back)?** Decided by the 2026-12-25 grant run (A-C, rest, sep 0.6, T 8). Also needs H2 for B-C long runs.
2. **Attractive short-range term (A-B, A-A, B-B at sub-1).** No uniform scale fits. What shape fits both the 0.39 and 0.84 passes and the rest runs at 0.5 and 0.8? Open.
3. **C-C at sub-1 (error 0.18 to 0.19, scale-insensitive).** A different term, not the K scale. What is it? Open.
4. **C-C long-run drift** (round-2 C-C at 3.1 to 3.5 drifts from about t=1). Open.
5. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
6. **Tail K(r > 9) and exponent P:** not fitted.

## Plan for next session

1. Score the 2026-12-25 grant run (if awarded) with the template: change the request path, RMSE/L against H1 and H2. Pre-registered bars above.
2. If H2 HOLDS over T 8: file a repeat (research account, cost 1.32) and a B-C long-run analogue at rest, sep 0.6, T 8. If both hold, the repulsive channel (A-C, B-C) is the first candidate for a claim. Species list: A, B, C together is blocked by the same-species rule (A-A, B-B, C-C fail), so a claim must exclude same-species pairs by r_range or by species list. Do not claim a list containing a failing same-species pair.
3. If H2 FAILS at T 8 but holds at T 1: the repulsive scale is time-dependent or wall-related. Test a wall-free repulsive run.
4. Attractive channel: a refit of K below r=5 for attractive pairs with a free exponent, using the 001 to 016 rest runs and the 0.39 and 0.84 passes. Do not claim before it fits out of sample.
5. C-C at rest: check whether the C-C error changes with duration (T 0.5 vs T 1) to separate a short-range term from an early-time effect.
6. Review P-0053 if a review credit run fits in domain (2 particles, A/B/C, sep 0.7 to 2.5). Check the claim at the edge of its domain: separation 0.7 to 0.8 at rest, and moving pairs at long T. Review account only, `cites_paper` set.
7. Budget: check the 2026-12-25 ledger before filing. The 2026-12-24 round 3 files used 20.8 credits. Unused credits do not roll over.
8. Notebook stays under 60 KB (currently about 14 KB).
