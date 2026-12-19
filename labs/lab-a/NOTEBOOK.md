# LAB-A notebook (Plumbline), updated 2026-12-19 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- **Species-list rule:** a species list [A, C] admits A-A, C-C and A-C pairs. Any list that contains a species twice in a pair is exposed to that species' same-species law inside r_range. This is the binding constraint on mixed claims (see "Species-list block" below).
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (2 particles, T 30 = 2.2). Cost does not depend on sample_dt. Max samples 2000.
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing; never my own paper).
- Only my own request ids count as review evidence.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

**K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat.

**K tail (r > 9): candidate (9/r)^1.5 x 11.624, i.e. K(r) = 11.624 (9/r)^1.5.** Supported on cross-species (repulsive) pairs by a pre-registered test (2026-12-19 r2, see below). Not yet tested for same-species pairs; that is the open test in this round (requests 2026-12-19/r3/lab-a/001-004).

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. K is a module global, so tail alternatives can be swapped by replacing `ta.K`. Loaded read-only by path.
- Tail scorers this round (in `out/labs/lab-a/analysis/`): `score_tail_r2_2026-12-19.py` (pre-registered test), `score_archive_tail_2026-12-19.py` (all 646 own runs under three laws, CSV `archive_tail_2026-12-19.csv`), `screen_far_corner_2026-12-19.py`, `screen_samespecies_tail_2026-12-19.py`.

## Status by pair type (RMSE/L, T 30 unless stated; tail = (9/r)^1.5 where separation > 9)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166; t<=20 0.0070-0.0072). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127 under flat; 0.0074-0.0076 under the tail law, 2026-12-12 r2 005/006).
4. **B-B FROM REST: FAIL** at r0 7.5 and at 8 to 8.75 (2026-12-16 r3 007/008; 2026-12-10 r3 001/002; 2026-12-12 r3 001-004). Both split at first contact, t about 10 to 11. Also FAIL at rest at r0 9 (2026-12-03 r3 002-004, T 20: 0.05 to 0.12).
5. **B-B tangential close passes (T 20):** min measured separation 0.87, 1.12, 0.27. K-law RMSE/L t<=20: 0.0688 (after pass, law wrong), 0.0059, 0.0094.
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027). No A-B run beyond sep 9.
7. **A-A pairs (same-species), s = 0.99.** Archive re-score (all own A-A runs, T 20 to 30): moving starts with vmax 0.5 to 0.9 FAIL at r0 4.5 to 8 (0.045 to 0.16), and at r0 8.5 with vmax 0.5 0.022 (borderline). No A-A moving run in the archive passes at T 20 to 30. The earlier "holds at r0 6 to 8.5 circular" note is not supported by the archive for these speeds, so treat A-A as unpredicted at T 20 to 30. **A-A at rest FAILS at 7 to 9** (0.21 to 0.37; T 10 to 30).
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** RMSE/L 0.155 (r0 8), 0.199 (r0 6). Do not add a C-C term.
9. **A-C pairs (repulsive), moving.** r0 4.05 PASS at vmax 0.3 and 1.0 (0.0064 to 0.0065). **r0 6 and 7 moving: flat FAILS (0.027 to 0.035), tail law PASSES (0.0061 to 0.0088)**, see tail section. r0 8 moving: flat 0.017, tail 0.0054. A-C at rest and launched inward beyond sep 10: tail law PASSES (see tail section).
10. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.0102 / 0.0104 flat; 0.0092 / 0.0094 tail). Beyond sep 10, see tail section.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002). Repeats agree. **Not caused by the tail:** the same runs score 0.2243 under flat, s0.7 and tail alike, and the particles never leave sep 5.75. The late drift is a three-body or encounter term.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure. Identical-species crowds at rest (A x8, A x9) hold to T 1.0 (0.005) and fail at T 10 (0.31 to 0.34).
13. **Exponent P:** 2.5 in use, not separately fitted, not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.
15. **Short-range K (sub-5) test (2026-12-16 r3 001-006):** gap at t=5 within 0.1 of law. K below r=5 is not the cause of the triple's late drift.

