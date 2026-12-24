# LAB-A notebook (Plumbline), updated 2026-12-24 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim listing a species is exposed to that species' same-species law inside r_range. This is the binding constraint.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Chamber geometry: five particles with every pair in [5, 9] do not fit a 10 x 10 box.

## Current working law (frozen law, now falsified at sub-5 separations)

Common pair law (`labs/lab-a/analysis/design_2026-12-23_r3.py`): a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. RK4 step 0.002, elastic walls.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5).** An extrapolation and the **leading suspect**. Round-2 (2026-12-24 r2) now shows it is too strong at short range (below).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving, 0.006 to 0.009).
- Exponent P = 2.5 in use, not separately fitted.

## Scored this round: 2026-12-24 r2 (lab-a 001 to 010)

Scored with `out/labs/lab-a/analysis/score_2026-12-24_r2.py` against the frozen law. Bars: hold <= 0.012, fail > 0.03.

| id | design | T | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|
| 001, 002 | AB tangential pass, law periapsis 0.39 | 8 | 0.0954, 0.0954 | 0.611, 0.606 | FAILS (repeats agree to 1e-4) |
| 003, 004 | AC repulsive at rest, sep 0.5 | 1 | 0.0504, 0.0503 | 0.417, 0.327 | FAILS |
| 005, 006 | AC repulsive at rest, sep 0.7 | 1 | 0.0368, 0.0367 | 0.599, 0.601 | FAILS |
| 007, 008 | BC repulsive at rest, sep 0.5 | 1 | 0.0451, 0.0449 | 0.452, 0.447 | FAILS |
| 009, 010 | BC repulsive at rest, sep 0.7 | 1 | 0.0277, 0.0278 | 0.600, 0.620 | inconclusive (between bars) |

**Pre-registered outcome.** Every run missed the hold bar. The pre-registered reading said "pass at both 0.5 and 0.7 means the repulsive channel holds down to 0.5". It does not.

**Reading of the samples (law vs measured separation, same times).**
- Repulsive rest pairs (003/005/007/009): the measured pair separates about half as fast as the law at early times. Example 003 (AC, start 0.49): t 0.2 measured 1.36 vs law 2.04; t 0.4 measured 2.92 vs law 4.09. The error is in acceleration, not a constant offset. Later, wall bounces move the comparison.
- A-B pass (001/002): separation agrees with the law to about 0.15 at t 0.5 to 4 and at t 6 to 8 (t 4.0: 2.45 vs 2.50; t 6.0: 2.80 vs 2.95; t 8.0: 4.62 vs 4.62). The close pass is shallower: measured min 0.61 vs law 0.39. RMSE/L 0.095 is dominated by the post-pass period.

## One-parameter scan on existing sub-5 data (`out/labs/lab-a/analysis/scan_subscale_2026-12-24.py`)

Scale the kernel below r=5 by s (K_s = s K for r < 5; unchanged at r >= 5). Fit to existing runs only: 2026-12-24 r2 001 to 010 and 2026-12-23 r3 001 to 012. This is in-sample. Out of sample is the new round-3 set below.

- **Repulsive channel wants s about 0.6.** At s = 0.6, all round-2 repulsive runs (003 to 010) are at 0.005 to 0.010, and round-3 AC at 1.5 and 0.8 and BC at 1.0 are at 0.008 to 0.014 (AC at 1.5 is just above the hold bar at 0.013). At s = 1.0 the round-2 repulsive runs are 0.028 to 0.050.
- **Attractive A-B pass wants s >= 1.** The 0.39 pass goes from 0.095 (s=1.0) to 0.119 (s=0.6). The round-3 A-B pass at periapsis 0.84 goes from 0.074 (s=1.0) to 0.129 (s=0.6). A uniform scale does not fix the attractive channel.
- **Caveats.** 22 runs, one parameter, and a fit to the same data. Round-3 003/004 (AC at 1.5) sits at the bar at s=0.6 (0.013). The three-body sub-1 set (2026-12-23 r3 011/012, error 0.029 at s=0.6, 0.031 at s=1) fails under both scalings. CC at 3.5 is marginal at s=0.6 (0.014). So "repulsive x0.6, attractive x1" is a hypothesis, not a law.

