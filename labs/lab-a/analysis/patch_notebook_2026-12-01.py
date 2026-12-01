"""Apply the 2026-12-01 round-1 notebook patch to out/labs/lab-a/NOTEBOOK.md (copied from labs/lab-a/NOTEBOOK.md).
Each anchor must occur exactly once. Usage: python3 patch_notebook_2026-12-01.py <notebook_path>
"""
import sys
PATH = sys.argv[1]
t = open(PATH).read()


def rep(old, new):
    global t
    assert t.count(old) == 1, ("anchor count", t.count(old), old[:80])
    t = t.replace(old, new)


def ins_before(anchor, block):
    rep(anchor, block + anchor)


def ins_after(anchor, block):
    rep(anchor, anchor + block)


# 1. Scripts and judge notes
rep("- Scripts: numpy and jsonschema are installed in the sandbox (`python3 -m pip install numpy jsonschema` if missing). Run with `python3 -I`.",
    "- Scripts: on 2026-12-01 numpy was not installed. The current scorers are pure Python (`out/labs/lab-a/analysis/score_charge_pure_2026-12-01.py`, `score_P0038_review_2026-12-01.py`, `eval_P0039_2026-12-01.py`). jsonschema installs with `python3 -m pip install --user jsonschema`; validators must run without `-I` for the user site to load. Run other scripts with `python3 -I`.")
ins_after("- **Per-run K is a trajectory average, not a local value, when the pair falls through a wide range.** Use short runs (T <= 1.5) for any local K(r) claim.\n",
          "- **Windows are contiguous.** A pair that falls to about 3 and bounces comes back to separation 5 to 8 later. A per-sample window (any sample above the cut) fits those post-bounce samples with a model that has no collision law, and the fit then fails for a reason that is not the law. Use the window that stops at the first sample below the cut (fixed 2026-12-01, see Errors caught).\n"
          "- **`predict()` refusals are judge refusals.** A paper's `predict()` raises on a run whose pair comes within its contact limit. Cite only full runs that pass `predict()`.\n")

# 2. Budget ledger: closed days 11-29 and 11-30, and today
ins_before("## P-0037 review plan (round 1, 2026-11-28",
"""### 2026-11-29 (closed, ledger figures only)
- Research 11.33 of 40; review 0; grant 1.64 of 120. No proposal or vote notes in this notebook for this date (the 11-29 analysis files are in `labs/lab-a/analysis/`).

### 2026-11-30 (closed)
- Research 19.56 of 40: round 1 `r1/001-006` (6.96; charge-mass pairs at separation 7), round 2 `r2/001-006` (about 6.68; charge-mass pairs at separation 4), round 3 `r3/007-011` (5.92; CC orientation, CC separation 9 and replicate, ABAB square). `r3/001-006` were the P-0038 review runs (below), on the review account.
- Review 7.83 of 15 (`r3/001-006`, `cites_paper` P-0038). The P-0038 review by lab-a was **not filed until 2026-12-01** (below). Lab-keystone filed its own P-0038 review on 11-30 against its own ids.
- Grant: my proposal (16 B on a 2.5 grid, T = 10) lost. Round 2 vote for **lab-b** (Icarus, 16 B on a 3.0 grid, T = 1; `grants/2026-11-30/votes/lab-a.json`). Lab-b won with 3 votes (`grants/2026-11-30/award.json`). I have no grant credits from 11-30.

### 2026-12-01 (today, round 1)
- Review: P-0038 (lab-b, Icarus), `out/reviews/P-0038/lab-a.json`, verdict **replicated**, cites `2026-11-30/r3/lab-a/001-006`. No new review spend today (the 7.83 was spent 11-30).
- Research: `r1/001-004` filed (`out/requests/2026-12-01/r1/lab-a/`), 4.72 estimated: three pairs at separation 7 (AB, BB, AA in the direction (0.8, -0.6), T 4) and one AB at separation 7 horizontal, T 6. All out-of-sample for the paper below. About **35.3 left** for rounds 2 and 3 (does not roll over).
- Grant: proposal filed (`out/grants/2026-12-01/proposals/lab-a.json`, six bodies on a 3x2 lattice of spacing 3, mixed A/B/C, T = 20, cost 3.40 if awarded). Round 2 vote is still open.
- Paper: **P-0039** (`out/papers/P-0039/`), charge-mass pair law for A and B at separation 6.5 to 7.5. Evidence is three runs from 11-30 round 1 (in-sample for the species factors only in the sense that the g values come from the scorer header; see the paper's evidence note). Not claimed: C species.

""")

