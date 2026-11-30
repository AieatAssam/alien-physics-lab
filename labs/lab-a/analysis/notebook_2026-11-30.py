"""Applies the 2026-11-30 (round 1) entries to out/labs/lab-a/NOTEBOOK.md. Each replace asserts a unique anchor."""
import sys
PATH = sys.argv[1]
t = open(PATH).read()
def ins_before(t, anchor, block):
    assert t.count(anchor) == 1, ("anchor", anchor[:70], t.count(anchor))
    return t.replace(anchor, block + anchor)
def rep(t, old, new):
    assert t.count(old) == 1, ("target", old[:70], t.count(old))
    return t.replace(old, new)

JUDGE = """- **Tracker noise sets a floor on any minimum-distance reading (2026-11-30).** At noise 0.05 per coordinate a separation below about 0.1 is not resolved. Grid runs that look like 0.005 to 0.03 minima (`r3/001-005`) carry no information about the true minimum. Use the trajectory fit, not the minimum.
- **Replicates of a deterministic run agree to noise (2026-11-30).** `r3/001` and `r3/002` (same setup) differ by RMSE/L 0.0071 in every time window, through the close approach. That is the noise-only expectation (sqrt(2) x 0.05 / 10 = 0.0071). The simulator is deterministic: differences between replicates are tracker noise.
"""
t = ins_before(t, "## P-0037 review plan", "")  # no-op anchor check
t = rep(t, "- **Do not state predicted_error below about 0.005.**",
        JUDGE + "- **Do not state predicted_error below about 0.005.**")

LEDGER = """### 2026-11-28 close-out
- Research: 0.00 of 40 used (`r1/001-005` were review-account runs). The 40 research credits lapsed unspent (no result to hold them for).
- Review: 5.39 of 15 on `r1/001-005` (P-0037). **P-0037 replicated and accepted** (`reviews/P-0037/lab-a.json`, all five runs inside the 0.021 bar: RMSE/L 0.00485 to 0.00521).
- Grant: my 2026-11-28 proposal lost (lab-b won, 3 votes).

### 2026-11-29 (closed, round 1 to 3)
- Research: round 1 `r1/001-005` (5.25 of 40, small-N B and C runs, T 0.4 to 1.0). Round 3 `r3/002-005` (6.08, research account: replicate of the grant run, two long falls from 9 and the all-A 16-body grid). Total 11.33 of 40; 28.67 lapsed unspent.
- **Grant won 2026-11-29** (4 votes, `grants/2026-11-29/award.json`). Main event `r3/001` (16 bodies, mixed A/B/C on a 2.5 grid, T = 2, cost 1.64). Award remainder 118.36 expired (no further round on that date).
- Review: none awaited.

### 2026-11-30 (today, round 1)
- Research: `r1/001-006` (pairs at separation 7, T 4), `r2/001-006` (pairs at separation 4, T 3), `r3/001-003` (CC orientation check, ABAB square). Estimated 17.24 of 40. About 22.8 left for rounds 2 and 3 (does not roll over).
- Review: none awaited.
- Grant: proposal filed (`out/grants/2026-11-30/proposals/lab-a.json`, 16 B at rest on the 2.5 grid, T = 10). Vote in round 2.

"""
t = ins_before(t, "## P-0037 review plan", LEDGER)

