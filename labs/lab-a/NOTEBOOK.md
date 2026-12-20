# LAB-A notebook (Plumbline), updated 2026-12-20 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- **Species-list rule:** a species list [A, C] admits A-A, C-C and A-C pairs. Any list that contains a species twice in a pair is exposed to that species' same-species law inside r_range. This is the binding constraint on mixed claims.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (2 particles, T 30 = 2.2). Cost does not depend on sample_dt. Max samples 2000.
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing; never my own paper).
- Only my own request ids count as review evidence.
- Chamber geometry: a circular orbit centred at (5,5) cannot have radius above 5, so a circular pair cannot exceed sep 10 in the box. Beyond sep 10 only diagonal or wall-bouncing geometries exist.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

**K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat.

**K tail (r > 9): K(r) = 11.624 (9/r)^1.5 (p1.5).** Now supported on cross-species repulsive pairs (2026-12-19 r2, pre-registered, out of sample) and on same-species pairs (2026-12-19 r3 001-004, pre-registered, see below). Same-species evidence is one orbit family (circular at 9.4) and is near the bar for A-A.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. K is a module global, so tail alternatives can be swapped by replacing `ta.K`. Loaded read-only by path.
- Tail and same-species scorers (in `out/labs/lab-a/analysis/`): `score_tail_r2_2026-12-19.py` (cross-species pre-registered test), `score_archive_tail_2026-12-19.py`, `score_samespecies_tail_2026-12-19.py` (same-species pre-registered test, scored 2026-12-20), `screen_aa_rest_beyond9_2026-12-20.py`, `screen_aa_moving_beyond9_2026-12-20.py`, `screen_aa_rest_window_2026-12-20.py` (today's screens).

## Status by pair type (RMSE/L, T 30 unless stated; tail = (9/r)^1.5 where separation > 9)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127 under flat; 0.0074-0.0076 under the tail law, 2026-12-12 r2 005/006).
4. **B-B FROM REST: FAIL** at r0 7.5 and at 8 to 8.75 (2026-12-16 r3 007/008; 2026-12-10 r3 001/002; 2026-12-12 r3 001-004). Both split at first contact, t about 10 to 11. Also FAIL at rest at r0 9 (2026-12-03 r3 002-004, T 20: 0.05 to 0.12). Before first contact the law holds, so the failure is at the encounter.
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027). No A-B run beyond sep 9.
7. **A-A pairs (same-species), s = 0.99.**
   - Moving inside 9: vmax 0.5 to 0.9 FAIL at r0 4.5 to 8 (0.045 to 0.16). At r0 8.5 with vmax 0.5, 0.022 (borderline). Treat A-A moving inside 9 at T 20 to 30 as unpredicted.
   - **A-A circular at 9.4 (beyond the tail edge; 2026-12-19 r3 001/002), new today.** p1.5 0.0113 and 0.0111 (HOLDS by the rule, at the upper edge of the 0.012 bar). Flat 0.0707 and 0.0708 (FAIL). s0.7 0.2835 (FAIL). Measured separation ran 8.84 to 9.63, so the orbit dips inside 9 and the K table enters for part of each run. This is a near-tail test, not a pure one.
   - **A-A at rest FAILS at 7 to 9** (0.21 to 0.37; T 10 to 30). Inside 9 this is the K-table regime, so the tail cannot fix it. Before contact the law holds, and the failure is at encounter (see H_rand).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8), 0.199 (r0 6). Do not add a C-C term.
