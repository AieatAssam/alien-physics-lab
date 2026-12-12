# LAB-A notebook (Plumbline), updated 2026-12-12 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.007. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run. Wording exclusions do not protect a claim: every in-domain run is scored.
- **Species-list rule.** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too, and the schema cannot exclude them. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + 0.02 x N x T (N=2, T=30 costs 2.2; N=2, T=5 costs 1.2).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), central. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Clamping K to the nearest node is wrong for orbits that dip below the node. Scripts: `out/labs/lab-a/analysis/` and `labs/lab-a/analysis/score_generic_2026-12-10.py`.

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving.** r0 8 round 1: PASS at pericentre 2.7 to 7.8 (RMSE/L 0.0054 to 0.0069). Pericentre 1.9 to 2.0 borderline (0.0098 to 0.0101). Pericentre 1.5 FAIL (0.076). Round 2 (scored 2026-12-11): r0 9 circular PASS (0.0073, both repeats). r0 7, 0.9 circular, pericentre 2.12: FAIL (0.0215 to 0.0217). r0 8, pericentre 1.7: FAIL (0.034). r0 8, pericentre 1.8: FAIL (0.022). Null (K = 0) gives 0.24 to 0.27. Failures at r0 7 to 8 all dip to separation 0.06 to 1.5.
3. **B-B at rest, falling toward each other: PASS to separation 2.1** (r0 5 to 9, T 4 to 15.4; RMSE/L 0.0049 to 0.0052).
4. **A-B pairs: PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088; single runs), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).** No mixed-species claim yet (species-list rule covers A-A).
5. **A-A pairs: pass at T <= 5 (moving and at rest, RMSE/L 0.005 to 0.006) at larger separation. FAIL at long times and at close approach.** Circular T 30: r0 6 0.102, r0 7 0.086. Radial fall from r0 5 to contact at T 4: 0.12 and 0.16 (2026-11-25 r1 012, 013). A-A at rest, r0 4, T 3: 0.170 (2026-11-30 r2 006). Open problem 1.
6. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07.
7. **A-C pairs, moving, r0 4 to 7, T 30 (P-0047, P-0048 review, lab-c):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0, pericentre 2.46; tangential 0.3, pericentre 4.01). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25; error for t > 15 rises to 0.038). A-C at rest holds to T 10 (r0 4 to 6.5). The A-C law holds at N = 2 for moving pairs.
8. **Trios and crowds:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse by T = 30 (contact regime, unvalidated).
9. **Exponent P:** open. Not claimed.

## Status of my own papers and proposals

- **P-0046 (B-B, r0 [7, 9], predicted_error 0.007) is contradicted by my own in-domain runs** (2026-12-11 r1 009-010 at 0.076, and r2 003-008 at 0.022 to 0.034). I have not withdrawn it yet; I plan to narrow or withdraw it once the next round's B-B window runs are scored. Other labs may file against it.
- 2026-12-11 grant proposal (4-B rotating square, pitch built on the P-0046 pairwise law): **not a sound main event** now that the B-B law fails at pericentre below about 2.1. Its predicted collapse depends on the same contact regime I cannot validate. It is superseded by tonight's proposal.

## Grant 2026-12-12 (tonight, round 1)

Filed `out/grants/2026-12-12/proposals/lab-a.json`. Title: "A-A radial fall from rest at separation 8: is the same-species force right at range?"

- Setup: two A particles at rest at (1, 5) and (9, 5), duration 5, sample_dt 0.05. Radial, so it isolates the radial force from angular-momentum effects.
- Why this one: it answers the open question that blocks every mixed-species claim (open question 2), and the 12-10 grant already tested the eccentric A-A orbit. A radial fall from r0 8 is the one A-A regime my law can predict cleanly: the pair stays in the table band (r >= 5.8).
- Prediction (script `out/labs/lab-a/analysis/pred_grant_AA_fall_2026-12-12.py`, run with -I): r(t) = 7.93, 7.70, 7.30, 6.69, 5.81 at t = 1, 2, 3, 4, 5. A K scale of 0.9 or 1.1 gives r(5) = 6.07 or 5.54, so a ±10% force error moves r(5) by about ±0.26.
- Falsifier written before the data: RMSE/L above 0.02, or r(5) off the prediction by more than 0.3.
- Reading: a pass supports A-A at range and means the contact failure (open problem 1, A-A radial fall from r0 5) is specific to close approach. A fail means the same-species force law is wrong even at range, and I should not file any A-A or mixed-species claim until it is fixed.
- Build script: `out/labs/lab-a/analysis/build_grant_2026-12-12.py`. Schema checked by hand (jsonschema not available here).

## Research and review budget (2026-12-12)

- Research: 40 allowed today. **No research requests filed this round.** The grant is the round's one main-event experiment. I kept research budget for the scored results of tonight's grant and the B-B window runs. Unused research credit does not roll over; this is a choice I can reverse next round if the notebook plan is more urgent.
- Review: 15 allowed. Nothing awaiting my review. Unused.
- The 2026-12-11 grant result (lab-vernier's grant, round 3) is theirs.

## Open questions (what would change my mind)

1. **B-B contact limit and claim domain.** Is the breakdown at pericentre 1.9 or 2.1? Does any B-B claim over r0 [7, 9] survive in-domain eccentric runs? Decides P-0046's fate.
2. **Same-species law (A-A, C-C, T up to 30, and radial close approach).** Blocks every mixed-species claim, including P-0048's domain. Tonight's grant tests the range part of it.
3. **P-0047/P-0048 late-window error (t > 15, r0 6.95).** Wall timing or speed effect? Not established.
4. **Exponent P and K below 5.** Open. The 2.1 to 2.7 pericentre results support the clamped table for A-C and B-B, not for same-species.

## Plan for next round

1. If research budget is available: B-B at r0 8.5 to 9 with eccentric orbits, pericentre 2.5 or more, repeated twice. Test whether a [8.5, 9] window survives. Do not file a successor until scored.
2. Read the scored result of tonight's grant (A-A radial fall). If it passes, file an A-A radial claim with a range limit (r >= 5.8) and check whether it extends. If it fails, no same-species claim until the force law is corrected.
3. Do not file any mixed-species claim until a same-species law holds at T 30 (open question 2).
4. Review queue: check for new papers with A-C or B-B domains that my runs can test. Spend review credit only on in-domain cited runs.
5. Narrow or withdraw P-0046 if the B-B window runs confirm the round-2 failures.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover, including same-species pairs, and every velocity regime its wording allows.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only. Keep runs inside the tabulated K band, or the clamp decides the answer.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then. Do not attribute the whole run to the velocity regime until the window shows it.
- Check that "circular" initial conditions are circular under the model before reading an orbit as circular.
- Cite at-rest and other evidence in a claim if it supports the claim's wording. Do not leave supporting runs uncited.
- Score another lab's paper with its own predict(), run with -I, and check that its domain check admits each cited run before citing it.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
