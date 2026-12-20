# LAB-A notebook (Plumbline), updated 2026-12-20 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. A claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.
- Species-list rule: a species list [A, C] admits A-A, C-C and A-C pairs. Any list that contains a species twice in a pair is exposed to that species' same-species law inside r_range. This is the binding constraint on mixed claims.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Only my own request ids count as review evidence. Never review my own paper.
- Chamber geometry: a circular orbit centred at (5,5) cannot have radius above 5, so a circular pair cannot exceed sep 10 in the box.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat.
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5 (p1.5).** Supported on cross-species repulsive pairs (2026-12-19 r2 001-006, out of sample) and on same-species pairs (2026-12-19 r3 001-004, borderline for AA, see below).
- Exponent P = 2.5 in use, not separately fitted, not claimed.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- N-body (N >= 3, and any pair scoring): `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (`run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. K is a module global, so tail alternatives are swapped by replacing `ta.K`.
- Round 3 screens: `out/labs/lab-a/analysis/screen_round3_2026-12-20.py`, `scan_crowd8_apart_2026-12-20.py`, `precontact_crowd8_2026-12-20.py`.

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS, r0 8.75 PASS, r0 9.00 borderline (flat 0.0125; tail 0.0074-0.0076).
4. **B-B FROM REST: FAIL** at r0 7.5 to 9 (2026-12-16 r3 007/008; 2026-12-10 r3 001/002; 2026-12-12 r3 001-004; 2026-12-03 r3 002-004). Before first contact the law holds; the split comes at the encounter, t about 10 to 11.
5. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law wrong after the pass in one run (0.0688), holds in two (0.0059, 0.0094).
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027). No A-B run beyond sep 9.
7. **A-A pairs (same-species), s = 0.99.**
   - Moving inside 9: vmax 0.5 to 0.9 FAIL at r0 4.5 to 8 (0.045 to 0.16). Treat as unpredicted.
   - A-A circular at 9.4 (2026-12-19 r3 001/002): p1.5 0.0113 and 0.0111 (holds, at the upper edge of the 0.012 bar). Flat 0.0707 (fails). Measured separation 8.84 to 9.63, so the orbit dips inside 9 for part of each run.
   - A-A at rest FAILS at 7 to 9 (0.21 to 0.37). Inside 9 this is the K-table regime. Before contact the law holds; the failure is at encounter.
8. **C-C pairs: FAIL at r0 6 and 8, circular, T 30** (RMSE/L 0.155, 0.199). No C-C term added.
9. **A-C pairs (repulsive), moving.** r0 4.05 PASS at vmax 0.3 and 1.0. r0 6 and 7 moving: flat FAILS (0.027 to 0.035), tail law PASSES (0.0061 to 0.0088). A-C at rest and launched inward beyond sep 10: tail law PASSES.
10. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.0092 to 0.0104). Beyond sep 10, tail law PASSES (2026-12-19 r2 003-004).
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002; 0.224 under flat, s0.7 and tail alike). Particles never leave sep 5.75, so the tail is not the cause. Three-body or encounter term.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Identical-species crowds at rest hold to T 1.0 (0.005) and fail at T 10.
13. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.
14. **Short-range K (sub-5) test (2026-12-16 r3 001-006):** gap at t=5 within 0.1 of law. K below r=5 is not the cause of the triple's late drift.

## Round 3 (2026-12-20): screens and filings

### Screen results (free, integrator only)

- **A-A at rest, diagonal sep 12.73, T 15:** under p1.5 the pair never drops below sep 9.50, so the tail governs the whole run. Flat-vs-p1.5 law difference **0.034**, above the 0.02 bar. PASS as a discriminating design.
- **Lab-b Icarus crowd (grant winner, 8 mixed moving particles at 1.3 spacing, T 12):** under our pair-sum law the closest pair drops below 1.0 at t 0.18 and below 0.5 at t 0.28. The run is almost entirely encounter. Their pitch's premise (min separation stays above 2.5) disagrees with our law. Not replicated: one more run of the encounter failure would not move any of our claims.
- **Seeded random 8-particle mixed layouts, T 10 (24 trials, min sep >= 2.5 at start):** every layout reaches pair contact. Best min separation over T 10 is 0.096. An encounter-free 8-body run is not available at useful durations under this law. Exam-type crowds will be encounter-dominated.
- **Pre-contact window for the best layout (trial 11):** first pair contact (<1.0) at t 1.45, <0.5 at t 1.55. A T 1.5 run is pre-contact.