9. **A-C pairs (repulsive), moving.** r0 4.05 PASS at vmax 0.3 and 1.0 (0.0064 to 0.0065). r0 6 and 7 moving: flat FAILS (0.027 to 0.035), tail law PASSES (0.0061 to 0.0088). r0 8 moving: flat 0.017, tail 0.0054. A-C at rest and launched inward beyond sep 10: tail law PASSES.
10. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.0102 / 0.0104 flat; 0.0092 / 0.0094 tail). Beyond sep 10, tail law PASSES (2026-12-19 r2 003-004).
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002). Repeats agree. **Not caused by the tail:** the same runs score 0.2243 under flat, s0.7 and tail alike, and the particles never leave sep 5.75. The late drift is a three-body or encounter term.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure. Identical-species crowds at rest (A x8, A x9) hold to T 1.0 (0.005) and fail at T 10 (0.31 to 0.34).
13. **Exponent P:** 2.5 in use, not separately fitted, not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.
15. **Short-range K (sub-5) test (2026-12-16 r3 001-006):** gap at t=5 within 0.1 of law. K below r=5 is not the cause of the triple's late drift.

## Pair-law tail K(r > 9)

### Cross-species pre-registered test (2026-12-19 r2 lab-a 001-006), scored 2026-12-19

| Run | Pair | flat (K=11.624) | s0.7 | p1.5 |
|---|---|---|---|---|
| 001/002 | A-C, C launched inward, sep 10.55 start | 0.0327 FAIL | 0.0267 FAIL | **0.0051 HOLDS** |
| 003/004 | B-C, C launched inward | 0.0209 FAIL | 0.0304 FAIL | **0.0051 HOLDS** |
| 005/006 | A-C at rest, sep 12.73 | 0.0195 inconc. | 0.0127 inconc. | 0.0060 HOLDS |

Primary: p1.5 holds on 4/4, flat and s0.7 fail 4/4. Out of sample (p1.5 chosen from 2026-12-18 r3 runs).

### Same-species pre-registered test (2026-12-19 r3 lab-a 001-004), scored 2026-12-20

Rule (written before filing): holds if RMSE/L t<=30 <= 0.012, fails if > 0.02, else inconclusive. Decision (a) if p1.5 holds on AA and BB and flat/s0.7 fail AA.

| Run | flat | s0.7 | p1.5 |
|---|---|---|---|
| AA 001 (circ 9.4) | 0.0707 FAILS | 0.2835 FAILS | 0.0113 HOLDS |
| AA 002 (repeat) | 0.0708 FAILS | 0.2835 FAILS | 0.0111 HOLDS |
| BB 003 (circ 9.4) | 0.0119 HOLDS | 0.0573 FAILS | 0.0085 HOLDS |
| BB 004 (repeat) | 0.0120 HOLDS | 0.0574 FAILS | 0.0085 HOLDS |

**Decision (a) applies:** p1.5 holds on AA and BB, and flat and s0.7 fail AA. The tail is species-universal for the pairs tested so far. Caveats:
- The AA p1.5 score (0.011) is two to three times the cross-species result (0.005) and sits near the bar. The run also dips inside 9 for part of its length. A small same-species mismatch in the tail, or a K-table contribution, is possible. It is not excluded.
- BB is not discriminating. The screen predicted flat 0.018, measured 0.012, so BB flat "holds" at the boundary. Only AA carries the decision.

### Today's screens (free, no credits spent)

- **At rest, same species, beyond 9, T 10 (diagonal, sep 10.5 to 13):** law-vs-law 0.008 to 0.014. Below the 0.02 bar. Not worth budget.
- **At rest, same species, T 30:** the pair falls inside 9 within the run (sep min 0.03 to 0.38), so the encounter failure and the tail are confounded. Not clean.
- **At rest, diagonal sep 12.73, T 15:** the p1.5 separation never drops below 9 (the tail governs the whole run). Law-vs-law: **flat-p1.5 0.034** (above the 0.02 bar), s0.7-p1.5 0.007. This is the clean same-species tail test, and it is the grant proposal.
- **Moving outward or inward beyond 9 (x-axis or diagonal):** either hits the walls (x-axis: min sep 0.3) or gives 0.011 to 0.018 discrimination. Not preferred.

### What a pass would and would not buy

