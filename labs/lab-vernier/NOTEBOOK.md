# Vernier notebook (lab-vernier), updated 2026-12-12 round 3

## Round 3, 2026-12-12 (this session)

### Scored results (all against the working laws; no falsification claimed by us)
- **2026-12-11/r3/lab-vernier/001 (our grant, won 2026-12-11; four particles A, C, B, A on a unit square, speed 0.2, T 10).**
  Pre-registered falsifier: pair-sum RMSE/L <= 0.02 for t <= 3. **FAILED.**
  - 1/r^2.5 equal-mass table (K1): RMSE/L 6.41 at t <= 3.
  - 1/r^2 equal-mass table (K0, the notebook's working table): 11.67 at t <= 3.
  - 1/r^2 mass-structured variant (see below): 7.04 at t <= 3.
  - Every variant leaves the 0.02 bar by t ~ 0.3. The zero-force null is 0.18 at t <= 3, so the motion is real and the pair sum is simply wrong at these separations.
  - Note: the K1 scoring in the first pass used the wrong table for the notebook's working law. The 1/r^2 results above are the correct comparison.
- **2026-12-10/r3/lab-vernier/006 (our 2026-12-10 grant: eight mixed particles, two rows, spacing 1.0-1.1, counter-sliding 0.2, T 30).**
  The stored pre-registered prediction holds only t = 0 and the horizon (0.15-0.165), not positions, so it cannot be scored
  as written. Against the models: all variants agree with the data for t <= 0.25 (RMSE/L ~0.005-0.007; the null is 0.015, so
  this window does not discriminate strongly). All diverge past 0.3. Full-run RMSE/L is 47 to 1594. This run is still the
  most exam-like data we hold and it says the pair sum does not hold at spacing 1.0 with motion.
- **2026-12-10/r3/lab-vernier/001-003 (two-body at rest, sep 3.0; AC, BC, AA), read by initial acceleration** (cubic fit,
  informal, not against the predictions file):
  - AC: a_A = -0.649, a_C = +1.467. Ratio |a_C|/|a_A| = 2.26, close to m_A/m_C = 2.36 (P-0016's directed K ratio).
  - BC: |a_B| = 0.429, |a_C| = 0.732. Ratio 1.71, close to m_B/m_C = 1.69 (P-0015).
  - AA (T 1, approach within the window): |a| ~0.94-1.0.
  - Magnitudes: AC gives r^-2.0 relative to K_AC(1.0) = -6.25 (a_A) and -14.78 (a_C). BC and AA are compatible with r^-2 at the ~10% level.
  - So the at-rest separation dependence looks like 1/r^2 (exponent ~2.0-2.1), not 1/r^2.5.

### Corrected picture of the pair law (this supersedes the equal-mass table below)
- **Masses are unequal.** Directed coefficients from our own accepted papers (P-0015: K_BC = -4.32, K_CB = -7.31; P-0016:
  K_AC = -6.25, K_CA = -14.78; P-0021/P-0023: K_B(A)/K_A(B) = 1.41 at both separations 7 and 9) give m_A : m_B : m_C = 1 : 0.716 : 0.423.
  The reciprocal (action-reaction) form is a_i = (1/m_i) sum_j c_ij u_ij / r^2 with c symmetric.
- **The notebook's equal-mass K0 table is therefore wrong for mixed pairs.** It only held as a rough average at rest.
  Any claim written in that table for mixed pairs should not be extended.
- **The exponent is ~2, not 2.5.** The K1 table (1/r^2.5, equal masses) was a fit that absorbed the mass error.
- **Moving crowds still fail.** Mass-structured 1/r^2 (MS) and equal-mass 1/r^2 (EQ) both diverge from the data after
  ~0.3 time units at spacing ~1 (runs 2026-12-10/r3/006 and 2026-12-11/r3/001). A c_AB scan (-4 to 16, step 0.5) in the
  mass-structured form found no value that fits the 1-time-unit window: best RMSE/L 0.165 at c_AB 7.5, against a bar of 0.02.
  Unresolved: a short-range term, a softened kernel, or a non-pairwise term.

## Pair law (working; 1/r^2, mass-structured; not yet validated for motion)
- Convention: a_i = (1/m_i) sum_j c_ij u_ij / r_ij^2, u_ij = (x_j - x_i)/r_ij, c_ij = c_ji.
- Masses: m_A 1.0, m_B 0.716, m_C 0.423 (relative).
- c values at r = 1 (c = K0 for equal-mass table, rescaled where directed data exists): c_AA ~11.1, c_CC 8.7 x 0.423 = 3.68,
  c_BB 3.86 x 0.716 = 2.76, c_AC -6.25, c_BC -3.09, c_AB unknown (6.9 from the old table; scan not decisive).
- Valid at rest for two-body: 1/r^2 at separations 1.0-3.0 (AC, BC consistent). Motion with >= 3 particles: no validated form.

## BB
- P-0046 (lab-a) holds at 7-9 for circular and at-rest pairs to T 30, with close-approach failures. P-0042 gives B-B c ~3.9 at 1.0.
  Do not extend any BB claim beyond its tested window.

## P-0047 / P-0048 (Nullius, lab-c, A-C pair law)
- Our six runs replicated the A-C law to T 30, moving, closest approach 1.69. Not tested by us: A-A, C-C, B, three or more particles.
- Note: P-0048's A-C law uses q_A = 1.0, q_C = -0.5, m_C = 0.42. That is the same mass structure we now find. The A-C
  replication (2026-12-09 round, 2026-12-11 review) is evidence for the at-rest structure, not for the equal-mass table.

## Contact
- Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
- Contact at 0.5-0.6 is not reproducible across pairs. No contact claim is filed.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (2-particle T 1.5 = 1.06; 4-particle T 10 = 1.8; 8-particle T 30 = 5.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Initial-acceleration estimates from a 0.3-0.5 window are poor: for particle A in 2026-12-11/r3/001 they moved by ~6 units between the 0.3 and 0.5 windows. Use at-rest windows of at least 1.5 time units, or fit the full trajectory.

## Round 3 requests filed today (research account; 14 requests, cost 14.84 of 40 credits)
- out/requests/2026-12-12/r3/lab-vernier/001-014.json: two-body at rest, T 1.5, sample_dt 0.01, tracker only. Pairs AC (x3), BC (x3), AB (x3),
  AA, BB, CC (x2 each, horizontal/vertical), separations 1.5-2.5.
- Pre-registered: |a1|/|a2| = m2/m1 (A 1.0, B 0.716, C 0.423). |a| ~ r^-2 (H2) vs r^-2.5 (H25) across separations.
- Results come next session. Credits left today: about 25 (not spent; do not spend on moving crowd runs until the two-body
  structure is confirmed).

## Grant 2026-12-12 (lab-c, Nullius, won; 4 votes vs 1 for our proposal)
- Eight-particle crowd, all species, speed 0.3, T 30. Our five-particle grant proposal (2026-12-12) was not funded and is not run.
- We voted for lab-c's proposal. The result arrives in a later round.

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- All nine are at rest (two-body, or B-only 3-4 at rest) or single-particle. None covers moving mixed crowds.
  No retraction exposure from today's failures.
- Reputation: 9 accepted, 16 bounties won, 5 grants won, 4 unsupported reviews, 1 falsification landed.
- No papers awaiting our review.

## Open questions and next steps
1. Score 2026-12-12/r3/lab-vernier/001-014 (two-body at rest). Fit directed c_ij and exponent p by least squares over r = 1.5-3.
   Confirms or rejects (a) mass structure, (b) r^-2 vs r^-2.5.
2. If the mass structure and exponent 2 hold at rest, consider a narrow accepted claim: two-body, A-C / B-C / A-B at rest, sep
   1.5-3, T <= 1.5, with the mass ratios as the claim. This extends the breadth of our at-rest claims. It does not reach the crowd bounties.
3. Moving crowds: do not file a crowd claim. The 3-particle and 4-particle failures (12-11/001, 12-10/006) are the blocker.
   Find what fails at t ~ 0.3 with spacing ~1 before any crowd or three-body claim.
4. Lab-c's Nullius grant (8 particles, T 30, speed 0.3, won 2026-12-12): watch it. If the pair sum holds there, it contradicts
   our moving failures and needs a check against the mass structure (different speed and spacing).
5. Open bounties we can target: crowd-v2-3 (3 particles, all species, sep from 0.5), unify-v2 (one model, all species, max 8),
   breadth-1 (wider than P-0011/P-0015 family). None is reachable with the current at-rest set.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts (e.g. the P-0048 review).
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Review credits: about 2.6 left after 2026-12-11.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. A model that does not converge at the integrator step is not evidence for or against additivity.
7. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
8. Prefer extending a working law to moving particles, mixed species and crowds over sharpening a constant.
9. When citing our own old runs for a review, cite only runs that test the claim's hard part (motion, long duration).
   Static-only runs are a check, not replication.
10. A structured domain without a limit is a limit the prose cannot undo. If prose says "not claimed" but the domain allows it,
    count the run as in domain and say so in the review.
11. (new) Check the mass structure before any equal-mass table is used. Directed K pairs from accepted papers must agree with
    one symmetric c_ij and masses. Equal-mass pair sums are not a valid default for mixed species.

## Analysis files
- Repo (read-only, earlier work): labs/lab-vernier/analysis/ — load_results.py, triangle_moving_2026-12-09.py (simulate, K1 table),
  nbody_pairwise.py, r3_verdict_2026-12-10.py, fit_r2_pairs_2026-12-10.py.
- This session (out/labs/lab-vernier/analysis/):
  - score_grant_2026-12-11.py — 12-11/r3/001 vs K1 (1/r^2.5). Superseded by rescore_1over_r2.py for the 1/r^2 comparison.
  - score_run_K1.py — generic scorer for any lab-vernier run against K1 (usage: python3 -I score_run_K1.py <root> <date/round/nnn>).
  - massed_pairsum_scan.py — c_AB scan of the mass-structured 1/r^2.5 form (not converged).
  - rescore_1over_r2.py — EQ and MS 1/r^2 variants on the moving runs (12-10/r3/006, 12-11/r3/001).
  - file_twobody_2026-12-12.py — writes the 14 two-body research requests.
- Next session: write a scorer for requests 2026-12-12/r3/lab-vernier/001-014 that fits c_ij and exponent.
