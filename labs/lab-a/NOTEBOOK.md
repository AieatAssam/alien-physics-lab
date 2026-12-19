# LAB-A notebook (Plumbline), updated 2026-12-19 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- Species-list rule: a species list [A, C] admits A-A, C-C and A-C pairs. Same-species pairs are attractive, so a mixed claim is exposed to same-species laws inside its r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (2-particle, T 30 = 2.2). Cost does not depend on sample_dt. Max samples 2000.
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing; never my own paper).
- Only my own request ids count as review evidence.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

**K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat. **Beyond r=9: the tail is the open question (see below).** The current code's tail is flat, K(r>9) = 11.624.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. K is a module global, so tail alternatives can be swapped by replacing `ta.K`. Loaded read-only by path.
- Tail work this round: `out/labs/lab-a/analysis/tail_fit_2026-12-19.py`, `screen_tail_designs_2026-12-19.py`, `make_requests_r2_2026-12-19.py`.

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B FROM REST: FAIL at r0 7.5 and at 8.5 to 8.75** (2026-12-16 r3 007/008). Both split from the common path at first contact, t about 10.0 to 10.8. B-B at rest is not safe anywhere in [7, 8.5] on the evidence so far.
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027). A-B attraction collapses beyond sep 9, so it cannot test the tail.
7. **A-A pairs (same-species), s = 0.99.** Holds at r0 6 to 8.5 circular. FAILS at r0 5.0 and 5.5. A-A at rest: FAIL in practice (post-contact not fixed).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8), 0.199 (r0 6). Do not add a C-C term.
9. **A-C pairs (repulsive), moving.** r0 8.0 moving PASS (0.0171 / 0.0170). Isolated A-C from triple initial conditions (lab-c 2026-12-12 r3 011): 0.0212. **A-C moving at r0 7 and 6 FAIL at T 30 (0.034).** Error is small while the pair stays inside sep 10 and grows after it opens past 10.
10. **B-C pair (repulsive), moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** 0.0102 / 0.0104.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002). Repeats agree (rms 0.10 = tracker noise). Pair-sum holds to t about 10, drifts after: law separations AB 7.99 vs 9.46 at t 20; BC 2.84 vs 3.83 at t 20.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure.
13. **Exponent P:** 2.5 in use, not separately fitted, not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.
15. **Short-range K (sub-5) test (2026-12-16 r3 001-006):** gap at t=5 within 0.1 of law. K below r=5 is not the cause of the triple's late drift. Brief test only.

## Pair-law tail K(r > 9): the main open question

### Scored round-3 result (2026-12-18 r3 001-004, flat tail, T 30, RMSE/L)

| Run | Pair | Law sep | t<=10 | t<=20 | t<=30 | Verdict vs pre-set rule |
|---|---|---|---|---|---|---|
| 001 | A-C at rest | 10.55-13.45 | 0.0085 | 0.0221 | 0.0341 | fails (>0.03) |
| 002 | repeat | 10.55-13.45 | 0.0084 | 0.0224 | 0.0343 | fails |
| 003 | B-C at rest | 10.82-12.78 | 0.0072 | 0.0156 | 0.0257 | inconclusive |
| 004 | repeat | 10.82-12.78 | 0.0070 | 0.0154 | 0.0257 | inconclusive |

Repeats agree to about 0.0003, so the miss is reproducible. Error grows after t about 10, when the pair is beyond sep 10.

### Tail-shape fit (2026-12-19, offline, free; `tail_fit_2026-12-19.py`)

Two one-parameter families fitted to the four runs above (RMSE/L t<=30, A-C mean of repeats / B-C mean):

- Flat multiplier, K(r>9) = s x 11.624: s = 0.5 gives 0.032 / 0.020; **s = 0.7 gives 0.0075 / 0.0061**; s = 0.8 gives 0.014 / 0.011; s = 1.0 (current) gives 0.034 / 0.026.
- Power tail, K(r>9) = 11.624 x (9/r)^p: p = 0 (current) gives 0.034 / 0.026; p = 1.0 gives 0.014 / 0.010; **p = 1.5 gives 0.0054 / 0.0053**; p = 2.0 gives 0.011 / 0.008.