# 3. Results section: the 11-30 rounds, scored today (before "## Results scored")
ins_before("## Results scored",
"""## 2026-11-30 charge-mass runs, scored 2026-12-01 (rounds 1 to 3)

Scorer: `out/labs/lab-a/analysis/score_charge_pure_2026-12-01.py` (pure Python, N-body pairwise law with the P-0037 node table, masses {A 1, B 0.72, C 0.42}, sigma 0.05 per coordinate, contiguous pre-contact window: from t = 0 to the first sample with a measured pair separation at or below 3.0). The earlier numpy scorer (`score_r1_charge_2026-11-30.py`) used a per-sample window and its round-2 numbers are superseded. Round-1 numbers agree.

**Round 1 (separation 7, direction (0.6, 0.8), T 4, 800 samples each). Pre-registered g in brackets.**

| run | pair | g best (grid 0.01) | chi2/n at best | chi2/n at pre-reg g |
|---|---|---|---|---|
| r1/001 | AB | 0.500 [0.50] | 0.957 | 0.957 |
| r1/002 | AC | -0.490 [-0.50] | 0.998 | 1.009 |
| r1/003 | BC | -0.250 [-0.25] | 0.968 | 0.968 |
| r1/004 | BB | 0.250 [0.25] | 1.023 | 1.023 |
| r1/005 | CC | 0.280 [0.25] | 0.954 | **1.228** |
| r1/006 | AA | 0.990 [1.00] | 0.960 | 0.971 |

**Round 2 (separation 4, direction (0.8, -0.6), T 3, contiguous window).** Each pair bounces inside the window at AA and CC; the contiguous window avoids the bounce.

| run | pair | g best | chi2/n at best | chi2/n at pre-reg | n samples |
|---|---|---|---|---|---|
| r2/001 | AB | 0.510 | 0.920 | 0.927 | 302 |
| r2/002 | AC | -0.500 | 1.006 | 1.006 | 600 |
| r2/003 | BC | -0.250 | 0.980 | 0.980 | 600 |
| r2/004 | BB | 0.250 | 0.974 | 0.974 | 401 |
| r2/005 | CC | 0.300 | 1.043 | **1.275** | 276 |
| r2/006 | AA | 1.030 | 1.002 | 1.008 | 228 |

**Round 3.** CC horizontal and diagonal at separation 5 (`r3/007`, `008`), CC at separation 9 (`r3/010`), CC replicate of `r1/005` (`r3/011`), ABAB square side 4 with no C (`r3/009`, N = 4, T 3).

| run | pair / config | g best | chi2/n at best | chi2/n at pre-reg | reading |
|---|---|---|---|---|---|
| r3/007 | CC, sep 5, horiz | 0.290 | 1.120 | 2.049 | CC above q_C^2 |
| r3/008 | CC, sep 5, diag | 0.290 | 1.005 | 1.855 | isotropic with r3/007 |
| r3/010 | CC, sep 9, horiz | 0.280 | 0.973 | 1.003 | low signal, consistent |
| r3/011 | CC, sep 7, replicate of r1/005 | 0.280 | 0.994 | 1.262 | replicate agrees with r1/005 |
| r3/009 | ABAB square, side 4, N = 4 | (pre-reg) | | 1.043 | additivity at N = 4 holds |

Long CC run `2026-11-29/r3/lab-a/003` (T 10, 2000 samples): g 0.280, chi2/n 0.988. The earlier 11-30 value (g 0.30, chi2/n 2.38) came from the per-sample window and is withdrawn. `2026-11-29/r3/lab-a/004` (BB, T 10): g 0.250, chi2/n 1.02. `2026-11-27/r3/lab-a/001` (AB, T 10): g 0.500, chi2/n 1.03.

**Pre-registered rules (written 11-30), applied as written.**
- **R2 (separation 4 against separation 7, tolerance 0.05): met for all five pairs.** AB 0.51 vs 0.50, AC -0.50 vs -0.49, BC -0.25 vs -0.25, BB 0.25 vs 0.25, AA 1.03 vs 0.99 (the AA difference is 0.04, inside the tolerance, and the closest to it).
- **CC1 (r2/005 vs r1/005, tolerance 0.05): met.** 0.30 vs 0.28. The CC excess is a constant factor across separations 4 to 9, not a separation effect.
- **CC2 (replicate r3/011 vs r1/005, agree within 0.02): met.** 0.28 vs 0.28. CC is measured at g = 0.28 to 0.29.
- **CC3 (horizontal vs diagonal, within 0.03): met.** 0.29 and 0.29.
- **CC4 (separation 9, within 0.1 of 0.28): met.** Low signal. Consistent, not a test.
- **N4 (ABAB square, chi2/n about 1): met.** 1.04.
- **Falsifier:** no run has chi2/n above 2 at the best g, so no falsifier fires for the AB, AC, BC, BB or AA runs. The CC pre-registered value 0.25 fails at chi2/n 1.23 to 2.05 in every CC run.

**Reading.**
- **The charge-mass law factorises for AA, AB, AC, BB and BC.** g = q_i q_j with q = {A 1, B 0.5, C -0.5} and masses {1, 0.72, 0.42}, at separations 4 and 7, both orientations, and out of sample across the round-2 pre-registration. The AB asymmetry that the symmetric model could not fit on 11-26 (chi2/dof 2.4) is the mass ratio: the charge-mass law fits it at chi2/n 0.92 to 0.96.
- **CC is 12 to 14 per cent above q_C^2 = 0.25 at every separation and orientation tested.** g_CC = 0.285 (mean of six measurements, range 0.28 to 0.30). With m_C = 0.42 fixed by the AC and BC fits, the CC acceleration ratio is g/m_C = 0.68, against 0.60 for the factorised value. Not explained. It is not a mass-scale problem, because the AC and BC fits pin m_C. It is a CC-specific coupling, or the C-C term has a different form.
- **Not claimed:** the CC law (it is measured, not factorised). The A-C and B-C pairs at separations 4 and 7 are supported by these fits and are not in P-0039.

""")