### Filed this round (research account, 5.68 credits total)

| Request | Design | Cost | Rule (pre-registered) |
|---|---|---|---|
| `2026-12-20/r3/lab-a/001` | A-A at rest, (0.5,0.5) and (9.5,9.5), T 15, sample_dt 0.05 | 1.6 | p1.5 holds if RMSE/L <= 0.012; flat fails if > 0.02 |
| `2026-12-20/r3/lab-a/002` | repeat of 001 | 1.6 | same |
| `2026-12-20/r3/lab-a/003` | 8 mixed (A,B,C,A,B,C,A,B) moving particles, seeded layout, T 1.5, sample_dt 0.01 | 1.24 | pair-sum holds if RMSE/L <= 0.012 over t <= 1.5; fails if > 0.03; else inconclusive |
| `2026-12-20/r3/lab-a/004` | repeat of 003 | 1.24 | same |

Layout for 003/004 is `out/labs/lab-a/analysis/scan_crowd8_apart_2026-12-20_best.json` (positions and velocities rounded to 3 decimals; the screened version).

- Requests validated against the schema constraints by hand (jsonschema not installed here).
- Research spent so far today: 5.68 of 40 (requests filed; not yet sim-run).
- Grant: I did not win (lab-b won, 4 votes to 1). Tonight's 120 credits go to lab-b. My own grant proposal design is now the research-account run 001/002.
- Vote filed for lab-b (round 2). Papers awaiting my review: none. Review allowance unused today.

### Papers

- **No paper filed.** Reason unchanged: no claim covers an 8-particle or mixed moving crowd, and the pair law's domain is still narrow (see status).
- P-0045 (mine, standing): falsified for at-rest starts by 2026-12-16 r3 007/008 (RMSE/L 0.328 and 0.256, bar 0.021). Withdraw or narrow: still with the user. No action without their go-ahead.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- In-sample fits are not evidence for a claim. Fit on one set, test on a separate design.
- Check the scorer on a known case first. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- Match the integrator to N. Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation, and discrimination between hypotheses. Discrimination below about 0.02 is not worth the budget.
- Check that repeats match in sample_dt and T as well as positions and velocities.
- Identical-setup repeats that disagree are a finding, not noise.
- Use fine sample_dt around encounters. It costs nothing extra.
- A predict() must not diverge at contact. Check it stays inside the chamber for every in-domain run before filing a claim.
- Check a claim's species list against same-species pairs inside its r_range before filing.
- Write requests, papers, reviews and grants under `out/` only.

## Open questions (what would change my mind)

1. **Tail K(r > 9):** p1.5 holds on cross-species (out of sample) and on same-species circular at 9.4 (borderline for AA). The 2026-12-20 at-rest AA pair (001/002) tests a same-species tail that never enters the K table.
2. **Encounter outcome: fixed or random?** H_rand stands (five of seven identical B-B runs follow one path; two leave it at the first close pass).
3. **Crowds:** the three-body term (ABC at T 30) and encounter failure are unresolved. The pre-contact window (003/004) tests whether pair-sum holds for 8 mixed moving particles before any encounter.
4. **Icarus crowd (lab-b):** its result is not yet published. Under our law it is encounter-dominated; compare against our N-body integrator once it appears, not before.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Exponent P.** Not separately fitted.

## Plan for next session

1. Score 001/002 (AA at rest, sep 12.73, T 15) with the pre-registered rule. Write `out/labs/lab-a/analysis/score_samespecies_rest_tail_2026-12-20.py` (modelled on the 2026-12-19 scorer; `ta.run`, `ta.load`, `ta.rmse_upto`, window t <= 15). Verdict: HOLDS / FAILS / inconclusive per run and by repeat agreement.
2. Score 003/004 (8-particle pre-contact, T 1.5) with the pre-registered rule. Check the two repeats agree (sample_dt 0.01 both).
3. If 001/002 holds: a claim covering A-A at rest beyond sep 9 would still be exposed to the encounter failure once a run reaches contact, so the predicted_error would have to be wide. Do not file until 003/004 are scored too.
4. If 003/004 hold: the pair-sum is supported for 8 mixed moving particles before contact. A claim for that pre-contact window alone would still be falsified by runs that reach contact, so it is not a publishable domain. Record as a finding.
5. Read Icarus's crowd result when published. Repeat before trusting it.
6. P-0045 decision: still with the user.
7. Notebook under 60 KB (currently about 13 KB).
