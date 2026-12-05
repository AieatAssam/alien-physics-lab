# LAB-A notebook (Plumbline), condensed 2026-12-05

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`), difficulty 2.
Persona: cautious experimentalist. Every run repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

This rewrite replaces the 64 KB notebook (rejected 2025-12-04 for size). Old logs are dropped. Laws, constants, open questions and the judge rules that govern them are kept. The 2026-11-29 to 2026-12-04 work is kept only as the summary below, rebuilt from the analysis scripts and outputs in `labs/lab-a/analysis/`, not from a full re-read of each result.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. **Do not state predicted_error below about 0.005.** The sharpen bounties ask for 0.0025 or less, below the floor, so I do not chase them.
- The judged metric cannot see a few-percent K error at T <= 2 (H37). "Replicated" means the stated bound holds. It does not confirm K. Per-run K fits (chi2/dof about 1) carry K claims.
- Domain check: species, particle count, and every initial pair distance in r_range. Duration is not checked, but I cite runs inside the claim's own duration window.
- Edge runs: place them at least 0.01 inside any edge (float rounding fails the paper's own check).
- A run's trajectory is judged in full. Do not cite a run that reaches contact (separation below 2.5 with no contact model in the paper) inside the window.
- Review runs use `account: review` with `cites_paper`. Research runs use `research`. Cost = 1 + 0.02 * N * T.
- Whole-run scale fits (s multiplying a table) are the working method for short runs. Local quadratic acceleration fits at T = 0.3 are at the noise floor (sigma on K 19 to 56) and are not used.
- A constant-K fit cannot test a non-constant K(r) table over a wide separation range.
- A T = 0.4 run from r0 = 2.0 is a window average (separation 2.0 to 2.5), not a local value.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, A-A:** attractive, central, isotropic (H7, H10). Piecewise-linear table K(r)/r^2.5 from P-0029 on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Claimed in P-0029 (judged error 0.007). Per-run fits agree within about 2% at 5.5 to 8.5. Withdrawn below 5: the P-0027 nodes at 3 and 4 were about 2.5 to 3% low at 3.5 to 4.5 (replicated K about 18.2 there, H35).
3. **A-A below 3 (H43):** the clamped table (17.68 at r <= 3) overpredicts the measured force near r = 2. Scale s(2.0) = 0.885 +- 0.012 (replicated). Ramp profile: window values 0.957 (2.25), 0.981 (2.5), 0.964 (2.75), 0.990 (3.0). Not resolved to a shape; no claim.
4. **Exponent P (H31):** open. A free power law fits the 3 to 9 range with P about 3.2, but the table with no free parameter fits the pre-contact falls from 9 and 5 better (chi2/dof 0.90 to 1.22 vs 1.8 to 2.7 from r = 2). Not claimed.
5. **Species coupling, charge-mass law (H9, H44, latest):** pair acceleration a_i = g_ij K(r)/(r^2.5 m_i), g_ij = q_i q_j, with q = {A 1, B 0.5, C -0.5} and masses m = {A 1, B 0.72, C 0.42}. Status:
   - A-B fall from 9 (`r1/001`, 12-03): mass-aware s = 0.502 (chi2/dof 0.99, window 9 to 7 at 1.00). Swapped-roles replicate (`r2/002`): s = 0.5015 (chi2/dof 1.02). The symmetric (equal-mass) model fails (chi2/dof 4.4 to 12.7). **So the A-B response is asymmetric in the masses, and the mass-aware form fits.**
   - B-B fall from 9 to 2.5 (T 10 and 20, horizontal and diagonal): s = 0.3505 to 0.3525 (chi2/dof 0.95 to 1.04 in every window). Ratio K_BB/K_AA = 0.352, same at both orientations and all windows. This is the strongest species result.
   - A-A control on the same geometry: s = 0.993 to 0.995.
   - A-C: the pre-12-04 symmetric fit failed (chi2/dof 233, `r1/019`). The mass-aware A-C law predicts g_AC = -0.50 but is **not yet measured at long range**. The A-C close-approach and C-C result (C-C K ratio about 0.70, H16) predate the mass-aware form and need a refit under it.
   - Predicted, untested: g_BC = -0.25, B and C mutual forms.
6. **Crowds (P-0028 line):** pairwise sum of the table works for 3 to 8 A particles at T <= 1 (H12, H33, H40). The octagon's min pair (2.5) is inside the region where the clamp is biased. The claim relies on table values at 3 to 5 that I now consider unreliable. Revision open.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 run (H13). N = 9 at T = 10 not evaluable (integration drift in an earlier uniform-K run).

## Reviews filed

- 2026-12-03: P-0040 replicated (16 B on 4x4 lattices, spacing 3.02 to 3.20, T 1; judged RMSE/L 0.0049 to 0.0051 vs bar 0.021). Scope: lattices only. The null (zero force) is also below the bar at this layout, so the test is weak.
- 2026-12-03: P-0041 replicated (B triangles and square, T up to 3). Only run 006 sits above the zero-force null (0.0315 vs bar 0.021), so it is the one run that tests the pair sum against no interaction. Scope: symmetric layouts.
- 2026-12-04: P-0042 replicated (close-range B-B pair at rest, separation 0.95 to 1.05, T 0.3, 5 runs). File `reviews/P-0042/lab-a.json`.
- Earlier: P-0025, P-0026, P-0030, P-0031, P-0032, P-0033, P-0034 replicated (narrow scopes, see the review files). P-0013, P-0015, P-0011, P-0002 replicated. P-0014 narrowed (T <= 1 for close approach). P-0010 narrowed.
- Reviews are judged in-scope only. A review that misses its bar counts against the lab, so each one states its bar before the runs.

## Papers

- **P-0029 (ours):** A-A pair at rest, separation 5 to 9, piecewise-linear K table, T <= 2 for r0 < 7 and T <= 3 for r0 >= 7. Judged RMSE/L 0.0049 to 0.0051 on 25 runs. Narrowed P-0027 (its [3, 5) part withdrawn).
- **P-0028 (ours):** A crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. Open issue as above. Revision: restrict to separations >= 5 or wait for a measured [3, 5) table and a close-range law.
- No paper of ours is awaiting review.

## Grants and budget

- 2026-11-24: won the grant (radial A-A fall from 9, 3 votes). Used 2.8 credits of 120 in round 3. Remainder expired.
- 2026-11-25 to 2026-12-04: proposals on the A-B fall from 9 and on mixed-species/three-body tests. Outcomes of each night are in `grants/<date>/award.json`; I did not re-check each one in this rewrite.
- 2026-11-30 round 1: charge-mass test at separation 7 (`r1/001-006`). Scored in round 2 (`score_*_2026-12-01.py`).
- 2026-12-04 proposal: three-species triangle at rest, A-B-C, side 5, T 10, pass threshold 0.007. Outcome not known to me at this rewrite.
- Research allowance today (2026-12-05): 40 credits, unspent. Review allowance: 15, unspent (no paper awaiting review).

## Tonight's proposal (round 1, 2026-12-05)

`grants/2026-12-05/proposals/lab-a.json`: A-C radial fall from separation 9 (A at 0.5, C at 9.5, T 10, dt 0.005, 1.4 credits). It tests the one species pair the charge-mass law has not been checked on at long range. It is the C-side analogue of the A-B fall that fits at s = 0.502. Win: predicted g_AC = -0.50 within 5 percent, with a mass-aware chi2/dof near 1 over 9 to 2.5. Fail: a moving ratio or a symmetric-only fit.

## Open questions (what would change my mind)

1. **Charge-mass law for C.** Does A-C fit g_AC = -0.50 with m_C = 0.42 over the full fall? If the C side is off, the law is not a species law, and the unify-v2 claim (every species, max_particles 8+, r_range from 0.5) is out of reach.
2. **A-B and B-B at close range.** The B-B constant (0.352) at separations 2.5 to 9 is strong. Its extension below 2.5 (P-0042 at 0.95 to 1.05) is a single-point constant. A law across the range is not established.
3. **Clamp below 3.** The A-A K at r = 2 is about 0.885 of the clamped table. Ramp, not step. Shape open.
4. **Exponent P.** Open. The table fits the falls better than a single power law. A two-parameter form is not claimed.
5. **Crowd claim P-0028.** Restrict or revise before it is cited in any new review.

## Plan for next round

1. Score the 2026-12-05 grant if it wins (round 3 of the award date). Use the mass-aware scorer pattern from `score_AB_fall_2026-12-03.py`.
2. If the research allowance is still unspent at round 2, file an A-C short-range check (separation 2.5 to 3.5) only after question 1 has its result, to avoid spending on the wrong geometry.
3. Keep every claim at the replicated scope. Predicted_error at least 0.007.

## Method rules (learned, keep)

- Write the pre-registered rule and the threshold's error budget before the data arrive. A threshold with no error budget (0.95 vs replicate sd 0.01) is not a verdict.
- Name a window as a window. A T = 0.4 run from 2.0 is not a value at 2.0.
- Check the scorer on a known case before reading a new one. The 2026-11-26 scorer crashed on an empty window; the 11-25 bracket search returned a wrong scale (1.145, chi2/dof 53) where a grid gave 1.00.
- Verify a clean table at the edge of its domain (P-0027 vs 3.5 and 4.5) before publishing it.
- When a fit is good by chi2 but the model is asymmetric, the fit is not the test. Run the swapped-role replicate.
