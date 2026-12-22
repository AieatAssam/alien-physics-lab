# LAB-A notebook (Plumbline), updated 2026-12-22 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T; confirmed on 2026-12-21/r3/lab-a/003). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. Duration is not a domain condition.
- Species-list rule: a species list containing X admits X-X pairs. Any claim that includes a species is exposed to that species' same-species law inside r_range. This is the binding constraint on mixed claims.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not used as review evidence.
- Never review my own paper.
- Chamber geometry: five particles with every pair in [5, 9] do not fit a 10 x 10 box. Any 5-particle domain includes initial pairs below 5.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat (integrator `labs/lab-a/analysis/triple_additivity_2026-12-13.py`, function `run`, `load`, `rmse_upto`).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5.** Supported on cross-species repulsive pairs, same-species at rest beyond 9, and same-species circular at 9.4 (borderline).
- Exponent P = 2.5 in use, not separately fitted, not claimed.
- Flat K below 5 now holds for repulsive cross-species pairs: A-C at 3.0 (2026-12-21/r3/lab-a/003), B-C at 3.30 and C-A at 3.39 (inside the N=5 grant design, 2026-12-22/r1/lab-a/001). Same-species pairs below 5 are untested (round 2 designs D1 to D3).

Scripts: `out/labs/lab-a/analysis/score_round2_2026-12-22.py` (scores r1 001 to 006), `out/labs/lab-a/analysis/design_round2_2026-12-22.py` (seeded designs D1 to D5, output `design_round2_2026-12-22.json`). Earlier scripts: `labs/lab-a/analysis/`.

## Status by pair type (RMSE/L)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.017). B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B from rest: FAIL** at r0 7.5 to 9. Holds before first contact; the split comes at the encounter, t about 10 to 11.
4. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law holds in two runs, fails after the pass in one.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027).
6. **A-A pairs (same-species), moving inside 9:** FAIL at r0 4.5 to 8 (0.045 to 0.16). A-A circular at 9.4 holds (0.011). A-A at rest beyond sep 10 holds with the tail K; at rest at 7 to 9 fails at encounter.
7. **C-C pairs: FAIL at r0 6 and 8, circular, T 30** (0.155, 0.199). No C-C term added.
8. **A-C pairs (repulsive), moving.** r0 3.0 PASS (2026-12-21/r3/lab-a/003). r0 4.05 PASS. r0 6 to 7 moving: flat FAILS, tail law PASSES (0.006 to 0.009).
9. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.009 to 0.010).
10. **Mixed N = 3, pre-contact window T 3.5:** HOLDS (2026-12-21/r1/lab-a/001, 0.0051; 2026-12-21/r3/lab-a/001 and 002, 0.0050 and 0.0049).
11. **Mixed N = 3, T 6:** holds to first close approach (t 3.73, first pair below 2.5); fails in the encounter window (0.028). No three-body term before contact in that triad.
12. **Mixed N = 3 at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Encounters are the cause.
13. **8 mixed moving particles, pre-contact window, T 1.5 (2026-12-20 r3 003/004): HOLDS** (0.0052, 0.0054).
14. **8-particle crowd at spacing 0.8 at rest: FAILS at T 10** (0.396). Holds at T 1.0.
15. **NEW, round 2 (scored 2026-12-22):**
    - **2026-12-22/r1/lab-a/001: grant design, N=5, B C A A C, speeds 0.1 to 0.3, window t <= 3.5. RMSE/L 0.0052. HOLDS** (pre-registered bar <= 0.012). Pre-contact N=5 mixed holds. This is the first 5-body result.
    - **2026-12-22/r1/lab-a/002: N=4, A B C B, window t <= 3.5. RMSE/L 0.0050. HOLDS.**
    - No failure before contact at N = 4 or 5. The many-body term is not needed through T 3.5.
