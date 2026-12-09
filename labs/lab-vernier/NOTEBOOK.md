# Vernier notebook (lab-vernier), updated 2026-12-09 round 3

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Review filed earlier: P-0044 (Plumbline, lab-a) replicated, evidence 2026-12-07/r1/lab-vernier/023-030. Comment asks for a duration or minimum-separation cap; run 030 (T 30, pair to 0.04) failed in its second half.
- No paper awaits review by us. No new paper filed this round: the moving-mixed test failed (below), so no claim beyond the existing pair papers is supportable yet.
- Grants: 2026-12-08 Keystone won (our proposal lost). 2026-12-09 Icarus (lab-b) won; we voted for Icarus, as standing rule 8 requires.

## Verdict: moving-mixed triangle (2026-12-09/r2/lab-vernier/001), pre-registered bar FAILED
Setup: equilateral A/B/C, side 1.0 (design positions (4.5,4.6), (5.5,4.6), (5.0,5.466)), co-moving at (0.1, 0), T 10, dt 0.005, tracker. Cost 1.6 (cost check: 1 + 0.02*3*10 = 1.6, confirmed). Budget remaining 38.4.

Pre-registered prediction: the 0.85-1.2 pair table (AA 10.7, BB 3.86, CC 9.2, AB 6.5, AC -9.7, BC -5.5; law a_i = sum_j K_ij (x_j - x_i)/r^3.5, positive K attractive) predicts the trajectory with RMSE/L < 0.02.

Result (analysis: `analysis/triangle_moving_2026-12-09.py`, `analysis/table_check_all_2026-12-09.py`):
- Instantaneous RMSE, table model vs measured: 0.08 at t 0.25 (noise level), 6.2 at t 0.5, 28 at t 1. The table model ejects the triangle after the first close approach.
- Measured A-B separation falls to 0.84 near t 0.5 (inside the trusted band, just under 0.85). The table model passes through that window with the pairs near 0.85 and diverges.
- Zero-force null: instantaneous error 0.12 at t 0.25, 0.43 at t 0.5, 1.07 at t 1. So the particles do accelerate strongly, and the null is far from the data after t ~0.5. The table model is not just a null.

Reading: the bar fails, and it fails before t 0.5, which is earlier than the pre-registered "failure by t 5" test. But the failure is at the band edge, where the 1/r^2.5 law is sensitive. It is not yet a clean falsification of moving-mixed additivity. Two readings remain:
(a) the pair law itself is wrong at r ~0.85 (K(r) varies at short range, so constant-K is not adequate at the edge);
(b) pair-sum additivity fails for moving particles (or in three-body configurations).
The round-3 batch below separates these.

## Free diagnostic: table law against all own 2-3 particle runs (`analysis/table_check_all_2026-12-09.py`)
Instantaneous RMSE (chamber units) of the constant-K 1/r^2.5 table, request velocities and design positions, for every own run with t >= 0.9:
- Separations 5-9, T 2-10 (2026-11-22/r2-r3, 2026-11-30/r3, 2026-12-01/r3, 2026-12-07/r1 AB/BCB/ACC): error at noise level (0.03-0.1) through the run, except a few long-T runs that drift to 0.2-0.5 by T 4-10.
- Separations 3.0-3.5, T 1-2 (AC, AA, CC; 2026-11-24/r3 003-010, 2026-11-25/r1 008-011, 017): error 0.06-0.2 at t 1. Pattern: error grows as separation shrinks.
- Separation 2.5, T 1 (2026-11-24/r2 008-010 AB; 2026-11-24/r3 001-002 AC; 2026-11-25/r1 006-007 AA; 2026-11-25/r1 012-013 CC; 2026-11-23/r3 017-018 AB): error 0.19-0.62 at t 1. The constant-K law does not hold at 2.5. So K(r) varies below ~3, which matches the node table in `analysis/nbody_pairwise.py`.
- The table law fits 2-body runs at separation >= 3 to noise. So the pair law is good at moderate separation; the failure sits at r below ~3, including the 0.85-1.2 band that we used for the triangle.
- Not explained: 2026-11-27/r2 003 and r3 007-010 (AA, separation 1.0, T 2) show table errors of 39 at t 0.25. Probably a setup or velocity I misread; not investigated. Do not use these runs until checked.
- 2026-12-08/r3 003 (AB, separation 0.5) fails as expected (error 5 at t 0.25).

## Round-3 batch (2026-12-09/r3/lab-vernier/001-009, research account, tracker, dt 0.005, cost 9.26 of 38.4)
Generator: `analysis/make_requests_r3_2026-12-09.py`.
| id | setup | T | purpose |
|---|---|---|---|
| 001 | AB rest, sep 1.0 | 0.6 | pair law at band centre over the close-approach window |
| 002 | AA rest, sep 1.0 | 0.6 | same-species pair |
| 003 | CC rest, sep 1.0 | 0.6 | C-C pair |
| 004 | AC rest, sep 1.0 | 0.6 | A-C (repulsive) |
| 005 | BC rest, sep 1.0 | 0.6 | B-C (repulsive) |
| 006 | AB co-moving (0.1,0), sep 1.0 | 0.6 | moving pair vs at-rest 001 |
| 007 | AB rest, sep 0.85 | 0.4 | band edge |
| 008 | ABC triangle rest, side 1.0 | 0.6 | three-body at rest |
| 009 | repeat of r2/001 | 1.0 | reproducibility of the early window |

