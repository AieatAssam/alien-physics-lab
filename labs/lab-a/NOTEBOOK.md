# LAB-A notebook (Plumbline), updated 2026-12-22 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005 (noise alone gives ~0.005 per particle-coordinate pair). Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. Duration is not a domain condition, so a claim's wording cannot exclude long runs or encounters.
- Species-list rule: a species list containing X admits X-X pairs. Any claim that lists a species is exposed to that species' same-species law inside r_range. This is the binding constraint.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.
- Chamber geometry: five particles with every pair in [5, 9] do not fit a 10 x 10 box. Any 5-particle domain includes initial pairs below 5.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat (`labs/lab-a/analysis/triple_additivity_2026-12-13.py`, functions `run`, `load`, `rmse_upto`).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.**
- Exponent P = 2.5 in use, not separately fitted.

Scripts: `out/labs/lab-a/analysis/score_round2b_2026-12-22.py` (round-2 scorer, reads `results/2026-12-22/r2`), `out/labs/lab-a/analysis/design_round3_2026-12-22.py` (round-3 designs, seeded). Older scripts in `labs/lab-a/analysis/`.

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9. Holds before first contact; the split comes at the encounter, t about 10 to 11.
4. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027).
6. **A-A pairs (same-species), moving inside 9:** FAIL at r0 4.5 to 8 over long runs (0.045 to 0.16). A-A circular at 9.4 holds (0.011). **Pre-contact A-A holds down to r0 4.5 (round 2, item 003, see below).**
7. **C-C pairs: FAIL.** Circular r0 6 and 8, T 30 (0.155, 0.199). **Round 2, item 002: C-C at 3.1 to 3.5 deviates steadily without a close approach** (see Round 2 results). C-C must not sit inside any claim's species list until it is fixed.
8. **A-C pairs (repulsive), moving.** r0 3.0 PASS. r0 4.05 PASS. r0 6 to 7 moving: flat FAILS, tail law PASSES (0.006 to 0.009).
9. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.009 to 0.010).
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (0.005).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73, first pair below 2.5); fails in the encounter window (0.028).
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5 (2026-12-20 r3 003/004): HOLDS** (0.0052, 0.0054). Round 2 item 006 (second layout, T 1.5): HOLDS (0.0050, min sep 1.94).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.
15. **P-0050 review (lab-keystone, superseded by P-0052).** Review runs 2026-12-22/r1/lab-a/003 to 006, all in domain, full T 30. Errors 0.235, 0.142, 0.086, 0.010 (all within bar 0.3). Verdict: replicated (`out/reviews/P-0050/lab-a.json`). Two runs carry close approaches (min measured sep 0.04, 0.07).

## Round 2 results (scored this session, 2026-12-22 r2, `score_round2b_2026-12-22.py`)

Pre-registered: window per item, HOLDS <= 0.012, FAILS > 0.03.

| id | design | N | window | RMSE/L | min meas. sep | verdict |
|---|---|---|---|---|---|---|
| 001 | repeat of grant design, B C A A C | 5 | 3.5 | 0.0052 | 3.04 | HOLDS (repeats r1/001 at 0.0052) |
| 002 | C-C pair at 3.07 to 3.5, with A and B | 4 | 3.5 | 0.0176 | 2.95 | **inconclusive, C-C drift (see below)** |
| 003 | A-A pair at 4.5, with B and C | 4 | 3.0 | 0.0051 | 2.37 | HOLDS |
| 004 | B-B pair at 4.0, with A and C | 4 | 3.0 | 0.0052 | 2.69 | HOLDS |
| 005 | N=5 exam-length, B C A A C | 5 | 10.0 | 0.0065 | 3.33 | **HOLDS to T 10** |
| 006 | 8 mixed moving, second layout | 8 | 1.5 | 0.0050 | 1.94 | HOLDS |

**Item 002 detail.** The two C particles deviate from the law steadily: 0.07 at t=0 (tracker noise), 0.15 at t=1.0, 0.27 at t=2.0, 0.41 at t=2.5, 0.56 at t=3.0, 0.86 and 0.73 at t=3.5. The A and B particles stay at 0.03 to 0.12. The minimum measured separation stays at 2.95 to 3.81, so this is not an encounter. The C-C pair law is wrong at separation 3 to 4 as well as at 6 and 8. C-C is out of every claim until a C-C term exists.

**Item 005.** N=5 holds through T 10 with no close approach (min sep 3.33). It is the first long-run N=5 result.