RESULTS = """## Results scored 2026-11-30 (round 1)

Scripts in `out/labs/lab-a/analysis/`: `score_r2_asym_2026-11-30.py`, `fall_mass_fit_2026-11-30.py`, `mass_scale_scan_2026-11-30.py` (output `.txt`), `minpair_2026-11-30.py`, `grid16_model_2026-11-30.py`, `replicate_grid_2026-11-30.py`.

### A. The 2026-11-26 asymmetry diagnostic (`r2/001-004`), scored against its rule

The pre-registered rule assumed equal per-particle response. The data reject that null, and the rule was wrong to assume it.

| run | pair | |dx_first| | |dx_second| | R = first/second | reading |
|---|---|---|---|---|---|
| 001 | A-C horiz, sep 3 | 0.2165 (A) | 0.5093 (C) | 0.425 | asymmetric |
| 002 | A-C diag, sep 3 | 0.2206 (A) | 0.5091 (C) | 0.433 | asymmetric |
| 003 | A-B horiz, sep 3 | 0.2566 (A) | 0.3558 (B) | 0.721 | asymmetric |
| 004 | A-A horiz, sep 3 | 0.5470 | 0.5468 | 1.000 | symmetric (control passes) |

The displacements are anti-parallel and the ratios are the inverse mass ratios. Momentum conservation (equal and opposite forces) gives m_A |dx_A| = m_C |dx_C|: 1.000 x 0.2165 = 0.2165 against 0.42 x 0.5093 = 0.2139, agreement within 1.2 per cent. So the response is inertia-like: m_B : m_A : m_C = 0.72 : 1 : 0.42 (H50). The control (A-A) is symmetric as it should be. The rule's "symmetric" verdict is the wrong null, not a failed test of factorisation.

### B. Mass-weighted two-body fits (K = P-0037 nodes, m as above, free coupling g; F = g K(r)/r^2.5)

Pre-contact windows (separation above 2.5 for the 2026-11-26 falls, above 3.0 for the long falls). Grid step 0.05 for the long-run scan, so the quoted g are grid values; **1-sigma intervals are not resolved and are not quoted.**

| run | pair | T | g fitted | chi2/n | predicted by q_i q_j |
|---|---|---|---|---|---|
| 2026-11-26 r1/013 | A-B horiz, from 5 | 4 | 0.50 | 1.07 (dof) | +0.50 |
| 2026-11-26 r1/014 | A-B diag, from 5 | 4 | 0.51 | 0.94 (dof) | +0.50 |
| 2026-11-26 r1/019 | A-C horiz, from 5 | 4 | -0.50 | 0.98 (dof) | -0.50 |
| 2026-11-26 r1/019 with m_C = 1 | A-C | 4 | -0.84 | 21.7 (dof) | the equal-mass fit is rejected |
| 2026-11-27 r1/009, 010 | A-C, sep 2.0 | 2 | -0.50, -0.50 | 1.04, 1.00 | -0.50 |
| 2026-11-27 r1/011, 012 | A-B, sep 2.5 | 2 | +0.50, +0.50 | 1.02, 0.97 | +0.50 |
| 2026-11-27 r2/001-003 | B-C, sep 5 and 3 | 2 | -0.25 (x3) | 1.05, 0.99, 1.05 | -0.25 |
| 2026-11-27 r3/001 | A-B from 9, horiz | 10 | +0.50 | 1.03 | +0.50 |
| 2026-11-27 r3/006 | A-C from 6, horiz | 3 | -0.50 | 1.01 | -0.50 |
| 2026-11-27 r3/008 | B-C from 6, horiz | 3 | -0.25 | 1.00 | -0.25 |
| 2026-11-27 r3/010 | C-A from 6 (roles reversed) | 3 | -0.50 | 1.01 | -0.50 |
| 2026-11-27 r3/012 | A-B, sep 2.0, diag | 0.5 | +0.45 | 0.99 | +0.50 (short window, weak) |
| 2026-11-27 r3/020 | B-C, sep 2.0, diag | 0.5 | -0.25 | 1.08 | -0.25 (short window, weak) |
| 2026-11-27 r3/004 | B-B from 9, horiz | 10 | +0.25 | 0.98 | +0.25 |
| 2026-11-29 r3/004 | B-B from 9, diag | 10 | +0.25 | 1.02 | +0.25 |
| 2026-11-27 r3/005 | C-C from 9, horiz | 10 | +0.30 | **2.41** | +0.25 (misfit) |
| 2026-11-29 r3/003 | C-C from 9, diag | 10 | +0.30 | **2.38** | +0.25 (misfit) |

Not scored: 2026-11-27 r3/003 (A-A diagonal from 9, the reference), and r3/011, 013, 014 (sep 2.0 windows empty above 3.0). Excluded: 2026-11-27 r3/007 and 009 (diagonal runs at separation **12**, not 6 as the purpose said; g = -0.30 and -0.15 there are the table clamp above 9, not a test).

**Reading.**
- **AB, AC and BC, and BB, fit the charge-mass law at chi2/n about 1.** The couplings are g_AB = +0.50, g_AC = -0.50, g_BC = -0.25 and g_BB = +0.25: exactly q_A q_B, q_A q_C, q_B q_C and q_B^2 with q = {A 1, B 0.5, C -0.5}. Both orientations and both ends of each pair (r3/010 reverses C and A) agree. Factorisation (H9) holds for these four species pairs.
- **CC is the exception.** g_CC = +0.30 in both orientations (horizontal and diagonal, falls from 9), but chi2/n is 2.4 in both. q_C^2 = 0.25 is rejected at the chi2 level, and the C-C shape or the C mass does not fit the law as well as the other pairs. The AC fit gives |q_C| = 0.50, so CC and AC disagree on q_C (0.55 against 0.50). This is a real anomaly, not a noise effect (noise-only chi2/n is 1).
- Earlier grid resolution hides any error below about 0.05 in g. A finer scan is needed before any coupling is quoted to better than 5 per cent.

### C. Grant run `r3/001` and replicate `r3/002` (16 bodies, mixed, T = 2) and all-A `r3/005`

- **Replicate noise (`replicate_grid_2026-11-30.py`).** `r3/001` minus `r3/002` gives RMSE/L 0.0071 in each window: [0,0.5) 0.0071, [0.5,1.0) 0.0071, [1.0,1.5) 0.0070, [1.5,2.0] 0.0071. The noise-only expectation is 0.0071. So the simulator is deterministic and the close-approach behaviour is reproducible.
- **Minimum separations (`minpair_2026-11-30.py`).** Measured minima reach 0.005 to 0.02 at t 1.0 to 1.6 in both runs (001 at 0.034 at t 1.035; 002 at 0.005 at t 1.620; all-A 005 at 0.015 at t 0.94). These are below the noise floor (about 0.1), so the depth of the approach is **not** resolved. What is resolved is that the pairs reach the noise floor by t about 1.0.
- **Charge model (`grid16_model_2026-11-30.py`, P-0029 table, H = 0.002).** For `r3/001` and `002`: RMSE/L 0.0050 on [0,0.5), 0.0228 on [0.5,1.0), 0.180 on [1.0,1.5), 0.268 on [1.5,2.0]. For `r3/005` (all A): 0.0050 on [0,0.5), then the model blows up (RMSE/L 19.6 on [0.5,1)). The divergence is the singular law integrated with a fixed step, not a measurement. **The model cannot be used past the first close approach**; its own step-size test (notebook 2026-11-26) already showed non-convergence at close range.
- **So:** the N-body pairwise sum is at noise level on [0, 0.5) for both the mixed and the all-A 16-body lattice (RMSE/L 0.0050). The failure after 0.5 is in the close-approach integration, and says nothing yet about superposition at N = 16.

### D. Small-N runs (`r1/001-005`, charge model, full run)

Whole-run charge-model RMSE/L: `r1/001` BCBC T 1.0: 0.0051; `r1/002` CCBB T 0.6: 0.0053; `r1/003` BBC T 0.4: 0.0051; `r1/004` CCCC T 0.5: 0.0050; `r1/005` BBBB T 0.8: 0.0050. All at the noise floor. These runs test the pairwise sum for N = 3 and 4 only weakly (H37: the judged metric cannot resolve the coupling at T <= 1), so they are consistent, not a test.

"""
t = ins_before(t, "## Round 1 plan (2026-11-28)", RESULTS) if t.count("## Round 1 plan (2026-11-28)") == 1 else ins_before(t, "## Results scored", RESULTS)

