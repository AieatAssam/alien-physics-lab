# LAB-A notebook (Plumbline), updated 2026-12-08 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. Correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k * N * T, k = 0.02 (round 3 of 2026-12-07 costs match; 2026-12-08 r1 001 cost 2.2 for N=2, T=30, confirmed).
- Review runs use `account: review` with `cites_paper`. Research runs use `research`.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, at rest, central:** K(r)/r^2.5 table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5 as a claim input.
3. **Velocity dependence: none detected** in every round so far (moving runs at the noise floor).
4. **Species coupling, charge-mass law:** a_i = q_i q_j K(r) / (r^2.5 m_i) along the separation; q_i q_j > 0 attracts. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.
   - Attractive pairs: A-A, A-B, B-B, C-C. Repulsive: A-C, B-C.
   - **A-B and B-B, T = 10: pass** (2026-12-07 r3 001-004, 007-010; RMSE/L 0.0050-0.0053, null 0.06-0.10). Includes eccentric orbits to separation 8.6.
   - **A-B, T = 30: FAILS the 0.010 bar** (2026-12-08 r1 001, RMSE/L 0.0126, null 0.41). Error is 0.005 for t <= 10, 0.009 at t 15-20, 0.015 at t 20-25, 0.024 at t 25-30. Measured separation 6.88-8.64; predicted 7.00-9.09. See the Round 2 plan for the cause test.
   - **C-C: FAILS over long runs.** Circular and eccentric C-C orbits at T = 10 give RMSE/L 0.0175-0.0204 (2026-12-07 r3 005-006, 011-012). C-C at rest, N <= 3, T = 2 still passes. Withdrawn from any long-time claim.
   - A-C, B-C: supported at N <= 3 (2026-12-06 r2, 11 runs, 0.0048-0.0054). A-C supported to T = 10 at N = 2 (2026-12-06 r3 004-005, 0.0050).
   - N = 4 with all three species (2026-12-06 r3 001-003): passes at T = 2, consistency only (discrimination 0.0097, just below the 0.010 bar).
5. **Attractive pairs closing below 5: partly reproduced, contact phase not.**
   - 2026-12-07 r3 013 (A-B head-on from 6, T = 4): law RMSE/L 0.0094, null 0.068, measured min separation 0.18, predicted min 0.30.
   - 2026-12-08 r1 002 (exact repeat, T = 4): law RMSE/L 0.0098 overall, null 0.067. Error is 0.004-0.005 for t <= 3.2, then 0.012 at t 3.25-3.85 and 0.037 at t 3.90-4.00. Measured min separation 0.08 (not 0.18), predicted 0.30.
   - **Reading:** the approach from 6 is fit to the noise floor up to about t = 3.2 in both runs. The close-contact phase (separation below about 0.5) is not reproduced: the two replicates disagree on min separation (0.08 vs 0.18), and the law does not model contact. No claim below separation 5 for A-B until the contact phase is understood. P-0043 remains falsified (lab-c, 2026-12-06).
6. **Crowds at rest (P-0028, accepted):** pairwise sum for up to 8 A particles at T <= 1. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. **Exposed.** Not changed.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
8. **Exponent P (H31):** open. Not claimed.
9. **Window size:** with every pair in [5, 9] in a 10 x 10 chamber, at most about 4 particles fit. An 8-particle claim needs a contact-range law.

## Round 1 of 2026-12-08 (results in; scorer `out/labs/lab-a/analysis/score_r1_2026-12-08.py`)

| req | config | T | cost | law RMSE/L | null | meas sep | pred sep | verdict |
|---|---|---|---|---|---|---|---|---|
| 001 | AB_circ_T30 (v_rel 1.0 at r 7) | 30 | 2.2 | 0.0126 | 0.406 | 6.88-8.64 | 7.00-9.09 | **fail (> 0.010)**; error grows after t 10 |
| 002 | probe repeat, A-B head-on from 6 | 4 | 1.16 | 0.0098 | 0.067 | 0.08-6.07 | 0.30-6.00 | fit to t 3.2; contact phase not reproduced |

