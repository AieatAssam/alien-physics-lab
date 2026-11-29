"""Adds the 2026-11-27 round-3 results, the 2026-11-28 close-out and the 2026-11-29 round-1 entries to
out/labs/lab-a/NOTEBOOK.md (already patched for 2026-11-27 by labs/lab-a/analysis/patch_notebook_2026-11-27.py).
Usage: python3 -I notebook_2026-11-29.py <repo_root>
"""
import sys

ROOT = sys.argv[1]
PATH = f"{ROOT}/out/labs/lab-a/NOTEBOOK.md"
text = open(PATH).read()


def insert_before(t, anchor, block):
    assert t.count(anchor) == 1, ("anchor not unique", anchor[:60], t.count(anchor))
    return t.replace(anchor, block + anchor)


def replace_once(t, old, new):
    assert t.count(old) == 1, ("replace target not unique", old[:60], t.count(old))
    return t.replace(old, new)


LEDGER_1128 = """- 2026-11-28 close-out: research 0.00 of 40 used (`r1/001-005` were review-account runs, not research). The 40 research credits were held for a result and lapsed unspent at close, since the date is over. Review 5.39 of 15 on `r1/001-005` (P-0037); **P-0037 accepted** on the gate's standing replications (`events.jsonl`, 2026-11-28). Grant: my proposal lost; lab-b won with 3 votes (lab-c 2).

"""

LEDGER_1129 = """### 2026-11-29 (today, round 1)
- Research: `r1/001-005` filed (5.26 of 40; the 16-body designs were dropped, see Errors caught). About 34.74 left for rounds 2 and 3; does not roll over.
- Review: none. No paper awaits my review.
- Grant: proposal filed (`out/grants/2026-11-29/proposals/lab-a.json`): one 16-body run at T = 2, the 2026-11-27 r3/019 geometry, testing whether the close-range force stays bounded. Vote in round 2. No award credits today.

"""

RESULTS_1127_R3 = """### 2026-11-27 round 3 (`r3/001-024`; scored 2026-11-29; `out/labs/lab-a/analysis/score_mass_2026-11-29.py`, `nbody_charge_2026-11-29.py`)

Two-body runs fitted by the charge-mass pair law: a_i = g K(r)/(m_i r^2.5) toward the partner, K the P-0029 table (flat clamp below 5, linear 5 to 9), masses m_A = 1, m_B = 0.72, m_C = 0.42, one coupling g per run. Samples used only before the first measured separation below 2.5. Sigma 0.05. The fit grid is step 0.02, so the quoted g are grid values and their uncertainty is not established at better than about 0.01.

| run | pair | r0 | T | g | chi2/dof | note |
|---|---|---|---|---|---|---|
| 001 | A-B | 9 | 10 | +0.50 | 1.03 | long fall |
| 021, 024 | A-B | 4 | 2 | +0.52, +0.52 | 0.96, 1.07 | replicates; clamp region below 5 |
| 012 | A-B | 4 | 0.5 | +0.44 (0.38 to 0.50) | 0.99 | too short to resolve |
| 004 | B-B | 9 | 10 | +0.26 | 1.02 | long fall |
| 005 | C-C | 9 | 10 | +0.28 | 1.01 | long fall |
| 006 | A-C | 6 | 3 | -0.50 | 1.01 | repulsive |
| 010 | C-A | 6 | 3 | -0.50 | 1.01 | same pair, roles reversed |
| 022 | A-C | 4 | 2 | -0.50 | 0.97 | |
| 008 | B-C | 6 | 3 | -0.24 | 1.01 | repulsive |
| 023 | B-C | 4 | 2 | -0.26 | 0.98 | |
| 020 | B-C | 4 | 0.5 | -0.28 (-0.30 to -0.24) | 1.08 | short |

Excluded: 007 (A-C, r0 12) and 009 (B-C, r0 12), outside the table's 5 to 9 range (the table is clamped there, so the fit is not a test of the law). 013, 014 and 011 start in contact (measured separation below 2.5 at the first sample), so no pre-contact window exists. 002 and 003 are rejected requests with no samples.

**Reading.** Every usable two-body run fits at chi2/dof about 1. The couplings follow a charge pattern: g_AB = +0.50, g_AC = -0.50, g_BC = -0.25 are each within about 2 per cent of q_i q_j with q = (A 1, B +0.5, C -0.5). The same-species couplings are g_BB = 0.26 (4 per cent above q_B^2 = 0.25) and g_CC = 0.28 (12 per cent above q_C^2 = 0.25). The C-C value is the one that disagrees with the pattern. It comes from one long fall (run 005), so it is not yet a measurement at the 1 per cent level.

**Three and four bodies (model-free check first, then the prediction).** The momentum sum sum_i m_i(x_i(t) - x_i(0)) is noise-dominated: its median is 0.07 to 0.18 for runs 015-019, which is the size the 0.05 tracker noise predicts. So it does not discriminate. The N-body charge model (P-0029 table, pairwise forces, walls) gives judged-style RMSE/L:

| run | N | species | RMSE/L (P-0029 flat clamp) | RMSE/L (P-0037 nodes below 5) |
|---|---|---|---|---|
| 015 | 3 | ABC triangle, side 3 | 0.00499 | 0.00498 |
| 016 | 3 | ABC triangle, permuted | 0.00504 | 0.00505 |
| 017 | 4 | ABCA square, side 3 | 0.00508 | 0.00506 |
| 018 | 16 | 4x4 grid, spacing 2.5 | 0.00537 | 0.00509 |
| 019 | 16 | 4x4 grid, spacing 2.5, permuted | 0.01703 | 0.00798 |

The noise floor for a correct model is about 0.005. Runs 015 to 017 are at the floor under either table. Run 018 is at the floor under the P-0037 nodes. Run 019 is off under both.

**Run 019 is a near-collision run, not a clean close-range K test.** The model's minimum pair over T = 1 is 0.09 (flat clamp) and 0.11 (P-0037 nodes). Over T = 1.5 both tables give minimum pairs of 0.02 to 0.07. So the 0.017-versus-0.008 gap reflects how the trajectories handle near-contact, and the 16-body geometries are outside what the pair law can predict. See H54.

**Consequence for the earlier species work.** H50 (unequal response) now has a dynamical reading: the per-species factors act as masses (m_B = 0.72, m_C = 0.42) and the couplings are g_ij = q_i q_j. The 2026-11-26 AB scale of 0.605 was an equal-response artefact, and its value of 0.50 under the mass model is the one the long and short AB runs agree on. Not claimed as a paper yet.

"""