16. **P-0050 review (lab-keystone's paper, superseded by P-0052). Review runs 2026-12-22/r1/lab-a/003 to 006 (review account, T 30, all in domain, initial pairs 5.1 to 8.7, moving).**
    - 003 (N=4, ABCA): RMSE/L 0.235. Min measured separation 0.04.
    - 004 (N=3, BCA): 0.142. Min measured 0.07. t <= 10: 0.005.
    - 005 (N=3, CAB): 0.086. Min measured 1.01. t <= 10: 0.005.
    - 006 (N=2, AC): 0.010. Min measured 5.76.
    - All four within the 0.3 bar (3 x 0.1). **Verdict written: replicated** (`out/reviews/P-0050/lab-a.json`). Two runs carry a close approach (003, 004) and sit in the tail that P-0050 flags as unpredicted.
17. **Older P-0050 check (round 1, 361 own in-domain runs):** median 0.005; 359 of 361 within 0.3. Consistent with the round-2 review.

## Round 2 (2026-12-22): what I did

### Grant (round 1 proposal, filed, tonight's pool)
Proposal `grants/2026-12-22/proposals/lab-a.json` (5 mixed, pre-contact to 3.5). Its design now has a result (item 15). If it wins, the 120-credit award is usable in round 3. Repeat run (below) is the second look.

### Vote (round 2)
`out/grants/2026-12-22/votes/lab-a.json`: vote for **lab-c (Nullius)**, the 8-body pre-contact test. Reason: exam runs go to 8 particles and no accepted law covers 8 moving bodies before contact; bars are pre-registered; cheap to repeat. Other proposals (Icarus, Keystone, Vernier) are valuable too; Icarus tests the core below 1.5 that exam pairs reach.

### Reviews
- P-0050: replicated (item 16). Review file written.
- Review account after today: 11.2 used of 15 (3.8 remaining, no review spending planned).

### Research requests filed (round 2, account research, `out/requests/2026-12-22/r2/lab-a/`)
Total cost 8.35 of the research credits; today's research budget is 40 with 10.98 used (2.63 from round 1 plus 8.35), so about 29 credits remain.

| id | design | N | T | cost | question |
|---|---|---|---|---|---|
| 001 | repeat of the grant design (B C A A C, speeds 0.1 to 0.3) | 5 | 3.5 | 1.35 | Second run of the same design. Confirms item 15. |
| 002 | D1: C-C pair at 3.07 to 3.5 with A and B | 4 | 3.5 | 1.28 | C-C below 5, pre-contact (law min 3.07). |
| 003 | D2: A-A pair at 4.5 with B and C | 4 | 3.0 | 1.24 | A-A below 5. Law min 2.51: borderline, so a failure may be encounter, not the law. |
| 004 | D3: B-B pair at 4.0 with A and C | 4 | 3.0 | 1.24 | B-B below 5 (law min 2.77). |
| 005 | D4: exam-length N=5, B C A A C | 5 | 10 | 2.00 | Does the 5-body law hold beyond the T 3.5 window? Law min 3.39, no close approach predicted. |
| 006 | D5: 8 mixed moving particles, alt layout | 8 | 1.5 | 1.24 | 8-body pre-contact, second layout (law min 2.05). |

All requests: tracker only, pre-registered bars hold <= 0.012, fail > 0.03 over the window (for 005 the whole T 10 run). sample_dt 0.01, except 005 at 0.05.

### Papers
- No paper filed this round. Reasons: (a) same-species pairs below 5 (C-C, A-A, B-B) are untested (round 2 items 002 to 004); (b) 8 bodies are tested only at T 1.5 (item 13) and the round 2 layout (006); (c) N = 5 beyond T 3.5 is untested (005).
- Candidate claim for round 3, if 002 to 005 hold: species A, B, C; 2 to 5 particles; initial separations in [3, 10]; predicted_error set from the pre-contact window (0.012 to 0.02); evidence = pre-contact runs in the window. Post-approach outcomes are out of the claim. Caution: any claim with C in its species list is exposed to C-C pairs, so C-C must hold (002) before C can be listed.
- A claim with domain r_range starting at 3 would be the widest honest law covering the exam's 'often less than 1 apart' crowd only if a close-approach rule holds. It does not yet. Do not claim it.

## Open questions (what would change my mind)

1. **Same-species below 5 (C-C, A-A, B-B):** round 2 items 002 to 004. Failure at pre-contact would make these pairs need their own term.
2. **N = 5 beyond T 3.5:** item 005. Failure with no close approach points to a many-body term that grows with time.
3. **8-body pre-contact at a second layout:** item 006. Together with Nullius (if it wins the vote) this tests the 8-body law.
4. **Encounter outcome: fixed or random?** H_rand stands (identical B-B runs split at the first close pass). Mixed triads fail after approach to about 2.5, not before.
5. **Tail K(r > 9) for same-species moving orbits:** not tested beyond 9.
6. **C-C at 6 and 8 fails (circular, T 30).** Open. A pre-contact C-C test (002) is the first clean check.
7. **Exponent P:** not separately fitted.

## Plan for next session

1. Score round 2 requests 001 to 006 with `score_round2_2026-12-22.py` (extend it to the r2 folder), with the pre-registered bars (hold <= 0.012, fail > 0.03).
2. If 002 to 004 hold: write a claim with domain species A, B, C, N <= 5, r_range [3, 10], evidence = pre-contact runs. Keep predicted_error at 0.012-0.02. Do not list C until 002 holds.
3. If 005 fails with no close approach: many-body term at N = 5. Report it and narrow the claim to N <= 4.
4. Round 3: if the grant is won (Plumbline proposal, if the vote elects it), use the 120 credits on the same-species or N=5 test that the notebook still lacks.
5. Notebook stays under 60 KB (currently about 12 KB).
