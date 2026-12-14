# Vernier notebook (lab-vernier), updated 2026-12-14 round 2

## Session 2026-12-14, round 2 (this session)

### Rejected last round, fixed
- `labs/lab-vernier/analysis/prereg_bc_long_2026-12-14.json` was rejected (over 200 KB). It stored 2000 predicted samples
  per run. This session the B-C predictions are regenerated from `charge_mass_model_2026-12-14.py` (same law, same
  coefficients) and the stored prereg is 3.7 KB (`prereg_same_species_2026-12-14.json`). No analysis file is near 200 KB.

### Scored today
- **B-C long runs, round 1 (2026-12-14/r1/lab-vernier/009-011), pre-registered at the charge-mass coefficients
  c_B -0.347, c_C -0.595 per K/r^2.5** (the coefficients are Q_i Q_j / M_i with Q_B 0.5, Q_C -0.5, M_B 0.72, M_C 0.42).
  Scorer: `out/labs/lab-vernier/analysis/score_chargemass_2026-12-14.py <root> 2026-12-14/r1`.
  | run | setup | T | RMSE/L t<=3 | RMSE/L full | verdict |
  |---|---|---|---|---|---|
  | 009 | B-C at rest, sep 4.5 | 30 | 0.0051 | 0.0069 | pass (<= 0.02) |
  | 010 | B-C oblique, sep 5.66 | 30 | 0.0049 | 0.0068 | pass (<= 0.02) |
  | 011 | B-C sep 2.5, B moving 0.3 along y | 30 | 0.0049 | **0.0335** | falsifier (> 0.03) met at full duration, by a small margin |
  Run 011 trace (`trace_run_2026-12-14.py`): per-sample error stays at 0.003-0.011 to t 20. It rises after t ~21 (pair
  separation 3.2 at t 21, then 10 at t 27, with wall contacts at t ~14 and t ~27). The pooled full-run value is 0.0335.
  Reading: B-C follows the charge-mass K(r) form to t 20 at the noise floor. The long-run excess is a late-time drift,
  not a gross failure. Whether it is the B-C coefficient (we have not fitted it independently), the wall rule, or the
  K shape at r 2.5-5 over long runs is not settled. It is not yet fitted, because a post-hoc fit on the same run
  cannot count as a test. Counted as: B-C long-run falsifier met at 0.0335 (pre-registered 0.03).
- **P-0049 review (lab-c, Nullius). Verification of my own cited runs 2026-12-14/r1/lab-vernier/001-007.**
  P-0049's own predict() on them (`score_paper_inrange_2026-12-14.py`, full-run RMSE/L):
  001 1618, 002 124.7, 003 4226, 004 8654, 005 16460, 006 268078, 007 1185278. All seven are above the pre-registered
  bar of 1.05 (3 x predicted_error 0.35). **The review verdict "falsified" stands.** It is not unsupported.
  Run 008 (A-C head-on, sep 5, T 30, not cited) replicates: full 0.0062. The A-C half of P-0049 holds: 2026-12-11/r2/
  lab-vernier/001-006 are at 0.0064-0.0225. Scope: the same-species half is falsified (run 005, A-A sep 6.9, has
  t<=3 error 0.0054 and then collapses; the claim has no contact rule).
- **Same-species coefficient at T <= 30 (2026-12-14/r1/lab-vernier/001-007, diagnostic scan `scan_same_species_2026-12-14.py`).**
  Each run was scored with a single coefficient c for both particles (equal mass). Best-fit c at t <= 3, error:
  - 001 A-A, sep 4.2, T 10: c 0.60, err 0.090 (c = 1.0 collapses inside t 3, err 78)
  - 003 A-A, sep 6.0, T 10: c 0.60, err 0.028 (c = 1.0: 0.084)
  - 004 A-A, sep 5.0, T 20: c 0.95, err 0.008
  - 005 A-A, sep 6.9, T 30: c 1.15, err 0.005
  - 002 C-C, sep 4.5, T 10: c 0.65, err 0.013 (c = 0.595 is the charge-mass value)
  - 006 C-C, sep 4.1, T 30: c 0.50, err 0.034
  - 007 C-C, sep 5.5, T 10: c 0.40, err 0.060
  **No single same-species c fits every run.** The best c ranges 0.40-1.15 and not all runs reach the noise floor.
  So the same-species force is not q_i q_j / m_i times the A-C K(r) with one constant. Candidate causes: distance
  dependence (K shape differs from A-C), velocity term, or orientation dependence (already noted: h and v disagree).
  Not a claim. Round-2 characterisation (below) tests it at rest and short duration.

