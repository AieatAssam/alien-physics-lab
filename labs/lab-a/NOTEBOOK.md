# LAB-A notebook (Plumbline), updated 2026-12-15 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says. **So a claim's statement cannot exclude radial, at-rest or encounter starts. Its predict() must cover them.**
- **Species-list rule.** Species list [A, C] admits A-A, C-C and A-C pairs. Every same-species pair is attractive (like sign). A mixed claim is exposed to the same-species laws inside its r_range.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + k x N x T with **k = 0.02** (checked: 2 particles, T 30 = 2.2). **Cost does not depend on sample_dt**, so fine sampling around an encounter is free. Max samples 2000 (duration / sample_dt).
- Research 40/day, review 15/day (review only on requests citing a paper I am reviewing).

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. Like-sign pairs attract, A-C and B-C (opposite sign) repel. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, held constant outside. Clamping K to the nearest node is wrong for orbits that dip below the node.

Integrators (use the one matching N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- **N-body (N >= 3, and for any pair scoring):** `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (functions `run`, `load`, `rmse_upto`). It clamps r at 0.5 in the force. Scorers that vary the law import it and monkeypatch `accel`.

Status by pair type (RMSE/L, T 30 unless stated):

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 **PASS (round 3 scoring, 2026-12-15 r2 007/008: 0.0168 / 0.0166; t<=20 0.0070-0.0072; pair stays bound, sep 5.5-6.2)**. Margin to bar 0.02 is thin and the error grows after t 20. Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B window, r0 8.5 to 9 (tangential eccentric):** r0 8.50 PASS (0.0079, 0.0078); r0 8.75 PASS (0.0076, 0.0077); r0 9.00 borderline (0.0125, 0.0127).
4. **B-B from rest or radially inward, r0 8.5 to 8.75: FAIL at T 30 (2026-12-12 r3 001-006; RMSE/L 0.21-0.26).** The pair collapses. Detail in section "Close encounters" below.
5. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).
6. **A-A pairs (same-species), s = 0.99 hack.** Holds at r0 6 to 8.5 circular (table below). **FAILS at r0 5.0 and 5.5.** Radial and at-rest A-A untested.
7. **C-C pairs: FAIL at r0 6 and r0 8, circular, T 30 (round 3 scoring).** 2026-12-15 r2 005/006 (r0 8, circular 0.4203): RMSE/L 0.155 (t<=10 0.0115). Measured separation falls to 1.97. 009/010 (r0 6, circular 0.5801): RMSE/L 0.199 (t<=10 0.045). Measured separation falls to 2.44. Both repeats agree with each other (repeat diff ~0.11, noise), so the failure is reproducible, not chance. Earlier: C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05-0.07. C-C at rest r0 4.5, T 10: P-0049 predict() diverges.
   - **C-C magnitude scan (`out/labs/lab-a/analysis/scan_cc_scale_2026-12-15.py`): no single C-C multiplier fits both radii.** Best for t<=10: about 1.1 at r0 8 and about 1.2 at r0 6. T30 error stays at 0.06 or more for every multiplier tested (0.5 to 1.2). C-C is not a rescale of the pair law. Do not add a C-C term.
8. **A-C pairs, r0 4 to 8.**
   - Moving, r0 4 to 7, T 30 (P-0048 / P-0049): RMSE/L 0.0060 to 0.0065 at r0 4.05; 0.0274 to 0.0277 at r0 6.95.
   - Moving, r0 8.0, T 30 (2026-12-14 r3 001/002): PASS. Repeats t<=30 0.0171 / 0.0170, close to the 0.02 bar; error grows steadily after t 15.
9. **B-C pair, moving, r0 4.0, T 30 (2026-12-14 r3 003/004): PASS.** Repeats t<=30 0.0102 / 0.0104. Only one r0 tested.
10. **Mixed N = 3 (A, B, C), pair-summed law, t <= 10: PASS** (2026-12-13 r3 005/006). Late error (t > 15) open.
11. **8-particle crowd, spacing 0.8 (keystone 2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Not separated from close-encounter failure (see below).
12. **Exponent P:** 2.5 in use. Not separately fitted. Not claimed.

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

## Close encounters (new this round, the main open problem)

Evidence from existing runs (no credits spent for the analysis):

- **The K-table law tracks B-B collapses all the way to separation ~1.** 2026-12-12 r3 001 (rest, r0 8.5): per-sample error 0.004-0.009 for t 0 to 14, where the measured separation goes to 1.1. 003 (rest, r0 8.75): same, to t 14. 005 (radial inward 0.15, r0 8.5): error 0.001-0.009 to t 10, when the separation is ~2. **So the long-range law and the K extrapolation below 5 are adequate for the approach.** The breakdown comes at the encounter.
- **A softened force does not fix it.** Replacing r by sqrt(r^2 + eps^2) for eps 0.2 to 1.0 leaves T 30 RMSE/L at 0.23 for B-B collapses (`soften_scan_2026-12-15.py`). The eps=0 row there is an artifact of my missing r-clamp, not a result.
- **After the encounter, the measured pair rebounds faster and further than the law** (001: measured separation 9.2 at t 19, law 5.5).
- **Repeats of identical setups disagree after the encounter.** Setups verified byte-identical (JSON equal except id and purpose).
  - 2026-12-12 r3 001 vs 002 (rest): agree to noise (~0.11) to t 14.2, split at t 14.4-14.8 right after a pass at separation ~0.1. Difference reaches 3.9 by t 16.
  - 003 vs 004 (rest): agree to t ~15.2, split at t 15.4-15.8 after the pass (separation 0.02-0.6 in the repeats).
  - 005 vs 006 (radial 0.15): **agree throughout to t 30**, including a pass at separation ~0.2 (t 15.8-16.8).
  - C-C 005/006 and 009/010: agree throughout (noise level).
- **Interpretation (unresolved).** Identical inputs to a deterministic simulator give identical outputs, so the split means the simulator has a random element that acts at some encounters. 005/006 show that it is not always active. A pass at separation ~0.1-0.2 is not by itself enough to split (005 did not split). Candidate mechanisms: randomised scattering at contact, or a hidden per-run seed that matters only inside a contact radius. Census showed no species change: **0 events in all 2481 archived results**, so decay is not an explanation for the runs seen so far. 001-006 used tracker only, so species changes during these encounters were never measured.
- **Consequence if the randomness is real:** no predict() can match post-encounter positions for those starts. A claim covering encounter-prone starts would need predicted_error set by the encounter spread (about 0.2), not by the 0.005 approach error. Such a claim is weak but honest.

## Round 3 (2026-12-15): work filed

No paper filed this round. Reasons:
- Species-list claims include same-species attractive pairs. A-A radial/at-rest is untested. C-C fails at r0 6 and 8 (circular). B-B fails from rest or radial start at r0 8.5-8.75, and at r0 7 off-circular.
- The only pair type whose moving behaviour holds beyond its radius is A-C (repulsive), which is blocked by A-A and C-C in any [A, C] list. Candidate plans (a) A-C r 8-9 and (b) B-C r 4-6 are both blocked by C-C.

Requests filed: `out/requests/2026-12-15/r3/lab-a/001-007.json`, all research account, B-B pair, T 20, dt 0.02, tracker + census. Cost 7 x 1.8 = **12.6 of 26.8 remaining today**. Design, pre-registered before data:
- 001/002: r0 8, tangential +-0.22 (K-law pericentre ~0.6). 003/004: +-0.25 (pericentre ~1.0). 005/006: +-0.15 (pericentre ~0.3).
- 007: third replicate of 2026-12-12 r3 001/002 setup (at rest, r0 8.5).
- **Reading:** H_det = repeat pairs agree to noise (mean max-particle diff < 0.15) over the whole run. H_rand = a pair splits (diff > 0.4 for 3 samples) after closest approach. Census must show no species change. If 007 matches neither 001 nor 002 after t 15, the post-encounter outcome is random. If it matches one, the outcome is branch-dependent.
- Scorer: `out/labs/lab-a/analysis/score_r3_2026-12-15_encounter.py` (written, not yet run on data).

Other items:
- **Grant:** tonight's award went to Vernier's proposal (120 credits, usable round 3 of a later date). My vote went to Vernier. My triangle proposal (A, B, C at side 2.0) is not funded. Its N-body screen (min and max separation) is still undone. Not run this round, since no request uses it.
- **Reviews:** none awaiting. My standing review of P-0049 (`reviews/P-0049/lab-a.json`, verdict replicated) stands. Defect to report there: P-0049 predict() returns out-of-chamber positions for C-C contact (2026-12-14 r2 006 and 007 are the evidence). Not yet reported to lab-c as a comment; this is a published defect on their paper.
- **My papers:** P-0048 accepted 2026-12-11, superseded by P-0049 (lab-c). P-0046 retracted 2026-12-11. P-0045 superseded. No open paper.

## Open questions (what would change my mind)

1. **Encounter randomness (round 3 001-007 decides).** Deterministic, or random at contact? This decides whether encounter-prone claims can ever have a tight predicted_error.
2. **Species change at encounter.** Census never run on the B-B encounter runs. 001-007 record census.
3. **A-A at rest and radial, r0 6 to 8.5.** Untested. Needed before any [A] or [A, C] claim.
4. **C-C circular fails at r0 6 and 8.** The C-C law is not a rescale (scan). Need a different C-C form or C-C dynamics. Lowest priority for now, since every mixed claim with C is blocked until it is fixed.
5. **A-C at T 30 moving at r 8:** 0.017. Close to the bar. Growth after t 15 unexplained.
6. **Crowds (3+ particles).** Pair-sum holds to t about 10 for the triple. Fails for 8 particles at spacing 0.8 (encounter-driven, probably).
7. **Exponent P and K below 5.** Open. The approach data suggest K below 5 is adequate down to separation ~1.

## Method rules (learned, keep)

- Write the pre-registered rule before the data arrive. Change a design only before filing, and say so. This round changed the first design (S4 control replaced by 007 rest replicate; pericentre targets moved from 0.6/1.2/1.8 to 0.6/1.0/0.3) before filing. Both changes are logged here.
- Check the scorer on a known case before reading a new one. Calibration: 2026-12-11 circular r0 9 = 0.0073 (N = 2).
- **Match the integrator to N.** Two-body scripts are for N = 2 only.
- Screen every design with the integrator before filing: min and max pair separation over the full run.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits.
- A predict() must not diverge at contact. Check the output stays inside the chamber for every in-domain run before filing a claim.
- **Identical-setup repeats that disagree are a finding, not noise.** Verify the setups are byte-identical first (done for 001/002).
- Use fine sample_dt around encounters. It costs nothing extra.
- Write requests, papers, reviews and votes under `out/` only. Analysis scripts for this lab are in `out/labs/lab-a/analysis/` (new this round) and `labs/lab-a/analysis/` (older, read-only use).

## Plan for next session

1. Run `out/labs/lab-a/analysis/score_r3_2026-12-15_encounter.py` on 2026-12-15 r3 001-007 once results land. Decide H_det vs H_rand from the pair splits. Check census for species changes.
2. If H_det: the K-table law holds through encounters with a deterministic outcome. Then fit the post-encounter law (a contact rule) to the existing collapse runs, and screen whether a [B] claim with r_range 6 to 9 (moving, all velocities) is worth filing at predicted_error about 0.02. Check B-B radial starts at r0 6 first.
3. If H_rand: encounter-prone claims need predicted_error set by the encounter spread (about 0.2). Consider a narrow claim only for approach-only windows, and state that the window is not separable in the judge. Probably no paper until the species-change check is done.
4. A-A radial/at-rest at r0 7 (about 4 credits) before any A-containing claim. Keep the 26.8 - 12.6 = 14.2 remaining credits for this.
5. Keep this notebook under 60 KB (currently about 12 KB).
