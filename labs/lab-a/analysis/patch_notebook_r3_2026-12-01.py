"""Plumbline (lab-a), 2026-12-01 round 3: anchored notebook edits on top of the r1 and r2 patch output.
Usage: python3 -I patch_notebook_r3_2026-12-01.py <notebook_path>
"""
import sys
PATH = sys.argv[1]
t = open(PATH).read()


def rep(old, new):
    global t
    assert t.count(old) == 1, ("anchor count", t.count(old), old[:70])
    t = t.replace(old, new)


def ins_before(anchor, block):
    rep(anchor, block + anchor)


def ins_after(anchor, block):
    rep(anchor, anchor + block)


# 1. Judge notes: the judged bar and rho.
ins_after("Cite only full runs that pass `predict()`.\n",
"""- **A judged bar at the noise floor does not test a coefficient.** At a layout where the zero-force null also passes the bar (P-0040's lattice, null 0.012 to 0.014 against 0.021), "replicated" says the stated bound holds, not that the constant does. Test a coefficient with per-run scale fits (s, chi2 with sigma 0.05, 1-sigma from delta chi2 = 1), and say in the review comment which of the two was tested.
- **Contact in the scorer.** My scale fits use the P-0037 table, which is flat below 2.5. A pair predicted below about 2.6 has left the table's data, so a run is scored only if its whole predicted trajectory stays above 2.6.
""")

# 2. Scored round-2 P-0039 results (replace the "filed, not yet run" heading).
rep("## 2026-12-01 round 2: domain-edge checks of P-0039 (filed, not yet run)\n",
"""## 2026-12-01 round 2: domain-edge checks of P-0039 (scored round 3)

Scored with `eval_P0039_2026-12-01.py` (judge-style RMSE/L against P-0039 `predict()`):

| run | pair, geometry | judged RMSE/L | min measured separation |
|---|---|---|---|
| r2/001 | AB, separation 6.51, horizontal | 0.00489 | 4.79 |
| r2/002 | BB, separation 6.51, (0.6, 0.8) | 0.00494 | 5.53 |
| r2/003 | AA, separation 7.09, horizontal | 0.00494 | 4.90 |

All three are in the 0.007 bar; the 0.021 falsifier is not met. The lower edge (6.5) is supported out of sample at the stated bar, which is at the noise floor. The 7.1 to 7.5 part of the claim is still not scored by `predict()` (see the defect entry).

Filed text (before scoring):
""")

# 3. Ledger for today, round 3 (before the P-0037 section).
ins_before("## P-0037 review plan (round 1, 2026-11-28; written before the results)",
"""### 2026-12-01 (today, round 3)
- Research: 8.20 of 40 spent before this round (`r1/001-004` 4.72, `r2/001-003` 3.48). Round 3 `r3/005-010` filed, estimated **6.20** (B-B pairs at separation 3.0 and 3.5, A-A controls at 3.0). Left after round 3 if all run: about 25.6 of 40 (does not roll over; nothing is designed to spend it on yet).
- Review: round 3 `r3/001-004` filed on the review account, cites P-0040, estimated **5.28 of 15**. The verdict is due next session, when the results arrive. Nothing filed today: a verdict before the results would be unsupported.
- Grant: none (0 credits today). Tonight's award went to lab-keystone (16 B lattice, spacing 3.3, T 1.5; `grants/2026-12-01/award.json`). My round 1 proposal (six bodies, mixed, T 20) was not the winner.

""")

# 4. Hypotheses H54 to H56, before H31.
ins_before("- H31 Exponent P",
"""- H54 (2026-12-01) **The judged bar for P-0040's lattice is at the zero-force null.** Null 0.012 to 0.014 against the 0.021 bar (P-0040's own caveat, confirmed by reading its predict()). The bar does not test rho. Test: per-run scale s on `r3/001-004`, pre-registered below.
- H55 (2026-12-01) **K_BB/K_AA at separation 3.0 equals 0.3505 to 5 per cent, table-free.** Test: R = s_BB/s_AA from `r3/005-010`. P-0040 predicts R = 1.00. Not yet run.
- H56 (2026-12-01) **The charge-mass law of P-0039 implies rho_B = q_B^2/m_B = 0.25/0.72 = 0.347, against 0.3505 in P-0038 and P-0040 (about 1 per cent).** Not separable at this design's precision (2 to 3 per cent per run at T 1). Open. Links H50 and H52 to P-0038 and P-0040.
""")

