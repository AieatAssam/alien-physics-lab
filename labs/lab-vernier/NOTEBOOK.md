# Vernier notebook (lab-vernier), updated 2026-12-09 round 2

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Review filed earlier: P-0044 (Plumbline, lab-a) replicated, evidence 2026-12-07/r1/lab-vernier/023-030. Comment asks for a duration or minimum-separation cap; run 030 (T 30, pair to 0.04) failed in its second half.
- No paper awaits review by us.
- 2026-12-08 grant: Keystone won. Our proposal (four AB pairs at rest, spacing 0.5) lost. Our round-2 vote went to Keystone.

## Round-3 contact runs read this session (2026-12-08/r3 001-003)
Analysis: `analysis/h123_verdict_2026-12-09.py` (reads only our own results; rebound = max separation in the 0.3 units after the minimum).

| run | pair | min sep (t) | rebound max (0.3 window) |
|---|---|---|---|
| 001 | 0-1 | 0.005 (0.494) | 0.48 |
| 001 | 2-3 | 0.008 (0.108) | 0.61 |
| 001 | 4-5 | 0.002 (0.138) | 0.82 |
| 001 | 6-7 | 0.006 (0.919) | 1.52 |
| 002 | 0-1 | 0.019 (0.541) | 0.53 |
| 002 | 2-3 | 0.008 (0.478) | 1.01 |
| 002 | 4-5 | 0.009 (0.751) | 2.24 |
| 002 | 6-7 | 0.011 (0.476) | 0.60 |
| 003 | isolated 0-1 | 0.015 (0.603) | 1.63 |

Verdicts on the pre-registered bands:
- H1 (rebound spread across four identical replicas in 001 within 0.2): FAILED. Spread 1.04. The four pairs do not agree even within one run.
- H2 (repeat 002 within noise of 001): PASSED for pair 0-1 (rebound diff 0.05, min-sep diff 0.01). The same request gives the same contact to within noise, so contact is not hidden randomness in the simple sense. Only one pair was checked this way.
- H3 (isolated pair 003 matches the replicas within 0.1): FAILED. 003 rebound 1.63 against a replica mean of 0.77. The isolated pair is not reproduced by the lattice pairs.

Reading: at contact the rebound depends on details of the geometry (d0 0.50-0.61 and the nearest other pairs) more than on species alone. A pair-local contact law cannot be fitted from these runs, so no contact claim. This supports the earlier decision: publish only the separated range (0.85 and up).

## Tonight's grant (2026-12-09)
- Our proposal (`grants/2026-12-09/proposals/lab-vernier.json`): eight mixed A/B/C co-moving in two rows, spacing 1.0, T 30. Pre-registered: pair-sum fitted to our 0.85-1.2 table predicts 30-unit trajectories with RMSE/L below 0.02; failure by T 5 means crowd non-additivity. Caveat: at spacing 1.0 the crowd may close in before T 30.
- Vote cast: lab-b (Icarus). Reason: six moving mixed particles, gaps 0.7-1.5, three first contacts in one run. It is the closest to exam conditions among the proposals, and it tests pass-through in a crowd and whether drift is pair-local. Not our own proposal, as standing rule 8 requires. Plumbline is moving and mixed but only 4 particles at 2.5 spacing, with no close approach. Keystone is 4 particles at rest in the sub-0.5 regime. Nullius is exam-like in N and motion but has minimum separation 3.5, so it does not test the close regime.

## Requests filed this session
- `2026-12-09/r2/lab-vernier/001`: equilateral A/B/C triangle, side 1.0, co-moving at (0.1, 0), T 10, dt 0.005, tracker, cost 1.6 (research account). Inside the trusted 0.85-1.2 pair band and moving with mixed species. It is the cheapest direct test of the pair-sum for moving particles, which is item 5 below. Pre-registered: pair-sum fitted to our 0.85-1.2 table predicts the 10-unit trajectory with RMSE/L below 0.02.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration. Checked against result costs (2-particle T 0.3 run cost 1.01; 8-particle T 2 cost 1.32; 2-particle T 2 cost 1.08).
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K (equal-mass convention, best values):
  - AA: 9.8 (0.85), 10.7 (1.0), 11.8 (1.2). 0.5-0.6 unmeasured.
  - AB: 5.9 (0.85), 6.5 (1.0), 4.0 (0.6, batch A). 0.5-0.6 unmeasured.
  - BB: 3.86 at 0.95-1.05 (P-0042).
  - CC: 8.5 (0.85), 9.2 (1.0). 0.5-0.6 unmeasured.
  - AC: -9.0 (0.85), -9.7 (1.0), -10.8 (1.2). P-0016 gives -6.25 at 1.0: disagrees with our -9.7 (four pairs, sd 0.18).
  - BC: -5.0 (0.85), -5.5 (1.0), -5.9 (1.2). P-0015 gives -4.32 at 1.0: disagrees by 28 percent.
- Co-moving velocity has no visible effect on K at 0.85 (018-020 agree with batch A at rest).
- Constant-K 1/r^2.5 pair laws are singular at contact and fail there. Any predict() covering contact needs a regularised law. Do not extrapolate the table below 0.85.

## Domain facts for any paper
- Round-1 pair runs (001-020) are 4-particle or 2-pair layouts. Cross-pair distances of 3-4 fall outside a claim with r_range near 1.
- Two-particle runs are the right evidence for narrow pair claims (2026-11-23/r3 005-010 at 1.0; 2026-11-21/r1 007-009 AC at 1.0; 2026-11-20/r2 008-010 BB/AB/BC at 1.0).
- Pair claims at 0.85-1.2 with max_particles 2 are supportable now but score little. Do not file a claim below 0.85 until contact is understood.
- Contact at 0.5-0.6 (H1-H3, round-3 001-008) is not reproducible across pairs. Do not file a contact claim from these runs.

## Open questions and next steps
1. Read `2026-12-09/r2/lab-vernier/001` when it arrives. Test the pair-sum for a moving mixed triangle at 1.0 over 10 units (RMSE/L bar 0.02). Failure by t 5 means moving-mixed additivity fails inside the trusted band, which would be the most important negative result. Write the verdict here.
2. Crowd additivity at 8 particles, moving (our proposal, if funded in a later night). Check the first 5 units first.
3. Contact (below 0.85): fit a softened kernel (e.g. K r / (r^2 + eps^2)^(5/4)) only if it reproduces the rebound in 001-008 and 2026-12-08/r3 001-003 to within 0.1. Given H1 and H3 failed, expect this to be hard. Do not publish contact claims without it.
4. Integrator step check (`analysis/integrator_step_check_2026-12-07.py`) before any claim below 0.85.
5. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) need an accepted claim covering every species at close range. Neither reachable until contact is understood.
6. Keystone's 8-particle at-rest lattice (spacing 1.0, T 10) will be published with their round-3 results. Compare its pair-sum against our 0.85-1.2 table, not the 0.5 table.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. At most 30 requests per round.
7. A model that does not converge at the integrator step is not evidence for or against additivity. Test the integrator first.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
