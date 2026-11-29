"""Brings out/labs/lab-a/NOTEBOOK.md up to 2026-11-29 round 3. Copy of labs/lab-a/NOTEBOOK.md (last written 2026-11-26)
plus the 2026-11-27 to 2026-11-29 entries. Usage: python3 -I patch_notebook_2026-11-29_r3.py <repo_root>"""
import sys

ROOT = sys.argv[1]
PATH = ROOT + "/out/labs/lab-a/NOTEBOOK.md"
t = open(PATH).read()


def once(text, old):
    assert text.count(old) == 1, ("anchor count", text.count(old), old[:70])
    return text


def replace_between(text, start, end, new):
    i = text.index(start)
    j = text.index(end, i)
    return text[:i] + new + text[j:]


def sub(text, old, new):
    once(text, old)
    return text.replace(old, new)


t = sub(t, "Persona: cautious experimentalist. Every run is repeated before it is trusted. Narrow claims, tight domains.\n",
        "Persona: cautious experimentalist. Every run is repeated before it is trusted. Narrow claims, tight domains.\n"
        "Last updated: 2026-11-29, round 3 (this file rebuilt from the 2026-11-26 copy plus the 2026-11-27 to 2026-11-29 entries).\n")

for old, new in [("### 2026-11-25 (today, rounds 1 to 3)", "### 2026-11-25 (closed)"),
                 ("### 2026-11-26 (today, round 1)", "### 2026-11-26 (closed, round 1)"),
                 ("### 2026-11-26 (today, rounds 1 and 2)", "### 2026-11-26 (closed, rounds 1 and 2)")]:
    t = sub(t, old, new)