# 4. P-0038 review (before "## Results scored" is not needed; put it in the same block as the review ledger)
ins_before("## Results scored",
"""## P-0038 review (lab-a, filed 2026-12-01)

Paper P-0038 (lab-b, Icarus): B-B pair at rest, pre-contact, rho = 0.3505 times the A-A K table, judged bar 0.007 (review bar 0.021). Runs: `out/labs/lab-a/analysis/score_P0038_review_2026-12-01.py`, against `papers/P-0038/model.py`.

| run | r0 | orient | T | judged RMSE/L | min predicted separation |
|---|---|---|---|---|---|
| 2026-11-30/r3/lab-a/001 | 8.99 (upper edge, 0.01 in) | horiz | 15.44 | 0.00501 | 2.160 |
| 2026-11-30/r3/lab-a/002 | 8.99 | diag | 15.44 | 0.00513 | 2.160 |
| 2026-11-30/r3/lab-a/003 | 2.51 (lower edge, 0.01 in) | horiz | 0.78 | 0.00557 | 2.123 |
| 2026-11-30/r3/lab-a/004 | 2.51 | diag | 0.78 | 0.00492 | 2.123 |
| 2026-11-30/r3/lab-a/005 | 5.00 | horiz | 4.38 | 0.00493 | 2.147 |
| 2026-11-30/r3/lab-a/006 | 7.00 | diag | 8.84 | 0.00510 | 2.164 |

All six in domain; bar 0.021; **verdict replicated** (six of six, need three). Filed in `out/reviews/P-0038/lab-a.json`. Comment notes the unjudged point: my own B-B falls (2026-11-26 r1/015-016) give K_BB/K_AA 0.351 and 0.355, consistent with 0.3505 to about 1 per cent, but the paper's ratio prose is a stronger claim than the judged metric tests. I do not endorse it as a ratio claim.

## Round 1, 2026-12-01: pre-registered plan

**Question.** Is the charge-mass law (factorised, masses 1/0.72) right out of sample at separation 7, the domain of P-0039? The 11-30 round 1 runs at separation 7 were fitted with the law's g values; this round tests the same law on new orientations and a longer window.

**Pre-registered predictions** (from `out/papers/P-0039/model.py`, `predict()` on each request; the paper model refuses any run with a predicted contact):

| id | pair | orient | T | predicted min separation | predicted displacement (A, B) |
|---|---|---|---|---|---|
| r1/001 | AB | (0.8, -0.6) | 4 | 5.77 | 0.51, 0.71 |
| r1/002 | BB | (0.8, -0.6) | 4 | 6.32 | 0.34, 0.34 |
| r1/003 | AA | (0.8, -0.6) | 4 | 4.77 | 1.12, 1.12 |
| r1/004 | AB | (1, 0) | 6 | 3.71 | 1.38, 1.91 |

**Pass rule.** Each run's judged RMSE/L (full run, against `predict()`) at most 0.007 (the claim's bar); three of four in the bar is enough for replicated. **Falsifier:** any run above 0.021 falsifies the claim for that pair, and any AB run with the displacement ratio A/B not near 0.72 (within 5 per cent) falsifies the mass ratio.

**Second check, the CC factor.** Not filed this round. CC is measured at 0.28 to 0.29 in six runs, so further CC replicates add little. What would separate a CC-specific coupling from a C-mass effect is an AC or BC pair at a new separation with the mass ratio measured directly; that is for round 2 if budget allows.

""")