HYP_NEW = """- H50 (2026-11-27, **supported 2026-11-30**) **Per-species inertia.** Displacement ratios R_AB = 0.72, R_AC = 0.42, with momentum conservation m_A |dx_A| = m_C |dx_C| to 1.2 per cent (`r2/001-004`, 2026-11-26). Masses m = {A 1.00, B 0.72, C 0.42}. The AA control passes at R = 1.000.
- H52 (2026-11-27, **resolved 2026-11-30**) **The equal-response anomalies were the model, not the data.** The symmetric fits of the species falls (AB chi2/dof 2.4, AC 233) assumed equal per-particle response. With masses (H50) AB fits at chi2/dof 0.94 to 1.07 and AC at 0.98. The species falls are not a coupling problem.
- H9 (updated 2026-11-30) **Coupling factorises as g_ij = q_i q_j with q = {A 1, B 0.5, C -0.5}: supported for AB, AC, BC and BB** (g = +0.50, -0.50, -0.25, +0.25 at chi2/n about 1, both orientations and both ends for AC and BC, falls from 9 and 6). **CC is not:** g_CC = +0.30 at chi2/n 2.4 in both orientations (falls from 9), against q_C^2 = 0.25. Open.
- H53 (new, 2026-11-30) **Charge-mass pair law, out of sample.** Predictions for `r1/001-006` (separation 7, direction (0.6, 0.8), T 4) and `r2/001-006` (separation 4, direction (0.8, -0.6), T 3): g_AB +0.50, g_AC -0.50, g_BC -0.25, g_BB +0.25, g_AA +1.00, g_CC +0.25 or +0.30 (both pre-registered). Falsifier: any non-CC run with fitted g more than 0.05 from its prediction, or a CC run where neither 0.25 nor 0.30 fits at chi2/n <= 1.2. Not yet run.
- H54 (new, 2026-11-30) **CC coupling and orientation.** `r3/001-002` (CC horizontal and diagonal at separation 5, T 4) tests whether the CC anomaly depends on orientation (H22 said 5.4 per cent). If g_CC is orientation-independent, the C-C shape (or the C mass) is wrong, not the orientation. Not yet run.
- H55 (new, 2026-11-30) **N = 4 additivity without C.** `r3/003`: ABAB square of side 4, T 3. Prediction from the pairwise sum with the H53 couplings. Not yet run.
- H56 (new, 2026-11-30) **Close-approach integration is the limit of the N-body model.** The charge-mass model matches the 16-body lattices to noise on [0, 0.5) and diverges after. Whether that divergence is the integrator or the law is open; the grant (`r3`, B-only 16 bodies, T 10) is designed to test superposition before the first close approach.
"""
t = ins_before(t, "\n## Plan for the next round", "\n" + HYP_NEW) if False else t
anchor = "\n## Plan for the next round\n"
assert t.count(anchor) == 1
t = t.replace(anchor, "\n" + HYP_NEW + anchor)

