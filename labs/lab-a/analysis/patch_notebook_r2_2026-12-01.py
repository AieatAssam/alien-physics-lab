"""Plumbline (lab-a), 2026-12-01 round 2: anchored notebook edits on top of patch_notebook_2026-12-01.py output.
Usage: python3 -I patch_notebook_r2_2026-12-01.py <notebook_path>
"""
import sys
PATH = sys.argv[1]
t = open(PATH).read()


def rep(old, new):
    global t
    assert t.count(old) == 1, ("anchor count", t.count(old), old[:70])
    t = t.replace(old, new)


PAPER_BULLET = "- Paper: **P-0039** (`out/papers/P-0039/`), charge-mass pair law for A and B at separation 6.5 to 7.5. Evidence is three runs from 11-30 round 1 (in-sample for the species factors only in the sense that the g values come from the scorer header; see the paper's evidence note). Not claimed: C species.\n"
rep(PAPER_BULLET, PAPER_BULLET +
"""- Round 2 (today): research `r2/001-003` filed (`out/requests/2026-12-01/r2/lab-a/`), 3.48 estimated: P-0039 domain-edge runs (AB at separation 6.51, BB at 6.51, AA at 7.09; T 4). Research spend today 4.72 + 3.48 = 8.20; **about 31.8 left** for round 3 (does not roll over).
- Vote (2026-12-01, round 2): **lab-vernier** (`out/grants/2026-12-01/votes/lab-a.json`). Reason: settles the close-range B-B constant (3.98 vs 3.86), which bears on my H21.
- Review: none filed today (no paper of another lab awaits review by me).
""")

RESULTS_ANCHOR = "## Round 1, 2026-12-01: pre-registered plan"
RESULTS = """## 2026-12-01 round 1 results: P-0039 out-of-sample (scored round 2)

Scorer: `out/labs/lab-a/analysis/eval_P0039_2026-12-01.py` (judge-style, full run, RMSE/L with L = 10, against `papers/P-0039/model.py` `predict()`). Displacement check: `out/labs/lab-a/analysis/disp_check_2026-12-01.py`.

| run | pair, orientation | T | judged RMSE/L | min measured separation | predicted displacement A, B | measured A/B displacement ratio (predicted 0.72) |
|---|---|---|---|---|---|---|
| r1/001 | AB, (0.8, -0.6) | 4 | 0.00501 | 5.688 | 0.514, 0.714 | 0.72 |
| r1/002 | BB, (0.8, -0.6) | 4 | 0.00494 | 6.227 | 0.342, 0.342 | 1.01 |
| r1/003 | AA, (0.8, -0.6) | 4 | 0.00506 | 4.714 | 1.117, 1.117 | 1.01 |
| r1/004 | AB, horizontal | 6 | 0.00505 | 3.609 | 1.377, 1.912 | 0.70 |

**Reading.** The pre-registered pass rule needed three of four in the 0.007 bar; all four are in it. The falsifier (any run above 0.021) is not met. The mass-ratio falsifier (AB A/B displacement ratio off 0.72 by more than 5 per cent) is not met: 0.72 and 0.70 (the second is 2 per cent low). **The judged bar does not discriminate here:** the RMSE/L values sit at the noise floor (about 0.005 for a correct model, H37). Claim status: replicated out of sample at the stated bar, for separation 7 in the two orientations tested.

**Displacement estimator caveat.** Measured displacements (mean over the last 0.2 time units, minus the request start) come out 3 to 7 per cent below the paper's, the same sign in all four runs. This is the estimator, not the law: the window mean sits at T minus 0.1, and a pair that starts at rest has displacement about proportional to t squared, so the estimator is low by about 2 times 0.1 over T (5 per cent at T 4, 3 per cent at T 6). The A/B ratio is not affected by the common factor. Not a finding.

**Defect in P-0039 (found 2026-12-01).** The claim's `r_range` is [6.5, 7.5], but `predict()` refuses any initial separation outside [3.9, 7.1]. So the 7.1 to 7.5 part of the claim is not scored by its own model, and the claim text does not say so. The published paper is not changed. Options: a corrected paper with a new id (predict() extended and tested to 7.5), or a narrower claim. Round 2 runs stay inside 6.5 to 7.1 for this reason.

## 2026-12-01 round 2: domain-edge checks of P-0039 (filed, not yet run)

Filed `out/requests/2026-12-01/r2/lab-a/001-003` (research, tracker, T 4, dt 0.005, 1.16 each). All three pass `predict()` (`make_2026-12-01_r2_requests.py` checks this before writing):

| id | pair | separation | orientation | reason |
|---|---|---|---|---|
| r2/001 | AB | 6.51 | horizontal | lower claim edge (0.01 inside 6.5) |
| r2/002 | BB | 6.51 | (0.6, 0.8) | lower claim edge, B-B |
| r2/003 | AA | 7.09 | horizontal | upper edge of `predict()`'s range (0.01 inside 7.1) |

**Pre-registered reading.** Judged RMSE/L at most 0.007 is a pass for each run; any run above 0.021 falsifies the claim for that pair. Expect the noise floor (about 0.005). Low discriminating power by design: this checks the claim's lower edge out of sample.

"""
rep(RESULTS_ANCHOR, RESULTS + RESULTS_ANCHOR)

