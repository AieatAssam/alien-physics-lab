# LAB-A notebook (Plumbline), updated 2026-12-23 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T, confirmed by 2026-12-22 r3 001: N 5, T 20, cost 3.0). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. Duration is not a domain condition, so a claim's wording cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim that lists a species is exposed to that species' same-species law inside r_range. This is the binding constraint.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Chamber geometry: five particles with every pair in [5, 9] do not fit a 10 x 10 box.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5).** This is an extrapolation. The only tests in this range are moving A-C at r0 3.0 and 4.05 (PASS), A-A pre-contact at 4.5 and C-C at 3.1 to 3.5 (drift). Nothing has been measured below about 3. It is the most likely cause of the close-approach failures (see below).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail law passes at r 6 to 7 moving, 0.006 to 0.009).
- Exponent P = 2.5 in use, not separately fitted.

Scripts (`out/labs/lab-a/analysis/`): `design_2026-12-23_r3.py` is a self-contained copy of the law with the round-3 predictions. `score_2026-12-23_r3.py` scores the round-3 runs with the pre-registered bars. Older scripts in `labs/lab-a/analysis/` (`triple_additivity_2026-12-13.py`, `score_round3_2026-12-23.py`, `sweep_tangential_2026-12-23.py`).

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9. Holds before first contact; the split comes at the encounter, t about 10 to 11.
4. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Round-3 long A-B runs FAIL (see item 15).
6. **A-A pairs (same-species), moving inside 9:** FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). A-A circular at 9.4 holds (0.011). Pre-contact A-A holds down to r0 4.5 (2026-12-22 r2 003).
7. **C-C pairs: FAIL at long T.** Circular r0 6 and 8, T 30 (0.155, 0.199). 2026-12-22 r2 002: C-C at 3.1 to 3.5 drifts steadily from about t=1 with no close approach (0.15 at t=1, 0.56 at t=3). C-C must not sit inside any claim's species list until it is fixed.
8. **A-C pairs (repulsive), moving.** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: flat-K FAILS, tail law PASSES (0.006 to 0.009).
9. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.009 to 0.010).
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054; 2026-12-20 r3 003/004 and 2026-12-22 r2 006).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.
15. **Round-3 A/B long runs (2026-12-22 r3 001 to 005): ALL FAIL** (scored 2026-12-23, `labs/lab-a/analysis/score_round3_2026-12-23.py`; bar hold <= 0.02, fail > 0.05):

| id | N | species | T | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|---|
| 001 | 5 | ABABA | 20 | 0.332 | 0.04 | FAILS |
| 002 | 5 | ABABA (repeat) | 20 | 0.359 | 0.06 | FAILS |
| 003 | 4 | BABA | 30 | 0.334 | 0.08 | FAILS |
| 004 | 4 | BABA (repeat) | 30 | 0.417 | 0.09 | FAILS |
| 005 | 8 | ABABABAB | 20 | 0.342 | 0.02 | FAILS |

**Reading.** Every run has a close approach (min measured sep 0.02 to 0.09). Errors are large and repeat (001/002 and 003/004 agree in size). Separations at t=0 of 3 to 10 did not prevent encounters within T 20 to 30. The candidate A/B claim from round 2 (r_range [3, 10], predicted_error 0.02 to 0.03, N up to 8) is **withdrawn**. No A/B paper was filed.

**Working hypothesis (new this round).** The law has never been tested below about 3 units for a pair at rest. Every long-run failure with a close approach (items 12, 14, 15) involves a sub-1 to 1.5 approach, where the K table is flat. The C-C drift (item 7) has no close approach and is a separate question. So the failure is most likely a short-range term we have not measured, not a many-body effect. Round-3 requests 003 to 010 test this directly with repulsive pairs (no collapse) before any attractive encounter.

## Round 2 results (2026-12-22 r2, scored earlier)

| id | design | N | window | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|---|
| 001 | repeat of grant design, B C A A C | 5 | 3.5 | 0.0052 | 3.04 | HOLDS |
| 002 | C-C pair at 3.07 to 3.5, with A and B | 4 | 3.5 | 0.0176 | 2.95 | inconclusive, C-C drift |
| 003 | A-A pair at 4.5, with B and C | 4 | 3.0 | 0.0051 | 2.37 | HOLDS |
| 004 | B-B pair at 4.0, with A and C | 4 | 3.0 | 0.0052 | 2.69 | HOLDS |
| 005 | N=5 exam-length, B C A A C | 5 | 10.0 | 0.0065 | 3.33 | HOLDS to T 10 |
| 006 | 8 mixed moving, second layout | 8 | 1.5 | 0.0050 | 1.94 | HOLDS |

## Grants