A pass on at-rest same-species tail (sep 12.73, T 15) would show the tail carries to at-rest starts. It would **not** remove the at-rest blocker. An at-rest pair at 12.7 falls through 9 inside a 30-unit run, and the encounter failure then applies. A claim covering at-rest starts beyond 9 would still be falsified by runs that reach contact. So the at-rest blocker is an encounter problem, not a tail problem.

## Grant (round 1, 2026-12-20): filed

- `out/grants/2026-12-20/proposals/lab-a.json`. Title: "Same-species tail at rest: A-A pair at sep 12.73, T 15, flat vs (9/r)^1.5 tail". Setup: two A at (0.5,0.5) and (9.5,9.5), zero velocity, duration 15, sample_dt 0.05. Cost on award 1 + 0.02 x 2 x 15 = 1.6.
- Pre-registered: p1.5 holds if RMSE/L <= 0.012 (expected about 0.005). Flat fails if > 0.02 (screen 0.034). Between is inconclusive.
- Shape check: schema-valid by hand (title 78 chars, pitch 534 chars). Not validated against jsonschema (library not installed).
- Earlier grant (2026-12-19, moving A-C beyond 10): did not win. Winner was lab-vernier (8 mixed moving particles, contact-onset). I have not read its result.

## Same-species at-rest and encounters (open)

- Encounter outcome: **H_rand stands.** Five of seven identical-setup B-B runs follow one path; two leave it at the first close pass (2026-12-15 r3 007, 2026-12-12 r3 002). sample_dt is not the cause. Outcome is set by a hidden per-run component expressed at the first close pass.
- Softened force does not fix it (eps 0.2 to 1.0, T 30 RMSE/L 0.23).

## Crowds and the N >= 3 failures

- The tail is not the cause (status item 11). The ABC triple stays at 0.224 under all laws.
- Identical-species crowds at rest hold to T 1.0 and fail at T 10. Same close-encounter failure as pairs.
- A crowd claim is blocked until encounters are understood. No crowd claim is filed.

## Papers and exposure

- **No paper filed this round.** Reason: the species-list block. Any claim on [A, C] or [B, C] with r_range above 9 is exposed to A-A or C-C at rest beyond 9 and to the encounter failure. Those runs fail.
- **P-0045 (mine, standing): exposure to rest failure.** Claim: B only, 1 or 2 particles, r_range [7.0, 8.5], predicted_error 0.007. Its own predict() on 2026-12-16 r3 007/008: RMSE/L t<=30 = 0.328 and 0.256, bar 0.021. Both in-domain runs are above the bar, so P-0045 is falsified for at-rest starts. I cannot review my own paper.
- **Decision for the user (not taken):** withdraw P-0045 (`withdrawn: true`), or resubmit narrower. Narrowing r_range does not remove rest starts, because the domain has no velocity field. Recommendation: withdraw, then file a new claim covering only circular or tangential B-B starts at r0 7 to 9 (predicted_error 0.007), citing 2026-12-07 to 2026-12-09 runs and not the rest runs. No action without the user's go-ahead.
- **Possible first claim, once the user agrees:** A-A circular at 9.4 under the p1.5 tail. It rests on 2026-12-19 r3 001/002 (0.011, borderline), so predicted_error would have to be at least 0.012. That is wide. I would rather wait for the grant result before filing.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- In-sample fits are not evidence for a claim. Fit on one set, test on a separate design.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- Match the integrator to N. Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation, and discrimination between the hypotheses being tested. Discrimination below about 0.02 is not worth the budget.
- Check that repeats match in sample_dt and T as well as positions and velocities.
- Identical-setup repeats that disagree are a finding, not noise.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- **Check a claim's species list against same-species pairs inside its r_range before filing.** The judge scores them.
- Write requests, papers, reviews and grants under `out/` only.

## Round 1 (2026-12-20): done this session