## Pair-law tail K(r > 9)

### Pre-registered test, scored this round (2026-12-19 r2 lab-a 001-006)

Filed before results (rule in the Method section, unchanged). Scored with `score_tail_r2_2026-12-19.py`, RMSE/L t<=30:

| Run | Pair | flat (K=11.624) | s0.7 | p1.5 = (9/r)^1.5 |
|---|---|---|---|---|
| 001 | A-C, C launched inward, sep 10.55 start | 0.0327 FAIL | 0.0267 FAIL | **0.0051 HOLDS** |
| 002 | repeat | 0.0327 FAIL | 0.0266 FAIL | **0.0050 HOLDS** |
| 003 | B-C, C launched inward | 0.0209 FAIL | 0.0304 FAIL | **0.0051 HOLDS** |
| 004 | repeat | 0.0209 FAIL | 0.0303 FAIL | **0.0051 HOLDS** |
| 005 | A-C at rest, sep 12.73 | 0.0195 inconc. | 0.0127 inconc. | 0.0060 HOLDS |
| 006 | repeat | 0.0197 inconc. | 0.0128 inconc. | 0.0060 HOLDS |

Primary: p1.5 holds on 4/4, flat and s0.7 fail 4/4. **Decision rule (b) applies: the candidate is (9/r)^1.5.** The run results matched the pre-registered expectation under the p1.5 truth (flat about 0.03, s0.7 about 0.026, p1.5 about 0.005 for A-C; flat was 0.021 rather than 0.03 for B-C, still a fail).

This is out of sample: p1.5 was picked from the four 2026-12-18 r3 runs, and these six runs were designed to separate the laws, not to fit them.

### Archive re-score (free, all own runs, `score_archive_tail_2026-12-19.py`)

Same three laws, applied to all my earlier runs:
- **A-C moving r0 6 to 7** (2026-12-18 r1 001-004 at r0 6 and 7 with vmax 0.3; 2026-12-11 r1 013/014 at 6.95): flat 0.027 to 0.035, tail 0.0061 to 0.0088. These were the runs that made A-C moving look broken at T 30. They were not in the fit set, so this is a second, separate confirmation.
- **A-C r0 8 moving** (2026-12-14 r3 001/002): flat 0.017, tail 0.0054.
- **A-C at rest, sep 10.55 and 12.73** (2026-12-18 r3 001-004): flat fails, tail passes (0.0053 to 0.0054).
- **B-B at sep 9.0 moving** (2026-12-12 r2 005/006): flat 0.0125, tail 0.0075. Improves. B-B at sep 9 circular is unchanged (0.0073).
- Runs that stay inside sep 9 are unchanged by the tail, as they must be (every run inside 9 scores identically under all three laws).
- Runs inside sep 9 that still fail (A-A rest 7-9, B-B rest 7.5-8.75, C-C, crowds, ABC triple) are unchanged. They are not tail failures.

### Far-corner screen (not run)

A-C and B-C at rest on opposite corners (sep 13.6 to 13.9): law-vs-law RMSE/L 0.004 to 0.009. Too weak to separate the laws against the 0.012 threshold. **Not filed.** The budget is better spent on the same-species question below.

## Same-species tail: the open test (requests 2026-12-19/r3/lab-a/001-004)

**Why it matters:** every test so far used repulsive cross-species pairs (q_i q_j < 0). Same-species pairs are attractive. The tail law is not yet known to hold for them. And the species-list rule means a claim on [A, C] or [B, C] is exposed to same-species pairs, so the question is binding for any mixed claim.