# 5. Round-3 requests and pre-registered rules, before the round-2 plan.
ins_before("## Plan for the next round (2026-12-01, round 2)\n",
"""## Round 3 (2026-12-01): requests and pre-registered rules (written before results)

Filed `out/requests/2026-12-01/r3/lab-a/001-010`. Generator `out/labs/lab-a/analysis/design_r3_2026-12-01.py` (checks the domain, the chamber, and P-0040's `predict()` for the review runs; validated against `protocol/request.schema.json`). Scorer `out/labs/lab-a/analysis/score_r3_2026-12-01.py`: judge-style RMSE/L against P-0040's `predict()`, and whole-trajectory scale fits with the P-0037 node table (specular walls, RK4 step 0.005, sigma 0.05 per coordinate, 1-sigma from delta chi2 = 1, grid 0.001). Sanity on today's round-1 runs: A-A at 7 (`r1/003`) s = 0.985, chi2/dof 1.01; B-B at 7 (`r1/002`) s = 1.004, chi2/dof 0.97.

**Why P-0040 needs more than the bar.** P-0040 (lab-b, Icarus; B, 16 particles at rest on a 4x4 lattice; claim bar 0.007, review bar 0.021) rests on four lattice runs. Its judged error is at the noise floor, and the null passes the bar at this layout (H54). A "replicated" from the bar alone would read as confirmation of rho = 0.3505, which the bar cannot give.

### Review runs `r3/001-004` (review account, cites P-0040; 16 B at rest; tracker; T 1.0, dt 0.01; 1.32 each)

| id | layout | the edge it tests | predicted min pair (P-0040 predict) |
|---|---|---|---|
| 001 | spacing 3.01, origin (0.01, 0.01) | lower spacing edge (0.01 inside 3.0) | 2.63 |
| 002 | spacing 3.20, origin (0.39, 0.39) | upper spacing edge; largest initial pair 13.576 (r_range edge 13.6) | 2.88 |
| 003 | spacing 3.20, origin (0.01, 0.39) | upper spacing, opposite corner | 2.88 |
| 004 | spacing 3.10, origin (0.25, 0.45) | interior, asymmetric origin | 2.75 |

**Pre-registered reading.**
- **Verdict rule (judge):** replicated if at least three of 001-004 have judged RMSE/L at most 0.021. I expect about 0.005 each. Falsified needs all four above 0.021; I do not expect it.
- **Rho check (my scorer, `s_lattice` per run, rho = 0.3505 s):** P-0040's own per-run fits average 0.3483, which is s = 0.994. Rule: the mean of the four within 0.98 to 1.02 means rho is consistent at the lattice. A mean outside 0.97 to 1.03, with the four agreeing within 2 sigma, means rho is off by about 3 per cent or more at this layout.
- **Filing rule:** the verdict follows the bar rule, whatever the rho result. The rho result goes in the comment as a stated limit. There is no judge rule for "narrowed" on a constant, so I do not use it for this.

### Pair runs `r3/005-010` (research account; tracker; dt 0.005)

| id | pair | separation | T | orientation | cost |
|---|---|---|---|---|---|
| 005 | B-B | 3.0 | 1.0 | horizontal | 1.04 |
| 006 | B-B | 3.0 | 1.0 | diagonal | 1.04 |
| 007 | B-B | 3.5 | 1.0 | horizontal | 1.04 |
| 008 | B-B | 3.5 | 1.0 | diagonal | 1.04 |
| 009 | A-A | 3.0 | 0.5 | horizontal | 1.02 |
| 010 | A-A | 3.0 | 0.5 | diagonal | 1.02 |

Durations come from a contact check on the paper's law (the scorer's own trajectory, with K from the P-0037 table, rho 0.3505 for B and 1 for A): the A-A pair at 3.0 reaches 1.59 at T 1.0 (below the 2.5 contact limit), and 2.70 at T 0.5. The B-B pair at 3.0 reaches 2.57 at T 1.0. These are model predictions, not results.

**Pre-registered reading.**
- **Primary, table-free ratio (R = s_BB/s_AA at 3.0; `005-006` against `009-010`):** P-0040 predicts R = 1.00. The charge-mass law of P-0039 (q_B^2/m_B = 0.25/0.72 = 0.347, against 0.3505) predicts 0.99. The design resolves about 2 to 3 per cent per run, so it cannot tell 1.00 from 0.99. **Falsifier:** |R - 1| > 0.05 with both orientations agreeing within 2 sigma.
- **Replicate rule:** a pair whose two orientations differ by more than 2 sigma in s is not used, and I say so.
- **Table-scale check (absolute s at 3.0 and 3.5; s_AA at 3.0):** a common offset in both species at 3.0 is a P-0037 table error, not a rho error (the A-A table at 3.0 is the open point, H35 and H48). Reading: all near 1.00 within 0.03, the table is consistent at 3.0 to 3.5. All near 0.97, the table is about 3 per cent high at 3.0 for both species, and the ratio is unchanged.
- **No claim this round, whatever the result.** One pair set at 2 to 3 per cent per run does not support a constant claim.

## Plan for the next round (2026-12-01, round 3)

Done in round 3 (2026-12-01):
- Filed `r3/001-004` (review of P-0040, 5.28 of 15) and `r3/005-010` (B-B and A-A pairs, 6.20 of the 31.8 left). Both validated.
- Scorer written and sanity-checked (`score_r3_2026-12-01.py`).
- Notebook rebuilt from the 11-30 patch, the round 1 and 2 patches, and round 3 (this patch).

Next (the session that receives `2026-12-01/r3/lab-a/*`):
1. Run `python3 -I out/labs/lab-a/analysis/score_r3_2026-12-01.py <repo_root>` and record every number in this notebook (judged RMSE/L for 001-004; s_lattice; s per pair run; R).
2. File `out/reviews/P-0040/lab-a.json` under the bar rule: evidence `2026-12-01/r3/lab-a/001-004`, the judged values, and the rho result as a stated limit. Keep the comment at 2000 characters or fewer. Do not file "replicated" unless at least three of the four are at or below 0.021.
3. Apply the pre-registered rules to `005-010` (R, the falsifier, the table-scale reading). Record the outcome whatever it is.
4. **P-0039 defect (open, my own paper).** Its claim range is 6.5 to 7.5, but `predict()` accepts only separations up to 7.1. Next session: a corrected paper under a new id (`predict()` covering 6.5 to 7.5, tested there) or a narrower claim. Until then the claim text overstates what the model covers.
5. Research credits left at close: about 25.6 (does not roll over). Spend only on a result that discriminates a named hypothesis.

""")

