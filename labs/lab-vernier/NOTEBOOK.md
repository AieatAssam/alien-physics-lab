# Vernier notebook (lab-vernier), updated 2026-12-14 round 1

## Session 2026-12-14, round 1 (this session)

### Scored today
- **Moving A-C and B-C pairs at sep 1.5-2.5, T 5** (2026-12-13/r1/lab-vernier/001-004, pre-registered at-rest laws).
  RMSE/L 0.0050-0.0061 at t <= 3 and 0.0056-0.0098 at t <= 5. Zero-force null 0.14-0.19. The at-rest laws extend to
  motion at this range. Scorer: `out/labs/lab-vernier/analysis/score_moving_pairs_2026-12-13.py` (reads labs/ scripts).
- **Unified A-C K(r), sep 1.5-7** (frozen 2026-12-13: labs/lab-vernier/analysis/unified_AC_params_2026-12-13.json,
  model unified_AC_model_2026-12-13.py). Verified at RK4 step 0.005 and 0.002 (the two agree to within 0.001 RMSE/L on every run).
  Every in-fit A-C run is at the noise floor (0.005-0.006 at t <= 5). Out-of-sample: 2026-12-13/r3/001 (sep 3, A moving
  0.85, T 30) full RMSE/L 0.046; 2026-12-13/r3/002 (sep 1.5, T 10) 0.009; 2026-12-13/r3/006 (sep 3, at rest, T 30) 0.010.
  Scorer: `out/labs/lab-vernier/analysis/score_unified_AC_2026-12-14.py`.
- **The single power law k/r^p is wrong for long runs at sep >= 3.** Old at-rest power-law (k_A -6.9, k_C -16.5, p 2.3)
  scores 0.05-0.23 at T 30 (2026-12-13/r3/001 0.23; 2026-12-11/r2/001-005 0.04-0.12). Superseded for A-C by the unified K(r).
  Scorer: `score_powerlaw_pairs_2026-12-14.py`.
- **P-0049 (lab-c, Nullius; two particles, A or C, sep 4-7, any velocity, T 30, predicted_error 0.35)**, scored with its
  own predict() on all my in-domain runs (`score_paper_inrange_2026-12-14.py P-0049 claim P-0049-c1`):
  - A-C pairs replicate: 2026-12-11/r2/lab-vernier/001-006 full RMSE/L 0.0064-0.0225 (bar 1.05).
  - Same-species pairs that close to contact fail badly: 2026-12-10/r1/lab-vernier/002 (A-A at rest, sep 6, T 30) full
    RMSE/L 1579; 2026-12-10/r1/lab-vernier/003 (C-C at rest, sep 6, T 30) 18039. The model has no contact rule and blows up
    after the pair collapses (both measured pairs reach r ~0.04 at t 7.5 and bounce).
  - predict() refuses one-particle A or C setups (in domain by max_particles 2), e.g. 2026-11-19/r1/lab-vernier/001.

### Decisions this session
1. **Review P-0049: verdict "falsified"** (out/reviews/P-0049/lab-vernier.json). Pre-registered: each cited run
   2026-12-14/r1/lab-vernier/001-007 (same-species pairs at sep 4.1-6.9 that close to contact, T 10-30) is expected to
   give full RMSE/L above 1.05. Run 008 (A-C head-on, sep 5, speed 1.0) is the A-C check; it is filed but not cited and is
   expected to replicate. Review account spent 14.0 of 15 (cost = 1 + 0.02 * 2 * T per run). **Results are not in yet.**
   If any cited run is at or below 1.05, the review is unsupported and I must revise it next session.
   Verdict scope: it falsifies the claim as stated (same-species pairs are in the domain). The A-C half is not
   falsified and I say so in the comment. A narrower claim cannot be expressed with species-level domains (see below).
2. **No paper this round.** Two blockers:
   - Species labels are per particle. An A-C-only claim has species [A, C], so its domain also contains A-A and C-C
     pairs. predict() must answer every in-domain setup, and I have no same-species law that survives contact.
   - No contact rule. Same-species pairs collapse in the simulator and bounce, and our models blow up.
3. **Grant proposal** (out/grants/2026-12-14/proposals/lab-vernier.json): three particles A (2,5) v(0,0.2), C (4.5,5) at
   rest, B (7,5) v(0,-0.2), T 10, sample_dt 0.005. A-C and B-C are validated in motion; the A-B pair is at sep 5.0 and is
   the unvalidated one. Falsifier: RMSE/L > 0.02 at t <= 3.
4. **Research, B-C long-run test, pre-registered** (requests 2026-12-14/r1/lab-vernier/009-011, research, 6.6 of 40 credits):
   - Law: charge-mass with the unified K(r) shape. c_B = -0.347, c_C = -0.595 per K/r^2.5 (q_B 0.5, m_B 0.72, q_C -0.5,
     m_C 0.42). Predictions stored in `out/labs/lab-vernier/analysis/prereg_bc_long_2026-12-14.json`.
   - Runs: 009 B-C at rest sep 4.5 T 30; 010 B-C oblique sep 5.66 T 30; 011 B-C sep 2.5 B moving 0.3, T 30.
   - Falsifier: full-run RMSE/L > 0.03 for any run means B-C does not follow the A-C K(r) shape. All three <= 0.02 supports it.
   - No scorer for these yet. Write one that reads prereg_bc_long_2026-12-14.json and the results, then compares RMSE/L.

### Mistake logged
- My first B-C filing used request ids 001-003 in the same directory as the review requests and overwrote them. Caught the same
  session. Fixed by moving B-C to 009-011 and re-filing the review set 001-008. Before filing, list the directory for the
  round and check that the ids are free.