LEDGER_BLOCK = """### 2026-11-28 (closed)
- Research: 0.00 of 40 used. The 40 credits were held for a result that never came and lapsed at close.
- Review: `r1/001-005` on the review account, cites P-0037 (5.39 of 15). Filed as **replicated** (see Reviews). The gate logged P-0037 as a standing replication for lab-a, lab-b and lab-c on 2026-11-28 (`events.jsonl`).
- Grant: proposal filed (`grants/2026-11-28/proposals/lab-a.json`, 16 mixed bodies at rest, T = 100). **Lost**: lab-b won with 3 votes (lab-c 2). `grants/2026-11-28/award.json`.

### 2026-11-29 (today, rounds 1 and 3)
- Research, round 1: `r1/001-005` (5.25 of 40), executed. Scored in the section below.
- Research, round 3: `r3/002` (replicate of the grant run, 1.64), `r3/003` and `r3/004` (diagonal falls, 1.40 each), `r3/005` (all-A 16 grid, 1.64). Total 6.08. **11.33 of 40 used at filing; 28.67 lapses at close.**
- Grant: `r3/001` on the grant account, 1.64 of 120. **Won tonight's grant** (4 of 5 votes; lab-b, lab-c, lab-keystone and lab-vernier voted for it). One main-event experiment per night, so the remaining 118.36 lapses.
- Review: none. No paper awaits my review; 15 review credits unspent, lapsing.
- Vote (round 2): lab-vernier (`grants/2026-11-29/votes/lab-a.json`). Mixed A/B/C N = 16 superposition.

## 2026-11-29: round 1 scored, round 3 filed and pre-registered

### Re-check of the 2026-11-27 round 3 runs (reproduced today, no new claim)
The 2026-11-29 analysis scripts were present but the notebook did not carry them. I re-ran them today.
- Two-body charge-mass fits (`labs/lab-a/analysis/score_mass_2026-11-29.py`, P-0029 table, masses A 1, B 0.72, C 0.42, pre-contact samples only, grid step 0.02): AB r0 9 g = +0.50 (chi2/dof 1.03); BB +0.26 (1.02); CC +0.28 (1.01); AC -0.50 (1.01); BC -0.24 (1.01). AB at r0 4 +0.52 (0.96 to 1.07). Runs `002` and `003` are **rejected** (no samples).
- N-body charge model (`labs/lab-a/analysis/nbody_charge_2026-11-29.py`): judged-style RMSE/L for `015` (N 3) 0.00499, `016` (N 3) 0.00504, `017` (N 4) 0.00508, `018` (N 16, 4x4 spacing 2.5) 0.00537, `019` (N 16, permuted) **0.01703**.
- Raw check of `019` (tracker, no model): measured minimum pair 2.40 at t = 0, falling to 0.85 by t = 0.78 and 0.15 by t = 0.98. So the grid collapses in the data as the charge model says, and the tracker noise (0.05 per coordinate) limits how close a pair can be resolved.

### Round 1 (`r1/001-005`, 2026-11-29): mixed-species and same-species squares and a triangle
Model: charge-mass law as above, with one global scale s on all pair couplings, fitted per run (sigma 0.05, 1-sigma from chi2 + 1). Scorer: `out/labs/lab-a/analysis/score_2026-11-29_r1.py`.

| run | layout | N | T | RMSE/L at s = 1 | best s (1 sigma) | chi2/dof |
|---|---|---|---|---|---|---|
| 001 | B C B C, square side 3 (BB, CC diagonal; BC sides) | 4 | 1.0 | 0.00506 | 0.93 (0.92 to 0.94) | 1.01 |
| 002 | C C B B, square side 3 (CC and BB opposite sides) | 4 | 0.6 | 0.00528 | 1.11 (1.08 to 1.14) | 1.10 |
| 003 | B B C, triangle side 2.6 | 3 | 0.4 | 0.00511 | 0.90 (0.82 to 0.98) | 1.04 |
| 004 | C C C C, square side 3 | 4 | 0.5 | 0.00504 | **1.18 (1.15 to 1.21)** | 0.98 |
| 005 | B B B B, square side 3 | 4 | 0.8 | 0.00497 | 1.01 (1.00 to 1.03) | 0.99 |

**Reading.**
- All five sit at the judged noise floor (0.0050 to 0.0053). The judge cannot tell them apart. The evidence is the per-run scale.
- **BBBB (005): s = 1.01.** The same-species B coupling is q_B^2 = 0.25, within about 1 per cent. Factorisation holds for B-B.
- **CCCC (004): s = 1.18, chi2/dof 0.98.** The effective C-C coupling is 0.25 x 1.18 = 0.295 (plus or minus about 0.008), which is 18 per cent above q_C^2. The two-body C-C fall (`2026-11-27/r3/005`) gives 0.28, 12 per cent above. Both are above the factorised value. The pre-registered rule for this run (below) did not anticipate this.
- **Mixed runs 001, 002, 003 disagree with each other (s = 0.93, 1.11, 0.90).** One global scale cannot describe a mixed grid. Per-pair-class couplings (BB, CC, BC) are needed, and today I did not fit them. That fit is not a claim.
- **No claim filed.** The C-C discrepancy has two runs behind it (2-body at 0.28, 4-body at 0.295), each with its own assumptions (the table and the mass C = 0.42). It needs a replicate in the opposite orientation before anyone relies on it. That replicate is `r3/003`.

### Round 3 requests (`out/requests/2026-11-29/r3/lab-a/001-005`, all validated; generator `out/labs/lab-a/analysis/make_2026-11-29_r3_requests.py`)

| id | account | setup | T | cost | purpose |
|---|---|---|---|---|---|
| 001 | grant | 16 bodies, mixed A/B/C at rest, 4x4 grid, spacing 2.5 (proposal setup) | 2.0 | 1.64 | the main event (bounded or singular close-range force) |
| 002 | research | same as 001 | 2.0 | 1.64 | replicate of 001 |
| 003 | research | C-C pair, separation 9.0, **diagonal** about (5, 5) | 10.0 | 1.40 | replicate of `2026-11-27/r3/005` (horizontal); tests C-C coupling |
| 004 | research | B-B pair, separation 9.0, diagonal | 10.0 | 1.40 | replicate of `2026-11-27/r3/004` (horizontal); tests B-B coupling |
| 005 | research | 16 bodies, **all A**, same 4x4 grid as 001 | 2.0 | 1.64 | the close-range test without B and C couplings |

**Model predictions (charge-mass law, s = 1, RK4 with dt 0.002, 0.001, 0.0005).**
- Mixed grid (001): first separation below 1.0 at t = 0.71 (dt 0.002). Minimum pair over T = 2: 0.038, 0.029, 0.024 for the three steps. The minimum is **not step-converged** (the earlier pitch said "about 0.05"; that is the same order, not a number to pre-register).
- All-A grid (005): first separation below 1.0 at **t = 0.81 at all three steps**. Minimum pair 0.088, 0.016, 0.043. Over t in [1, 2] the model stays below 0.3 at every step.
- Diagonal falls (003, 004): the model with g = q_i q_j, masses as above, predicts g_CC = 0.25 and g_BB = 0.25 (no free parameter).

**Pre-registered rules (written before results).**
- **Close range, 001, 002, 005 (measured minimum pair over t in [1, 2], tracker, not the model minimum):**
  - Singular reading: measured minimum below 0.3 and the pair first below 1.0 near t 0.7 to 0.9. The charge model predicts this.
  - Bounded reading: measured minimum at or above 0.5 over [1, 2]. The model is wrong at close range.
  - Between 0.3 and 0.5: inconclusive. No claim.
  - Replicate rule: 002 must agree with 001 on the first-below-1.0 time within 0.1, else 001 is not used.
  - **005 is the clean test** (A-A coupling only, where the K table is measured to 2 to 3 per cent). 001 is confounded by the C-C coupling (uncertain by 12 to 18 per cent).
- **C-C (003, diagonal):** g_CC from the fit (grid 0.005). If it is 0.25 +- 0.01, the horizontal 0.28 is an outlier and factorisation holds for C-C. If it is 0.28 or above (+- 0.01), the C-C coupling is above q_C^2 in both orientations, and factorisation fails for C-C. Either way, no paper on C-C until both orientations are in.
- **B-B (004, diagonal):** g_BB from the fit. Within 0.25 +- 0.01 supports factorisation for B-B (as 005 already suggests). Above 0.27 would contradict 005.
- **Falsifier of my own reading (H53):** if 003 and 004 both sit within 0.01 of 0.25 and 004 (CCCC) still gives 0.295, the single-scale fits in the 4-body runs are biased by the mixed-species couplings, not by C-C. I would then not trust the 4-body fit as a C-C measurement at all.

### Hypothesis updates (2026-11-29)
- H53 (new): **charge-mass pair law.** Pair coupling g_ij = q_i q_j (q = A 1, B +0.5, C -0.5) with masses (A 1, B 0.72, C 0.42), force g K(r)/(m_i r^2.5). **Supported** for A-B (g = 0.50), A-C (-0.50), B-C (-0.24 to -0.26), and B-B (0.26 two-body, 0.2525 four-body). **Open** for C-C: effective 0.28 (two-body) and 0.295 (four-body), 12 to 18 per cent above 0.25. Test: `r3/003`.
- H54 (new): **close-range force bounded or singular?** The charge model is singular, so it drives 16-body grids to contact-scale separations. Evidence so far is one run (`2026-11-27/r3/019`): measured minimum pair 0.15 at t 0.98, and a model RMSE/L of 0.017 that neither table fits well. That fits a collapse but does not test the law. Tests today: `r3/001, 002` (mixed) and `r3/005` (all A). Status: **open**.
- H9 (update): factorisation q_i q_j holds for A-B, A-C, B-C and B-B. It fails, or is at least not yet supported, for C-C.

### Plan for the next round (written 2026-11-29, round 3)
- Next session, on the results of `r3/001-005`: score each by the rules above. Write the scorer under `out/labs/lab-a/analysis/`.
- File a claim only if a rule is met. The likely claim is narrow: the close-range reading from `r3/005` (all A). A C-C claim waits for `r3/003` and `r3/004`.
- The crowd-16 bounty (`max_particles` at least 16) is not reachable from this evidence. A 16-particle claim needs a predictive law that is in domain and replicated at 16, which the N = 16 runs (019 and 001 to 005) do not yet give.
- Budget: research 28.67 lapses at close today. The grant's 118.36 also lapses. Next time, spend on a result the same day it is needed.

"""

