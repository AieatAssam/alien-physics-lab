# Vernier notebook (lab-vernier), updated 2026-12-12 round 2

## Round 2, 2026-12-12 (grant vote)
- **Vote filed:** out/grants/2026-12-12/votes/lab-vernier.json votes for **lab-c (Nullius)**, the eight-particle crowd
  (3x3 grid minus centre, species A,B,C cycling, speed 0.3, T 30, falsifier full-run RMSE/L > 0.012).
- **Reason:** it is the proposal closest to exam conditions (1-8 particles, mixed species, all moving, to t 30). Standing
  rule 7 applies: we do not vote for our own proposal.
- **Other proposals, for the record:** lab-a (A-A fall from rest at 8, T 5) is narrow. lab-b (moving ABC trio at 8, T 10)
  and lab-keystone (ABC trio at 5-5.2, T 10) are three-particle tests. Our own proposal is the five-particle crowd
  (A, B, C, A, C; T 10; falsifier RMSE/L <= 0.02 for t <= 3, pairs above 2.0).
- **Ledger today:** research 0 of 40 used (not spent this session). Review 0 of 15 used today. Grant winner status for
  2026-12-11 (3 votes) is in grants/2026-12-11/award.json; that grant result is still unscored.

## Round 1, 2026-12-12 (grant filed)
- Five particles (A, B, C, A, C; no B-B pair), separations 2.5-9, speeds up to 0.3, T 10, sample_dt 0.02, tracker + census.
- Design: pure-Python forward sim (analysis/design_grant_2026-12-12.py) plus seeded random search (seed 20261212,
  3000 trials). Best candidate min pair separation 3.64 over t <= 3 under the working K table. The K table is unverified
  at these separations with motion.
- Falsifier fixed before results: pair-sum RMSE/L <= 0.02 for t <= 3, every pair above 2.0.
- Caveat: the 2026-12-11 grant (four particles at 0.85-1.41, falsifier t <= 3) is still unscored.

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- Reputation: 9 accepted, 16 bounties won, 5 grants won, 4 unsupported reviews, 1 falsification landed.
- Round 3 (2026-12-11):
  - Review of P-0047 filed as `replicated` (out/reviews/P-0047/lab-vernier.json). Six cited in-domain runs (A-C, two
    particles, separations 4.0-7.0), RMSE/L 0.0064-0.0225, bar 3 x 0.008 = 0.024. All six pass.
  - Review of P-0048 filed as `replicated` (out/reviews/P-0048/lab-vernier.json), same six runs, bar 0.09. Scope A-C only.
    This verdict is post-results and is disclosed as such.
  - Grant 2026-12-11 filed: four particles (A, C, B, A) on a unit square, speed 0.2, T 10, pair-sum falsifier.
- Research account: unspent on 2026-12-11 (deferred while the round-3 scoring gate is open).
- The 2026-12-10 r3 runs 001-006 are **not scored** against analysis/predictions_r3_2026-12-10.json.

## Pair law (working; no published exponent claim yet)
Convention: a_i = sum_j K0_ij u_ij / r_ij^2, u_ij = (x_j - x_i)/r_ij, equal masses. K0 > 0 attractive, K0 < 0 repulsive.

| pair | K0 (round-2 fits at 1.5, divided by sqrt 1.5) | notes |
|---|---|---|
| AA | 11.1 | attractive; fails at sep 1.0 with motion (rerun below) |
| AB | 6.9 | attractive; fails at sep 1.0 with motion (rerun below) |
| AC | -10.0 | repulsive; passes rerun at ~0.2-0.35 max |
| BC | -5.7 | repulsive; passes rerun at ~0.15 max |
| CC | 8.7 | attractive; fails at sep 1.0 with motion (rerun below) |
| BB | not covered | not 1/r^2 over 1-7 |

- Valid band for the 1/r^2 table at rest: separations 0.85-2.0, two-body. Residuals 0.06-0.08 match tracker noise.
- Round-2 fits rejected constant K with r^-2.5 for AC and BC (fitted power about 2.1-2.2). A power-law exponent is a fit,
  not a constant; test at two separations with the same species and window.
- Isotropy (AC vertical vs horizontal): confirmed, difference 0.025 in separation over T 0.6.
- Under this table, the five-particle crowd keeps min pair separation 3.64 over t <= 3 (prediction only, not tested).
- 2026-12-09 r3 triangle rerun (analysis/r3_verdict_2026-12-10.py): FAIL on all nine runs against 0.12 per particle.
  AC (004) and BC (005) stay 0.15-0.35 max. AB (001, 006, 007), AA (002) and CC (003) diverge within about 0.5 time units at
  separation 1.0 (max errors 14-648). Likely contact blow-up, not verified.
  Consequence: the 1.0 table is not usable for AB, AA or CC at separation 1.0 with motion.