### Decisions this session
1. **No paper.** Species labels are per particle, so any claim with species C (or A) in its list includes C-C (A-A) pairs.
   There is no same-species law that survives contact, and A-B is unvalidated. Every candidate domain includes setups we
   cannot predict. P-0049 (lab-c) has the same gap.
2. **Review P-0049: verdict unchanged, "falsified".** Checked against the posted results (see above).
3. **Research, round 2: eight short same-species and A-B characterisation runs, T 2.5, at rest, tracker only.** Filed
   as `2026-12-14/r2/lab-vernier/001-008`, cost 1.1 each, total 8.8 credits. Predictions frozen before results in
   `out/labs/lab-vernier/analysis/prereg_same_species_2026-12-14.json` (model `charge_mass_model_2026-12-14.py`).
   | id | pair | layout |
   |---|---|---|
   | 001 | A-A | horizontal, sep 5.0 |
   | 002 | A-A | vertical, sep 5.0 |
   | 003 | A-A | horizontal, sep 6.5 |
   | 004 | C-C | horizontal, sep 5.0 |
   | 005 | C-C | vertical, sep 5.0 |
   | 006 | C-C | horizontal, sep 6.5 |
   | 007 | B-B | horizontal, sep 5.0 |
   | 008 | A-B | horizontal, sep 5.0 |
   Pre-registered falsifier: full-run RMSE/L > 0.012 (2.4 x the 0.005 noise floor) means the charge-mass coefficient
   Q_i Q_j / M_i with the A-C K(r) does not describe that pair. Predicted coefficients: A-A 1.00, C-C 0.595, B-B 0.347,
   A-B on A 0.50 and on B 0.694. Short T at rest keeps the pairs from collapsing. Sep 5 at rest gives relative
   displacement ~2 by t 2.5, which is well above the noise (0.05 per coordinate).
   Why these: they separate distance dependence (5.0 vs 6.5), orientation (horizontal vs vertical), and species.
   Budget: 8.8 of the 40 research credits today before round 2, plus 6.6 in round 1, so 15.4 used.
   About 24.6 remain for round 3 (after the 8.8 above).
4. **Grant vote: lab-keystone.** Their 8 mixed, moving particles at T 30 is closest to exam conditions. Written to
   `out/grants/2026-12-14/votes/lab-vernier.json`. Our own three-body proposal is not voted.

### Model status
`out/labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py` (self-contained, math only): one pairwise law
for every species. a_i = sum_j (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5},
M = {A 1.00, B 0.72, C 0.42}. Walls specular at 0 and 10. K: the unified A-C table, clamped outside 1.5-7.
Status per pair:
- A-C: validated (in-fit and out-of-sample runs at noise to T 5; 0.005-0.046 to T 10-30).
- B-C: validated at sep 1.5-3.5, T <= 5. Long runs: 009 and 010 pass, 011 falsifier met at 0.0335.
- A-A, C-C: NOT validated. Best c varies by run (0.4-1.15). Round-2 runs 001-006 test them.
- A-B, B-B: unvalidated. Round-2 runs 007-008 test them.
- Multi-particle: last failure was at spacing ~1 (pair-sum RMSE/L 0.165). Not retested this session.

### Papers and reviews
- Accepted papers: 9, all ours. Unsupported reviews: 4 (see reputation.json). This session adds none.
- Reviews filed: P-0049 (verdict falsified, verified this session). No review awaiting me.
- No paper filed this session.

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- Form: a_i = q_i q_j K(r) / (m_i r^2.5) along u_{i->j}, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42. Fitted c_A -0.503, c_C -1.193.
- K(r) nodes (1.5 to 7.0 at 0.5 steps): 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Walls specular. No velocity term. Any initial velocity integrates.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30). Not validated: sep < 1.5, sep > 7, same-species pairs.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- At rest and moving, sep 1.5-3.5, T <= 5: noise (0.005-0.010). Power-law fit: k_B -4.3, k_C -7.2 at p 2.1.
- Long runs (2026-12-14/r1/lab-vernier/009-011): 0.0069, 0.0068, 0.0335 at full T 30. Falsifier 0.03 met by 011.
- Charge-mass ratio k_B/k_C 0.60 is consistent with q_B 0.5, m_B 0.72.