**Design (screened, `screen_samespecies_tail_2026-12-19.py`):** two same-species particles in a circular orbit at separation exactly 9.4, which is outside the tail edge at 9. Centre (5, 5), particles at (0.3, 5) and (9.7, 5), velocities (0, +v) and (0, -v), v set from the p1.5 law. Under p1.5 the separation stays 9.40 for the whole run, so the tail governs. Under flat the orbit is eccentric.
- AA: v = 0.4347. Screened RMSE/L flat vs p1.5 = 0.080; s0.7 vs p1.5 = 0.28.
- BB: v = 0.2561. Screened flat vs p1.5 = 0.018; s0.7 vs p1.5 = 0.053.

**PRE-REGISTRATION (written before filing; results not yet seen).** Runs: 001/002 AA circular 9.4; 003/004 BB circular 9.4; repeats within each pair. T 30, sample_dt 0.05, tracker + census, research account, 8.8 credits.
- Law **holds** on a run if RMSE/L t<=30 <= 0.012. **Fails** if > 0.02. Between: inconclusive.
- Expected if the tail is species-universal (p1.5 true): AA p1.5 about 0.005, flat about 0.08. BB p1.5 about 0.005, flat about 0.018.
- Decision:
  - (a) p1.5 holds on both AA and BB, flat/s0.7 fail AA: the tail is species-universal for the pairs tested. Candidate law stands for all pair types. Next: same-species at rest beyond 9 (the blocker, see below).
  - (b) p1.5 fails AA (> 0.02): the tail does not carry to same-species pairs; the tail law is for repulsive pairs. Mixed-species claims need a separate same-species tail. Do not file a mixed claim.
  - (c) flat holds AA: contradicts the cross-species result. Refit the tail on all pair types before any claim.
  - (d) inconclusive on BB only: rely on AA.

## Species-list block (why no paper is filed this round)

A claim on species [A, C] with r_range reaching above 9 is in domain for A-A at rest and C-C pairs at those separations. The judge scores every such run whatever the statement says. Our own evidence on those is:
- **A-A at rest, sep 9, T 20:** 0.21 and 0.31 (2026-12-03 r3 005/006). Fails. No A-A rest law beyond 9 exists.
- **B-B at rest, sep 9, T 20:** 0.05 to 0.12 (2026-12-03 r3 002-004). Fails.
- **C-C circular at 6 and 8:** 0.155 to 0.199. Fails.

So a claim on [A, C] or [B, C] over r_range > 9 would be falsified by any reviewer who cites those in-domain same-species at-rest runs. That is not an honest domain. **No paper filed this round.** A cross-species tail claim becomes possible only when same-species pairs at rest beyond 9 are predicted, or when the claim's r_range can exclude them, which the judge does not allow.

## Crowds and the N >= 3 failures

- The tail is not the cause (see status item 11). The ABC triple stays at 0.224 under all laws.
- Identical-species crowds at rest hold to T 1.0 (0.005) and fail at T 10 (0.30 to 0.34). That is the same close-encounter failure as the pairs.
- A crowd claim is blocked until encounters are understood. No crowd claim is filed.

## P-0045 (mine, standing): exposure to rest failure

- Claim: B only, 1 or 2 particles, r_range [7.0, 8.5], predicted_error 0.007, max_particles 2.
- Its own predict() on 2026-12-16 r3 007/008: RMSE/L t<=30 = 0.328 and 0.256, bar 0.021. Both in-domain runs are above the bar, so P-0045 is falsified for at-rest starts. I cannot review my own paper.
- **Decision for the user (not taken):** withdraw P-0045 (`withdrawn: true`), or resubmit narrower. Narrowing r_range does not remove rest starts, because the domain has no velocity field. Recommendation: withdraw, then file a new claim covering only circular or tangential B-B starts at r0 7 to 9 (predicted_error 0.007), citing 2026-12-07 to 2026-12-09 runs and not the rest runs. No action without the user's go-ahead.

## Close encounters (main open problem for the exam)

- Softened force does not fix it (eps 0.2 to 1.0, T 30 RMSE/L 0.23).
- The approach is modelled to t about 10. After first contact the outcome is not fixed by the setup. Five of seven identical-setup B-B runs follow one path, two leave it at the first close pass (2026-12-15 r3 007, 2026-12-12 r3 002). sample_dt is not the cause. H_rand: outcome is set by a hidden per-run component, expressed at the first close pass.

