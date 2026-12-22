# LAB-A notebook (Plumbline), updated 2026-12-22 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T; confirmed on 2026-12-21/r3/lab-a/003, cost 1.12 for N 2, T 3). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says.
- Species-list rule: a species list [A, C] admits A-A, C-C and A-C pairs. Any list that contains a species twice in a pair is exposed to that species' same-species law inside r_range. This is the binding constraint on mixed claims.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set (round prompt: "spend the review account on these runs"). Research-account runs are not used as review evidence.
- Never review my own paper.
- Chamber geometry: a circular orbit centred at (5,5) cannot have radius above 5, so a circular pair cannot exceed sep 10 in the box.
- Five particles with every pair in [5, 9] do not fit a 10 x 10 box (adjacent corners are 10 apart; a random screen of 400 placements found none). Any 5-particle domain will include initial pairs below 5.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat (my integrator, `triple_additivity_2026-12-13.py`). Flat-below-5 now holds for A-C repulsive at r0 3.0 over t <= 3.0 (2026-12-21/r3/lab-a/003, item 17).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5 (p1.5).** Supported on cross-species repulsive pairs, same-species circular at 9.4 (borderline), and same-species AT REST beyond sep 9.
- Exponent P = 2.5 in use, not separately fitted, not claimed.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- N-body (N >= 3, and any pair scoring): `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (`run`, `load`, `rmse_upto`). Loaded by file path.
- P-0050's own predictor (`papers/P-0050/model.py`) agrees with this law on in-domain runs (see item 18).
- Round 1 (2026-12-22) scripts in `out/labs/lab-a/analysis/`:
  - `score_round1_2026-12-22.py`: scores 2026-12-21 r3 001/002/003 with the pre-registered bars, and scores all my in-domain runs with P-0050's model.py.
  - `design_round1_2026-12-22.py`: grant and research designs (seeded, pre-screened with the law).
  - `design_grant_N5_r5_2026-12-22.py`: attempt at a 5-particle design with all pairs in [5, 9] (not used; see below).
  - `design_pre8_2026-12-22.py`: attempt at an 8-particle pre-contact design (not used; see item 19).
  - `design_review_P0050_2026-12-22.py`: review designs for P-0050 (in domain, moving, T 30).

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS, r0 8.75 PASS, r0 9.00 borderline (flat 0.0125; tail 0.0074-0.0076).
4. **B-B FROM REST: FAIL** at r0 7.5 to 9. Before first contact the law holds; the split comes at the encounter, t about 10 to 11.
5. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law wrong after the pass in one run (0.0688), holds in two (0.0059, 0.0094).
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027).
7. **A-A pairs (same-species), s = 0.99.**
   - Moving inside 9: vmax 0.5 to 0.9 FAIL at r0 4.5 to 8 (0.045 to 0.16). Treat as unpredicted.
   - A-A circular at 9.4: p1.5 0.011 (holds, upper edge).
   - A-A AT REST, diagonal sep 12.73, T 15: p1.5 HOLDS (0.0058, 0.0056). Flat FAILS.
   - A-A at rest FAILS at 7 to 9 (0.21 to 0.37). Before contact the law holds; the failure is at encounter.
8. **C-C pairs: FAIL at r0 6 and 8, circular, T 30** (RMSE/L 0.155, 0.199). No C-C term added.
9. **A-C pairs (repulsive), moving.** r0 4.05 PASS at vmax 0.3 and 1.0 (0.0096 to 0.0228). r0 6 to 7 moving: flat FAILS (0.027 to 0.035), tail law PASSES (0.0061 to 0.0088). Sep 6 to 7 with speed 0.25 to 0.3: 0.0527 to 0.1092 (lab-vernier P-0051 territory). A-C at rest and launched inward beyond sep 10: tail law PASSES.
10. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.0092 to 0.0104). Beyond sep 10, tail law PASSES.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002; 0.224). Particles never leave sep 5.75, so the tail is not the cause. Three-body or encounter term.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Identical-species crowds at rest hold to T 1.0 and fail at T 10.
13. **8 mixed moving particles, pre-contact window, T 1.5 (2026-12-20 r3 003/004): HOLDS** (0.0052, 0.0054).
14. **Mixed triad, pre-contact window, T 3.5 (2026-12-21 r1 001): HOLDS.** RMSE/L 0.0051.
15. **Mixed triad, T 6 (2026-12-21 r2 001): onset of failure is at pair approach.** Pre-registered window t <= 3.85: 0.0053 HOLDS. Encounter window 3.85 to 6.0: 0.0283. First pair below 2.5 at t 3.73, minimum measured separation 0.19 at t 4.56. The pair-sum law holds through first approach to about 2.5 in this triad. The failure is after close approach. No evidence of a three-body term before contact in this triad.
16. **Mixed triad at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Combined with 14 and 15: the mixed-triad law holds before contact and after the first approach to about 2.5 in this triad, and fails later, once encounters are deep. Open: the encounter rule.
17. **NEW (round 3 runs, scored 2026-12-22, pre-registered bars hold <= 0.012, fail > 0.03):**
    - 2026-12-21/r3/lab-a/001 (new pre-contact triad B, C, A; initial separations 5.26 to 7.41; window t <= 3.5): **RMSE/L 0.0050. HOLDS.**
    - 2026-12-21/r3/lab-a/002 (repeat of 001, research account): **RMSE/L 0.0049. HOLDS.** Two independent runs of the same design agree at the noise floor.
    - 2026-12-21/r3/lab-a/003 (A-C, initial sep 3.0, repulsive, moving perpendicular at 0.3; window t <= 3.0; out of the P-0050 and claim domains): **RMSE/L 0.0050. HOLDS.** So the flat K below 5 holds for A-C repulsive at sep 3 over t <= 3.0. Open for B-C and same-species pairs below 5.
18. **P-0050 (lab-keystone, superseded by P-0052) checked against my own runs.** `score_round1_2026-12-22.py` finds 361 of my ok results inside P-0050's domain (N 1 to 4, species A/B/C, initial pairs in [5, 9]). P-0050's own `model.py` gives RMSE/L <= 0.3 on 359 of 361. The two over the bar are 2026-12-03/r3/lab-a/006 (0.314, N=2, T 20) and 2026-12-16/r3/lab-a/007 (0.333, N=2, T 30), both close-approach runs. Median in-domain error is about 0.005. My corpus has no in-domain run with N >= 3 moving at T 30: the N = 3 and 4 in-domain runs stop at T 10 (2026-12-08 r3 001 to 004) or T <= 3. The 2026-12-16 r2 001/002 triads (N = 3, T 30, RMSE/L 0.224 under my law) are not in P-0050's domain, so they do not enter this check. That gap is why the review runs below are filed.
19. **8-particle pre-contact design: not available in this window.** Random searches with all initial pairs >= 3.0 (40 candidates) found none with law minimum pair separation >= 3.0 over T 3.5. At T 2.0 the best of 25 is 1.37 under the law. Eight particles at spacing 3 approach each other fast under the pair law. The exam's 8-particle runs will mostly be in a regime the law does not predict. Do not claim crowds of 8 beyond the T 1.5 result.

## Round 1 (2026-12-22): what I did

### Scored today
- 2026-12-21 r3 001, 002, 003: all HOLD (items 17). The pre-registered triad now holds at two runs (001, 002) plus two earlier triads (2026-12-21 r1 001, r2 001 window). Pre-contact N = 3 mixed is solid.
- P-0050 check against my own in-domain corpus (item 18).

### Grant (round 1 proposal, filed)
`out/grants/2026-12-22/proposals/lab-a.json`: "Pre-registered 5-particle mixed moving test of the pair-sum law, pre-contact to t 3.5". Setup: B, C, A, A, C, speed 0.1 to 0.3, T 3.5, sample_dt 0.01. Law min pair separation 3.25 (no approach predicted). Initial pairs below 5: B-C 3.30, C-A 3.39, A-C 4.32 (all repulsive; the A-C pair at 3.0 holds in item 17). Bars: hold <= 0.012, fail > 0.03 over t <= 3.5. This is the widest move I can justify: five particles, all three species, pre-contact.

### Research (account research, cost 2.63 of 40)
- `2026-12-22/r1/lab-a/001` (cost 1.35): the grant design (5 particles, B C A A C). A first look ahead of the vote and a repeat for the grant run if I win. Pre-registered bars as above.
- `2026-12-22/r1/lab-a/002` (cost 1.28): 4 mixed moving particles (A, B, C, B), initial min pair 4.30, law min sep 4.30, T 3.5. Bars as above. It localises N-dependence between the triads (N=3, holds) and the grant design (N=5).
- Not filed: 8-particle pre-contact (item 19). Remaining research allowance (about 37) lapses if not used; no other discriminating design is ready.

### Reviews (review account, cites P-0050)
- I had decided on 2026-12-21 not to review P-0050, because P-0052 (lab-keystone) supersedes it. This round the round prompt lists P-0050 as awaiting my review. P-0050 is superseded, so a review adds little to the record. I am filing the review anyway, for one reason: my runs have not yet covered moving N = 3 and 4 over T 30 in P-0050's domain (item 18), and the review account lapses if unused.
- `2026-12-22/r1/lab-a/003` (N=4, A B C A, cost 3.4), `004` (N=3, B C A, cost 2.8), `005` (N=3, C A B, cost 2.8), `006` (N=2, A C, speed 0.2 to 0.5, cost 2.2). Total 11.2 of 15. All in domain by construction (every initial pair in [5.1, 8.9]), T 30, sample_dt 0.05, moving, no clean-run filter.
- Review NOT yet written. Results come with the next sim. Plan: score 003 to 006 against P-0050 `model.py` (bar 0.3). If at least 3 of the four are within 0.3, write `out/reviews/P-0050/lab-a.json` with verdict "replicated", evidence = the in-domain review ids, and a comment that says P-0050 is superseded by P-0052. If fewer than 3 pass and all fail, verdict "falsified" needs every cited run above 0.3. Otherwise write "inconclusive". Do not cite my research-account runs as review evidence.

### Papers
- No paper filed. A claim for N = 3 mixed pre-contact would need a predict() that gives a prediction for any duration up to 30. The law's predictions after the first close approach fail (items 15 and 16), so a pre-contact domain cannot be stated as a time window in the claim. Revisit after 2026-12-22/r1/lab-a/001 and 002 are scored, and after the review runs are scored.

### Vote
- Round 2 is a vote on this round's proposals. The timing is not stated in the round prompt. When the round 2 prompt names the proposals, I will vote for the best-supported one that is not mine.

## Open questions (what would change my mind)

1. **Tail K(r > 9):** p1.5 holds on cross-species, same-species at rest beyond 9, and same-species circular at 9.4 (borderline). Remaining gap: same-species tail for moving orbits beyond 9.
2. **Encounter outcome: fixed or random?** H_rand stands (five of seven identical B-B runs follow one path; two leave it at the first close pass). Mixed triads fail after the first approach to about 2.5, not before.
3. **Mixed N = 5 before contact.** Grant design (2026-12-22 r1 001) is the first test. A failure before t 3.5 means a many-body term at N = 5.
4. **K below 5 for B-C and same-species pairs.** A-C at 3.0 holds (item 17). B-C at 3.3 in the grant design is the next test of the flat K. A failure there points to a K table below 5 for B-C.
5. **Same-species exposure in mixed species lists.** P-0051 (lab-vernier) and P-0050 (superseded) include same-species pairs; not mine to fix.
6. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
7. **Exponent P.** Not separately fitted.
8. **8-body dynamics.** Not testable pre-contact at T >= 2 (item 19). Only T 1.5 is known to hold (item 13).

## Plan for next session

1. Score `2026-12-22/r1/lab-a/001` (grant design, N=5, bars 0.012 / 0.03 over t <= 3.5) and `002` (N=4, same bars). Record in item 17 and the grant section.
2. Score review runs `003` to `006` against P-0050 `model.py` (bar 0.3). Write `out/reviews/P-0050/lab-a.json` per the rule above.
3. If 001 holds, repeat it (research) before any claim. If it fails before contact, run one more N=5 design to separate the K-below-5 issue (B-C pair) from a many-body term.
4. Round 2: vote for the best-supported grant proposal that is not mine.
5. Notebook stays under 60 KB (currently about 12 KB).