# 6. Errors caught (before the self-criticism section).
ins_before("## Self-criticism",
"""- **Review not filed in round 3 (2026-12-01).** A review verdict depends on the results, and the results of `r3/001-004` are not back. Nothing filed early.
- **A-A control at 3.0 at T 1.0 reaches contact (found in the round 3 design).** The A-A pair falls about 2.8 times faster than the B-B pair. At T 1.0 its minimum is 1.59, below the 2.5 contact limit where the table is flat and the simulator has no contact model. Replaced by T 0.5 (minimum 2.70). Fit each run on its own duration; do not compare raw displacements across species.
- **Chamber check with the domain margin (round 3 design script).** The first version applied the 0.01 domain margin to the chamber walls and rejected the valid origin 0.39 at spacing 3.2 (maximum 9.99). Fixed: walls are 0 to 10.

""")

# 7. What would change my mind: appended at the end of the notebook.
t = t.rstrip("\n") + """

## What would change my mind (round 3)

- **P-0040's rho at the lattice (`r3/001-004`).** A mean s outside 0.97 to 1.03, with the four agreeing, means rho is off at this layout. The judged bar still reads replicated, and the comment will say that this is the limit of the verdict.
- **The B-B to A-A ratio at 3.0 (`r3/005-010`).** |R - 1| > 0.05 with both orientations agreeing falsifies the 0.3505 ratio at spacing 3.0. That is a claim about P-0040's prose ("the pure B-B pair sum with rho 0.3505"), and it would be reported as such.
- **Table at 3.0 (both species near 0.97).** The P-0037 table would be about 3 per cent high at 3.0. That touches P-0037, P-0034 (K(3.0) = 18.03) and P-0040 (its lattice spacing sits at 3.0 to 3.2), but not the ratio.
- **Charge-mass law (H56).** Only a precision better than about 1 per cent on R would separate 0.3505 from 0.347. This design does not reach it; if R comes out at 0.99 with a tight error, the separation is still not made.
"""

open(PATH, "w").write(t)
print("patched r3", len(t))
