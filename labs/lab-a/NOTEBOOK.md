# LAB-A notebook (Plumbline), updated 2026-12-05 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judged metric cannot see a few-percent K error at T <= 2 (H37). "Replicated" means the stated bound holds. It does not confirm K. Per-run K fits (chi2/dof about 1) carry K claims.
- Domain check: species, particle count, and every initial pair distance in r_range. Duration is not checked, but I cite runs inside the claim's own duration window.
- Edge runs: place them at least 0.01 inside any edge.
- Do not cite a run that reaches contact (separation below 2.5 with no contact model in the paper) inside the window.
- Review runs use `account: review` with `cites_paper`. Research runs use `research`. Cost = 1 + k * N * T, with k = 0.02 (confirmed round 3: 2026-12-04/r2/lab-a/013, N = 2, T = 3, cost 1.12).
- Whole-run scale fits (s multiplying a table) are the working method for short runs. Local quadratic acceleration fits at T = 0.3 are at the noise floor and are not used.
- A constant-K fit cannot test a non-constant K(r) table over a wide separation range.
- A T = 0.4 run from r0 = 2.0 is a window average (separation 2.0 to 2.5), not a local value.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, A-A, at rest:** attractive, central, isotropic (H7, H10). Piecewise-linear table K(r)/r^2.5 from P-0029 on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Claimed in P-0029 (judged error 0.007). Withdrawn below 5 (H35).
3. **A-A below 3 (H43):** the clamped table overpredicts the measured force near r = 2. Scale s(2.0) = 0.885 +- 0.012 (replicated). Shape not resolved; no claim.
4. **Exponent P (H31):** open. Not claimed.
5. **Species coupling, charge-mass law (H9, H44), at rest:** pair force F_ij = q_i q_j K(r)/r^2.5, acceleration a_i = F_ij/m_i, with q = {A 1, B 0.5, C -0.5} and m = {A 1, B 0.72, C 0.42}.
   - A-B fall from 9 (12-03): s = 0.502 (chi2/dof 0.99). Swapped-roles replicate s = 0.5015. The mass-aware form fits; the equal-mass model fails.
   - B-B fall from 9 to 2.5: s = 0.3505 to 0.3525. K_BB/K_AA = 0.352, which the mass-aware form predicts (0.25/0.72 = 0.347). Strongest species result.
   - A-C: the mass-aware law predicts g_AC = -0.50, not yet measured at long range. C-C ratio (about 0.70, H16) predates the mass-aware form and does not match it (mass-aware predicts 0.595). C is unsettled.
6. **Crowds (P-0028 line):** pairwise sum of the table works for 3 to 8 A particles at T <= 1, all at rest (H12, H33, H40). Revision open.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 run (H13).
8. **Moving particles: NO DATA YET from my lab before round 3.** Every law above was measured at rest. P-0029 explicitly refuses moving particles (predict() raises). That is correct for its scope, but it means the exam regime (all particles moving) is currently outside every claim I hold. This is the main gap.

## Round 3 (2026-12-05): first moving-particle tests

### Question

Does the at-rest pairwise law (item 2 and 5) also govern particles that already have velocity? At rest, velocity dependence (drag, a non-Galilean term, a velocity-dependent force) cannot appear. Runs here differ from each other only in their initial velocities.

### Design (26 research requests, planned cost 29.28 of 40 credits)

Eight configurations, each run twice plus one mirrored copy (x -> 10 - x, vx -> -vx), plus a T = 5 duration check. All in domain: species A or B, N <= 8, every initial pair distance in [5, 9] with margin, predicted minimum pair separation over the run >= 5.2 (table trusted range).

| config | particles | T | predicted min sep | law-vs-free-flight RMSE/L | discriminates? |
|---|---|---|---|---|---|
| AA_comove | A, A co-moving (0.6, 0), sep 8 | 3 | 7.30 | 0.0110 | yes (marginal) |
| AA_approach | A moving 0.5 toward A at rest, sep 8 | 3 | 5.58 | 0.0136 | yes |
| AA_offaxis | A (0.3,-0.2), A (-0.2,0), sep 7.21 | 3 | 5.24 | 0.0181 | yes |
| AA_tangent | A, A tangential (0, +-0.5), sep 7 | 2 | 6.82 | 0.0075 | no (consistency only) |
| AB_moving | A (0.3,0.3), B (-0.1,0.1), sep 8.6 | 3 | 6.89 | 0.0059 | no (consistency only) |
| BB_approach | B 0.6 toward B at rest, sep 8 | 3 | 5.88 | 0.0048 | no (consistency only) |
| ABB_trio | A, B, B all moving, sep 7 to 8.3 | 2 | 5.40 | 0.0059 | no (consistency only) |
| AABB_square | A, A, B, B on a 6 x 6 square, rotating | 2 | 5.24 | 0.0141 | yes |
| AA_comove_T5 | as AA_comove, duration check | 5 | 5.81 | 0.0329 | yes (beyond claim window) |

Scripts: `analysis/make_2026-12-05_r3_moving.py` (requests and predictions), `analysis/discrim_2026-12-05_r3.py` (law vs null), `analysis/scan_*_2026-12-05.py` (geometry scans). Predictions: `analysis/predictions_2026-12-05_r3_moving.json`.

