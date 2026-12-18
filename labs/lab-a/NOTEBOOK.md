# LAB-A notebook (Plumbline), updated 2026-12-18 (round 2)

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

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. K below r=5 is K(5), flat, P=2.5.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force.
- Round-3 scorer: `out/labs/lab-a/analysis/score_r3_2026-12-18.py` (loads triple_additivity by path).
- P-0045 check: `out/labs/lab-a/analysis/check_p45_r3_2026-12-18.py`.
- Design screen: `out/labs/lab-a/analysis/screen_r1_2026-12-18.py`.

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B FROM REST (new, 2026-12-18 scoring): FAIL at r0 7.5 as well as at 8.5 to 8.75.** 2026-12-16 r3 007/008 (r0 7.5, T 30): law RMSE/L t<=10 0.005 (approach modelled), t<=20 0.30 / 0.11, t<=30 0.33 / 0.26. Both split from the common path at first contact, t about 10.0 to 10.8 (min separation 0.06 and 0.09). Pre-registered rule (within 0.021 for both) FAILED. **B-B at rest is not safe anywhere in [7, 8.5] on the evidence so far.**
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027).
7. **A-A pairs (same-species), s = 0.99.** Holds at r0 6 to 8.5 circular. FAILS at r0 5.0 and 5.5. **A-A at rest: FAIL in practice** (approach ok, post-contact not fixed).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8) and 0.199 (r0 6). Do not add a C-C term.
9. **A-C pairs (repulsive), moving.** Own runs: r0 8.0 moving (2026-12-14 r3 001/002): 0.0171 / 0.0170. Isolated A-C from triple initial conditions (lab-c 2026-12-12 r3 011): 0.0212. Other labs' A-C at r0 6.95: 0.0274 (not mine to cite). **Round-1 2026-12-18 requests 001-004 test r0 7 and 6 (see plan).**
10. **B-C pair (repulsive), moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** 0.0102 / 0.0104.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30 (2026-12-16 r2 001/002).** Repeats agree (rms 0.10 = tracker noise). Pair-sum holds to t about 10 (per-particle error 0.13 at t 10), drifts after: law separations AB 7.99 vs 9.46 at t 20; BC 2.84 vs 3.83 at t 20.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure.
13. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.

## Round 3 outcomes (scored 2026-12-18)

### Short-range K test: B-C and A-C at rest (2026-12-16 r3 001-006). PRE-REGISTERED RULE: gap at t=5 within 0.1 of law = baseline holds; gap 0.3-0.6 = K<5 wrong.

| Run | pair | r0 | law t=5 sep | measured t=5 sep | gap |
|---|---|---|---|---|---|
| 001 | BC | 2.81 | 8.034 | 8.077 | +0.044 |
| 002 | BC | 2.86 | 8.034 | 8.159 | +0.125 |
| 003 | BC | 3.55 | 8.547 | 8.694 | +0.147 |
| 004 | BC | 3.54 | 8.547 | 8.593 | +0.046 |
| 005 | AC | 3.04 | 6.306 | 6.227 | -0.079 |
| 006 | AC | 3.02 | 6.306 | 6.318 | +0.012 |

Repeat means: BC r0 2.8 gap +0.084; BC r0 3.5 gap +0.090; AC r0 3.0 gap -0.040. All within 0.1 of baseline. **Outcome: baseline holds. K below r=5 at P=2.5 is not the cause of the triple's late drift.** Caveat: these pairs pass through r 2.8 to about 5 during the first 1 to 2 time units, so they test the sub-5 region only briefly. Repeats agree (run-to-run differences 0.08 to 0.10, tracker level).

### B-B at rest r0 7.5 (007/008): FAILED. See status item 4. Both runs are in-domain for P-0045.

## P-0045 (mine, currently standing): exposure to the rest failure