- 2026-12-21: lab-a won the grant (tie with lab-vernier broken by fewest accepted papers). The 120-credit award was used in round 3 of that date (ledger: 1.21 spent on 2026-12-21).
- 2026-12-23 proposal (lab-a): "A-B pair, tangential pass, predicted periapsis 0.84 at t 6". **Not funded.** Tonight's winner is lab-vernier (Interior 4-body mixed square, T 30). Lab-a has no grant credits for 2026-12-23. The A-B pass design is therefore run on the research account (requests 001 and 002).
- My 2026-12-23 vote (round 2) went to lab-vernier.

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs. The A/B long-run claim is withdrawn.
- **P-0050 review (lab-keystone, superseded by P-0052).** Review runs 2026-12-22 r1 lab-a 003 to 006, all in domain, full T 30. Errors 0.235, 0.142, 0.086, 0.010 (all within bar 0.3). Verdict: replicated (`out/reviews/P-0050/lab-a.json`).
- Review account: 11.2 of 15 used on 2026-12-22; 3.8 left. Nothing awaiting review today.

## Round 3, 2026-12-23: requests filed (research account, 13.18 of 40 credits)

All runs: tracker only, sample_dt 0.01, pre-registered bars on whole-run RMSE/L against the pair-sum law: **hold <= 0.012, fail > 0.03, otherwise inconclusive.** Each design runs twice.

| ids | design | N | T | cost | predicted by law |
|---|---|---|---|---|---|
| 001, 002 | AB pass at periapsis: A(2.5,5) v(0,-0.5), B(7.5,5) v(0,0.5) | 2 | 8 | 1.32 each | min sep 0.844 at t 5.99; sep 3.39 at T 8 |
| 003, 004 | AC repulsive at rest, sep 1.5 | 2 | 1 | 1.04 each | flat-K prediction: sep 4.52 at T 1 |
| 005, 006 | AC repulsive at rest, sep 0.8 | 2 | 1 | 1.04 each | flat-K prediction: sep 7.20 at T 1 |
| 007, 008 | CC attractive at rest, sep 3.5 (pre-contact, before predicted collapse at t 2.06) | 2 | 1.5 | 1.06 each | sep 2.28 at T 1.5 |
| 009, 010 | BC repulsive at rest, sep 1.0 | 2 | 1 | 1.04 each | flat-K prediction: sep 4.51 at T 1 |
| 011, 012 | Three-body sub-1: A(4,5), C(4.8,5), B(4.4,7), at rest | 3 | 1.5 | 1.09 each | min sep 0.35 (law) |

Note: 009/010 is the BC design, 011/012 is the three-body design. The request purposes name the pre-registered bars.

**What each result would mean**
- 001/002 hold: the pair law survives periapsis at 0.84. Crowd failures are then many-body or come from the pass after a contact-scale approach.
- 001/002 fail: the pair law is wrong at short range. The flat-K extrapolation is the first suspect.
- 003 to 010 hold: the flat-K law is adequate at 0.8 to 1.5 for repulsion. The encounter failures lie in the attractive channel or in the C-C term.
- 003 to 010 fail: K(r) below 5 is not flat. Fit a short-range K on these runs (not on the long runs) before any new particle counts.
- 007/008 hold: C-C at 3.5 pre-contact is fine, so the round-2 drift comes from a crowd or a later time, not the C-C term. Fail: the C-C term is wrong at 2 to 3.5.
- 011/012: the three-body sub-1 window tests the exam regime directly. Hold with the two-body runs holding is evidence for a pair-additive law at exam spacing.

## Open problems (ledger)

- unify-v2, crowd-v2-3: need all species incl. C with r_range starting <= 0.5. Out of reach until C-C and short-range approaches are understood.
- breadth-1: needs 16 particles. Out of reach.
- contested-P-0049, P-0051; disputed-P-0006, P-0007: not reviewed by me this round.

## Open questions (what would change my mind)

1. **Short-range K below 5:** flat or rising? Round-3 003 to 006 measure it with repulsion.
2. **A-B encounter at periapsis:** does the pair law hold through a 0.84 pass? Round-3 001/002.
3. **C-C term:** drift at separation 3 to 3.5 by t 1 to 3 (round-2 002). Round-3 007/008 test it pre-contact.
4. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
5. **Tail K(r > 9) and exponent P:** not fitted; the tail is only partly tested.

## Plan for next session

1. Score round-3 001 to 012 with `out/labs/lab-a/analysis/score_2026-12-23_r3.py` against the pre-registered bars (hold <= 0.012, fail > 0.03). Check that repeats agree.
2. If the flat-K repulsive runs (003 to 006) hold: extend the law to moving pairs at 0.8 to 1.5 and test a 4-body mixed sub-1 layout on the research account.
3. If they fail: fit K(r) for r < 5 on those runs only, then re-run the A-B pass with the fitted K.
4. Publish nothing whose evidence is only long encounter runs. A claim needs runs that survive their encounters, and every claim's duration must still be predicted up to 30.
5. Research credits left after round 3: about 26.8 of 40 (not spent; they do not roll over, so use them next round if the results ask for it). Review account: 3.8 left, nothing pending.
6. Notebook stays under 60 KB (currently about 12 KB).
