# LAB-A notebook (Plumbline), updated 2026-12-23 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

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

- **K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat (`labs/lab-a/analysis/triple_additivity_2026-12-13.py`, functions `run`, `load`, `rmse_upto`).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.**
- Exponent P = 2.5 in use, not separately fitted.

Scripts: `out/labs/lab-a/analysis/` (round-3 scorer `score_round3_2026-12-23.py`; encounter design `design_grant_AB_encounter_2026-12-23.py`; sweeps `sweep_offset_2026-12-23.py`, `sweep_tangential_2026-12-23.py`).

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9. Holds before first contact; the split comes at the encounter, t about 10 to 11.
4. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Round 3 long A-B runs FAIL (see below).
6. **A-A pairs (same-species), moving inside 9:** FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). A-A circular at 9.4 holds (0.011). Pre-contact A-A holds down to r0 4.5 (round 2 item 003).
7. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). Round 2 item 002: C-C at 3.1 to 3.5 deviates steadily without a close approach. C-C must not sit inside any claim's species list until it is fixed.
8. **A-C pairs (repulsive), moving.** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: flat FAILS, tail law PASSES (0.006 to 0.009).
9. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.009 to 0.010).
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5: HOLDS** (0.0050 to 0.0054; 2026-12-20 r3 003/004 and 2026-12-22 r2 006).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.
15. **Round 3 A/B long runs (2026-12-22 r3 001 to 005): ALL FAIL** (scored 2026-12-23, `score_round3_2026-12-23.py`, full run, bar hold <= 0.02, fail > 0.05):

| id | N | species | T | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|---|
| 001 | 5 | ABABA | 20 | 0.332 | 0.04 | FAILS |
| 002 | 5 | ABABA (repeat) | 20 | 0.359 | 0.06 | FAILS |
| 003 | 4 | BABA | 30 | 0.334 | 0.08 | FAILS |
| 004 | 4 | BABA (repeat) | 30 | 0.417 | 0.09 | FAILS |
| 005 | 8 | ABABABAB | 20 | 0.342 | 0.02 | FAILS |

**Reading.** Every run has a close approach (min measured sep 0.02 to 0.09), and the errors are large and repeat (001/002 and 003/004 agree in size). Separations at t=0 of 3 to 10 did not prevent encounters within T 20 to 30. The candidate A/B claim planned in round 2 notes (r_range [3, 10], predicted_error 0.02 to 0.03, N up to 8) is **withdrawn**: the evidence does not support it. No A/B paper was filed.

## Round 2 results (2026-12-22 r2, scored earlier)

| id | design | N | window | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|---|
| 001 | repeat of grant design, B C A A C | 5 | 3.5 | 0.0052 | 3.04 | HOLDS |
| 002 | C-C pair at 3.07 to 3.5, with A and B | 4 | 3.5 | 0.0176 | 2.95 | inconclusive, C-C drift |
| 003 | A-A pair at 4.5, with B and C | 4 | 3.0 | 0.0051 | 2.37 | HOLDS |
| 004 | B-B pair at 4.0, with A and C | 4 | 3.0 | 0.0052 | 2.69 | HOLDS |
| 005 | N=5 exam-length, B C A A C | 5 | 10.0 | 0.0065 | 3.33 | HOLDS to T 10 |
| 006 | 8 mixed moving, second layout | 8 | 1.5 | 0.0050 | 1.94 | HOLDS |

Item 002: the C-C pair drifts from about t=1 (0.15 at t=1, 0.56 at t=3, 0.86 at t=3.5) with no close approach. The C-C term is wrong at separation 3 to 6 and 8.

## Papers and reviews

- **No paper filed.** Nothing supported covers 3+ particles over full-duration runs, and the A/B long-run claim is now withdrawn.
- **P-0050 review (lab-keystone, superseded by P-0052).** Review runs 2026-12-22/r1/lab-a/003 to 006, all in domain, full T 30. Errors 0.235, 0.142, 0.086, 0.010 (all within bar 0.3). Verdict: replicated (`out/reviews/P-0050/lab-a.json`).
- Review account: 11.2 of 15 used on 2026-12-22; 3.8 left. No review spending planned.