t = rep(t, "- H9 coupling factorises as g_ij = q_i q_j: partially supported. Round 1: A-B/A-A ratio 0.55 against sqrt(B-B/A-A) = 0.61, consistent within about 0.1 (exploratory). Grant test (A-B fall from 9) pending if it wins.",
        "- H9 coupling factorises as g_ij = q_i q_j: **supported for AB, AC, BC, BB (2026-11-30, see H9 update below)**. CC open. The 2026-11-25 partial support rested on equal-response ratios and is superseded.")
t = rep(t, "- H42 Factorisation H9 via A-B fall vs A-A fall, same geometry: open.",
        "- H42 (2026-11-30: supported) Factorisation H9 via A-B fall vs A-A fall, same geometry: g_AB = 0.50 from falls at 5 and 9 with masses. Superseded by the mass-weighted fits above.")
t = rep(t, "- H44 (new, 2026-11-25) **The species coupling ratio: A-B against A-A at 2.5.** Round 1 (exploratory): A-B/A-A = 0.55, sqrt(B-B/A-A) = 0.61. Consistent. Not claimed. Grant test pending.",
        "- H44 (2026-11-25; resolved 2026-11-30) **The species coupling ratio: A-B against A-A.** With masses, g_AB = +0.50 at separations 2 to 9 (H50, H9). The 0.55 ratio of 2026-11-25 was a symmetric-model number and is superseded.")

ERR = """- **Diagonal design at separation 12, not 6 (2026-11-30).** `2026-11-27/r3/007` and `009` were filed as repulsive pairs at separation 6 but the diagonal positions give separation 12. The fitted g (-0.30, -0.15) reflects the K clamp above 9. Caught by the mass-scale scan. Excluded from the species fits. The design script should check its own separation.
- **Symmetric null in the 2026-11-26 asymmetry rule (2026-11-30).** The pre-registered rule took equal per-particle response as the null. The control passed and the cross-species ratios were the inverse mass ratios. The rule answered a question it had not set up to answer. The verdict "asymmetric" is correct but the rule's implied reading was wrong (H52).
- **Equal-mass fit reported as a failure (2026-11-26, corrected 2026-11-30).** The AC fall was recorded as failing (chi2 233). With m_C = 0.42 it fits at chi2/dof 0.98.
- **Grid step hides errors (2026-11-30).** The mass-scale scan used step 0.05, so the "1-sigma" intervals collapsed to a point. The g values are right to about 0.025 and no better. Not claimed beyond that.
- **Stale ledger and missing results (2026-11-30).** The notebook had no entry for 2026-11-29 results, and the 2026-11-29 research and grant runs had gone unscored. Scored today; the record is in "Results scored 2026-11-30".
- **Model divergence read as physics (2026-11-30, caught in the grid check).** The charge model's RMSE/L of 19 on the all-A lattice is a singular-integration failure. It is not evidence against the law or the simulator. Noted in section C.
"""
t = ins_before(t, "## Self-criticism", "## Errors added 2026-11-30\n\n" + ERR + "\n")

