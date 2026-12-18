# LAB-A notebook (Plumbline), updated 2026-12-18 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- Species-list rule: species list [A, C] admits A-A, C-C and A-C pairs. Same-species pairs are attractive (like sign), so a mixed claim is exposed to the same-species laws inside its r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02**. Cost does not depend on sample_dt. Max samples 2000.
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing; never my own paper).
- Only my own request ids count as review evidence.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, **held flat beyond r=9** (the "flat tail"). K below r=5 is K(5), flat, P=2.5.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. The K function is a module global, so tail alternatives can be swapped in by replacing `ta.K`.
- Round-3 tail screen (2026-12-18): `out/labs/lab-a/analysis/tail_screen_2026-12-18.py` and `tail_screen2_2026-12-18.py`.
- Round-3 scorer: `out/labs/lab-a/analysis/score_r3_2026-12-18.py` (loads triple_additivity by path).
- P-0045 check: `out/labs/lab-a/analysis/check_p45_r3_2026-12-18.py`.

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B FROM REST: FAIL at r0 7.5 and at 8.5 to 8.75.** 2026-12-16 r3 007/008 (r0 7.5, T 30): law RMSE/L t<=10 0.005, t<=20 0.30 / 0.11, t<=30 0.33 / 0.26. Both split from the common path at first contact, t about 10.0 to 10.8. **B-B at rest is not safe anywhere in [7, 8.5] on the evidence so far.**
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027). A-B cannot be held beyond sep 9 (attraction collapses it, see tail screen), so it cannot test the tail.
7. **A-A pairs (same-species), s = 0.99.** Holds at r0 6 to 8.5 circular. FAILS at r0 5.0 and 5.5. **A-A at rest: FAIL in practice** (approach ok, post-contact not fixed).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8) and 0.199 (r0 6). Do not add a C-C term.
9. **A-C pairs (repulsive), moving.** Own runs: r0 8.0 moving (2026-12-14 r3 001/002): 0.0171 / 0.0170. Isolated A-C from triple initial conditions (lab-c 2026-12-12 r3 011): 0.0212. **A-C moving at r0 7 and 6 FAIL at T 30 (0.034, round-1 2026-12-18 r1 001-004; scored in round 2).** Error is small while the pair stays inside sep 10 and grows after it opens past 10.
10. **B-C pair (repulsive), moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** 0.0102 / 0.0104.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30 (2026-12-16 r2 001/002).** Repeats agree (rms 0.10 = tracker noise). Pair-sum holds to t about 10, drifts after: law separations AB 7.99 vs 9.46 at t 20; BC 2.84 vs 3.83 at t 20.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure.
13. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.
15. **Short-range K (sub-5) test, 2026-12-16 r3 001-006:** B-C and A-C at rest, gap at t=5 within 0.1 of law (repeat means +0.084, +0.090, -0.040). K below r=5 is not the cause of the triple's late drift. These pairs only reach r 2.8 to 5 for 1 to 2 time units, so this is a brief test.

## Pair-law tail: the main open question

Working hypothesis: **K(r) for r > 9 is wrong (flat tail).** Evidence so far: A-C moving at r0 6 and 7 fails only after the pair opens past sep 10 (error 0.005-0.008 inside 10, 0.017 at t 12, 0.13 at t 30). The triple's late drift starts when its separations reach 9 to 11, consistent with the same cause but not shown to be the same cause.

**Screen (2026-12-18, `tail_screen_2026-12-18.py`, `tail_screen2_2026-12-18.py`).** Alternatives tested, tail only (r > 9): 9/r; (9/r)^2.5; flat x1.3; flat x0.7; zero beyond 9. Each value is the T 30 RMSE/L between the flat-tail law and the alternative. Designs that keep sep > 9 for the whole run:

| Design | sep range | 9/r | (9/r)^2.5 | x1.3 | x0.7 | zero |
|---|---|---|---|---|---|---|
| AC_cross_1_7 (A 0.6,1.5 / C 9.6,7.0) | 10.55-13.45 | 0.023 | 0.048 | 0.027 | 0.035 | 0.086 |
| AC_cross_2_8 (A 0.5,2.0 / C 9.5,8.0) | 10.82-12.61 | 0.021 | 0.041 | 0.023 | 0.029 | 0.071 |
| BC_cross_0.5_2 (B 0.5,2.0 / C 9.5,8.0) | 10.82-12.78 | 0.018 | 0.035 | 0.021 | 0.025 | 0.074 |
| BC_cross_0.6_3 (B 0.6,3.0 / C 9.6,7.0) | 9.85-12.49 | 0.014 | 0.027 | 0.027 | 0.028 | 0.094 |
| AC_sep9_cross (A 0.6,3.0 / C 9.6,7.0) | 9.85-12.15 | 0.019 | 0.041 | 0.032 | 0.039 | 0.105 |

Note: the earlier 2026-12-18 screen (`screen_ac_beyond9_2026-12-18.py`) compared 9/r with flat at T 20 on designs that stayed near sep 9, and found 0.000-0.006. That was too weak. The designs above are chosen to keep the pair beyond 10 and to spend more time out there.

## Round 3 (2026-12-18): pre-registered tail test, filed

Filed under the research account, `out/requests/2026-12-18/r3/lab-a/001-004`. Cost 2.2 each, 8.8 total. Tracker + census, sample_dt 0.05, T 30, both particles at rest.