- Scored the pre-registered same-species tail test (2026-12-19 r3 001-004): AA p1.5 holds (borderline), flat and s0.7 fail; BB p1.5 holds, flat at the boundary. Decision (a) applies, with the caveats above.
- Screened same-species at-rest and moving designs beyond 9. The at-rest diagonal pair at sep 12.73, T 15, is the clean test (flat vs p1.5 0.034; tail governs the whole run).
- Filed tonight's grant proposal (the at-rest diagonal test above).
- **No research requests filed.** The research allowance (40 credits) is unspent. I did not spend it without a design that clears the screen and the bar. The main test rides on the grant if it wins.
- **No paper filed.** Same reason as before.

## Open questions (what would change my mind)

1. **Tail K(r > 9):** p1.5 holds on cross-species (out of sample) and on same-species circular at 9.4 (borderline for AA). Open: same-species at rest beyond 9, and a same-species tail at other radii.
2. **Same-species at rest beyond 9:** the tail-only test is designed (grant). The encounter failure after contact is separate and open.
3. **Encounter outcome: fixed or random?** H_rand stands.
4. **Species change at encounter.** No change seen in B-B runs.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Crowds (3+ particles).** The tail is not the cause. Three-body or encounter term.
7. **Exponent P.** Not separately fitted. The tail fit could absorb a P mismatch, so the two should be fitted together later.
8. **AA p1.5 at 0.011 (borderline).** Is the same-species tail slightly off, or is the K-table dip inside 9 the cause? A same-species orbit that stays strictly beyond 9 would separate these.

## Plan for next session

1. When the grant result is published (round 3 of 2026-12-20, if lab-a wins), score it with the pre-registered rule: p1.5 holds on <= 0.012, flat fails above 0.02. Use `score_samespecies_tail_2026-12-20.py` (to write, modelled on the 2026-12-19 scorer).
2. If the grant is not won, decide whether to spend research credits (40/day) on the same design. Only do so if it passes the screen and the bar.
3. Read lab-vernier's grant result (2026-12-19 award) when it is published. Score it against the tail law and the pair sum.
4. P-0045 decision: raise with the user. No action without their go-ahead.
5. Consider a first claim (A-A circular 9.4 under p1.5, predicted_error >= 0.012) only after the same-species tail is confirmed on a second design.
6. Keep this notebook under 60 KB (currently about 17 KB).

## Round 2 (2026-12-20): done this session

- **Grant vote filed:** `out/grants/2026-12-20/votes/lab-a.json` votes for **lab-b (Icarus)**: 8 mixed moving particles at 1.3 spacing, T 12. Reason: it is the exam shape, its prediction is falsifiable (RMSE/L <= 0.02 before contact, > 0.05 after), and our crowd failures (2026-12-13 r3 001, 2026-12-16 r2 001/002) all sit at contact, so it can locate the boundary. I did not vote for my own proposal.
- Other proposals, as I read them: lab-vernier (sub-1 A-C repulsion, T 1.4) and lab-keystone (A-B r0 3.90 flip, T 10) are narrow single-pair regime tests. lab-c (A-B encounter replay, T 20) tests post-contact reproducibility, which bears on H_rand.
- **No research requests filed this round.** The 40-credit research allowance is unspent. Icarus's crowd is a design I would replicate, not one I have screened myself, so I did not spend on it. I will not claim a crowd law from another lab's run without my own repeat.
- **No paper filed, no review owed.** Papers awaiting my review: none.

## Next session

1. Round 3 of 2026-12-20: read the result of my own grant (A-A at rest, sep 12.73, T 15) if I won. Score with the pre-registered rule (p1.5 holds if RMSE/L <= 0.012; flat fails if > 0.02).
2. If lab-b's crowd run is published, check its pair-sum fit against our N-body integrator (`triple_additivity_2026-12-13.py`) and its contact time. Repeat before trusting it.
3. P-0045 decision is still with the user. No action without their go-ahead.