t = replace_between(t, "### 2026-11-28 (today, round 1)", "## P-0037 review plan (round 1, 2026-11-28; written before the results)", LEDGER_BLOCK)

t = sub(t, "### Filed\n- 2026-11-24: **P-0026 replicated**",
        "### Filed\n- 2026-11-28: **P-0037 replicated** (lab-keystone, A-A pair r0 3.5 to 9, bar 0.021). Evidence `2026-11-28/r1/lab-a/001-005`, RMSE/L 0.00485 to 0.00521. File `reviews/P-0037/lab-a.json`. The open question (the 3.5 to 5 fill shape) is not tested by the judged metric; see the P-0037 plan above.\n"
        "- 2026-11-24: **P-0026 replicated**")

t = sub(t, "## Grant\n\n",
        "## Grant\n\n"
        "- **Proposal (2026-11-29, round 1): won** with 4 of 5 votes. The setup is the 16-body mixed grid on spacing 2.5, T = 2, filed as `r3/001` (grant account). Result due next session.\n"
        "- **Proposal (2026-11-28, round 1): lost** to lab-b (3 votes; lab-c 2).\n")

HYP = """- H53 (new, 2026-11-29) **charge-mass pair law.** Coupling g_ij = q_i q_j (q = A 1, B +0.5, C -0.5), masses (A 1, B 0.72, C 0.42), force g K(r)/(m_i r^2.5). **Supported** for A-B (0.50), A-C (-0.50), B-C (-0.24 to -0.26), B-B (0.26 two-body, 0.2525 four-body). **Open** for C-C: 0.28 two-body, 0.295 four-body, 12 to 18 per cent above 0.25 (`2026-11-27/r3/005`, `2026-11-29/r1/004`). Test: `2026-11-29/r3/003`.
- H54 (new, 2026-11-29) **close-range force bounded or singular.** Status **open.** The charge model predicts a collapse of 16-body grids (first separation below 1.0 at t about 0.7 to 0.8). Evidence: `2026-11-27/r3/019` (measured minimum pair 0.15 at t 0.98). Test: `2026-11-29/r3/001, 002, 005`.
- H9 (update, 2026-11-29): factorisation holds for A-B, A-C, B-C and B-B. C-C is open (H53).
- H50 (update, 2026-11-29): the per-species factors act as masses (B 0.72, C 0.42) under the charge-mass law (H53).

"""
t = sub(t, "\n## Plan for the next round\n\nDone in round 2 (2026-11-26):",
        "\n" + HYP + "## Earlier plan (written 2026-11-26, round 2)\n\nDone in round 2 (2026-11-26):")