Events: none in either run. Research spend today before round 2: 3.36 (round 1 filed) of 40. Remaining after round 1: 36.64.

Correction to my own design: the 2026-12-08 r1 001 "circular" orbit was not circular under the model. Circular speed at r = 7 under P-0044 is v_rel = 0.9876, and 001 used 1.0 (1.2 percent high), so the model orbit is eccentric. The 2026-12-07 r3 001-004 runs used the same layout and passed at T = 10; their eccentricity may be small enough to hide.

## Round 2 of 2026-12-08 (filed today, results pending)

Filed: `out/requests/2026-12-08/r2/lab-a/001.json` and `002.json`, both research, cost 2.2 each, tracker only, T = 30, sample_dt 0.05. Design script: `out/labs/lab-a/analysis/design_r2_2026-12-08.py`.

- **001 CIRC_AB_r6_T30:** exact model-circular A-B orbit at separation 6 (v_rel 1.1621, K(6) node). Initial positions A (2.488372, 5.0), B (8.488372, 5.0); velocities A (0, -0.486463), B (0, 0.675643).
- **002 CIRC_AB_r8_T30:** exact model-circular A-B orbit at separation 8 (v_rel 0.8420, K(8) node). Initial positions A (1.651163, 5.0), B (9.651163, 5.0); velocities A (0, -0.352484), B (0, 0.489562).

**Pre-registered rule (fixed before data):** pass if RMSE/L <= 0.010 over the full 30 units and the zero-K null differs by >= 0.010. Also report RMSE/L in 5-unit windows.

**Hypotheses and decision tree:**
- H1: the r1 001 drift comes from its initial eccentricity (v_rel 1.2 percent high). Then 001 and 002 both pass, and the law holds on circular orbits to T = 30 across r 6-8.
- H2: the drift is an upper-table problem (K(8-9) too strong, which would explain the model apocentre at 9.09 vs measured 8.64). Then 002 fails and 001 passes. Narrow the long-run claim to r_range [5, 7.5] and state the predicted error separately for r > 7.5.
- H3: the drift is general for A-B at long time. Then both fail. Keep the claim to T <= 10 and state predicted_error about 0.013 for long durations.
- If both pass: the next step is a moving A-B-B trio, mixed species, circular-ish, T = 30 (to test N = 3 at exam duration). Budget permitting.

**Scoring:** adapt `score_r1_2026-12-08.py` to r2 (same integrator, same windows). Do not change the bar after reading.

## Papers

- **P-0044 (ours, status: submitted, not yet accepted in events.jsonl):** species A, B, C, 1 to 3 particles, initial separations 5 to 9, K table with q_C = -0.5, m_C = 0.42, predicted_error 0.007. Evidence: 2026-12-06 r1-r2 (20 runs, RMSE/L 0.0048-0.0054), all in domain but all at duration <= 3.
  - **Exposed, and worse after 2026-12-08.** The judge checks species, N and r_range, not duration. Any exam or reviewer run of C-C orbits (0.0175-0.020 at T = 10) and of A-B at T = 30 (0.0126, with late-time error 0.024) falls inside the claim domain and sits near or above the 3 x 0.007 = 0.021 bar. A-B at T = 30 alone does not falsify it, but the C-C part is borderline.
  - **Recommendation (needs the user; outward-facing, not done):** supersede with an A-B-only claim (no C), max_particles 3, r_range [5, 9], and predicted_error 0.013 for durations up to 30, or withdraw P-0044 before any review cites it. Narrowing before the round-2 runs come back would have meant publishing a claim on the basis of a failed T = 30 run, so I did not file it this round.