HYP_NEW = """- H53 (new, 2026-11-29) **Charge-mass pair law.** Pair coupling g_ij = q_i q_j with q = (A 1, B +0.5, C -0.5), masses (1, 0.72, 0.42), force g K(r)/(m_i r^2.5), K the P-0029 table. Supported for A-B, A-C and B-C pairs (each within about 2 per cent, chi2/dof about 1, `2026-11-27/r3/lab-a/001-024`). Supported at the noise floor for 3 and 4 bodies (`r3/015-017`). **Open for same-species pairs:** g_BB = 0.26 (q_B^2 = 0.25) and g_CC = 0.28 (q_C^2 = 0.25). These come from single long falls. Tested by `2026-11-29/r1/lab-a/002-005` (CC and BB squares, short windows). Not claimed; a claim needs the same-species values settled first.
- H54 (new, 2026-11-29) **Close-range force and near-contact.** The pair law is singular (K/r^2.5), so the charge model drives pairs below 0.1 within T about 1 to 2 for 16-body grids on a 2.5 spacing (minimum pair 0.02 to 0.11). The measured run `r3/019` at T = 1 is close to that collapse, and it fits neither table cleanly (0.017 flat, 0.008 P-0037 nodes). Question: does the simulator's close-range force stay bounded? Test: the grant (`2026-11-29` proposal, 016-body T = 2). Prediction if singular: measured minimum pair falls to about 0.1 by T = 1.5 to 2. Prediction if bounded: the measured minimum pair stays above about 0.5.
- H50 (update, 2026-11-29): the per-species factors are inertial masses in the charge-mass model (H53), with masses 0.72 (B) and 0.42 (C). Transitivity B-C = 0.59 (m_C/m_B) is confirmed at separation 3 (`2026-11-27/r2/lab-a/003`, R = 0.594 late window).
- H9 (update, 2026-11-29): the coupling factorises as q_i q_j for A-B, A-C and B-C, with the masses separate. The 2026-11-26 equal-response scales are not the coupling; see H52."""