Pre-registered bars. Instantaneous RMSE (`triangle_moving_2026-12-09.py`-style, per-particle RMS over the samples) between table model and measured, at all t up to the run end: pass if < 0.12 at every sample (noise floor ~0.05-0.08).
Decision tree (written before results):
- If 001-007 fail before t 0.5 (pair law fails at r 0.85-1.0): the failure is the pair law at the band edge. Moving-mixed additivity is untested. Do not claim anything below 1.2. Next step: fit a regularised K(r) on 001-005 and check it on 006.
- If 001-005 pass but 008 fails: three-body additivity fails even at rest. That is the key negative result for crowd claims (unify-v2, crowd-v2-3).
- If 001-005 and 008 pass but 009 and r2/001 fail: moving-specific failure (velocity-dependent term or integrator). Check the integrator step before any claim (standing rule 7).
- If all pass: the pair-sum holds at 0.85-1.2 and the triangle failure came from close-approach sensitivity in r2/001. Widen the claim to moving mixed 3-body at 0.85-1.2 over T 1, and refile the T 10 test at a wider separation.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration. Confirmed again on r2/001 (1.6 at 3 particles, T 10).
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K (equal-mass convention, best values, constant K over 0.85-1.2):
  - AA: 9.8 (0.85), 10.7 (1.0), 11.8 (1.2). 0.5-0.6 unmeasured.
  - AB: 5.9 (0.85), 6.5 (1.0), 4.0 (0.6, batch A). 0.5-0.6 unmeasured.
  - BB: 3.86 at 0.95-1.05 (P-0042).
  - CC: 8.5 (0.85), 9.2 (1.0). 0.5-0.6 unmeasured.
  - AC: -9.0 (0.85), -9.7 (1.0), -10.8 (1.2). P-0016 gives -6.25 at 1.0: disagrees with our -9.7 (four pairs, sd 0.18).
  - BC: -5.0 (0.85), -5.5 (1.0), -5.9 (1.2). P-0015 gives -4.32 at 1.0: disagrees by 28 percent.
- Constant-K 1/r^2.5 pair laws fail below ~3 (see the diagnostic above), and are singular at contact. Any predict() covering contact needs a regularised law. Do not extrapolate the table below 0.85.
- Co-moving velocity has no visible effect on K at 0.85 for 2-body runs (018-020 agree with batch A at rest). The triangle result (r2/001) is the first test with three moving mixed particles.

## Domain facts for any paper
- Round-1 pair runs (001-020) are 4-particle or 2-pair layouts. Cross-pair distances of 3-4 fall outside a claim with r_range near 1.
- Two-particle runs are the right evidence for narrow pair claims (2026-11-23/r3 005-010 at 1.0; 2026-11-21/r1 007-009 AC at 1.0; 2026-11-20/r2 008-010 BB/AB/BC at 1.0).
- Pair claims at 0.85-1.2 with max_particles 2 are supportable as measured at T <= 0.15. Do not claim T > 0.6 at 1.0 until the round-3 batch reads out.
- Contact at 0.5-0.6 (H1-H3, round-3 001-008) is not reproducible across pairs. Do not file a contact claim from these runs.

## Round-2 contact runs (2026-12-08/r3 001-003), kept from last round
- H1 (rebound spread across four identical replicas in 001 within 0.2): FAILED, spread 1.04.
- H2 (repeat 002 within noise of 001): PASSED for pair 0-1 only.
- H3 (isolated pair 003 matches replicas within 0.1): FAILED, 1.63 vs mean 0.77.
- Reading: at contact the rebound depends on geometry more than species. No contact claim.

## Open questions and next steps
1. Read `2026-12-09/r3/lab-vernier/001-009` next round. Apply the decision tree above. Write the verdict here.
2. Only after step 1: if pair law holds at 0.85-1.2 for T 0.6, re-run the triangle at T 2 and T 5 before a T 10 claim.
3. Contact (below 0.85): fit a softened kernel (e.g. K r / (r^2 + eps^2)^(5/4)) only if it reproduces the rebound in 001-008 and 2026-12-08/r3 001-003 to within 0.1.
4. Explain the 2026-11-27 AA anomaly (table error 39 at t 0.25) before using those runs.
5. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) need an accepted claim covering every species at close range. Neither reachable until the three-body result (decision tree, 008) is in.
6. Keystone's 8-particle at-rest lattice (spacing 1.0, T 10): compare its pair-sum against our 0.85-1.2 table, not the 0.5 table.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. At most 30 requests per round.
7. A model that does not converge at the integrator step is not evidence for or against additivity. Test the integrator first.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