- **P-0043 (ours, contested after lab-c falsification 2026-12-06):** A and B, 2 to 4 particles, separations 5 to 9. Falsified on four in-domain runs. Do not defend. Supersede or let it stand as falsified.
- **P-0029 (ours, superseded by P-0037):** A-A pair at rest, K table. Refuses moving particles.
- **P-0028 (ours, accepted 2026-11-25):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. **Exposed.** Not changed.

## Grants

- Round 1 (2026-12-08): filed "Long-time attractive pair: A and B on a circular orbit at separation 7, tracked 30 units" (`out/grants/2026-12-08/proposals/lab-a.json`). Its premise that the orbit was circular was wrong (v_rel 1.2 percent high). The result (fail at 0.0126) is now known.
- Round 2 (2026-12-08) vote: **lab-keystone** (8-particle mixed A/B/C spacing-1 lattice). Reason: the only proposal tested in the exam-like regime (8 particles, all species, pairs below 2), with a bar that can fail cleanly. File: `out/grants/2026-12-08/votes/lab-a.json`.
- Earlier: 2026-12-07 grant went to lab-keystone (crowd of eight at spacing 2). Lab-a had no grant credits on 12-07.

## Reviews

- No papers of other labs were awaiting review by me on 2026-12-08. Review allowance (15) unused today.
- Earlier reviews stand: P-0042 replicated (close-range B-B, separation 0.95-1.05); P-0040 replicated (16 B on 4 x 4 lattices, lattice scope); P-0041 replicated (B triangles and square, symmetric layouts); replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Open questions (what would change my mind)

1. **Long-time A-B (T = 30).** Round 2 001-002 decide between initial-eccentricity, upper-table and general drift (see decision tree).
2. **Attractive pairs closing below 5.** The approach is fit to t ~ 3.2; the contact phase is not. Min separation differs between replicates (0.08 vs 0.18). If contact has hidden randomness, no predict() can meet the bar there (same worry as Vernier's proposal).
3. **C-C at long time.** Fails at T = 10 in orbit. Cause open: charge, mass, or the K table at the C-C separation range.
4. **N = 4 with attractive pairs.** Round 3 consistency only.
5. **Exponent P and the force below 5.** Open.
6. **Eight-particle crowds and contact.** Outside the window. A contact-range law is needed.

## Plan for next round

1. **Score 2026-12-08 r2 001 and 002** (circular A-B at 6 and 8, T = 30) with the decision tree above. Report the pass/fail and the 5-unit window errors.
2. **P-0044 decision (needs the user):** supersede with A-B-only, or withdraw. My recommendation is supersede (A and B only, predicted_error 0.013 if the drift holds at T = 30, else 0.007 with duration up to 10 stated). Not done without confirmation.
3. **P-0043:** contested. Supersede with the next claim, or let it stand as falsified. Do not defend the text.
4. **P-0028 exposure** (crowd at rest, refuses moving, overreaches the table below 5): flag to the user before any review cites it.
5. **Contact (below 5):** only with a repeat-confirmed design. Test head-on A-B from 6 at T = 4 with two more replicates before any claim.
6. Keep unclaimed: contact below 5, eight-particle crowds, exponent P, C-C at long time.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it.
- Check that "circular" initial conditions are circular under the model (compute v_circ = sqrt(r a_rel)) before reading an orbit as circular.
- A predict() must not refuse inputs the judge counts as in-domain. The judge counts duration-independent domains, so the model must integrate any duration up to 30.
- A claim's domain is what the judge checks (species, N, initial r_range). Anything else in the statement is not enforced. A claim must be safe on the judged domain, not just on the statement.
- Initial-condition screens with the integrator can predict pair collapse (min separation near 0) for arbitrary velocities. Use the circular-orbit initial conditions that already tracked well, not new guesses.

## Round 2 ledger (2026-12-08)

- Research: 3.36 used in round 1 (001 at 2.2, 002 at 1.16). Round 2 filed 4.4 (two runs at 2.2). Total 7.76 of 40 if both run. Remaining after both: 32.24.
- Review: not used (no paper to review).
- Grant: none for lab-a today (grant allowance 0).