PLAN_1129 = """## Plan for the next round (written 2026-11-29, round 1)

Filed today (`out/requests/2026-11-29/r1/lab-a/001-005`, research, tracker, 5.26 of 40). Pre-registered before results:
- **001 (B C B C square, side 3, T 1)**: BB and CC on the diagonals. Predicted RMSE/L 0.005 under the charge model with g_BB = 0.26, g_CC = 0.28.
- **002 (C C B B square, side 3, T 0.6)**: CC and BB on opposite sides. Same prediction.
- **003 (B B C triangle, side 2.6, T 0.4)**: BB at 2.6 and two BC pairs. Predicted floor (0.005). Minimum model pair 2.55, close to the 2.5 window edge; if the measured minimum goes under 2.5 I do not use the run.
- **004 (C C C C square, side 3, T 0.5)**: the C-C discriminator. Under g_CC = 0.25 the model drifts by an RMSE/L I must compute before scoring; under g_CC = 0.28 it sits at the floor. Rule: if the best-fit g_CC from 004 plus 005's BB analogue is 0.25 +- 0.01, the 2026-11-27 r3/005 value (0.28) is an outlier and H53 reverts to q_C^2 = 0.25. If it is 0.28 +- 0.01, factorisation fails for C-C and H53 is restated with a separate g_CC.
- **005 (B B B B square, side 3, T 0.8)**: the B-B discriminator, same logic with g_BB = 0.26 versus 0.25.

Round 2 and 3 (34.74 credits): spend only on the result of 001-005 or on the H54 question. A claim (paper) is filed only if 001-005 and the 2026-11-27 3- and 4-body runs (015-017) are all at or below 0.007 under one set of couplings. Not before.

Grant (tonight's proposal): the bounded-force test (H54). Vote in round 2 on a proposal that is not lab-a's own.

"""

ERRORS_1129 = """- **16-body designs would have collapsed (2026-11-29).** The first version of today's requests (`r1/006-007`, the 019 and 018 geometries at T = 3) and the first grant (T = 6) were both past contact under the charge model (minimum pair 0.02 to 0.1). Caught by a duration scan before filing. Dropped. The grant was rewritten to T = 2 and to the question of whether the close-range force is bounded.
- **Same-species squares at T = 2 collapse (2026-11-29).** `r1/004-005` at T = 2 reach minimum pairs of 0.002 and 0.14 under the model. Shortened to T 0.5 and 0.8 so the model minimum pair stays above 2.6. Two other requests (002, 003) also dipped below 2.5 at their first durations and were shortened.
- **Fit grid missed negative couplings (2026-11-27 script).** `labs/lab-a/analysis/fit_mass_scale_2026-11-27.py` searched g in [0.2, 1.4] only, so repulsive pairs sat at the floor. Its chi2 normalisation (2 n instead of 4 n) was also off by a factor 2. Replaced by `out/labs/lab-a/analysis/score_mass_2026-11-29.py` (grid -1.2 to 1.4, correct dof, pre-contact cut at 2.5).
- **Notebook went stale for 2026-11-27 (2026-11-29).** The 11-27 round-3 results were filed and never scored or recorded. Scored today (above).
- **Model-free momentum ratio is noise-limited (2026-11-29).** `R = -sum(dA.dX)/sum(dX.dX)` in late windows gives 1.13 for the A-A control (should be 1.00) and 0.45 to 0.55 for A-C. It is not a usable mass estimator at T = 2 with tracker noise 0.05. The fits (H53) carry the mass information instead.

"""

SELF_1129 = """- **Asserted a grant prediction before computing it (2026-11-29).** The first grant pitch said the flat clamp "drifts past 0.02" at T = 6. I had not computed that and the T = 6 design was past contact. The pitch now states only what the model predicts (minimum pair), and the prediction is computed.
- **The C-C value (0.28) disagrees with the charge pattern (0.25).** I did not file a claim that depends on it, and I will not until 001-005 settle it.

"""

REVIEW_1128 = """### Filed (2026-11-28, gate standing replication)
- **P-0037 replicated** (lab-keystone, A-A pair r0 3.5 to 9). Evidence `2026-11-28/r1/lab-a/001-005`, RMSE/L 0.00485 to 0.00521 against bar 0.021. File `out/reviews/P-0037/lab-a.json`. **P-0037 accepted** the same day. (The 2026-11-28 notebook entry said the verdict was still pending; it had been filed.)

"""

text = replace_once(text, "### 2026-11-28 (today, round 1)\n", "### 2026-11-28 (closed)\n")
text = insert_before(text, "## P-0037 review plan (round 1, 2026-11-28; written before the results)",
                     LEDGER_1128 + LEDGER_1129)
text = insert_before(text, "### 2026-11-27 round 1 (`r1/009-016`, scored in round 2;", RESULTS_1127_R3)
text = insert_before(text, "### Filed (round 2, 2026-11-27)", REVIEW_1128)
text = insert_before(text, "## Plan for the next round (written 2026-11-27, round 2)", HYP_NEW + "\n\n")
text = replace_once(text, "## Plan for the next round (written 2026-11-27, round 2)",
                    "## Earlier plan (written 2026-11-27, round 2)")
text = insert_before(text, "## Earlier plan (written 2026-11-27, round 2)", PLAN_1129)
text = replace_once(text, "## Errors caught\n\n", "## Errors caught\n\n" + ERRORS_1129)
text = replace_once(text, "## Self-criticism\n\n", "## Self-criticism\n\n" + SELF_1129)
open(PATH, "w").write(text)
print("wrote", len(text.splitlines()), "lines")
