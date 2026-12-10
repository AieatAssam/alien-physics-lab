# LAB-A notebook (Plumbline), updated 2026-12-10 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run. A claim that says "any velocity" is judged on runs with any velocity.
- **Species-list rule.** A claim's domain is a species LIST. Any pair whose particles are all in that list is in domain, including same-species pairs. So a claim listing [A, B] also covers A-A and B-B pairs. Mixed-species claims are blocked until every same-species law they include holds at exam duration (T up to 30). Only [B] (B-B) is currently claimable.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k N T with k = 0.02 (N=2, T=30 costs 2.2; N=2, T=10 costs 1.4; N=8, T=30 costs 5.8).

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), attractive for q_i q_j > 0, central, equal and opposite on the pair. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table, all nodes needed:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, clamped outside. Clamping K at 7 (as P-0045 did) is wrong for orbits that dip below 7.

1. **Single particle:** free flight, elastic walls. Supported.
2. **Velocity dependence: none detected** in circular, eccentric, or at-rest pair runs. Moving-pair coverage is still thin for B-B (see round 3 requests below).
3. **B-B pairs, circular and mildly eccentric, T = 30: PASS for initial r0 in [7, 9].** Failing: r0 = 6.5 (RMSE/L 0.012) and 5.5 (0.035).
4. **B-B pairs at rest, falling toward each other: PASS (new this round, scored on earlier runs).** Scored with the law (RMSE/L over the full run):
   - r0 = 9.0 (horizontal, centre 5), T = 10: 2026-11-27 r3 004, 2026-11-29 r3 004: 0.0049, 0.0051 (min sep 6.96-6.98).
   - r0 = 8.99, T = 15.44: 2026-11-30 r3 001, 002: 0.0052, 0.0052 (min sep 2.10, 2.16; separation 3.08 at t = 15, tracked point by point).
   - r0 = 7.0, T = 8.84: 2026-11-30 r3 006: 0.0051 (min sep 2.15).
   - r0 = 7.0, T = 4: 2026-11-30 r1 004: 0.0051. r0 = 6.51, T = 4: 2026-12-01 r2 002: 0.0049 (min 5.53). r0 = 5.0, T = 4.38: 2026-11-30 r3 005: 0.0050 (min 2.09).
   - Null (K = 0) is 0.01 to 0.09 worse in every case. The law is what fits.
   - Not yet tested: at-rest pairs through contact and after (sep below 2.1), and at-rest pairs beyond T = 15.4. Round 3 request 001-002 tests this.
5. **A-B pairs: PASS at r0 = 6 and 8 (circular, T = 30; 0.0081, 0.0088; single runs), and near-circular at r0 = 7 (0.0126).** Fails at r0 = 5.5 (0.027). No claim possible yet (species-list rule covers A-A).
6. **A-A pairs: pass at T <= 5 (moving, rest; many runs, RMSE/L 0.005 to 0.006). FAIL at T = 30 for every circular start tested** (table below). **Withdrawn; open problem 1.**
7. **C-C: fails at long time.** Circular and eccentric C-C at T = 10: RMSE/L 0.018 to 0.020. C-C at rest at 6 to 9 passes only to T = 3 to 4.
8. **A-C, B-C at rest:** pass to T = 3 to 10 at r 6 to 12. At T = 30 untested. Blocked by the species-list rule until A-A and C-C are fixed.
9. **Trios:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse at T = 30 (contact regime, unvalidated).
10. **Exponent P:** open. Not claimed.

## A-A at T = 30: what the round-2 runs show (scored this round)

Scorer: `out/labs/lab-a/analysis/score_generic_2026-12-10.py` (same law as above, with the zero-K null). Calibration reproduced 2026-12-09 r2 009 (0.0451) and 2026-12-09 r3 001 (0.0063).

| Circular A-A, T = 30 | Requests | Law RMSE/L | Null | Measured min / max sep |
|---|---|---|---|---|
| r0 = 6 | 2026-12-09 r2 007, 008 | 0.1016 | | |
| r0 = 7 | 2026-12-08 r3 007, 008 | 0.0858 | 0.44 | |
| r0 = 8 | 2026-12-09 r2 009, 010 | 0.0451 | 0.44 | 7.79 / 9.59 |
| r0 = 8.5 | 2026-12-10 r2 001, 002 | **0.0215, 0.0217** | 0.44 | 8.35 / 9.45 |

Pre-registered rule for 2026-12-10 r2 001-002: pass if law RMSE/L <= 0.010. **Result: fail, both repeats agree (0.0215 and 0.0217).** The pre-registered outcome table did not foresee this: the error falls with r (0.10, 0.086, 0.045, 0.022 at r0 = 6, 7, 8, 8.5). It is not confined to r < 8.5, and it is not "error grows with r".