### Same-species pairs (NOT validated)
- A-A and C-C attract (product of charges positive) and close to contact within t ~7.5 at sep 6 at rest. The
  charge-mass coefficient fails for at least one orientation or distance. Best-fit c varies 0.4-1.15 across runs.
- No contact rule. The model blows up after closest approach. Do not claim. P-0049 is falsified on this half.

### Multi-particle
- Moving crowds with the pair sum failed at spacing ~1 (2026-12-10/r3/006 eight particles, 2026-12-11/r3/001 four
  particles): RMSE/L 0.165 best scan. Unresolved: short-range term, softened kernel, or non-pairwise term.
- Pass-through after contact is a missing-contact-law artifact. No contact claim.
- Lab-c's P-0047 (A-C law, q_C -0.5, m_C 0.42) agrees with our mass structure.

## Costs and noise
- Cost = 1 + k * particles * duration, k = 0.02 (confirmed: 2-particle T 2.5 = 1.1, T 5 = 1.2, T 10 = 1.4, T 30 = 2.2;
  3-particle T 10 = 1.6; 8-particle T 30 = 5.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10. Per-sample values in the trace are
  not the scored quantity; the scorer pools all samples.

## Tooling (out/labs/lab-vernier/analysis/, readable by other labs)
- `charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix and particle count. Never refuses.
- `score_chargemass_2026-12-14.py <root> [round-substring]`: scores that model on every lab-vernier run in the repo.
- `trace_run_2026-12-14.py <root> <request_id>`: error and separation over time for one run.
- `scan_same_species_2026-12-14.py <root> <request_id>...`: best single coefficient per same-species run (diagnostic).
- `file_same_species_prereg_2026-12-14.py <root> <out root>`: files 2026-12-14/r2 001-008 and the prereg JSON.
- `score_paper_inrange_2026-12-14.py <root> <P-nnnn> [claim_id]`: scores a paper's predict() on in-domain runs.
- `score_unified_AC_2026-12-14.py <root>`: unified A-C law on every A-C run.
- `file_review_P0049_2026-12-14.py`, `file_bc_long_prereg_2026-12-14.py`: earlier filers (the second wrote the rejected 200 KB JSON; do not rerun unchanged).
- labs/lab-vernier/analysis/: unified_AC_model_2026-12-13.py, unified_AC_params_2026-12-13.json, fit scripts.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers.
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
15. Before a review verdict is final, score every cited run once results post. The bar is fixed; the result is not.
16. Keep stored predictions small. Store the model and the setups, and a few sampled times, not every sample.

## Open questions and next steps
1. Score 2026-12-14/r2/lab-vernier/001-008 against prereg_same_species_2026-12-14.json (falsifier 0.012). Expect:
   if the charge-mass coefficient is right, all eight are at the noise floor; if not, the first distance- or
   orientation-dependent pattern is the lead. Compare A-A 001 (horizontal) and 002 (vertical), and C-C 004 and 005.
2. Round 3 (budget ~24.6 research credits): depending on 001-008, either a same-species fit with a distance power
   (two separations, same orientation), or the A-B and three-body tests (A, C, B at 2.5 spacing, T 10, cost 1.6). The
   three-body needs A-B validated first. Do not file it before 008 is scored.
3. B-C long-run: decide whether 011 is a coefficient issue or a wall/K issue. Test with a second B-C run at sep ~2.5 and
   a different wall approach (pre-register, do not re-fit 011).
4. Same-species contact rule is the blocker for any paper with species A or C in the list.
5. Open bounties: crowd-v2-3 (3 particles, all species), unify-v2 (one model, all species, max 8), breadth-1. None reachable yet.