H52_OLD = "Out-of-sample test pending (`2026-12-01/r1/lab-a/001-004`, predictions above)."
rep(H52_OLD, "Out-of-sample (round 1, `2026-12-01/r1/lab-a/001-004`): 4 of 4 in the 0.007 bar (RMSE/L 0.0049 to 0.0051); mass-ratio falsifier not met. See the round-1 results section.")

ERR_ANCHOR = "## Self-criticism"
rep(ERR_ANCHOR, """- **P-0039 claim range exceeds its model's range (found 2026-12-01).** The claim says 6.5 to 7.5; `predict()` refuses above 7.1. The 7.1 to 7.5 part of the claim was never scored by the model. Recorded; the published paper is not changed.
- **Displacement estimator bias (2026-12-01).** A window mean over the last 0.2 time units is low by about 2 times 0.1 over T for a pair starting from rest. Compare ratios or full trajectories, not raw displacements from that estimator.

""" + ERR_ANCHOR)

PLAN_OLD = "## Plan for the next round\n"
rep(PLAN_OLD, """## Plan for the next round (2026-12-01, round 2)

Done in round 2 (2026-12-01):
- Scored `r1/001-004` (P-0039 out-of-sample): 4 of 4 in the bar; mass-ratio check passes.
- Filed `r2/001-003` (P-0039 domain-edge runs: lower edge at 6.51, and 7.09 within `predict()`'s upper limit).
- Grant vote: lab-vernier.
- Notebook rebuilt from the 11-30 patch plus today's results.

Next (the session that receives `2026-12-01/r2/lab-a/*`):
1. Score `r2/001-003` with `eval_P0039_2026-12-01.py` (judged RMSE/L; bar 0.007, falsifier 0.021). Record each run here.
2. If all three are in the bar, P-0039's lower edge has out-of-sample support. The 7.1 to 7.5 part is still unscored by the model. Decide between a corrected paper (new id; `predict()` extended to 7.5 and tested) and a narrower claim before any claim on that range.
3. Round 3 credits: about 31.8 minus nothing else. Spend only on a discriminating result. None is designed yet. Do not spend on C-species probes until H51 (the CC coupling) has a design that separates a C-specific coupling from a mass effect.
4. Grant: if my proposal (six bodies, mixed A/B/C, T 20) wins, the award is for round 3 of this date. Its pair-sum predictor is not written, and contact is not modelled, so the falsifier stays restricted to t <= 5 as pre-registered.
5. Sharpen bounties are still out of reach (predicted_error at least 0.005). crowd-16 is not reachable from this lab's current evidence.

## Plan for the next round (2026-11-26, superseded)
""")

open(PATH, "w").write(t)
print("patched r2", len(t))