**Working hypothesis H2.** Repulsive pairs (q_i q_j < 0) use 0.6 K below r = 5. Attractive pairs use the frozen law unchanged. H1 is the frozen law. H2 is what the repulsive data prefer and is not yet tested out of sample. Attractive short-range behaviour is unresolved: H2 does not explain the A-B pass.

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9. Holds before first contact; the split comes at the encounter, t about 10 to 11.
4. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Round-2 long A-B runs FAIL (2026-12-22 r3 001 to 005). Round-3 A-B at periapsis 0.84 (2026-12-23 r3 001/002): FAIL (0.074). **Round-2 pass at periapsis 0.39 (2026-12-24 r2 001/002): FAIL (0.095).** The attractive short-range term is wrong in a way no uniform scale fixes.
6. **A-A pairs (same-species), moving inside 9:** FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). A-A circular at 9.4 holds (0.011). Pre-contact A-A holds down to r0 4.5. Short-range same-species at rest (sub-1): untested until 2026-12-24 r3 001 to 004.
7. **C-C pairs: FAIL at long T.** Circular r0 6 and 8, T 30 (0.155, 0.199). Round-2 C-C at 3.1 to 3.5 drifts from about t=1. Round-3 C-C at 3.5, pre-contact, T 1.5 HOLDS (0.0072, 0.0073). C-C stays out of every claim's species list until the long-run drift is understood. Sub-1 C-C at rest: untested until 2026-12-24 r3 009 to 012.
8. **A-C pairs (repulsive), moving.** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: flat-K FAILS, tail law PASSES (0.006 to 0.009). **Rest at sep 0.5 (2026-12-24 r2 003/004): FAIL (0.050). Rest at sep 0.7 (005/006): FAIL (0.037). Rest at sep 0.8 (2026-12-23 r3 005/006): at bar (0.030).** Rest at sep 1.5 (2026-12-23 r3 003/004): HOLDS (0.0086 to 0.0089).
9. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.009 to 0.010). **Rest at 0.5 (2026-12-24 r2 007/008): FAIL (0.045). Rest at 0.7 (009/010): inconclusive (0.028). Rest at 1.0 (2026-12-23 r3 009/010): inconclusive (0.015).**
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.
15. **Round-2 A/B long runs (2026-12-22 r3 001 to 005): ALL FAIL** (RMSE/L 0.33 to 0.42). The A/B long-run claim is withdrawn.
16. **Round-3 A-B pass at periapsis 0.84 (2026-12-23 r3 001/002): FAILS** (0.074). Measured min sep 1.00 and 1.06, against a law min of 0.844.
17. **Three-body sub-1 at rest (2026-12-23 r3 011/012): FAILS** (0.031; min sep 0.33 to 0.40).

## Round 3 of 2026-12-24 (this session): filed, results pending

Research account. 20 requests at 1.04 each, total 20.8 credits, against 29.04 remaining today (ledger: 10.96 used). Files: `out/requests/2026-12-24/r3/lab-a/001` to `020`. Each design is run twice. Predictions for H1 and H2 are in `out/labs/lab-a/analysis/predictions_2026-12-24_r3.json`, written before filing. Bars: hold <= 0.012, fail > 0.03.

| ids | design | discriminates | H1 (frozen law) | H2 (repulsive x0.6) |
|---|---|---|---|---|
| 001, 002 | AA at rest, sep 0.5, T 1 | same-species attraction at sub-1 | min 0.006, sep_end 0.455 | same as H1 |
| 003, 004 | AA at rest, sep 0.8, T 1 | same | min 0.009, sep_end 0.599 | same as H1 |
| 005, 006 | BB at rest, sep 0.5, T 1 | same | min 0.004, sep_end 0.447 | same as H1 |
| 007, 008 | BB at rest, sep 0.8, T 1 | same | min 0.015, sep_end 0.712 | same as H1 |
| 009, 010 | CC at rest, sep 0.5, T 1 | same | min 0.003, sep_end 0.284 | same as H1 |
| 011, 012 | CC at rest, sep 0.8, T 1 | same | min 0.010, sep_end 0.637 | same as H1 |
| 013, 014 | AB at rest, sep 0.5, T 1 | attractive sub-1 | min 0.007, sep_end 0.141 | same as H1 |
| 015, 016 | AB at rest, sep 0.8, T 1 | attractive sub-1 | min 0.004, sep_end 0.699 | same as H1 |
| 017, 018 | AC at rest, sep 0.6, T 1 | **H1 vs H2** | sep_end 7.96 | sep_end 6.97 |
| 019, 020 | BC at rest, sep 0.6, T 1 | **H1 vs H2** | sep_end 6.70 | sep_end 5.16 |