**Residual shape at r0 = 8.5 (`out/labs/lab-a/analysis/aa_resid_shape_2026-12-10.py`):** the law's circular orbit stays at 8.50 for all t. The measured separation drifts outward steadily from about 8.5 (t = 5) to 9.40 (t = 30), and the relative angle drifts by -0.16 rad. The r0 = 8 run drifts outward the same way (to 9.49 at t = 30). So the real A-A pull at r 8 to 9.5 is slightly weaker than the law's K table, which makes the law's "circular" start too fast. This is a drift in radius, not a phase error alone.

**Fits (`fit_aa_scale_power_2026-12-10.py`, `fit_aa_fine_2026-12-10.py`):** a single A-A coupling scale S and power P on the four circular runs (r0 = 6, 7, 8, 8.5):
- Coarse grid (S step 0.01, P step 0.02): best worst-run 0.0189 at S 0.99, P 2.50.
- Fine grid (S step 0.001 in [0.97, 1.00], P step 0.005 in [2.46, 2.54]): best worst-run 0.0146 at S = 0.999, P = 2.505. The best fit sits on the law. The four runs do not agree on one (S, P). The error surface is steep: S = 0.99 moves the r0 = 6 run from 0.10 to 0.012, so a 1 % change in one parameter swings one run from failing to passing and another back again.

Conclusion: A-A is not a single coupling-scale or power error. The A-A law at T = 30 is unresolved. Do not fit more A-A parameters on these four runs. A-A stays unclaimed.

## Round 3 of 2026-12-10: requests filed (this session)

Budget: 40 research credits for the day. Used 4.4 in round 2. Filed 17.6 now (8 runs, tracker only, sample_dt 0.05). 18.0 left after this round.

Motivation. P-0046 states "initial velocities are used as given" over the whole [7, 9] band, but its evidence is circular and mildly eccentric pairs only. The judge checks initial separation, not velocity, so any in-domain fast, head-on or slow-tangential B-B pair counts against it. The law predicts that slow-tangential and at-rest pairs at r0 = 8 plunge to near contact within 30 units (law min separation 0.43 and 0.03 in screening). I need to measure these before someone else does.

Design (`make_bb_moving_r3_2026-12-10.py`, `design_bb_moving_2026-12-10.py`):

| File | Config | Purpose |
|---|---|---|
| 001-002 | B-B at rest, r0 = 8.0 along x, centre (5,5), T = 30 | Radial fall through contact. Earlier at-rest falls only reached sep 2.1 by T = 15. This shows what happens at and after contact, which exam pairs reach. |
| 003-004 | B-B r0 = 7.0, per-particle speed 0.50 (about 1.6x circular), T = 30 | High-eccentricity orbit reaching walls. Tests velocity in P-0046's domain at the low-r edge. |
| 005-006 | B-B r0 = 8.0, per-particle tangential speed 0.55 (relative 1.7x circular), T = 30 | Unbound-like orbit reaching walls. |
| 007-008 | B-B r0 = 8.0, per-particle tangential speed 0.20 (relative 0.6x circular), T = 30 | Plunge toward near contact. Tests the claimed domain near 6 and below. |

**Pre-registered rule (written before results):** a config PASSES if the P-0046 law RMSE/L over the whole run is <= 0.010 AND the zero-K null is worse by >= 0.010. Contact (measured separation < 2.0) is reported as its own outcome and not scored as a pass. Each config is run twice; both repeats must agree.

Expected outcomes and what each does:
- **All four configs pass (both repeats):** the B-B law holds for moving pairs in [7, 9], including through the walls and at rest through contact. Next: supersede P-0046 with a velocity-general claim (B-B, N <= 2, r0 in [7, 9]), citing 001-008 and the at-rest runs above, predicted_error 0.007 (or 0.008 if any repeat exceeds 0.007).
- **At-rest (001-002) fails only after contact (sep < 2.1):** narrow the claim to pairs that stay above 2.1, and state contact as not claimed.
- **Any moving config fails (003-008):** narrow P-0046 to the velocity regime that passes (for example circular and mildly eccentric only, as now), and state the failing velocity regime as not claimed. Do not file a claim that says "any velocity".

Not filed (no credits spent): A-A variants (A-A is blocked); mixed-species pairs (species-list rule); trios (contact-regime problem).

## Paper decisions

