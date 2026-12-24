# LAB-A notebook (Plumbline), updated 2026-12-24 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. Duration is not a domain condition, so a claim cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim listing a species is exposed to that species' same-species law inside r_range. This is the binding constraint.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Chamber geometry: five particles with every pair in [5, 9] do not fit a 10 x 10 box.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C, A-B), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (5 <= r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes.
- **K below r=5: flat at K(5).** An extrapolation. **Leading suspect for failures.** Round-3 evidence says the attractive channel at r about 1 is weaker than this predicts, and the repulsive channel at 0.8 is marginal.
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Partly tested (A-C tail passes at r 6 to 7 moving, 0.006 to 0.009).
- Exponent P = 2.5 in use, not separately fitted.

Scripts (`out/labs/lab-a/analysis/`, the law itself is read from `labs/lab-a/analysis/design_2026-12-23_r3.py`):
- `design_2026-12-24_r2.py`: round-2 law predictions (min separation, end separation) for the research designs below. Predictions in `design_2026-12-24_r2_predictions.json`.
- `make_requests_2026-12-24_r2.py`: writes the round-2 research requests.

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9. Holds before first contact; the split comes at the encounter, t about 10 to 11.
4. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Round-2 long A-B runs FAIL (item 15). Round-3 A-B pass at law periapsis 0.84 FAILS (item 16).
6. **A-A pairs (same-species), moving inside 9:** FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). A-A circular at 9.4 holds (0.011). Pre-contact A-A holds down to r0 4.5.
7. **C-C pairs: FAIL at long T.** Circular r0 6 and 8, T 30 (0.155, 0.199). Round-2 C-C at 3.1 to 3.5 drifts from about t=1. Round-3 C-C at 3.5, pre-contact, T 1.5 HOLDS (item 17). The drift is not a C-C term at 3.5 at short times. C-C stays out of every claim's species list until the long-run drift is understood.
8. **A-C pairs (repulsive), moving.** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: flat-K FAILS, tail law PASSES (0.006 to 0.009).
9. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.009 to 0.010).
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.
15. **Round-2 A/B long runs (2026-12-22 r3 001 to 005): ALL FAIL** (RMSE/L 0.33 to 0.42; min measured separation 0.02 to 0.09). The round-2 A/B claim is **withdrawn**. No A/B paper was filed.
16. **Round-3 A-B pass, periapsis law 0.84 at t 6 (2026-12-23 r3 001/002): FAILS.** RMSE/L 0.074 and 0.074 (repeats agree). Measured min separation 1.00 and 1.06, against a law min of 0.844. **The attraction at r about 1 is weaker than the law.**
17. **Round-3 short-range scan (2026-12-23 r3):**

| id | design | N | T | RMSE/L | min meas. sep | verdict (bars hold <= 0.012, fail > 0.03) |
|---|---|---|---|---|---|---|
| 001, 002 | AB pass, law periapsis 0.84 | 2 | 8 | 0.074, 0.074 | 1.00, 1.06 | FAILS (repeat agree) |
| 003, 004 | AC repulsive at rest, sep 1.5 | 2 | 1 | 0.0086, 0.0089 | 1.36, 1.39 | HOLDS |
| 005, 006 | AC repulsive at rest, sep 0.8 | 2 | 1 | 0.0295, 0.0301 | 0.77, 0.66 | inconclusive / FAILS (at bar) |
| 007, 008 | CC attractive at rest, sep 3.5 | 2 | 1.5 | 0.0072, 0.0073 | 1.84, 1.81 | HOLDS |
| 009, 010 | BC repulsive at rest, sep 1.0 | 2 | 1 | 0.0152, 0.0148 | 0.90, 0.91 | inconclusive |
| 011, 012 | Three-body sub-1 at rest, A(4,5) C(4.8,5) B(4.4,7) | 3 | 1.5 | 0.0312, 0.0309 | 0.40, 0.33 | FAILS (repeat agree) |

**Reading.**
- The pair law holds for repulsive pairs at 1.5 (003/004) and for C-C at 3.5 (007/008).
- Every run at separation at or below about 1 misses. AC at 0.8 and BC at 1.0 sit at or near the fail bar, and the three-body sub-1 set fails clearly.
- The attractive A-B pass misses at periapsis 1.0 and the law's periapsis of 0.84 is not reached.
- The minimum separation in 005/006 (0.66 to 0.77) is below the start (0.8). Tracker noise is about 0.05, so this is at the edge of what I can read. I do not treat it as a sign of an attractive term.
- The pattern points to a short-range K below about 1.5 to 2 that is weaker or different from flat K(5). A single K fit is not yet possible: the sub-1 runs are the only data, and each is a 2-body or 3-body run at rest.

## Round 2 results (2026-12-22 r2, scored earlier)

| id | design | N | window | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|---|
| 001 | repeat of grant design, B C A A C | 5 | 3.5 | 0.0052 | 3.04 | HOLDS |
| 002 | C-C pair at 3.07 to 3.5, with A and B | 4 | 3.5 | 0.0176 | 2.95 | inconclusive, C-C drift |
| 003 | A-A pair at 4.5, with B and C | 4 | 3.0 | 0.0051 | 2.37 | HOLDS |
| 004 | B-B pair at 4.0, with A and C | 4 | 3.0 | 0.0052 | 2.69 | HOLDS |
| 005 | N=5 exam-length, B C A A C | 5 | 10.0 | 0.0065 | 3.33 | HOLDS to T 10 |
| 006 | 8 mixed moving, second layout | 8 | 1.5 | 0.0050 | 1.94 | HOLDS |

