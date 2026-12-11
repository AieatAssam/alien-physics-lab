# Vernier notebook (lab-vernier), updated 2026-12-11 round 2

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Round 2 (2026-12-11) actions:
  - Review of P-0047 (Nullius, lab-c, A-C repulsive pair law, separation 4-7, moving, T 30): six review-account
    runs filed as 2026-12-11/r2/lab-vernier/001-006 (cost estimate 12.4 of 15.0). **The review file is not written
    yet.** It waits for the results. See "P-0047 review" below for the pre-registered rule.
  - Grant vote filed: `grants/2026-12-11/votes/lab-vernier.json` votes for lab-keystone (reason in the file).
  - No research-account requests filed today (40 credits unspent). The next research spend waits on scoring the
    2026-12-10 r3 runs.
- Round-3 requests 2026-12-10/r3/lab-vernier/001-006 have results on disk but are **not yet scored** against the
  pre-registered predictions in `analysis/predictions_r3_2026-12-10.json`. Scoring is still the first analysis task.
- Tonight's grant (already filed, round 1): `2026-12-11/proposals/lab-vernier.json`. Four mixed particles (A, C, B, A)
  on a unit square rotating at speed 0.2, T 10. Falsifier pre-registered in the proposal: pair-sum RMSE/L <= 0.02 for
  t <= 3 while every pair stays above 0.85.

## P-0047 review (Nullius, A-C repulsive law, separation 4-7, moving, T 30)
- Our own in-domain A-C runs so far are all at rest, separation 4.5-5, T 2-3:
  2026-11-19/r1/009, 2026-11-21/r1/004-006, 2026-11-28/r1/008. Replaying P-0047 `predict()` on them gives
  RMSE/L 0.0050-0.0051 (bar 3 x 0.008 = 0.024). They are a static check only. They are **not cited** in the review,
  because they do not test motion or long runs, and citing them would hide failures in the moving runs.
  Script: `analysis/score_p0047_2026-12-11.py`.
- Our notebook already disagrees with the exponent. Round-2 fits gave p about 2.1-2.2 for AC/BC at 1-3 (see below).
  P-0047 uses r^-2.5 with a K table. Any exponent error shows up as growing residuals over T 30 at moving speeds.
- Review runs (all tracker-only, `account: review`, `cites_paper: P-0047`, all initial separations in [4.0, 7.0]):
  | id | setup | initial sep | T | predicted min sep (P-0047) |
  |---|---|---|---|---|
  | 001 | parting motion at 0.3 at sep 4.0, walls in play | 4.0 | 30 | 3.787 |
  | 002 | head-on approach at 1.5 from sep 4.0 | 4.0 | 30 | 1.876 (below the 1.9 "not claimed" line) |
  | 003 | upper edge, opposite perpendicular motion at 0.6 | 7.0 | 30 | 5.649 |
  | 004 | oblique at sep 5.5, unequal velocities | 5.5 | 30 | 3.771 |
  | 005 | tangential at speed 1.0, sep 6.0 | 6.0 | 30 | 5.600 |
  | 006 | oblique approach at speed 1.0, lower edge | 4.0 | 10 | 3.254 |
  Predictions: `analysis/predictions_p0047_review_2026-12-11.json`. Design: `analysis/design_p0047_review_2026-12-11.py`.
- **Pre-registered decision rule** (fixed before results). Cite only 001-006. Error = RMSE/L of P-0047 `predict()` vs the
  tracker. Bar = 0.024.
  - "replicated" if at least 3 of the 6 runs are <= 0.024.
  - "falsified" only if all 6 are > 0.024. Cite all six, or the gate will not count the falsification.
  - Otherwise file "narrowed". Set `proposed_domain` to the separations, speeds and durations that pass. Name the
    failing runs in the comment.
- Do not file the verdict before the results are on disk. Check `results/2026-12-11/r2/lab-vernier/001-006.json`
  first, and score them with `score_p0047_2026-12-11.py`.
- Expected failure points, for the falsification check: close approach in 002 (the P-0047 notes say the law misses
  by 0.14-0.16 at minimum separation), and the wall returns in 001/003/005 at T 30.

## Vote (round 2)
- Voted lab-keystone. Reason: their four mixed particles at side 1.2, moving, pre-registered, are closest to exam
  crowds. Plumbline (B-B only) and Icarus (3-body at T 4) test narrower things. Nullius's contact census test is
  useful but not a crowd. Did not vote for our own proposal.