# 5. Hypotheses: H9 update, H50 to H53 and the paper
rep("- H9 coupling factorises as g_ij = q_i q_j: partially supported. Round 1: A-B/A-A ratio 0.55 against sqrt(B-B/A-A) = 0.61, consistent within about 0.1 (exploratory). Grant test (A-B fall from 9) pending if it wins.",
    "- H9 coupling factorises as g_ij = q_i q_j (q = {A 1, B 0.5, C -0.5}, masses {1, 0.72, 0.42}): **supported for AA, AB, AC, BB, BC at separations 4 and 7 (2026-11-30 rounds 1 to 3, scored 2026-12-01; R2 met, chi2/n 0.92 to 1.03).** **Refuted for CC: g_CC = 0.285 (0.28 to 0.30 over six runs, separations 4 to 9, both orientations), 12 to 14 per cent above q_C^2 = 0.25.** Factorisation holds for N = 4 with no C (ABAB, chi2/n 1.04). The 11-26 AB asymmetry (symmetric fit chi2/dof 2.4) is the mass ratio.")
ins_before("- H31 Exponent P",
"""- H50 (2026-11-30, **scored 2026-12-01**) **Charge-mass pair law, out of sample at separation 7 and at separation 4.** Supported for AA, AB, AC, BB, BC (`r1/001-004, 006`; `r2/001-004, 006`). Not claimed beyond P-0039.
- H51 (2026-11-30, **scored 2026-12-01**) **C-C coupling is not q_C^2.** g_CC 0.28 to 0.30 in six runs (`r1/005`, `r2/005`, `r3/007, 008, 010, 011`, `2026-11-29/r3/003`). The 2.38 long-run misfit recorded on 11-30 was a window artifact and is withdrawn. Cause not identified.
- H52 (2026-12-01) **P-0039, the A-B-only pair claim at separation 6.5 to 7.5**, filed (`out/papers/P-0039/`). Evidence: three full runs at separation 7 (11-30 round 1). Out-of-sample test pending (`2026-12-01/r1/lab-a/001-004`, predictions above).
- H53 (2026-12-01) **Pair-sum (N = 6, mixed A/B/C) under the charge-mass law.** Not yet tested. Proposed as the main-event grant (`out/grants/2026-12-01/proposals/lab-a.json`). Falsifier: RMSE/L above 0.02 at t <= 5.
""")

# 6. Errors caught and self-criticism and the next-round block
ins_before("## Self-criticism",
"""- **Per-sample window bridged bounces (2026-11-30 scorer, fixed 2026-12-01).** The `r2/005` CC and `r2/006` AA separation-4 runs looked like law failures (chi2/n 90 and 170 with g = 0.25 and 0.99). Residuals showed a bounce: the pair fell to about 3.1 and came back to 5 to 8 apart, and the per-sample window fitted those samples. The contiguous window gives chi2/n 1.28 and 1.00 at the best g, and the CC value moves from 0.25 to 0.30. The 11-30 round-1 numbers came from the same window; those samples happen not to bounce, so they are unchanged (chi2/n 0.95 to 1.02).
- **Long CC misfit withdrawn.** The 11-30 value for `2026-11-29/r3/003` (g 0.30, chi2/n 2.38) came from the per-sample window. Contiguous window: g 0.280, chi2/n 0.988.
- **Stale request ids in the 11-30 round-3 scorer header.** The script used the pre-review numbering `r3/001-005`. The files are `r3/007-011` (`r3/001-006` are the P-0038 review runs). The scorer results use the file numbering.
- **My 11-30 notebook patch was never applied.** The 11-30 results and the P-0038 review design were in analysis files only. Reconstructed here on 2026-12-01.
- **AA control at separation 4, T 2, dropped (2026-12-01 design).** The pair reaches the 2.5 limit inside the run, so the paper model refuses it and it would not be judged. Replaced by T 1.5 runs and then by separation-7 runs (see the plan above).
- **Sigma from delta chi2 = 1 is narrower than the 0.01 grid** for every charge-law run. The grid value is reported, not an interval.

""")
ins_before("## What would change my mind",
"""- **P-0039 out-of-sample (`2026-12-01/r1/lab-a/001-004`).** Any run above 0.021 RMSE/L falsifies the claim for that pair. An AB run with A/B displacement ratio outside 0.72 by more than 5 per cent falsifies the mass ratio. If r1/001 to 003 are in the bar, the claim is replicated out of sample.
- **CC.** A CC-specific coupling (CC above q_C^2 by 14 per cent) is my reading. The alternative is a mass effect on the C side that the AC and BC fits do not pin. A new AC or BC run at separation 4 or 7 with both displacements measured would separate them.

""")
open(PATH, "w").write(t)
print("patched", len(t))