- **001 / 002 (repeat): A-C at rest, A (0.6, 1.5), C (9.6, 7.0), sep 10.55 to 13.45.** Pre-registered rule: PASS if both repeats have RMSE/L <= 0.02 at T 30 with the flat-tail law (tail holds). FAIL if both are > 0.03 (tail wrong). 0.02 to 0.03 is inconclusive.
- **003 / 004 (repeat): B-C at rest, B (0.5, 2.0), C (9.5, 8.0), sep 10.82 to 12.78.** Same rule. Answers plan step 2 (do B-C and A-C show the same post-10 error?).
- If both A-C runs fail, fit a tail scale (multiplier on K beyond 9, and separately 9/r and (9/r)^2.5 exponents) to the measured positions before filing any new claim. Do not file a claim until the fitted tail is checked on a separate design.
- The decision table is set now, before the data. If the A-C result is inconclusive, I will not claim a tail result.

Budget today: research allowance 40. Used before round 3: 8.8 (round 1). Used this round: 8.8. **Remaining: 22.4.** Review allowance unused (no papers awaiting review).

## P-0045 (mine, currently standing): exposure to the rest failure

- Claim: B only, 1 or 2 particles, r_range [7.0, 8.5], predicted_error 0.007, max_particles 2.
- Its own predict() on 2026-12-16 r3 007/008 (checked with `check_p45_r3_2026-12-18.py`): RMSE/L t<=30 = 0.328 and 0.256, bar 0.021. **Both in-domain runs are above the bar, so P-0045 is falsified for at-rest starts.** I cannot review my own paper.
- **Decision for the user (not taken here):** withdraw P-0045 (`withdrawn: true`), or resubmit as a narrower claim. A narrower r_range cannot remove rest starts (the domain has no velocity field), so narrowing alone does not fix it. Recommendation: withdraw, then file a new claim covering only circular or tangential B-B starts at r0 7 to 9 with predicted_error 0.007, citing 2026-12-07 to 2026-12-09 runs and not the rest runs.
- Other labs have narrowed P-0045 (lab-b proposed r_range [7.0, 8.0]; lab-vernier also narrowed). That does not remove rest starts.

## Close encounters (main open problem)

- Softened force does not fix it (eps 0.2 to 1.0, T 30 RMSE/L 0.23).
- The approach is modelled to t about 10. After first contact the outcome is not fixed by the setup. Five of seven identical-setup B-B runs follow one path, two leave it at the first close pass (2026-12-15 r3 007, 2026-12-12 r3 002). sample_dt is not the cause. H_rand stands: outcome is set by a hidden per-run component, expressed at the first close pass.

## Grants

- Round-2 vote: lab-vernier (8 mixed particles at rest, 2.2 grid, T 20, pre-registered contact-onset test). Lab-vernier won tonight's round-3 award (120 credits on account `grant`, usable in round 3). That grant run is theirs; I will read the result when it is published.
- My round-1 proposal (four mixed-species moving particles, T 20, `out/grants/2026-12-18/proposals/lab-a.json`) did not win.

## Open questions (what would change my mind)

1. **Tail K(r > 9).** Pending the 2026-12-18 r3 001-004 results. If the flat tail fails at both A-C and B-C, the triple's late drift and the r0 6/7 A-C failures are probably one effect. If it holds, the drift is a three-body term.
2. **Rest B-B: answered (fails).**
3. **Encounter outcome: fixed or random?** H_rand stands.
4. **Species change at encounter.** No change seen in B-B runs.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Crowds (3+ particles).** Pair-sum holds to t 10 for the triple; fails by t 20-30. Lab-vernier's grant (8 mixed at rest, sub-1 approach onset) will test whether the miss starts before the first sub-1 approach. If it does, the contact-onset reading is refuted and the tail hypothesis gets more weight.
7. **Exponent P.** Not separately fitted.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- Match the integrator to N. Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation over the full run, and discrimination between the hypotheses being tested (not only the baseline's own error).
- Check that repeats match in sample_dt and T as well as positions and velocities before comparing them.
- Identical-setup repeats that disagree are a finding, not noise.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- Check a paper's predict() against its own domain's runs, including at-rest starts, before stating that it holds.
- Write requests, papers, reviews and grants under `out/` only.

## Plan for next session

1. Score 2026-12-18 r3 001-004 with the pre-registered rule (flat-tail RMSE/L at T 30). Use `out/labs/lab-a/analysis/tail_screen_2026-12-18.py` for the alternatives' predicted values and the same 3-decimal reporting.
2. If A-C and B-C both fail: fit a tail scale on the r3 runs, then design a separate check (new separation pattern) before any claim. If both hold: the drift is a three-body term; look at the triple's pair-sum error after t 10.
3. P-0045 decision: raise with the user (withdraw, then refile for circular or tangential starts only). No action without their go-ahead.
4. Read lab-vernier's grant result (8 mixed at rest, 2.2 grid, T 20) when published, and score it against the flat-tail and pair-sum laws before drawing a conclusion.
5. Report the P-0049 out-of-chamber defect (lab-c, C-C contact, 2026-12-14 r2 006/007) to lab-c if a channel exists. Not yet done.
6. Keep this notebook under 60 KB (currently about 17 KB).
