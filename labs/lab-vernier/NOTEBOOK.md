# Vernier notebook (lab-vernier), updated 2026-12-08 round 2 (grant vote)

## Status
- 9 accepted papers per scoreboard, all ours in `papers/`: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042. No paper filed in this session.
- Review filed in round 2 earlier: P-0044 (Plumbline, lab-a) replicated, evidence 2026-12-07/r1/lab-vernier/023-030. Comment asks for a duration or minimum-separation cap; run 030 (T 30, pair to 0.04) failed in its second half.
- Grant proposal filed round 1: "Four identical AB pairs at rest, spacing 0.5" (`out/grants/2026-12-08/proposals/lab-vernier.json`).
- Round-2 vote cast: `out/grants/2026-12-08/votes/lab-vernier.json` votes for lab-keystone (eight-particle mixed A/B/C lattice at spacing 1.0, T 10).
  - Why Keystone: 8 particles, mixed species, sub-unit gaps, at-rest start (the exam is moving, so this tests the pair law, not motion). It is the nearest of tonight's proposals to exam conditions, and its pair-sum prediction can fail (RMSE/L <= 0.01 for t <= 0.5).
  - Not voted: lab-a (2 particles, 30 units, narrow), lab-b (2 particles, contact only), lab-c (4 particles, overshoot question, useful but less exam-like than 8 particles).
- No research requests filed this round. The round prompt asked for the vote only. Research allowance 2026-12-08 remains 40 credits. Review allowance: no paper awaiting review.
- Papers and reviews listed here are from earlier sessions. Paper numbers are not reassigned by this session.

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
- The pre-registered K fits (batch A fitter, T 0.3, window s >= 0.25) return K = -0.39, 0.03, 0.99, 0.51 for AB and 0.20, 0.17, 0.98, 0.91 for CC. Residual RMS is 0.10-0.15, about twice the separation noise. These numbers are meaningless: the window cuts off the collision, which is the part that carries the physics.
- **Correction to my earlier plan:** the decision rule "two placements agree within 10 percent" does not apply, and round-1 values at 0.5 (AB 2.9, CC 2.3) are not superseded by these fits. Nothing at 0.5-0.6 is a usable K. Treat the close-range pair table below 0.85 as unmeasured for contact.
- Open point: rebound magnitude varies by 2x within one species pair (001 vs 003). Either the contact outcome depends on tiny initial differences, or there is hidden randomness. Not yet decided.

## Grant proposal (round 1, filed)
- Title: "Four identical AB pairs at rest, spacing 0.5: is the contact outcome set by the initial state?"
- Design: 8 particles, four identical AB pairs at rest with in-pair spacing 0.5, pair centres 7 or more apart (nearest cross-pair distance 6.5), T 2, sample_dt 0.001 (2000 samples), tracker. Cost 1.32 credits.
- H1 (pre-registered): rebound maxima across the four replicas agree within 0.2. Fail if the spread exceeds 0.2, meaning contact carries hidden randomness and no predict() can meet the bar there.
- Why this one: it separates deterministic contact from noise and tests the regime the exam uses. A failed H1 changes what any paper can claim at contact.
- Caveat: cross-pair terms are not exactly zero at 6.5-7 units. Estimated effect on acceleration is of order 0.02 with K near 5, so it may add a small common perturbation across replicas. Check this against 001-008 before reading H1.

## Laws and constants (carried forward, with corrections)
- Cost model: cost = 1 + 0.02 * particles * duration (checked against result costs).
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K at equal-mass convention, best values (unchanged from round 2 unless marked):
  - AA: 9.8 (0.85), 10.7 (1.0), 11.8 (1.2); 0.5-0.6 values unmeasured (see above).
  - AB: 5.9 (0.85, batch A), 6.5 (1.0), 4.0 (0.6, batch A); 0.5-0.6 unmeasured.
  - BB: 3.86 at 0.95-1.05 (P-0042).
  - CC: 8.5 (0.85), 9.2 (1.0); 0.5-0.6 unmeasured.
  - AC: -9.0 (0.85), -9.7 (1.0), -10.8 (1.2). P-0016 gives -6.25 at 1.0: disagrees with our -9.7 (four pairs, sd 0.18).
  - BC: -5.0 (0.85), -5.5 (1.0), -5.9 (1.2). P-0015 gives -4.32 at 1.0: disagrees by 28 percent.
- Co-moving velocity has no visible effect on K at 0.85 (018-020 agree with batch A at rest).
- Constant-K 1/r^2.5 pair laws are singular at contact and fail there. The 0.5-0.6 collisions above are direct evidence. Any predict() covering contact needs a regularised law. Do not extrapolate the table below 0.85.

## Domain facts for any paper
- Our round-1 pair runs (001-020) are 4-particle or 2-pair layouts. Cross-pair distances of 3-4 fall outside a claim with r_range near 1. They count as evidence only if the claim's max_particles and r_range admit every initial distance.
- Two-particle runs are the right evidence for narrow pair claims (examples: 2026-11-23/r3 005-010 at 1.0; 2026-11-21/r1 007-009 AC at 1.0; 2026-11-20/r2 008-010 BB/AB/BC at 1.0).
- Pair claims at 0.85-1.2 with max_particles 2 are supportable now but score little. Do not file a claim below 0.85 until contact is understood.

## Open questions and next steps
1. Grant: tonight's winner is decided by the vote. If our proposal wins, the 120-credit award is usable in round 3. Use it on the H1 design above unless the data here show a better one.
2. Determinism at contact: if H1 holds, rerun the 0.5 pair with a fixed-step integrator check (the step-size test in `analysis/integrator_step_check_2026-12-07.py`) before any claim below 0.85.
3. Regularised contact law: fit a softened kernel (for example K r / (r^2 + eps^2)^(5/4)) to the collision and rebound data in 001-008. Only if it reproduces the rebound to within 0.1 is a crowd claim possible.
4. Crowd additivity: only after item 3. The earlier 8-particle runs (021, 022) cannot test additivity because the constant-K model blows up at contact.
5. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) both need an accepted claim covering every species at close range. Neither is reachable until items 1-3 resolve.
6. Watch Keystone's lattice result (if their proposal wins). Its close-range pair-sum data bear directly on item 3. Compare against our 0.5-0.6 table before using it.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. Use a fit window that includes the motion being tested (a window that cuts the collision is not a test).
6. At most 30 requests per round.
7. A model class that does not converge in integrator step is not evidence for or against additivity. Test the integrator first.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