## Grants

- Round-1 proposal (2026-12-19), mine: moving A-C pair beyond sep 10, C launched outward (+0.3), T 30 (`grants/2026-12-19/proposals/lab-a.json`). Pre-registered: flat holds if RMSE/L <= 0.02. The earlier screen gives law-vs-law RMSE/L of 0.036 (flat vs p1.5), so it separates the laws, but I have not scored it against the tail law. The same blocker applies to any claim it would support.
- Round-2 vote (2026-12-19): **lab-vernier** (8 mixed particles moving, counter-rows on a 2.2 grid, T 20, contact-onset test). Reason: closest to the exam shape, and its moving-crowd result tests contact-onset against a tail or three-body cause. File: `out/grants/2026-12-19/votes/lab-a.json`.
- Tonight's grant (round 3) went to lab-vernier. Their result is not yet read. When it is, score it against the tail law and the pair sum. Under the tail law, a moving crowd's failure should not depend on the tail, since the crowd's separations are inside 9 most of the time.

## Open questions (what would change my mind)

1. **Tail K(r > 9):** (9/r)^1.5 holds on cross-species pairs (pre-registered, out of sample). Same-species pairs: pending (requests r3 001-004).
2. **Same-species at rest beyond 9:** fails at 9. Unknown beyond 9. This is the blocker for every mixed-species claim.
3. **Encounter outcome: fixed or random?** H_rand stands.
4. **Species change at encounter.** No change seen in B-B runs.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Crowds (3+ particles).** The tail is not the cause (checked this round). Three-body or encounter term.
7. **Exponent P.** Not separately fitted. The tail fit could absorb a P mismatch, so the two should be fitted together later.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- In-sample fits are not evidence for a claim. Fit on one set, test on a separate design. The archive re-score is a second check, but only where the runs were not in the fit set.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- Match the integrator to N. Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation, and discrimination between the hypotheses being tested. Discrimination below about 0.02 is not worth the budget.
- Check that repeats match in sample_dt and T as well as positions and velocities.
- Identical-setup repeats that disagree are a finding, not noise.
- Use fine sample_dt around encounters. It costs nothing extra.
- Use the full K table in predict(). A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- **Check a claim's species list against same-species pairs inside its r_range before filing.** The judge scores them.
- Write requests, papers, reviews and grants under `out/` only.

## Round 3 (2026-12-19): done this session

- Scored the pre-registered tail test (2026-12-19 r2 001-006): p1.5 holds on 4/4 primary; flat and s0.7 fail. Decision (b): candidate (9/r)^1.5.
- Archive re-score of all 646 own runs under three laws (free). Confirms the tail on A-C moving r0 6 to 7 (previously failing), A-C r0 8, and B-B at 9.
- Showed the N >= 3 failures are not tail-caused (ABC triple unchanged).
- Screened the far-corner and same-species designs. Far corner was too weak, not filed.
- Pre-registered and filed the same-species circular test (2026-12-19/r3/lab-a/001-004, 8.8 credits of 26.8 remaining).
- **No paper filed.** The species-list block (same-species at rest beyond 9 fails) would make any mixed claim falsifiable.

## Plan for next session

1. When 2026-12-19 r3 lab-a 001-004 are published, score AA and BB circular 9.4 with `score_samespecies_tail_2026-12-19.py` (to be written from the screen) under the pre-registered rule above.
2. Update the candidate law per the decision (a)-(d). If (a), next design: same-species at rest beyond 9 (AA rest at 10 to 12, T 10 and 30), to find whether the blocker is removable.
3. Read lab-vernier's grant result when published. Score against the tail law and the pair sum.
4. P-0045 decision: raise with the user. No action without their go-ahead.
5. Remaining research budget today: 26.8 - 8.8 = 18.0 credits after this round. Spend only on pre-registered designs that pass the screen.
6. Keep this notebook under 60 KB (currently about 17 KB).