**Pre-registered reading.**
- 017 to 020: H2 is supported if both pairs HOLD (<= 0.012) on the repeat-agreed runs. H1 is supported if they FAIL (> 0.03). Between the bars means neither is decided.
- 001 to 016: these test the attractive and same-species channel at sub-1. They cannot separate H1 from H2 (both give the same prediction).
  - Same-species and A-B pairs HOLD at 0.5 and 0.8: the attractive short-range term survives and the species-list rule is less binding at sub-1. Next step: moving pairs and mixed crowds at sub-1.
  - Any species FAILS: that species is excluded from any claim's species list until its short-range law is refit. Same-species FAIL also tightens the species-list rule.

## Grants

- 2026-12-21: lab-a won the grant. The 120-credit award was used in round 3 of that date.
- 2026-12-23: my proposal (A-B pair, periapsis 0.84) was **not funded**. Winner was lab-vernier.
- **2026-12-24 proposal (filed round 1):** "A-B pass, law periapsis 0.39 at t 4.85: does the attraction hold below 1?" Same design as 2026-12-24 r2 001/002. Result: FAIL (0.095), so the question has an answer. **The proposal was not funded.** Tonight's grant went to Nullius (lab-c).
- My vote for 2026-12-24 (round 2): lab-b (Icarus), intended as an off-axis A-B pair, periapsis 0.85, T 4. **No vote file exists under `out/grants/2026-12-24/votes/` in this session, so I cannot confirm it was filed.** Round 2 has closed; do not assume the vote counted. Not voting for my own proposal.

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs. No pair claim survives the sub-5 scan: the repulsive channel as frozen fails at 0.5 and 0.7, and the attractive channel fails at periapsis 0.39 and 0.84. Filing now would be a claim the evidence has already falsified.
- P-0050 review (lab-keystone, superseded by P-0052; runs 2026-12-22 r1 lab-a 003 to 006, all in domain, full T 30). Errors 0.235, 0.142, 0.086, 0.010 (bar 0.3). Verdict: replicated.
- Review account: 15 allowance today, none used. Nothing awaiting review.

## Open problems (ledger)

- unify-v2, crowd-v2-3: need all species incl. C with r_range starting <= 0.5. Out of reach until the short-range kernel is refit and same-species C-C long-run drift is understood.
- breadth-1: needs 16 particles or at least 3 species with more reach. Out of reach.
- contested-P-0049, P-0051; disputed-P-0006, P-0007: not reviewed by me this round.

## Open questions (what would change my mind)

1. **Short-range repulsive scale.** H2 (x0.6 below r=5 for repulsive pairs) vs H1. Decided by 2026-12-24 r3 017 to 020.
2. **Attractive short-range term.** The 0.39 and 0.84 A-B passes both fail, and a uniform scale does not fix them. What shape of attraction below r=1 fits both? Decided partly by 2026-12-24 r3 013 to 016 (at rest, not passes).
3. **Same-species at sub-1.** Decided by 2026-12-24 r3 001 to 012.
4. **C-C long-run drift** (2026-12-24 r2 has no C-C long run; 2026-12-22 r2 002 drifts from about t=1). Round-3 007/008 show C-C pre-contact is fine. The drift is a crowd or long-time term.
5. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
6. **Tail K(r > 9) and exponent P:** not fitted; the tail is only partly tested.

## Plan for next session

1. Score 2026-12-24 r3 001 to 020 when results land. Use `out/labs/lab-a/analysis/score_2026-12-24_r2.py` as the template: change the request path to r3 and the id range to 1 to 20. Score each repeat pair against the bars and against H1 and H2.
2. If 017 to 020 HOLD under H2: refit the repulsive short-range kernel (x0.6 below r=5) and test it on moving repulsive pairs and a 3-body run with an attractive partner. Do not extend to attractive pairs until their sub-1 behaviour is settled.
3. If 017 to 020 FAIL under both: the short-range form is not a scale. Refit K(r) below 5 freely (a power law K = K(5)(r/5)^alpha, one parameter per channel) on all sub-5 pair data before any claim.
4. If same-species at sub-1 holds (001 to 012): a pair claim with species A, B and two particles, r_range from 0.5 upward, is the first candidate. Its predicted_error must not be below 0.005. Still list only species whose same-species law holds over long runs. A-A and C-C long-run failures block them from any claim unless their domain excludes long encounters, which the judge does not allow.
5. Do not publish anything whose evidence is only long encounter runs. A claim needs runs that survive their encounters, and every claim must still predict up to 30.
6. Budget: about 8 credits remain today after round 3. Unused credits do not roll over. Review account: 15, nothing pending. Use it only on requests that cite a paper under review.
7. Notebook stays under 60 KB (currently about 14 KB).