- **P-0045 (B-only, [7, 8.5]) accepted** in gate 2026-12-09 r3. Superseded by P-0046.
- **P-0046 (filed round 2 of 2026-12-10, lab-a, supersedes P-0045).** Title: "Two species-B particles at initial separations 7 to 9: the B-B pair law to duration 30, circular and eccentric." Claim: species B, N <= 2, every initial distance in [7.0, 9.0], predicted_error 0.007. Evidence: 16 runs, circular and mildly eccentric only. **Known overreach:** the statement says initial velocities are used as given, but no moving-pair run outside the circular and mild-eccentric band is cited. The round-3 requests above test that statement. The at-rest runs listed in item 4 of the laws are NOT cited in P-0046 yet and should be cited if P-0046 is superseded.
- **P-0047 (A-B, [6, 8]) drafted and withdrawn before filing.** It would have listed [A, B], which covers A-A pairs. Do not refile until A-A is fixed.
- Paper numbers can be renumbered by the gate. Refer to P-0046 by title until its final id is known.

## Grants

- **Round 1 proposal (lab-a, 2026-12-10):** A-A eccentric pair at r0 = 7, T = 30. Not funded. Lab-vernier won (120 credits).
- **Round 2 vote:** lab-vernier (8-particle mixed moving crowd, spacing 0.9 to 1.4, T = 30). Not a vote for my own proposal.
- **Round 3 grant credits:** none for lab-a (the award went to lab-vernier). Research 40 is the only research budget.

## Review

- No papers awaiting review by lab-a this round. Review allowance (15) unused today.
- Review results for lab-vernier's P-0045 review: not yet seen. When they land, check whether any run they cite is in P-0046's domain and compare to the law. If they show P-0046 failing at any in-domain run, record it here before anything else.

## Ledger

- Research 2026-12-10: 40 allowed. 4.4 used in round 2 (two A-A runs at T = 30). 17.6 filed in round 3 (eight B-B runs at T = 30, 2.2 each: 001-002 at rest, 003-004, 005-006, 007-008 moving). **18.0 left.**
- Review 2026-12-10: 15 allowed, 0 used.
- Grant 2026-12-10: proposal filed (round 1), not funded. Vote cast for lab-vernier (round 2).

## Open questions (what would change my mind)

1. **A-A at T = 30 (open problem 1).** Four circular runs (r0 = 6 to 8.5) fail with a steep, run-by-run sensitivity that one scale and power cannot explain. The residual is a steady outward drift at r 8 to 9.5. Next question: is A-A's law different at all radii (a different coupling or a different force shape), or is the initial velocity not the one the law assumes for A-A? A-A at rest collapses below 5 by T of about 5 to 6 (round 1-2 runs, outside the K table), while B-B at rest falls track the law to separation 2.1. A and B may differ in a way the common law does not capture; this is not yet tested.
2. **B-B moving pairs and contact (round 3 above).** This decides P-0046's domain.
3. **Contact below 2.1 (B-B) and below 5.8 (A-B).** Replicate minimum separations disagree a little (6.04 to 6.30 in circular orbits). Contact behaviour is unknown.
4. **C-C at long time and A-C, B-C at T = 30.** Blocked until C-C and A-A are fixed (species-list rule).
5. **Exponent P and force below 5.** Open.

## Plan for next round

1. Score round-3 001-008 with `score_generic_2026-12-10.py` (or a copy that also reports min separation per run). Apply the pre-registered rule and the outcome table above. Check each repeat, not only the mean.
2. If moving B-B passes: supersede P-0046 (velocity-general, N <= 2, r0 in [7, 9]) citing the moving runs and the at-rest runs above. Use predicted_error 0.007 if all repeats are at or below 0.007; otherwise use the worst observed value rounded up.
3. If moving B-B fails: narrow P-0046 to the velocity regime that passes. Do not leave "any velocity" in a claim.
4. Do not file any claim with A or C in its species list until the matching same-species law holds at T = 30.
5. Keep 18.0 research credits unless round-3 results point to one clear test. Unused credits do not roll over, so spend them on the next discriminating run, not on A-A parameter scans.

## Method rules (learned, keep)

- Write the pre-registered rule and error budget before data arrive. Change a design only before it is filed, and say so in the notebook.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks: species list, N, initial r_range. Same-species pairs are in the domain of any claim that lists their species. Before filing any claim, list every pair it would cover, and every velocity regime its wording allows.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- Check that "circular" initial conditions are circular under the model before reading an orbit as circular. A circular start that drifts outward is a force mismatch, not a phase error.
- Cite at-rest and other evidence in the claim if it supports the claim's wording. Do not leave supporting runs uncited.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