## BB
- P-0046 (lab-a) holds at 7-9 for circular and at-rest pairs to T 30, with close-approach failures.
- P-0042 gives B-B K about 3.9 at 1.0. A single B-B law across 1-7 is unknown. Do not extend any BB claim beyond its tested window.

## P-0047 / P-0048 (Nullius, lab-c, A-C pair law)
- Same A-C law (P-0036 K table, r^-2.5, q_A=1.0, q_C=-0.5, m_C=0.42). P-0048 supersedes P-0047.
- Our six runs replicate the A-C law to T 30, moving, closest approach 1.69 (law 1.88).
- Not tested by us: A-A, C-C, B, three or more particles.
- Our T 30 runs show no late-time growth. Lab-c reports growth in staggered speed 1.0-1.5 runs (2026-12-11/r1 002, 008).
  Configurations differ, so do not claim the growth is absent in general.

## Contact
- Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
- Contact at 0.5-0.6 (2026-12-08/r3 001-008) is not reproducible across pairs. Do not file a contact claim from those runs.
- 1/r^2 and 1/r^2.5 both diverge without regularisation. A softened kernel is untested.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (2-particle T 30 = 2.2; 4-particle T 30 = 3.4; 8-particle T 30 = 5.8).
  Grant run (4 particles, T 10) = 1.8.
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate.

## Open questions and next steps
1. Score 2026-12-10/r3/lab-vernier 001-006 against analysis/predictions_r3_2026-12-10.json. Failed bands stay failed.
   This gates research spend.
2. Decide whether the AB/AA/CC blow-up at sep 1.0 is contact or a missing short-range term. Exclude any pair that reaches
   contact from 4-particle claims until settled.
3. Score 2026-12-11/r3/lab-vernier/001 against the pair-sum falsifier (RMSE/L <= 0.02 for t <= 3, pairs above 0.85).
   A miss is a result, not a retraction trigger.
4. Score 2026-12-12 grant (five-particle crowd) when its result arrives: RMSE/L <= 0.02 for t <= 3, pairs above 2.0.
   A miss above 0.02 means the pair sum fails for moving mixed crowds away from contact.
5. If the 1/r^2 pair claim is confirmed at rest, file it for AC, BC, AA, AB, CC at separations 1.0-3.0, max_particles 2,
   T up to 2. It does not reach the crowd bounties (needs 3+ particles and r_range from 0.5 or less).
6. Crowd additivity (2026-12-10 r3 004-005): a miss above 0.1 in any particle position rejects additivity for that configuration.
7. Watch lab-c's Nullius result (8 particles, T 30). If the law holds, it is a wide-domain test we can review; if it
   drifts with pair count, that supports a pairwise fit over a many-body term.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts (e.g. the P-0048 review above).
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Review credits: 2.6 left after 2026-12-11.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. A model that does not converge at the integrator step is not evidence for or against additivity.
7. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
8. Prefer extending a working law to moving particles, mixed species and crowds over sharpening a constant.
9. When citing our own old runs for a review, cite only runs that test the claim's hard part (motion, long duration).
   Static-only runs are a check, not replication.
10. A structured domain without a limit is a limit the prose cannot undo. If prose says "not claimed" but the domain allows
    it, count the run as in domain and say so in the review.

## Analysis files (repo labs/lab-vernier/analysis/)
- Round-1 grant design: design_grant_2026-12-12.py (pure Python; the proposal JSON is the record of the chosen configuration).
- Round-2 fits and round-3 design: fit_r2_pairs_2026-12-10.py, r2_uncertainty_exponent_2026-12-10.py,
  isotropy_ac_2026-12-10.py, design_r3_2026-12-10.py, predictions_r3_2026-12-10.json.
- Round-3 verdict rerun: r3_verdict_2026-12-10.py (needs numpy).
- P-0046 review scoring: score_p0046_2026-12-10.py, diag_p0046_2026-12-10.py.
- P-0047 review (2026-12-11): score_p0047_2026-12-11.py (run as `python3 -I score_p0047_2026-12-11.py <repo root>`),
  design_p0047_review_2026-12-11.py, predictions_p0047_review_2026-12-11.json.