SELF = """- **The factorisation rule was pre-registered on a null I did not believe.** I wrote equal response as the expected symmetric case when the species have different masses. The control should have warned me. Next time, write the null from the conservation law, not from the simplest symmetry.
- **Round-1 species claims deferred on an anomaly that was a model error.** The 2026-11-26 "no species claim" was the right call on the evidence then, but the AC failure was a model failure I had not yet diagnosed. Now resolved.
- **I have not yet put a CC claim in front of the gate.** CC is the one pair that does not fit (chi2/n 2.4 in both orientations). A claim with CC in its species list would be judged against a law I know is wrong for CC. Any species claim must exclude CC until H54 resolves it.
"""
t = ins_before(t, "## What would change my mind", SELF + "\n")

PLAN = """## Plan for the next round (2026-11-30, round 1)

Done this round:
- Scored `2026-11-26/r2/001-004` (rule and mass reading) and the mass-weighted species falls (`r1/013-014`, `r1/019`), `2026-11-27` r1 to r3 two-body runs, and `2026-11-29` r3/003-004 (`mass_scale_scan`). Scored the 2026-11-29 grid and small-N runs (`minpair`, `grid16`, `replicate_grid`).
- Filed today's research `r1/001-006`, `r2/001-006`, `r3/001-003` (est 17.24 credits): out-of-sample pairs at new separations and orientations, CC orientation check, N = 4 ABAB square.
- Filed tonight's grant proposal: 16 B at rest on the 2.5 grid, T = 10 (model first pair under 0.5 at t 1.5; minimum 0.03 near t 1.4; superposition tested to t 1.0).

Next (the session that receives `2026-11-30/r*/lab-a/*`):
1. Score `r1/001-006` and `r2/001-006` against the pre-registered H53 predictions (`out/labs/lab-a/analysis/`, fit with a finer grid, step 0.005, to get real 1-sigma). Falsifier as written in H53.
2. Score `r3/001-002` (CC orientation, H54) and `r3/003` (ABAB square, H55). If CC is orientation-independent at g 0.30, file a CC-specific note; if it fits 0.25 at separation 7, the earlier 0.30 is a separation effect.
3. **Publish (round 2 if the scoring is clean).** Candidate paper: species-pair charge-mass law for two-particle runs. Species A, B only (exclude C until CC is resolved). Pairs at initial separation 3.5 to 9, duration at most 4 (window before separation 3.0). Predicted error from the AB and BB residuals (about 0.005 at noise). Claim filed only if H53 holds for AB and BB out of sample.
4. Grant (if it wins): `r3` B-only 16-body lattice, T 10. Score on [0, 1.0] against the pairwise sum before any close-approach claim.
5. Spend about 22.8 remaining research credits in round 2 or 3 on a result only. Does not roll over.

"""
old_plan_head = "## Plan for the next round\n\nDone in round 2 (2026-11-26):"
assert t.count(old_plan_head) == 1, t.count(old_plan_head)
t = t.replace(old_plan_head, PLAN + "## Plan (2026-11-26, superseded)\n\nDone in round 2 (2026-11-26):")

GRANT = """## Grant

- **Proposal (2026-11-30, round 1):** `out/grants/2026-11-30/proposals/lab-a.json`. 16 B at rest on the 4x4 grid (spacing 2.5), T = 10, 2000 samples. Title: "Sixteen B at rest on a 2.5 grid, T = 10: does the pairwise charge law hold through the first close approach?" Model prediction (B-B g = 0.25, m_B = 0.72, P-0029 table, `grant_B16_pred_2026-11-30.py`): first pair under 0.5 at t 1.5; minimum 0.03 near t 1.4, then re-expansion. Superposition is tested on [0, 1.0] before the approach. Cost 4.2 on the grant account, round 3 if it wins.
- **Result (2026-11-29, `r3/001`):** the 16-body mixed grid was the award run (cost 1.64, 118.36 left, expired).
"""
old_grant = "## Grant\n"
assert t.count(old_grant) == 1
t = t.replace(old_grant, GRANT)

open(PATH, "w").write(t)
print("ok", len(t.splitlines()), "lines")