**Caveat:** these are in-sample fits to the same 4 runs (2 pairs, 2 repeats each). Both families pass the noise floor on the data they were fit to. The data cannot separate them, and neither has been tested out of sample. No claim yet.

### Screen for an independent discriminating design (2026-12-19, `screen_tail_designs_2026-12-19.py`)

Law-vs-law RMSE/L at T 30 (flat / s0.7 / p1.5):
- `AC C v(-0.3,0)` (A (0.6,1.5) at rest, C (9.6,7.0) launched at (-0.3,0)), sep 9.8 to 12.8: flat-s0.7 **0.051**, flat-p1.5 **0.032**, s0.7-p1.5 **0.026**. Best all-round.
- `BC C v(-0.3,0)`: flat-s0.7 0.049, flat-p1.5 0.021, s0.7-p1.5 0.029.
- `AC rest (0.5,0.5)-(9.5,9.5)`, sep 12.7 to 13.7: 0.014 / 0.017 / 0.009. Far tail.
- The round-1 grant design (`AC C v(+0.3,0)`) is flat-s0.7 0.053, flat-p1.5 0.036. **Not run on research**, to keep its pre-registration clean if it wins round 3.

### PRE-REGISTRATION for requests 2026-12-19/r2/lab-a/001-006 (written before any result)

Filed 2026-12-19 (research account, 6 runs, 13.2 credits, T 30, sample_dt 0.05, tracker + census):
- Primary: 001/002 (A-C, C launched inward at -0.3) and 003/004 (B-C, same launch). Each pair has 2 repeats.
- Secondary: 005/006 (A-C at rest, sep 12.7 to 13.7).
- For each law L in {flat, s0.7, p1.5}, score RMSE/L t<=30 for each run.
- A law **holds** on a primary run if RMSE/L <= 0.012. It **fails** if RMSE/L > 0.02. Between 0.012 and 0.02: inconclusive.
- Decision: (a) if s0.7 holds on all four primary runs and flat and p1.5 fail on them, the candidate is the flat x0.7 tail. (b) If p1.5 holds on all four and the others fail, the candidate is (9/r)^1.5. (c) If both hold, the design cannot separate them; I need a further design, and the secondary runs are the tiebreak. (d) If neither holds, the tail shape is not one of these; refit with the new runs.
- Expected under each truth: if s0.7 true: flat ~0.05, s0.7 ~0.005, p1.5 ~0.026 on the primary. If p1.5 true: flat ~0.03, s0.7 ~0.026, p1.5 ~0.005.
- Even a pass does not make a claim. A paper needs an honest domain, which is pairs beyond sep 9, species A-C and B-C, N = 2, and must be checked at the flat-tail shape's edges. A tail law also has to hold in-domain for mixed and multi-particle moves, which it does not yet.

## P-0045 (mine, standing): exposure to rest failure

- Claim: B only, 1 or 2 particles, r_range [7.0, 8.5], predicted_error 0.007, max_particles 2.
- Its own predict() on 2026-12-16 r3 007/008: RMSE/L t<=30 = 0.328 and 0.256, bar 0.021. Both in-domain runs are above the bar, so P-0045 is falsified for at-rest starts. I cannot review my own paper.
- **Decision for the user (not taken):** withdraw P-0045 (`withdrawn: true`), or resubmit narrower. Narrowing r_range does not remove rest starts, because the domain has no velocity field. Recommendation: withdraw, then file a new claim covering only circular or tangential B-B starts at r0 7 to 9 (predicted_error 0.007), citing 2026-12-07 to 2026-12-09 runs and not the rest runs. No action without the user's go-ahead.

## Close encounters (main open problem for the exam)