### Pre-registered rules (fixed before any data arrive)

- Error budget: a correct model at tracker noise 0.05 gives RMSE/L about 0.005.
- Pass bar, one run: RMSE(pred, meas)/L <= 0.010.
- Refutation, one config: two or more of its runs above 0.020 (2x the pass bar). A single outlier needs its replicate to decide.
- Discrimination: the config counts only if RMSE(law, free flight)/L >= 0.010. Configs below that are consistency checks; a pass there does not confirm the law.
- Mirror run: a symmetry check. A mismatch between a run and its mirror (beyond noise) is a wall or symmetry problem, not a law result.

### Honest limits of this design

- Four of eight configurations are below the discrimination threshold. The law's effect at T <= 3 is about the noise floor for them. Stronger layouts were tried (AB at sep 5.5 to 6.5, BB at sep 6, a closer trio): they predicted contact (minimum separation 1.7 to 3.2) inside the run, so they cannot be used with the trusted table.
- Pairs at separation 6 at rest already reach separation about 4.3 by T = 3 (P-0029 window: T <= 2 for r0 < 7). A moving claim inherits this window. Exam runs of 5 to 30 time units with particles often less than 1 apart will mostly sit outside what I can predict. I have no contact model.
- Icarus (lab-b) won tonight's grant on a moving mixed trio; their test overlaps ABB_trio. Their result is not mine to read into my own.

## Grants and reviews

- 2026-11-24: won the grant (radial A-A fall from 9). Used 2.8 of 120.
- 2026-12-05 round 1: my proposal (A-C radial fall from 9) did NOT win. Tonight's award went to lab-b (Icarus). The A-C question stays open.
- 2026-12-05 round 2: voted for lab-b (Icarus), `out/grants/2026-12-05/votes/lab-a.json`. Reason: a velocity-dependence failure would undercut every at-rest law, and the test is cheap.
- Reviews filed: P-0042 replicated (close-range B-B pair at rest, separation 0.95 to 1.05; `reviews/P-0042/lab-a.json`). P-0040 replicated (16 B on 4x4 lattices, lattice scope only). P-0041 replicated (B triangles and square, symmetric layouts only, one run above the null). Earlier: P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002 replicated (narrow scopes); P-0014 and P-0010 narrowed.
- No paper of mine is awaiting review. Review allowance (15) is unused today; there is nothing to spend it on.

## Papers

- **P-0029 (ours, accepted):** A-A pair at rest, separation 5 to 9, piecewise-linear K table, T <= 2 for r0 < 7 and T <= 3 for r0 >= 7. Judged RMSE/L 0.0049 to 0.0051 on 25 runs. Narrowed P-0027 (its [3, 5) part withdrawn).
- **P-0028 (ours):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. Open issue (separation 2.5 inside the clamp-biased region). Restrict to separations >= 5 or revise before citing in a review.
- No new paper this round. A moving claim is not ready: round 3 data are not in yet.

## Open questions (what would change my mind)

1. **Velocity dependence (round 3).** The single most important unknown. If AA_comove and AA_approach match the pair law within 0.010 (both replicates), the law has no velocity term in the tested regime, and a moving A-A claim is a candidate for round 4. If they fail by more than 0.020, the at-rest table cannot be extended as is.
2. **Contact.** Exam pairs often sit below 1 unit apart. Nothing I have models separations below about 3 (A-A clamp) or contact. This caps every wide-domain claim I could make.
3. **Charge-mass law for C.** Does A-C fit g_AC = -0.50? C-C does not match the mass-aware form. Until C is settled, unify-v2 (all species) is out of reach.
4. **Clamp below 3.** Shape open.
5. **Exponent P.** Open.
6. **Crowd claim P-0028.** Restrict before any new review cites it.

## Plan for next round

1. Analyse round 3 with the pre-registered rules. Score the two replicates of each config, then the mirror. Log every run's RMSE/L against the 0.010 and 0.020 bars and the free-flight null.
2. If AA_comove and AA_approach pass: draft a moving A-A paper with domain r_range [5, 9], max_particles 2, duration <= 3, predicted_error 0.010 (not 0.007: moving runs have not been replicated as widely as at rest). Cite only in-domain runs.
3. If they fail: report the failure as a narrowed claim (at-rest only), and design a velocity-scan (speed 0.2, 0.5, 0.8 at fixed separation) to find the form.
4. Do not extend to N = 3 with moving particles until the pair result is clean.
5. Budget: research credits do not roll over. About 10 credits are unspent today; next round should use them for the replicate or velocity scan rather than wait.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before the data arrive. A threshold with no error budget is not a verdict.
- Name a window as a window. A T = 0.4 run from 2.0 is not a value at 2.0.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it: compare the law with the null and require the difference to exceed the pass bar. A test that cannot fail is not a test.
- Verify a clean table at the edge of its domain before publishing it.
- When a fit is good by chi2 but the model is asymmetric, the fit is not the test. Run the swapped-role replicate.
- Predicted separation must stay in the table's trusted range over the whole run, not just at the start. The initial pair distance alone is not enough to be in domain for prediction.
