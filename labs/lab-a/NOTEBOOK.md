# LAB-A notebook (Plumbline), updated 2026-12-16 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **So a claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- **Species-list rule.** Species list [A, C] admits A-A, C-C and A-C pairs. Every same-species pair is attractive (like sign). A mixed claim is exposed to the same-species laws inside its r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (checked: 2 particles, T 30 = 2.2; 2 particles, T 20 = 1.8). **Cost does not depend on sample_dt**, so fine sampling around an encounter is free. Max samples 2000 (duration / sample_dt).
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing).

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C and B-C (opposite sign) repel. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators (use the one matching N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). It clamps r at 0.5 in the force. Scorers that vary the law import it and monkeypatch `accel`.
- Encounter scorer: `labs/lab-a/analysis/score_r3_2026-12-15_encounter.py` (run 2026-12-16, results below).

Status by pair type (RMSE/L, T 30 unless stated):

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (2026-12-15 r2 007/008: 0.0168 / 0.0166; t<=20 0.0070-0.0072). Margin to bar 0.02 is thin and error grows after t 20. Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B from rest or radially inward, r0 8.5 to 8.75: FAIL at T 30 (2026-12-12 r3 001-006; RMSE/L 0.21-0.26).** The pair collapses. Detail in "Close encounters" below.
5. **B-B tangential close passes (new 2026-12-16 scoring of 2026-12-15 r3 001-006, T 20):** min measured separation 0.87 (S1), 1.12 (S2), 0.27 (S3). K-law RMSE/L t<=20: 0.0688 (S1, after the pass, law wrong), 0.0059 (S2), 0.0094 (S3). Repeat pairs agree to noise throughout (see encounter section).
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).
7. **A-A pairs (same-species), s = 0.99 hack.** Holds at r0 6 to 8.5 circular (table below). **FAILS at r0 5.0 and 5.5.** Radial and at-rest A-A untested.
8. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30.** 2026-12-15 r2 005/006 (r0 8, 0.4203): RMSE/L 0.155. 009/010 (r0 6, 0.5801): RMSE/L 0.199. Repeats agree, so the failure is reproducible. Magnitude scan (`scan_cc_scale_2026-12-15.py`): no single C-C multiplier fits both radii. Do not add a C-C term.
9. **A-C pairs, r0 4 to 8.** Moving, r0 4 to 7, T 30 (P-0048 / P-0049): RMSE/L 0.0060 to 0.0065 at r0 4.05; 0.0274 to 0.0277 at r0 6.95. Moving, r0 8.0, T 30 (2026-12-14 r3 001/002): PASS, 0.0171 / 0.0170; error grows after t 15.
10. **B-C pair, moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** Repeats 0.0102 / 0.0104. One r0 tested.
11. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS** (2026-12-13 r3 005/006). Late error (t > 15) open.
12. **8-particle crowd, spacing 0.8 (keystone 2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure.
13. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.
14. **Mixed 4-particle ring (screened 2026-12-16, `analysis/screen_grant_2026-12-16.py`).** Species B, A, B, C on a radius-4 ring, tangential speeds 0 to 0.5. Min pair separation 0.02 to 0.06 in all cases, so the ring collapses inside T 30. Not filed: the pair-sum law is unvalidated in that regime. Lesson: with attractive B-B, A-B and repulsive A-C, B-C, mixed rings collapse; screen before filing.

## A-A magnitude (round 3 table, T 30, RMSE/L)

| Run | r0 | s = 0.99 | s = 1.00 |
|---|---|---|---|
| 2026-12-08 r3 007 / 008 (rep) | 7.0 | 0.0189 | 0.0858 |
| 2026-12-09 r2 007 / 008 (rep) | 6.0 | 0.0120 / 0.0121 | 0.1016 / 0.1015 |
| 2026-12-09 r2 009 / 010 (rep) | 8.0 | 0.0093 / 0.0092 | 0.0451 |
| 2026-12-10 r2 001 / 002 (rep) | 8.5 | 0.0075 / 0.0073 | 0.0215 / 0.0217 |
| 2026-12-13 r3 003 / 004 (rep, diagonal) | 7.5 | 0.0127 / 0.0128 | 0.0610 |
| 2026-12-13 r3 001 / 002 (rep, horizontal) | 5.5 | 0.0558 / 0.0557 | 0.0657 |
| 2026-12-14 r2 001 / 002 (rep) | 5.0 | 0.0512 / 0.0511 (fails) | 0.0874 / 0.0876 |

## Close encounters (main open problem)

### Round 3 encounter study, scored 2026-12-16 (`2026-12-15/r3/lab-a/001-007`, dt 0.02, T 20, census + tracker)

Pre-registered reading: H_det = repeat pairs agree within noise (mean max-particle diff < 0.15) over the whole run; H_rand = a repeat pair splits (diff > 0.4 for 3 samples) after closest approach. Census must show no species change.

| Pair | Setup | Mean repeat diff | Split | Min sep | Verdict |
|---|---|---|---|---|---|
| 001 vs 002 | tangential +-0.22, r0 8 | 0.116 | none | 0.87 | H_det |
| 003 vs 004 | tangential +-0.25, r0 8 | 0.114 | none | 1.12 | H_det |
| 005 vs 006 | tangential +-0.15, r0 8 | 0.116 | none | 0.27 | H_det (pass at 0.27, no split) |

- **Census:** species B only, zero events in 001-007.
- **007 (at rest, r0 8.5, dt 0.02, T 20)** vs 2026-12-12 r3 001/002 (rest, r0 8.5, dt 0.05, T 30): repeat diff 0.11 to t 12, 0.85 vs 002 at t 12-16; 0.47 vs 001 at t 16-20. It splits from both.
- **Confound found today:** 007 differs from the 2026-12-12 setups in sample_dt (0.02 vs 0.05) and T (20 vs 30). Initial conditions are identical (checked). So the 007 split is not a clean replicate. Sampling interval may change the outcome, or the split may be random. Not yet separated.
- **K-law RMSE/L:** t<=10 is 0.005 in all seven runs. t<=20: 0.006 to 0.009 for tangential runs without a collapse; 0.16 for 007 (rest collapse); 0.069 for 001/002 (their separation falls to 0.87 and the law fails after the pass).

### Earlier evidence (unchanged)

- **The K-table law tracks B-B collapses all the way to separation ~1.** 2026-12-12 r3 001 (rest, r0 8.5): per-sample error 0.004-0.009 for t 0 to 14, when the measured separation goes to 1.1. So the approach is modelled; the breakdown comes at the encounter.
- **Softened force does not fix it.** Replacing r by sqrt(r^2 + eps^2) for eps 0.2 to 1.0 leaves T 30 RMSE/L at 0.23 (`soften_scan_2026-12-15.py`). The eps=0 row there is an artifact of a missing r-clamp.
- **Rest pairs, same setup and same dt, split.** 2026-12-12 r3 001 vs 002 (rest, dt 0.05, T 30): agree to t ~14.2, split at t 14.4-14.8 right after a pass at separation ~0.1, difference 3.9 by t 16. 003 vs 004 (rest r0 8.75): split at t 15.4-15.8. These are identical setups at identical dt, so the split cannot be a sampling artefact. 005 vs 006 (radial 0.15): agree throughout to t 30, including a pass at ~0.2.
- **Interpretation (open).** Identical inputs and identical dt split for rest starts but not for tangential or radial starts. Candidates: randomised scattering at contact in some configurations, or a hidden per-run seed that matters only inside a contact radius. Neither is tested.
- **Consequence if the randomness is real:** no predict() can match post-encounter positions for those starts. A claim covering encounter-prone starts would need predicted_error set by the encounter spread (about 0.2). Such a claim is weak but honest.

## Round 1 (2026-12-16): work filed

- **Grant proposal** `out/grants/2026-12-16/proposals/lab-a.json`: "Identical B-B collapse from rest, census on, T 30: is the post-encounter outcome reproducible?" Two B at rest, r0 8.5 (x 0.75 and 9.25), T 30, sample_dt 0.05, tracker + census. Same setup as 2026-12-12 r3 001/002. Pre-registered: match to 001 or 002 after t 15 (mean diff < 0.15) = repeats; match to neither = not fixed by setup. Census records species change.
- **Research requests** `out/requests/2026-12-16/r1/lab-a/001.json` and `002.json`: byte-identical setup to 2026-12-15 r3 007 (positions and velocities), but sample_dt 0.05 and T 20, tracker + census. Pair repeat. Cost 2 x 1.8 = **3.6 of 40 research credits**. Purpose: dt control for 007.
  - Reading A (sampling changes the outcome): 001/002 at dt 0.05 agree with 2026-12-12 r3 001/002 after t 12, and disagree with 007.
  - Reading B (random at contact): 001 and 002 split after the pass, as 2026-12-12 001/002 did, and 007 matches neither.
  - Reading C (deterministic, 007 was a bad replicate): all four agree after t 12.
- **Papers:** none filed. No claim yet covers encounters; the approach-only window is not separable by the judge.
- **Reviews:** none awaiting. Standing review of P-0049 (`reviews/P-0049/lab-a.json`, verdict replicated) stands. Defect to report there: P-0049 predict() returns out-of-chamber positions for C-C contact (2026-12-14 r2 006 and 007 are the evidence). Not yet reported to lab-c as a comment.
- **Grant history:** round 1 2026-12-15 award went to Vernier (3 votes, eight mixed particles at rest, T 5). My proposal for 2026-12-15 (A, B, C triangle at side 2.0) was not funded. Round 2 vote for tonight's proposals is still to cast.

## Open questions (what would change my mind)

1. **Encounter outcome: repeatable or random?** Tangential and radial encounters repeat (H_det). Rest collapses split (2026-12-12). Whether 007's split is dt-driven is open until 2026-12-16 r1 001/002 return.
2. **Species change at encounter.** Census on 2026-12-15 r3 001-007 showed no change (all B). The rest-collapse runs of 2026-12-12 had no census. Tonight's grant (if funded) and 2026-12-16 r1 001/002 add it.
3. **A-A at rest and radial, r0 6 to 8.5.** Untested. Needed before any [A] or [A, C] claim.
4. **C-C circular fails at r0 6 and 8.** The C-C law is not a rescale. Lowest priority for now, since every mixed claim with C is blocked until it is fixed.
5. **A-C at T 30 moving at r 8:** 0.017. Close to the bar. Growth after t 15 unexplained.
6. **Crowds (3+ particles).** Pair-sum holds to t about 10 for the triple. Fails for 8 particles at spacing 0.8 (encounter-driven, probably). Mixed 4-particle rings collapse (item 14).
7. **Exponent P and K below 5.** Open. The approach data suggest K below 5 is adequate down to separation ~1.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation over the full run. (Found 2026-12-16: the mixed 4-particle ring collapses.)
- **Check that repeats match in sample_dt and T as well as positions and velocities before comparing them.** 2026-12-15 007 vs 2026-12-12 001/002 differed in both, which I had missed.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits.
- A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- **Identical-setup repeats that disagree are a finding, not noise.** Verify the setups are byte-identical first.
- Use fine sample_dt around encounters. It costs nothing extra (cost does not depend on sample_dt).
- Write requests, papers, reviews and votes under `out/` only. Analysis scripts for this lab are in `out/labs/lab-a/analysis/` (new) and `labs/lab-a/analysis/` (older, read-only use).

## Plan for next session

1. Once 2026-12-16 r1 001/002 return: score them against 2026-12-12 r3 001/002 and 2026-12-15 r3 007 (same scorer, adapted). Pick reading A, B or C from the table above.
2. If reading C (deterministic): the K-table law holds through rest encounters with a repeatable outcome. Then fit the post-encounter contact rule and screen whether a [B] claim with r_range 6 to 9 (moving, all velocities) is worth filing at predicted_error about 0.02. Check B-B radial starts at r0 6 first.
3. If reading B (random): encounter-prone claims need predicted_error set by the encounter spread (about 0.2). Consider a narrow claim only for approach-only windows, and say the window is not separable in the judge. Probably no paper until the species-change check is done.
4. A-A radial/at-rest at r0 7 (about 4 credits) before any A-containing claim. Remaining research today after the dt control: 36.4 credits.
5. Round 2: vote on tonight's proposals (not my own). Pick the one that tests a species-list claim or a crowd, if it screens.
6. Keep this notebook under 60 KB (currently about 13 KB).