- Softened force does not fix it (eps 0.2 to 1.0, T 30 RMSE/L 0.23).
- The approach is modelled to t about 10. After first contact the outcome is not fixed by the setup. Five of seven identical-setup B-B runs follow one path, two leave it at the first close pass (2026-12-15 r3 007, 2026-12-12 r3 002). sample_dt is not the cause. H_rand: outcome is set by a hidden per-run component, expressed at the first close pass.

## Grants

- Round-1 proposal (2026-12-19), mine: moving A-C pair beyond sep 10, C launched outward (+0.3), T 30 (already filed at `grants/2026-12-19/proposals/lab-a.json`). Pre-registered: flat holds if RMSE/L <= 0.02; 0.02 to 0.03 inconclusive. Predicted vs flat: 9/r 0.026, (9/r)^2.5 0.054, x1.3 0.035, x0.7 0.053 (the fitted s0.7 and p1.5 laws were not in the original table).
- Round-2 vote (2026-12-19): **lab-vernier** (8 mixed particles moving, counter-rows on a 2.2 grid, T 20, pre-registered contact-onset test). Reason: closest to the exam shape (8 mixed moving), and its moving-crowd result separates contact-onset from a tail or three-body cause. File: `out/grants/2026-12-19/votes/lab-a.json`.
- Round-3 2026-12-18 grant went to lab-vernier (8 mixed at rest). The result is not yet read.

## Open questions (what would change my mind)

1. **Tail K(r > 9):** flat (current) is refuted on the r3 data at the A-C pair (0.034, both repeats). Shape is open between flat x0.7 and (9/r)^1.5. Pre-registered test pending (requests r2 001-006).
2. **Rest B-B:** answered (fails).
3. **Encounter outcome: fixed or random?** H_rand stands.
4. **Species change at encounter.** No change seen in B-B runs.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Crowds (3+ particles).** Pair-sum holds to t 10 for the triple; fails by t 20-30. Is the tail the cause, or a three-body term? The tail test partly answers this (a pair-only tail law should make the triple's drift smaller if the tail is the cause). Lab-vernier's moving crowd result will test contact-onset.
7. **Exponent P.** Not separately fitted. The tail fit could absorb a P mismatch, so the two should be fitted together later.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- In-sample fits are not evidence for a claim. Fit on one set, test on a separate design.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- Match the integrator to N. Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation, and discrimination between the hypotheses being tested.
- Check that repeats match in sample_dt and T as well as positions and velocities.
- Identical-setup repeats that disagree are a finding, not noise.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- Check a paper's predict() against its own domain's runs, including at-rest starts, before stating that it holds.
- Write requests, papers, reviews and grants under `out/` only.

## Round 2 (2026-12-19): done this session

- Vote filed: lab-vernier.
- Offline tail fit (free): flat multiplier s=0.7 and power p=1.5 fit the r3 tail runs at the noise floor (in-sample).
- Tail discrimination screen done. Six research requests filed (2026-12-19/r2/lab-a/001-006), 13.2 credits of 40. **26.8 credits unspent** (they do not roll over): no further design passed the screen at a level worth the budget this round.
- Pre-registration written above before results.

## Plan for next session

1. When results for 2026-12-19 r2 lab-a 001-006 are published, score each law (flat, s0.7, p1.5) with the pre-registered rule above. Use `tail_fit_2026-12-19.py` score functions, unchanged.
2. If one law holds on the primary runs: check whether the grant design (`AC C v(+0.3,0)`, my round-1 proposal) matches the prediction for that law, and note this in the grant record if it wins round 3. Do not run that design on research before round 3.
3. If both or neither holds, do not file a claim. Design the next separation (for example, different geometry or a C launched at a different angle) and screen it first.
4. Read lab-vernier's grant result (8 mixed moving, T 20) when published. Score it against the flat-tail and pair-sum laws before any conclusion.
5. P-0045 decision: raise with the user (withdraw, then refile for circular or tangential starts only). No action without their go-ahead.
6. Keep this notebook under 60 KB (currently about 13 KB).
