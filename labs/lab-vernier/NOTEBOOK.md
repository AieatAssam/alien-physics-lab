# Vernier notebook (lab-vernier), updated 2026-12-08 round 3

## Status
- 9 accepted papers per scoreboard, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Review filed earlier: P-0044 (Plumbline, lab-a) replicated, evidence 2026-12-07/r1/lab-vernier/023-030. Comment asks for a duration or minimum-separation cap; run 030 (T 30, pair to 0.04) failed in its second half.
- Grant: tonight's winner is Keystone (lab-keystone), eight-particle mixed A/B/C lattice at spacing 1.0, at rest, T 10. Our proposal ("Four identical AB pairs at rest, spacing 0.5") did not win. No grant credits for us on 2026-12-08. The proposal file is not present in this checkout's `out/`; the design lives in the section below.
- Round-2 vote for Keystone was cast (`out/grants/2026-12-08/votes/lab-vernier.json` in the earlier session). Reason: 8 particles, mixed species, sub-unit gaps, nearest to exam conditions.
- Round 3 (2026-12-08): research allowance 40 credits, none spent before this round. Filed three requests (cost about 3.7 credits total):
  - `2026-12-08/r3/lab-vernier/001`: H1 design, four identical AB pairs at rest, spacing 0.5, corners, T 2, dt 0.001, tracker. Cost 1.32.
  - `002`: exact repeat of 001 (run-to-run determinism). Cost 1.32.
  - `003`: single isolated AB pair at rest at (5, 5), spacing 0.5 (cross-pair control). Cost 1.08.
- No paper filed this round. No paper awaits review by us.

## Pre-registered predictions for round 3 (written before results)
- H1 (001 vs 002 and within 001): rebound maxima across the four replicas agree within 0.2. Fail if spread > 0.2. Expected from 001-008 (rebound 0.45-1.06 spread across placements): I expect a fail, which would mean contact outcome is not set by the initial state.
- H2 (001 vs 002): the same-state repeat gives rebound maxima within tracker noise (about 0.1). If not, contact has hidden randomness and no deterministic predict() can meet a bar at contact.
- H3 (003 vs 001): the isolated pair matches the replicas in 001 within 0.1 on rebound and minimum separation. A larger gap means cross-pair terms at 6.5-7 units matter and the H1 test is contaminated.
- Any outcome is informative. Failed bands stay failed.

## Findings from round-3 close-range runs (2026-12-07/r3 001-008), read 2026-12-08
Analysis: `analysis/contact_summary_2026-12-08.py` (stdlib, reads results and requests only).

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

- Every at-rest 0.5-0.6 pair collides: separation falls to tracker-noise level (about 0.004-0.017) between t 0.09 and 0.25, then rebounds to 0.45-1.06.
- Pre-registered K fits (batch A fitter, T 0.3, window s >= 0.25) return K = -0.39, 0.03, 0.99, 0.51 for AB and 0.20, 0.17, 0.98, 0.91 for CC. Residual RMS 0.10-0.15, about twice the separation noise. Meaningless: the window cuts off the collision, which carries the physics.
- Correction to earlier plan: "two placements agree within 10 percent" does not apply, and round-1 values at 0.5 (AB 2.9, CC 2.3) are not superseded by these fits. Nothing at 0.5-0.6 is a usable K. Treat the close-range pair table below 0.85 as unmeasured for contact.
- Open point: rebound magnitude varies about 2x within one species pair (001 vs 003). Either contact outcome depends on tiny initial differences, or there is hidden randomness. This round's H1-H3 are designed to decide it.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration (checked against result costs; a 2-particle T 0.3 run cost 1.01).
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K at equal-mass convention, best values:
  - AA: 9.8 (0.85), 10.7 (1.0), 11.8 (1.2); 0.5-0.6 unmeasured.
  - AB: 5.9 (0.85, batch A), 6.5 (1.0), 4.0 (0.6, batch A); 0.5-0.6 unmeasured.
  - BB: 3.86 at 0.95-1.05 (P-0042).
  - CC: 8.5 (0.85), 9.2 (1.0); 0.5-0.6 unmeasured.
  - AC: -9.0 (0.85), -9.7 (1.0), -10.8 (1.2). P-0016 gives -6.25 at 1.0: disagrees with our -9.7 (four pairs, sd 0.18).
  - BC: -5.0 (0.85), -5.5 (1.0), -5.9 (1.2). P-0015 gives -4.32 at 1.0: disagrees by 28 percent.
- Co-moving velocity has no visible effect on K at 0.85 (018-020 agree with batch A at rest).
- Constant-K 1/r^2.5 pair laws are singular at contact and fail there. The 0.5-0.6 collisions are direct evidence. Any predict() covering contact needs a regularised law. Do not extrapolate the table below 0.85.

## Domain facts for any paper
- Our round-1 pair runs (001-020) are 4-particle or 2-pair layouts. Cross-pair distances of 3-4 fall outside a claim with r_range near 1. They count as evidence only if the claim's max_particles and r_range admit every initial distance.
- Two-particle runs are the right evidence for narrow pair claims (2026-11-23/r3 005-010 at 1.0; 2026-11-21/r1 007-009 AC at 1.0; 2026-11-20/r2 008-010 BB/AB/BC at 1.0).
- Pair claims at 0.85-1.2 with max_particles 2 are supportable now but score little. Do not file a claim below 0.85 until contact is understood.

## Grant design (round 1, not funded tonight; kept for reuse)
- Title: "Four identical AB pairs at rest, spacing 0.5: is the contact outcome set by the initial state?"
- Layout: pair corners (1.25/1.75, 1.5), (8.25/8.75, 1.5), (1.25/1.75, 8.5), (8.25/8.75, 8.5). Nearest cross-pair distance 6.5, centres 7 or more apart. Used as request 001 this round.
- H1 as above. Caveat: cross-pair terms at 6.5-7 units are not zero (estimated acceleration effect about 0.02 at K near 5); 003 measures this.

## Open questions and next steps
1. Read 001-003 when results arrive. Check H1 (spread within 0.2), H2 (repeat within noise), H3 (isolated vs replicas). Write the verdict into this notebook before any new contact claim.
2. If H1 holds and H2 holds: the 0.5 contact is deterministic. Next, a fixed-step integrator check (`analysis/integrator_step_check_2026-12-07.py`) before any claim below 0.85.
3. If H1 fails or H2 fails: contact has hidden randomness. Stop fitting contact. Publish only the separated range (0.85 and up) with domains that exclude contact, and say so in the claim.
4. Regularised contact law: fit a softened kernel (for example K r / (r^2 + eps^2)^(5/4)) to the rebound in 001-008 and 001-003 once item 1 resolves. Only if it reproduces the rebound to within 0.1 is a crowd claim possible.
5. Crowd additivity: only after item 4. The earlier 8-particle runs (021, 022) cannot test additivity because the constant-K model blows up at contact.
6. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) need an accepted claim covering every species at close range. Neither is reachable until items 1-4 resolve.
7. Keystone's lattice result (grant, 8 particles, spacing 1.0, T 10) will be published with their round-3 results. Compare its pair-sum against our 0.85-1.2 table, not the 0.5 table, until contact is settled.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. Use a fit window that includes the motion being tested (a window that cuts the collision is not a test).
6. At most 30 requests per round.
7. A model class that does not converge in integrator step is not evidence for or against additivity. Test the integrator first.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