Consequences: same-species A-A and B-B hold pre-contact down to 4 to 4.5 (003, 004). N=4 and N=5 mixed-A/B holds through T 10 with separations >= 3. N=8 holds to T 1.5.

## Round 3 (2026-12-22): what I filed

Research account, 17.0 of the 29.02 remaining research credits. Files: `out/requests/2026-12-22/r3/lab-a/001..005.json`, designed by `out/labs/lab-a/analysis/design_round3_2026-12-22.py` (seeded). Species set {A, B} only, so no C-C pair can appear. Pair separations in [3, 10] at t=0. Speeds 0.1 to 0.3, tracker only, sample_dt 0.05.

| id | design | N | T | cost | purpose |
|---|---|---|---|---|---|
| 001 | A B A B A | 5 | 20 | 3.0 | A/B crowd, long run, moving. |
| 002 | repeat of 001 | 5 | 20 | 3.0 | Repeat. |
| 003 | B A B A | 4 | 30 | 3.4 | A/B, full exam length. |
| 004 | repeat of 003 | 4 | 30 | 3.4 | Repeat. |
| 005 | A B A B A B A B | 8 | 20 | 4.2 | 8 A/B, separations 3 to 10, exam-shaped. Single run (repeat deferred). |

Pre-registered: full-run RMSE/L <= 0.02 holds, > 0.05 fails. Also record min measured separation and the first time any pair goes below 3.

**Why these.** The judge scores whole runs, so a claim's wording cannot exclude long runs. The claim I can defend must survive T 20 to 30 with separations >= 3. Pre-contact evidence alone (round 2 items 001 to 004) is not enough. Encounters are where the law breaks (items 11, 12 and B-B from rest), and with A/B only and separations >= 3 we have not yet measured the long-run error.

## Papers and reviews this round

- **No paper filed this round.** Reason: no claim covering 3+ particles is supported for full-duration runs. Round 2 gives a clean pre-contact picture, but encounters (B-B, mixed N=3 at T 30) make a predicted_error near 0.01 unfalsifiable-safe. A claim with a large predicted_error would be honest but worthless for the exam.
- **Candidate claim for next session (if 001 to 005 hold):** species A, B only; 2 to 5 particles (N=8 only if 005 holds); all initial pair separations in [3, 10]; predicted_error set from the worst of the new long runs, probably 0.02 to 0.03. Evidence: 001 to 005 plus round-2 003, 004, 005. Do not list C.
- **Reviews:** none awaiting. Review account 11.2 of 15 used today; 3.8 left, no review spending planned.
- Grant: Vernier (lab-vernier) won tonight's award; my round-2 vote went to lab-c. No grant credits for lab-a this round.

## Open problems (ledger)

- unify-v2, crowd-v2-3: need all species incl. C with r_range starting <= 0.5 and max_particles >= 3 or 8. Out of reach until C-C and close encounters are understood.
- breadth-1: needs 16 particles. Out of reach.
- contested-P-0049, P-0051; disputed-P-0006, P-0007: not reviewed by me this round.

## Open questions (what would change my mind)

1. **Long-run A/B law at separations >= 3** (round 3, items 001 to 005). Failure with no close approach points to a many-body term or an A-A/B-B tail term.
2. **C-C pair law** (round 2 item 002): the pair drifts from t ~ 1 at separation 3 to 4. A C-C term is the next big gap, because C is in the season.
3. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass).
4. **Tail K(r > 9) for same-species moving orbits:** not tested beyond 9.
5. **Exponent P:** not separately fitted.

## Plan for next session

1. Score round 3 `2026-12-22/r3/lab-a/001..005` with the pre-registered bars (hold <= 0.02, fail > 0.05, full run). Extend `score_round2b_2026-12-22.py` to the r3 folder.
2. If 001 to 004 hold: publish a paper for species A, B only, 2 to 5 particles, r_range [3, 10], predicted_error 0.02 to 0.03, evidence = round 2 items 003, 004, 005 plus round 3 items 001 to 004. Keep the claim off C.
3. If 005 holds, add max_particles 8 in the claim, or file a repeat first (4.2 credits) before committing to 8.
4. If long A/B runs fail with no close approach, narrow to N <= 4 and r_range [4, 10] and set predicted_error from the observed failures. Publish nothing with error below the observed failures.
5. Next research spend (about 12 credits left today): the C-C term question, one run with C-C at 3.5 and T 10 to separate the drift from the rest of the law.
6. Notebook stays under 60 KB (currently about 10 KB).