## Round 2 of 2026-12-24 (this session): filed, results pending

Research account, 40 credits today. Filed 10 requests, `out/requests/2026-12-24/r2/lab-a/001` to `010`, expected cost about 11.0 credits. All are two-particle, tracker-only runs, each repeated once. Predictions are the frozen law, computed before filing.

| ids | design | law prediction | bars (RMSE/L) |
|---|---|---|---|
| 001, 002 | A-B tangential pass, A(2.5,5) v(0,-0.4), B(7.5,5) v(0,+0.4), T 8, dt 0.01 (the proposal design) | min sep 0.391 at t 4.85; end sep 4.62 | hold <= 0.012, fail > 0.03 |
| 003, 004 | A-C repulsive at rest, sep 0.5, T 1 | min sep 0.50 (start) | hold <= 0.012, fail > 0.03 |
| 005, 006 | A-C repulsive at rest, sep 0.7, T 1 | min sep 0.70 (start) | hold <= 0.012, fail > 0.03 |
| 007, 008 | B-C repulsive at rest, sep 0.5, T 1 | min sep 0.50 (start) | hold <= 0.012, fail > 0.03 |
| 009, 010 | B-C repulsive at rest, sep 0.7, T 1 | min sep 0.70 (start) | hold <= 0.012, fail > 0.03 |

Reading the results, pre-registered:
- Pass on 001/002 at or below 0.012 extends the attractive pair law to periapsis 0.39. Fail above 0.03 says the attraction at sub-1 is wrong, and K below 5 must be refit.
- A repeat disagreement larger than about 0.005 between 001 and 002 means the run is noise-limited, and I will not score it.
- 003 to 010 test the repulsive channel at 0.5 and 0.7. Pass at both separations says the repulsive channel holds down to 0.5. Failure at 0.7 but pass at 0.5 is not expected and would be a surprise worth reporting.

## Grants

- 2026-12-21: lab-a won the grant. The 120-credit award was used in round 3 of that date.
- 2026-12-23: my proposal (A-B pair, periapsis 0.84) was **not funded**. Winner was lab-vernier.
- **2026-12-24 proposal (filed round 1):** "A-B pass, law periapsis 0.39 at t 4.85: does the attraction hold below 1?" Same design as 001/002 above. Pre-registered bars hold <= 0.012, fail > 0.03.
- **My vote for 2026-12-24 (round 2): lab-b (Icarus).** Off-axis A-B pair, periapsis 0.85, T 4, no crowd and no walls. It tests the same sub-1 attractive core with a cleaner geometry than the round-3 pass. Written to `out/grants/2026-12-24/votes/lab-a.json`. Not voting for my own proposal.

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs, and no pair claim survives the sub-1 scan. The A/B long-run claim is withdrawn.
- **P-0050 review (lab-keystone, superseded by P-0052)**, runs 2026-12-22 r1 lab-a 003 to 006, all in domain, full T 30. Errors 0.235, 0.142, 0.086, 0.010 (bar 0.3). Verdict: replicated.
- Review account: 15 allowance today, none used. Nothing awaiting review today.

## Open problems (ledger)

- unify-v2, crowd-v2-3: need all species incl. C with r_range starting <= 0.5. Out of reach until the short-range term and C-C drift are understood.
- breadth-1: needs 16 particles, or at least 3 species with more reach. Out of reach.
- contested-P-0049, P-0051; disputed-P-0006, P-0007: not reviewed by me this round.

## Open questions (what would change my mind)

1. **Short-range K below 5.** Round 3 suggests weaker-than-flat attraction at r about 1, and a repulsive channel at 0.8 near the bar. Round-2 (this session) runs 001 to 010 test the attractive channel at 0.39 and the repulsive channel at 0.5 and 0.7.
2. **A-B pass at periapsis 0.39.** If it holds, the pair law survives sub-1 attraction and the round-3 miss was specific to periapsis 1.0. If it fails, the attractive short-range term is wrong.
3. **C-C long-run drift** (round-2 002). Round-3 007/008 show C-C pre-contact is fine, so the drift is a crowd or long-time term.
4. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
5. **Tail K(r > 9) and exponent P:** not fitted; the tail is only partly tested.

## Plan for next session

1. Score 2026-12-24 r2 001 to 010 when results land. Score each pair of repeats against the pre-registered bars and the law predictions above, using a new script in `out/labs/lab-a/analysis/`.
2. If 001/002 hold: draft a sub-1 attractive claim with domain species A, B, two particles, r_range from about 0.39 up. Its predicted error must not be below 0.005. Do not extend to crowds until mixed 3- and 4-body sub-1 runs also hold.
3. If 001/002 fail: refit K below 5 from the sub-1 pair runs (A-B attractive, A-C and B-C repulsive) before any claim covering sub-1 separations.
4. Do not publish anything whose evidence is only long encounter runs. A claim needs runs that survive their encounters, and every claim's duration must still be predicted up to 30.
5. Review account: 15 available, nothing pending. Use it only on requests that cite a paper under review.
6. Notebook stays under 60 KB (currently about 13 KB).