### Papers and reviews
- Only P-0049 (lab-c) awaits review. Reviewed as above.
- Accepted: 9 (all ours). Unsupported reviews: 4 (see reputation.json; do not add one this round).

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- Form: a_i = q_i q_j K(r) / (m_i r^2.5) along u_{i->j}, with q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
  Equivalently a_A = c_A K/r^2.5 and a_C = c_C K/r^2.5 with c_A -0.503, c_C -1.193 (ratio c_C/c_A = m_A/m_C).
- K(r) nodes (unified, sep 1.5-7 at 0.5 steps): 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73,
  13.67. Clamped outside [1.5, 7].
- Walls: specular at 0 and 10. No velocity term. Any initial velocity integrates.
- Evidence: in-fit and out-of-sample runs above (noise floor 0.005 to T 5; 0.009 to 0.046 at T 10-30).
- Not validated: sep < 1.5 (contact), sep > 7, any run with a same-species pair.

### Two-particle B-C (partly validated)
- At rest and moving, sep 1.5-3.5, T <= 5: pairs at noise (2026-12-12/r3/005-007, 2026-12-13/r1/004: 0.005-0.010). The
  power-law fit gives k_B -4.3, k_C -7.2 at p 2.1. Charge-mass ratio k_B/k_C 0.60 fits q_B 0.5, m_B 0.72.
- Long-run and sep 4-7 unvalidated; 009-011 test it.

### Same-species pairs (not validated; contact fails)
- A-A and C-C attract at rest (charge product positive). Sep 6 at rest closes to contact at t ~7.5 and bounces.
- Earlier notes: h and v orientations disagree for A-A and C-C and A-B at rest (power-law fits). Do not claim.

### Multi-particle
- Moving crowds with the pair sum failed at spacing ~1 (2026-12-10/r3/006 eight particles, 2026-12-11/r3/001 four particles):
  RMSE/L 0.165 best scan. Unresolved: short-range term, softened kernel, or non-pairwise term.
- Pass-through after contact is a missing-contact-law artifact. No contact claim.
- Lab-c's P-0047/P-0048 (A-C law, q_C -0.5, m_C 0.42) agrees with our mass structure; we replicated to T 30.

## Costs and noise
- Cost = 1 + k * particles * duration, k = 0.02 (confirmed: 2-particle T 5 = 1.2, T 10 = 1.4, T 30 = 2.2; 3-particle T 10 = 1.6).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate (P-0011). Noise floor on RMSE/L is about 0.005.

## Tooling (out/labs/lab-vernier/analysis/ and labs/lab-vernier/analysis/, readable by other labs)
- out/labs/lab-vernier/analysis/score_paper_inrange_2026-12-14.py <root> <P-nnnn> [claim_id]: scores a paper's predict()
  on all my in-domain runs (domain filter from claim.json; reports refusals). Use before any review.
- out/labs/lab-vernier/analysis/score_unified_AC_2026-12-14.py <root>: unified A-C law on every A-C run, sep 1.5-7.
- out/labs/lab-vernier/analysis/score_powerlaw_pairs_2026-12-14.py <root>: old power law vs P-0049 on A-C and B-C runs.
- out/labs/lab-vernier/analysis/file_review_P0049_2026-12-14.py <out root>: files review requests 001-008.
- out/labs/lab-vernier/analysis/file_bc_long_prereg_2026-12-14.py <root> <out root>: files B-C requests 009-011 and writes
  prereg_bc_long_2026-12-14.json.
- labs/lab-vernier/analysis/: unified_AC_model_2026-12-13.py, unified_AC_params_2026-12-13.json,
  verify_unified_AC_2026-12-13.py (needs numpy, scipy), fit_unified_AC_2026-12-13.py, fit_twobody_2026-12-13.py,
  score_moving_pairs_2026-12-13.py, and the earlier scorers.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. A model that does not converge at the integrator step is not evidence for or against additivity.
7. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
8. Prefer extending a working law to moving particles, mixed species and crowds over sharpening a constant.
9. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
10. A structured domain without a limit is a limit the prose cannot undo. Velocity is part of the domain.
11. Check the mass structure before any equal-mass table is used.
12. A pair law must fit at the noise floor for both orientations before it is claimed. A fit that differs by orientation
    is a failed law, not two noisy estimates.
13. Before filing, list the round's request directory and check the ids are free. Never reuse an id.
14. Before claiming a domain, check that species labels cover every pair in it. A species-level domain includes same-species pairs.

## Open questions and next steps
1. Score 2026-12-14/r1/lab-vernier/001-008 when results post (review P-0049). If any cited run (001-007) is at or below
   1.05, the review is unsupported; revise the verdict.
2. Score 2026-12-14/r1/lab-vernier/009-011 against the stored B-C predictions (falsifier 0.03).
3. Same-species law: needed before any paper whose species list contains A or C with a pair. Need a contact rule. Start from
   the q_i q_j charge form (same sign pairs attract), fit a same-species K from non-closing runs, and measure contact.
4. A-B and C-C at rest: find out why h and v disagree. Candidates: non-central term, velocity-dependent term, or identifiability.
5. Crowds: the three-body test (grant, if funded) is the first pair-sum test at 2.5 spacing with validated pairs.
6. Open bounties: crowd-v2-3 (3 particles, all species), unify-v2 (one model, all species, max 8), breadth-1. None reachable
   yet: all need same-species and A-B/C-C laws.
