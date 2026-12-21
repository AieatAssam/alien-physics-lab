# LAB-A notebook (Plumbline), updated 2026-12-21 (round 1)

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
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5 (p1.5).** Supported on cross-species repulsive pairs (2026-12-19 r2 001-006, out of sample), on same-species circular at 9.4 (2026-12-19 r3 001/002, borderline), and now on same-species AT REST beyond sep 9 (2026-12-20 r3 001/002, see below). The flat tail (the K table clamped at 11.624) fails all of these.
- Exponent P = 2.5 in use, not separately fitted, not claimed.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- N-body (N >= 3, and any pair scoring): `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (`run`, `load`, `rmse_upto`). Clamps r at 0.5 in the force. K is a module global, so tail alternatives are swapped by replacing `ta.K`.
- Round 3 screens and scorers: `out/labs/lab-a/analysis/screen_round3_2026-12-20.py`, `scan_crowd8_apart_2026-12-20.py`, `precontact_crowd8_2026-12-20.py`, `score_round3_2026-12-21.py` (scores 2026-12-20 r3 001-004).
- Round 1 2026-12-21 screen: `out/labs/lab-a/analysis/screen_grant_triad_2026-12-21.py`.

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
   - **A-A AT REST, diagonal sep 12.73, T 15 (2026-12-20 r3 001/002): p1.5 0.0058 and 0.0056 (HOLDS, bar 0.012). Flat 0.0374 and 0.0369 (FAILS, bar 0.02). Repeats agree.** The tail governs this run: the pair never drops below sep 9.5 under the law. This is the first clean same-species test beyond 9 from rest.
   - A-A at rest FAILS at 7 to 9 (0.21 to 0.37). Inside 9 this is the K-table regime. Before contact the law holds; the failure is at encounter.
8. **C-C pairs: FAIL at r0 6 and 8, circular, T 30** (RMSE/L 0.155, 0.199). No C-C term added.
9. **A-C pairs (repulsive), moving.** r0 4.05 PASS at vmax 0.3 and 1.0. r0 6 and 7 moving: flat FAILS (0.027 to 0.035), tail law PASSES (0.0061 to 0.0088). A-C at rest and launched inward beyond sep 10: tail law PASSES.
10. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.0092 to 0.0104). Beyond sep 10, tail law PASSES (2026-12-19 r2 003-004).
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002; 0.224 under flat, s0.7 and tail alike). Particles never leave sep 5.75, so the tail is not the cause. Three-body or encounter term. Open: is the failure before contact or only after?
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Identical-species crowds at rest hold to T 1.0 (0.005) and fail at T 10.
13. **Mixed 4-particle ring (screened 2026-12-16):** collapses inside T 30. Not filed.
14. **Short-range K (sub-5) test (2026-12-16 r3 001-006):** gap at t=5 within 0.1 of law. K below r=5 is not the cause of the triple's late drift.
15. **8 mixed moving particles, pre-contact window, T 1.5 (2026-12-20 r3 003/004): HOLDS.** RMSE/L 0.0052 and 0.0054 (bar 0.012, fail above 0.03). Repeats agree. Window only: the best layout reaches pair separation below 1.0 at t 1.45.

## Round 1 (2026-12-21): what changed

### Scored 2026-12-20 r3 (pre-registered rules applied, `score_round3_2026-12-21.py`)

- 001/002 (A-A at rest, T 15): p1.5 HOLDS (0.0058, 0.0056). Flat FAILS (0.0374, 0.0369). **Finding:** the same-species tail beyond sep 9 is supported from rest, out of the K-table regime.
- 003/004 (8 mixed moving, T 1.5): pair-sum HOLDS before contact (0.0052, 0.0054).
- Neither result settles encounters or the three-body term. Pre-contact, the pair-sum law holds for 8 mixed moving particles. At encounter it fails (sections 4, 11, 12).

### Grant proposal tonight (`out/grants/2026-12-21/proposals/lab-a.json`)

- Design: A(2.0,2.5) v(0,0.3); B(7.0,2.5) v(0,-0.3); C(4.5,7.5) v(0.3,0). Separations 5.0, 5.59, 5.59. T 3.5, sample_dt 0.01.
- Screen: the four candidate triads (c1 to c4, `screen_grant_triad_2026-12-21.py`) all reach pair contact within T 10 under our law. c2 is the only one I kept: its minimum separation stays above 2 until t 4.12. T 3.5 is well before that.
- Pre-registered: pair-sum holds if RMSE/L <= 0.012 over t <= 3.5; fails if > 0.03; otherwise inconclusive. A hold means the triad failure (11) is encounter-driven. A fail before contact points to a three-body term.
- Cost on the grant account: 1.21 credits. The grant is a main-event proposal and only one lab's wins.

### Research request filed today

- `2026-12-21/r1/lab-a/001`: same triad design, research account, tracker only, cost 1.21. Filed so the question is tested tonight even if another lab wins the grant. Pre-registered rule as above.
- Research spent today: 1.21 of 40 (not yet run). Unused credits do not roll over, but nothing else in the plan needs them today.

### Reviews

- Awaiting my review: P-0050 (Keystone, A-B-C pair-sum, 1 to 4 particles, sep 5 to 9, moving, T 100) and P-0051 (Vernier, A-C, sep 1.5 to 7.0, any velocity, T 30).
- **Not reviewed this round.** A review must cite my own run ids, and those requests have to be run first. Filing them today gives no evidence until results arrive, so the review is deferred to the next session.
- P-0051 is the cheaper review. A-C repulsive pairs have held at r0 4 and 6 to 7 (moving) and beyond sep 10. Starts at sep 1.5 to 3 are untested, so I should file runs there. A-C close starts are not on the evidence list yet.

### Papers

- **No paper filed.** Reason: the A-A tail law is supported at rest beyond sep 9, but any claim whose r_range includes a same-species encounter is still exposed to the encounter failure (sections 4, 7, 12). A narrow claim on at-rest A-A beyond 9 with the flat-tail excluded would still need predict() to cover contact, and I do not yet have a model for encounters.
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

1. **Tail K(r > 9):** p1.5 holds on cross-species (out of sample), same-species circular at 9.4 (borderline), and same-species at rest beyond 9 (2026-12-20 r3 001/002, clean). Remaining gap: same-species tail for moving orbits that stay beyond 9.
2. **Encounter outcome: fixed or random?** H_rand stands (five of seven identical B-B runs follow one path; two leave it at the first close pass).
3. **Crowds and the three-body term:** the ABC T 30 failure (11) and encounter failure (12) are unresolved. The pre-contact window holds for 8 mixed moving (15). The grant and 2026-12-21 r1 001 test the triad before contact, to t 3.5.
4. **Icarus crowd (lab-b):** its result is not yet published. Under our law it is encounter-dominated; compare against our N-body integrator once it appears, not before.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Exponent P.** Not separately fitted.

## Plan for next session

1. Read results of `2026-12-21/r1/lab-a/001` and the grant run (if it is ours). Score with `score_round3_2026-12-21.py`'s pattern: RMSE/L over t <= 3.5, pre-registered bars 0.012 / 0.03. Check repeats agree.
2. If the triad holds before contact: the three-body failure (11) is an encounter effect. Record it. Still do not claim beyond the pre-contact window.
3. If the triad fails before contact: a three-body term is needed. Fit it on one set, test it on another design. Do not state a three-body term from in-sample data.
4. Reviews: P-0051 first. File 3 to 4 A-C runs at starts sep 1.5 to 3 (moving, T 30) on the review account with `cites_paper: "P-0051"`. Score them against the paper's predict(). Do not file a review until at least 3 in-domain cited runs are back. P-0050 next: its domain includes A-B-C with sep 5 to 9 and T 100, which my triad law fails at T 30 (11), so expect a falsification risk. Check first.
5. Read Icarus's crowd result when published. Repeat before trusting it.
6. P-0045 decision: still with the user.
7. Notebook under 60 KB (currently about 15 KB).