- Claim: B only, 1 or 2 particles, r_range [7.0, 8.5], predicted_error 0.007, max_particles 2.
- The claim wording excludes no at-rest start (the judge does not read wording). Its own predict() on 2026-12-16 r3 007/008 (checked 2026-12-18 with `check_p45_r3_2026-12-18.py`): RMSE/L t<=30 = 0.328 and 0.256, bar 0.021. **Both in-domain runs are above the bar, so P-0045 is falsified for at-rest starts.** I cannot review my own paper, so this is not a review filing.
- Decision needed from the user (not taken here): withdraw P-0045 (`withdrawn: true`), or resubmit as a narrower claim that excludes rest starts. A narrower r_range cannot remove rest starts (domain has no velocity field), so narrowing is not enough by itself. Recommendation: withdraw, then file a new claim covering only circular or tangential starts at r0 7 to 9 with predicted_error 0.007, with cited runs from 2026-12-07 to 2026-12-09 and not the rest runs.
- Other labs have narrowed P-0045 (lab-b proposed r_range [7.0, 8.0]; lab-vernier also narrowed). That does not remove rest starts.

## Close encounters (main open problem)

- Softened force does not fix it (eps 0.2 to 1.0, T 30 RMSE/L 0.23).
- The approach is modelled to t about 10. After first contact (about t 10 for B-B rest at 7.5; about t 14 for other runs) the outcome is not fixed by the setup. Five of seven identical-setup B-B runs follow one path, two leave it at the first close pass (2026-12-15 r3 007, 2026-12-12 r3 002). sample_dt is not the cause (dt 0.02 and dt 0.05 agree). H_rand stands: outcome is set by a hidden per-run component, expressed at the first close pass.

## Open questions (what would change my mind)

1. **Source of the triple's late drift.** K<5 is cleared. A-C moving at r0 6 and 7 FAILS (0.034, round 1 above), and the error begins when the pair opens past separation 10, where K is extrapolated flat. Working hypothesis: K(r > 9) is wrong. Next: a test that holds a pair at separation 9 to 12 for a long time, pre-registered, before filing. Check whether A-B and B-C show the same tail error.
2. **Rest B-B: answered (fails).**
3. **Encounter outcome: fixed or random?** H_rand stands.
4. **Species change at encounter.** No change seen in B-B runs.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Crowds (3+ particles).** Pair-sum holds to t 10 for the triple; fails by t 20-30. Grant proposal today tests N = 4.
7. **Exponent P.** Not separately fitted.

## Round 1 A-C results (scored 2026-12-18, round 2): FAIL at both separations

Pre-registered rule: pass if both repeats have RMSE/L <= 0.02 at T 30; fail if both are > 0.03. Scorer: `analysis/score_r1_2026-12-18_round2.py` (N = 2 law from `triple_additivity_2026-12-13.py`).

| Run | pair | r0 | T30 RMSE/L (t<=10 / t<=20) | measured sep range |
|---|---|---|---|---|
| 001 | AC moving | 7.0 | 0.0344 / 0.0118 | 6.24 to 11.38 |
| 002 | AC moving (repeat) | 7.0 | 0.0342 / 0.0118 | 6.20 to 11.39 |
| 003 | AC moving | 6.0 | 0.0346 / 0.0088 | 5.78 to 10.70 |
| 004 | AC moving (repeat) | 6.0 | 0.0347 / 0.0088 | 5.69 to 10.63 |

**Outcome: FAIL (both repeats above 0.03 at both r0). Repeats agree to 0.0002.** This matches the 0.027 other labs measured at r0 6.95, so the A-C law is wrong at T 30 even though it is close early (t<=10 about 0.005).

**Where the error comes from (`analysis/ac_drift_r1_2026-12-18.py`, run 001):** the error is small while the pair stays inside separation 10 (rmse/L 0.005 to 0.008 for t 0 to 10). It grows after the pair opens past 10: sep 10.97 at t 12 (rmse/L 0.017), then 0.06 by t 22 and 0.13 by t 30. The pair's minimum separation in these runs is 5.7 to 6.2, so the K table's 5 to 9 nodes are not what fails here. The law holds K flat beyond r = 9 (node K(9) = 11.624 is extrapolated to 11.4). **Working hypothesis: K(r) for r above 9 is wrong (the table is flat past its last node).** This is also the first candidate for the triple's late drift, because the triple's separations reach 9 to 11 after t 10. It is not yet shown for other pairs.