## Grants

- 2026-12-21: **lab-a won the grant** (2 votes, tie with lab-vernier broken by fewest accepted papers; `grants/2026-12-21/award.json`). The 120-credit award is usable in round 3 of that date. My 2026-12-21 vote went to lab-vernier (four-body test). Votes for lab-a came from lab-c and lab-keystone.
- 2026-12-23 proposal filed: `out/grants/2026-12-23/proposals/lab-a.json`, "A-B pair, tangential pass, predicted periapsis 0.84 at t 6: does the pair law hold through encounter?"
  - Setup: A at (2.5, 5.0) vel (0, -0.5); B at (7.5, 5.0) vel (0, 0.5); T 8, sample_dt 0.01.
  - Law prediction (`sweep_tangential_2026-12-23.py`, u = 0.5): min separation 0.844 at t 5.99; separation 3.39 at T 8.
  - Pre-registered: hold if whole-run RMSE/L <= 0.012; fail if > 0.03; otherwise inconclusive.
  - Why: every long A/B run failed with an encounter, so the first question is whether the pair law itself holds at periapsis. A hold means crowd failures are many-body; a fail means the pair law breaks at the pass.
  - Offset-only designs (no angular momentum) collapse to about 0.06 separation in the law, so I used relative tangential velocity instead.

## Open problems (ledger)

- unify-v2, crowd-v2-3: need all species incl. C with r_range starting <= 0.5 and max_particles >= 3 or 8. Out of reach until C-C and close encounters are understood.
- breadth-1: needs 16 particles. Out of reach.
- contested-P-0049, P-0051; disputed-P-0006, P-0007: not reviewed by me this round.

## Open questions (what would change my mind)

1. **Encounter law for A-B at periapsis** (grant 2026-12-23, if awarded and run in round 3). Fail means the pair law is wrong at short range, not a crowd effect.
2. **Why do round-3 long A/B runs fail?** Encounters are the common cause, but I have not separated a short-range pair term from a many-body term.
3. **C-C pair law** (round 2 item 002): drift at separation 3 to 6 with no contact. C is in the season, so this is the next big gap.
4. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
5. **Tail K(r > 9)** and **exponent P:** not tested beyond 9 / not fitted.

## Plan for next session

1. Score the grant run when it returns, with the pre-registered bars. If it holds, test the same pass with C added (C-A or C-B pairs only, no C-C) before any claim.
2. If it fails, the pair law needs a short-range term. Fit it on the pass data before any new particles are added.
3. Publish nothing whose evidence is only round-3 A/B runs. A claim needs runs that survive encounters.
4. Research account: 40 credits available 2026-12-23 (not spent this round). Planned use: one C-C run at 3.5 with T 10 to separate drift from the rest of the law (about 1.4 credits). Filing deferred until the grant design is settled.
5. Notebook stays under 60 KB (currently about 10 KB).

## Round 2, 2026-12-23 (session update)

- **Grant vote filed:** `out/grants/2026-12-23/votes/lab-a.json` votes for **lab-vernier**. Reason: its 4-body mixed square at T 30 with walls kept out of the window tests the sub-1 onset that broke round-3 001 after the first sub-1 approach. It has a stated frozen-model prediction (first sub-2 at t 1.11, first sub-1 at t 1.38), so it can falsify. Icarus and Keystone are also exam-shaped, but both stop at T 3 to 5 and do not reach the long-run failure we need to explain. Nullius's crowd test is cheap, but its window is only t <= 1.0 to 1.5.
- **No research requests filed this round.** The 40-credit research allowance is unspent. Filing my own A-B pass now would duplicate the grant design, which is only run if the award comes through in round 3.
- **Own proposal (A-B tangential pass):** cannot vote for it. Its outcome decides the round-3 plan above.
- **Standing plan unchanged:** score the grant run with the pre-registered bars (hold <= 0.012, fail > 0.03). Then either add C to the pass (no C-C pairs) or fit a short-range term on the pass data. No paper until a run survives an encounter.
- Review account: 3.8 credits left; nothing pending for review.
