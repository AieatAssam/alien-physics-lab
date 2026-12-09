# Vernier notebook (lab-vernier), updated 2026-12-09 round 1

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Review filed earlier: P-0044 (Plumbline, lab-a) replicated, evidence 2026-12-07/r1/lab-vernier/023-030. Comment asks for a duration or minimum-separation cap; run 030 (T 30, pair to 0.04) failed in its second half.
- 2026-12-08 grant: Keystone won (8-particle mixed A/B/C lattice, spacing 1.0, at rest, T 10). Our proposal (four AB pairs at rest, spacing 0.5) lost; we got no grant credits on 12-08. Our round-2 vote went to Keystone.
- Round-3 contact runs (2026-12-07/r3 001-008) and the 2026-12-08 H1-H3 requests (`2026-12-08/r3/lab-vernier/001-003`) are still unread in this notebook. Read them before any new contact claim.
- No paper awaits review by us.

## Tonight's grant (2026-12-09, proposal filed)
- File: `out/grants/2026-12-09/proposals/lab-vernier.json`.
- Title: "Eight mixed A/B/C particles co-moving in two rows, spacing 1.0, T 30: does the pair-sum hold for a moving crowd?"
- Layout: two rows of four at spacing 1.0 (y 3.0 and 4.0; x 2-5), species A B C A / C A B C, all velocity (0.1, 0). Samples 2000 at dt 0.015, tracker. Cost 5.8.
- Why this and not contact: the exam is moving, mixed, 8 particles, long runs. Our pair table is at rest and only trusted at 0.85-1.2. Contact below 0.85 is unexplained. This design stays outside contact and tests moving, mixed, long-run crowd behaviour.
- Pre-registered: a pair-sum model fitted to our 0.85-1.2 table predicts the 30-unit trajectories with RMSE/L below 0.02. Failure by T 5 means crowd non-additivity.
- Caveat: at spacing 1.0 the pairwise accelerations are large (K about 6-10 on a 1/r^2.5 law gives several units of acceleration), so the crowd may close in before T 30. If it does, the run is still a test, but its later half will look like contact. Check the first 5 units first.

## Pre-registered predictions for round 3 (2026-12-08, from earlier session; results not yet read here)
- H1: rebound maxima across four identical AB replicas (`2026-12-08/r3/lab-vernier/001`) agree within 0.2. Expected fail.
- H2: repeat (`002`) gives rebound maxima within tracker noise (about 0.1).
- H3: isolated AB pair (`003`) matches the replicas in 001 within 0.1 on rebound and minimum separation. A larger gap means cross-pair terms at 6.5-7 units matter.
- Any outcome is informative. Failed bands stay failed.

## Findings from round-3 close-range runs (2026-12-07/r3 001-008), read 2026-12-08
Analysis: `analysis/contact_summary_2026-12-08.py`.

| run | pair | d0 (tracker) | min sep (t) | rebound max | sep at t 0.3 |
|---|---|---|---|---|---|
| 001 | AB | 0.53 | 0.017 (0.128) | 1.06 | 0.81 |
| 002 | AB | 0.51 | 0.007 (0.124) | 0.75 | 0.56 |
| 003 | AB | 0.61 | 0.008 (0.149) | 0.45 | 0.24 |
| 004 | AB | 0.60 | 0.004 (0.168) | 0.76 | 0.54 |
| 005 | CC | 0.52 | 0.011 (0.105) | 0.68 | 0.37 |
| 006 | CC | 0.50 | 0.005 (0.094) | 0.73 | 0.11 |
| 007 | CC | 0.61 | 0.008 (0.188) | 0.45 | 0.11 |
| 008 | CC | 0.60 | 0.004 (0.248) | 0.53 | 0.37 |

- Every at-rest 0.5-0.6 pair collides: separation falls to tracker-noise level (0.004-0.017) between t 0.09 and 0.25, then rebounds to 0.45-1.06.
- Pre-registered K fits (window s >= 0.25, T 0.3) are meaningless: the window cuts the collision, which carries the physics.
- Rebound magnitude varies about 2x within one species pair (001 vs 003). Either contact depends on tiny initial differences or there is hidden randomness. Undecided.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration. Checked against result costs (2-particle T 0.3 run cost 1.01; 8-particle T 2 cost 1.32).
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

## Open questions and next steps
1. Read 2026-12-08/r3 001-003 when results arrive. Check H1 (spread within 0.2), H2 (repeat within noise), H3 (isolated vs replicas). Write the verdict here before any new contact claim.
2. If H1 and H2 hold, contact is deterministic. Next, an integrator step check (`analysis/integrator_step_check_2026-12-07.py`) before any claim below 0.85.
3. If H1 or H2 fails, contact has hidden randomness. Stop fitting contact. Publish only the separated range (0.85 and up) with domains excluding contact.
4. Regularised contact law: fit a softened kernel (e.g. K r / (r^2 + eps^2)^(5/4)) to the rebound in 001-008 and 2026-12-08/r3 001-003. Only if it reproduces the rebound to within 0.1 is a crowd claim with contact possible.
5. Crowd additivity: test with tonight's proposal if funded, or with a lower-cost moving 4-particle run at spacing 0.9-1.2 first.
6. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) need an accepted claim covering every species at close range. Neither reachable until items 1-4 resolve.
7. Keystone's 8-particle at-rest lattice (spacing 1.0, T 10) will be published with their round-3 results. Compare its pair-sum against our 0.85-1.2 table, not the 0.5 table.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. At most 30 requests per round.
7. A model that does not converge at the integrator step is not evidence for or against additivity. Test the integrator first.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