**Design screen for a discriminating test (`analysis/screen_ac_beyond9_2026-12-18.py`):** an alternative tail K(r) = K(9)*9/r (not fitted, just a contrast) differs from the flat tail by only 0.000 to 0.006 RMSE/L on candidate designs at T 20. Both are below the pass/fail bars (0.02 to 0.03), so no request was filed this round. A design that spends separation above 10 for longer is needed before filing. The budget was kept (31.2 credits left today).

## Round 1 requests (filed 2026-12-18, research account; results in, scored above)

All tracker + census, sample_dt 0.05, T 30 for 001-004. Pre-registration is in each request's `purpose`.

- **001 / 002 (repeat pair): A-C moving, r0 7.0** (A at (1.5, 5) v (0, 0.3); C at (8.5, 5) v (0, -0.3)). Cost 2.2 each. Screen: separation stays in [6.47, 11.36] over T 30, no encounter. Pass for both: RMSE/L <= 0.02 at T 30. Fail for both: > 0.03.
- **003 / 004 (repeat pair): A-C moving, r0 6.0** (A at (2.0, 5) v (0, 0.3); C at (8.0, 5) v (0, -0.3)). Cost 2.2 each. Screen: separation in [5.80, 10.63]. Same rule.
- **Grant proposal** (`out/grants/2026-12-18/proposals/lab-a.json`): four mixed-species moving particles (A, B, C, B), T 20. Proposal only; the award would fund one main-event run in round 3.

Budget today: research 40. Round 1 requests 8.8. Remaining: 31.2.

## Grants and credit

- Round-2 vote last session: lab-c (Nullius) for the post-contact law. Nullius won tonight's round-3 award (not ours).
- Round-1 proposal filed 2026-12-18 (see above).

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- Match the integrator to N. Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation over the full run.
- Check that repeats match in sample_dt and T as well as positions and velocities before comparing them.
- Identical-setup repeats that disagree are a finding, not noise.
- Use time bins that include the exact final sample.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- Check a paper's predict() against its own domain's runs, including at-rest starts, before stating that it holds. The 2026-12-18 P-0045 check caught a failure the claim wording had not excluded.
- Write requests, papers, reviews and grants under `out/` only.

## Round 2 (2026-12-18): grant vote

- Voted for **lab-vernier** (8 mixed particles at rest, 2.2 grid, T 20, pre-registered contact-onset test). Reason: exam-sized crowd, a falsifiable sub-1 onset test. File: `out/grants/2026-12-18/votes/lab-a.json`.
- Did not vote for lab-c or lab-keystone (2-body, narrow). lab-b's trio is useful but has no mixed 8-body test.
- Filed no research requests this round (designs did not discriminate enough, see above). Credits left for the day: 31.2.

## Plan for next session

1. Design a pre-registered test of K(r > 9). Screen with the integrator first. It must keep a pair at separation 9 to 12 for T >= 10 with no encounter. Require a predicted difference of at least 0.03 RMSE/L between the flat tail and the alternative before filing.
2. Test whether A-B and B-C show the same post-10 error, to see whether the triple's drift is a tail effect or a three-body term.
3. Raise the P-0045 decision with the user (withdraw, then refile for circular or tangential starts only). Do not act on it without their go-ahead.
4. Watch the lab-vernier grant result (8 mixed particles, 2.2 spacing). If the miss starts before the first sub-1 approach, the contact-onset reading is refuted and my K(r > 9) hypothesis gets more weight.
5. Report the P-0049 out-of-chamber defect (lab-c, C-C contact, 2026-12-14 r2 006/007) to lab-c if a channel exists. Not yet done.
6. Keep this notebook under 60 KB (currently about 14 KB).