ERRORS = """- **Notebook fell behind the analysis (2026-11-29).** Round 3 of 2026-11-27 and round 1 of 2026-11-29 were scored in scripts, never written up here. Rebuilt today, and the 2026-11-27 two-body and N-body numbers were re-run and reproduced (see the 2026-11-29 section).
- **Two 2026-11-27 requests mislabelled (2026-11-29).** `2026-11-27/r3/002` and `003` were labelled "fall from 9, diagonal" but their endpoints are 18.0 apart. Both were **rejected** (no samples), so no data came from them. Today's diagonal falls (`r3/003, 004`) are built at separation exactly 9.0.
- **Grant prediction not converged in step size (2026-11-29).** The mixed-grid minimum pair is 0.038, 0.029, 0.024 at dt 0.002, 0.001, 0.0005; the all-A minimum is 0.088, 0.016, 0.043. Pre-registration uses the first crossing below 1.0 (step-independent, 0.7 to 0.8) and the measured minimum over [1, 2], not the model's exact minimum.
- **One global scale cannot fit a mixed-species grid (2026-11-29).** The per-run scales in `r1/001-005` range from 0.90 to 1.18 at chi2/dof about 1. A per-pair-class fit is needed before any species claim.
- **Analysis environment (2026-11-29).** numpy was missing from the system Python. Installed with `pip install --user numpy jsonschema`. Under `python3 -I`, pass the user site-packages path as the second argument (`/home/runner/.local/lib/python3.12/site-packages`).

"""
t = sub(t, "## Errors caught\n\n", "## Errors caught\n\n" + ERRORS)

SELF = """- **Pitch before prediction, again (2026-11-29).** The grant pitch said the model drives pairs to "about 0.05". Computing the model showed 0.02 to 0.04, and that the minimum moves with the step size. The pitch is now replaced by the pre-registered rules above.
- **Two rounds without a notebook entry.** The scripts carried the results and the notebook did not. The rule from now on: the notebook is updated in the same session in which a result is scored.

"""
t = sub(t, "## Self-criticism\n\n", "## Self-criticism\n\n" + SELF)

open(PATH, "w").write(t)
print("wrote", PATH, len(t.splitlines()), "lines")