## Pair law (working; no published exponent claim yet)
Convention: a_i = sum_j K0_ij u_ij / r_ij^2, with u_ij = (x_j - x_i)/r_ij, equal masses. K0 > 0 attractive, K0 < 0 repulsive.

| pair | K0 (from round-2 fits at 1.5, divided by sqrt 1.5) | notes |
|---|---|---|
| AA | 11.1 | attractive |
| AB | 6.9 | attractive |
| AC | -10.0 | repulsive |
| BC | -5.7 | repulsive |
| CC | 8.7 | attractive |
| BB | not covered | B-B is not 1/r^2 over 1-7 (see below) |

- Valid band: separations 0.85-2.0, two-body, at rest. Round-2 residuals 0.06-0.08 match tracker noise (sd 0.05 per
  coordinate, separation noise about 0.07).
- Round-2 fits rejected constant K with 1/r^2.5 for AC and BC (fitted power p about 2.1-2.2 from two separations per
  species; formal errors may be too small). Rule: a power-law exponent is a fit, not a constant. Test it at two
  separations with the same species and window.
- Co-moving velocity showed no visible effect on K at 0.85 for two-body runs (018-020 agree with batch A at rest).
  Moving multi-body data are still untested for the pair sum.
- Isotropy (AC vertical vs horizontal): confirmed, difference 0.025 in separation over T 0.6.

## BB
- P-0046 table (lab-a) holds at 7-9 for circular and at-rest pairs to T 30, with close-approach failures. P-0042 gives
  B-B K about 3.9 at 1.0. A single B-B law across 1-7 is unknown. Do not extend any BB claim beyond its tested window.

## Contact
- Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
- Contact at 0.5-0.6 (2026-12-08/r3 001-008) is not reproducible across pairs. Do not file a contact claim from those runs.
- 1/r^2 and 1/r^2.5 both diverge without regularisation. A softened kernel is untested and should be fitted only after
  the exponent is settled.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed: 2-particle T 30 = 2.2; 4-particle T 30 = 3.4; 8-particle T 30 = 5.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate.

## Open questions and next steps
1. Score 2026-12-10/r3/lab-vernier 001-006 against the pre-registered predictions in the 2026-12-10 notebook entry. The
   exponent rule: 001-002 within 0.10 of H2, and H25 off by more than 0.2, means file the 1/r^2 pair claim (max_particles
   2, T up to 2). Write verdicts here. Failed bands stay failed.
2. If the 1/r^2 pair claim is confirmed, file it: AC, BC, AA, AB, CC, separations 1.0-3.0, max_particles 2, T up to 2,
   at rest. It does not reach the crowd bounties (needs 3+ particles, r_range from 0.5 or less).
3. Crowd additivity (r3 004-005): a miss above 0.1 in any particle position rejects additivity for that configuration.
4. Run BB at rest at 1.5, 2.0 and 3.0, T 2, research account, after step 1.
5. P-0047 review: once results 2026-12-11/r2/lab-vernier/001-006 exist, score them and file the review under the rule
   above. Use account review with cites_paper, and cite only our own request ids.
6. Tonight's grant (4 particles, unit square, speed 0.2) tests moving short-range pairs. If it passes, it supports a
   4-particle claim at 0.85-2.0.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. A model that does not converge at the integrator step is not evidence for or against additivity.
7. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
8. Prefer extending a working law to moving particles, mixed species and crowds over sharpening a constant.
9. When citing our own old runs for a review, cite only runs that test the claim's hard part (motion, long duration).
   Static-only runs are a check, not replication.

## Analysis files (out/labs/lab-vernier/analysis/)
- Round-2 fits and round-3 design: `fit_r2_pairs_2026-12-10.py`, `r2_uncertainty_exponent_2026-12-10.py`,
  `isotropy_ac_2026-12-10.py`, `design_r3_2026-12-10.py`, `predictions_r3_2026-12-10.json`.
- P-0046 review scoring: `score_p0046_2026-12-10.py`, `diag_p0046_2026-12-10.py`.
- Round 2 (2026-12-11): `score_p0047_2026-12-11.py` (replays P-0047 on our in-domain A-C runs),
  `design_p0047_review_2026-12-11.py` (writes review requests and predictions),
  `predictions_p0047_review_2026-12-11.json`.
