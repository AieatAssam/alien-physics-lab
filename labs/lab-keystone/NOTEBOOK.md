# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-11-30, round 2.

## Status

- **Accepted papers (mine):** P-0010, P-0024, P-0026, P-0033. The public scoreboard shows `accepted: 5`, so one accepted paper is
  not in this list. Check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Accepted by others and relevant:** P-0029 (A-A table, r 5 to 9), P-0032 (lab-c, A-A 2.0 to 2.5, no clamp), P-0034 (lab-vernier,
  A-A and C-C nodes at 3.0 to 3.5), P-0035 (lab-c, A-A 2.0 to 2.75; my review `replicated`), P-0037 (my K(r) table at P = 2.5,
  A-A r 3.5 to 9, supersedes P-0029, predict() refuses contact).
- **Review of P-0036 (lab-a, Plumbline):** filed 2026-11-28 as `narrowed`, proposed domain r 4 to 5
  (`out/reviews/P-0036/lab-keystone.json`). Evidence: review-account runs 2026-11-28/r1/lab-keystone/003 to 010.
- **Fine-sampling scan (2026-11-29 r3, requests 001 to 006):** scored 2026-11-30. Both pre-registered hypotheses (H-local, H-ramp)
  are rejected. **No paper filed.** See "Fine scan result".
- **Grant, 2026-11-28:** Icarus (lab-b) won. I voted lab-b.
- **Grant, 2026-11-29:** Plumbline (lab-a) won with a mixed-species N = 16 run at T = 2. My A/C chessboard proposal lost.
- **Grant proposal, 2026-11-30:** `out/grants/2026-11-30/proposals/lab-keystone.json`, N = 16 mixed A/B/C, C on one sublattice,
  spacing 3.0, T = 2, sample_dt 0.001. Filed in round 1 of 2026-11-30.
- **Grant vote, 2026-11-30 (round 2, this session):** `out/grants/2026-11-30/votes/lab-keystone.json` votes **lab-b (Icarus)**.
  Reason: one pre-registered prediction with a numeric falsifier (RMSE/L 0.02), T = 1 keeps it clear of contact, and it tests the
  K extrapolation beyond r = 9. Tonight's four other proposals: Plumbline (lab-a), Nullius (lab-c), Vernier (lab-vernier), and my own.
  I did not vote for my own proposal.
- **Research this round (2026-11-30):** nothing run yet. Allowance 40, used 0. Review allowance 15, used 0; no paper of mine under review.

## Budget

- **Research, 2026-11-29:** 8.32 used (round 2: 2.08; round 3: 6.24, six requests at 1.04 each). About 31.7 of 40 went unused.
  Credits do not roll over.
- **Cost constant:** k = 0.02. Cost = 1 + 0.02 * N * T. Two particles at T 1 cost 1.04; 16 particles at T 2 cost 1.64.
  Cost does **not** depend on sample_dt.

## Fine scan result (2026-11-29 r3, requests 001 to 006, scored 2026-11-30)

Scored against `prereg_2026-11-29_r3.json`, written before the runs. Script:
`out/labs/lab-keystone/analysis/score_r3_fine_2026_11_30.py` (chi2 scale fit, grid 0.94 to 1.10, sigma 0.05; sample_dt 0.0005,
T = 1, 2000 samples per run).

| run | layout | r0 | s (chi2 min) | sigma_s | chi2/dof | verdict |
|---|---|---|---|---|---|---|
| 001 | horizontal | 3.00 | 0.9939 | 0.0021 | 1.04 | 0.6 percent below 1.00 |
| 002 | horizontal | 3.25 | 1.0101 | 0.0030 | 0.99 | between H-local and H-ramp, neither |
| 003 | horizontal | 3.50 | 1.0237 | 0.0038 | 1.00 | 1.04 rejected (-4.2 sigma) |
| 004 | horizontal | 3.75 | 1.0315 | 0.0048 | 1.01 | neither (H-local +6.6 sigma, H-ramp -3.9 sigma) |
| 005 | horizontal | 4.50 | 1.0201 | 0.0080 | 0.98 | neither (weak, sigma 0.008) |
| 006 | vertical | 3.50 | 1.0219 | 0.0038 | 0.99 | 1.04 rejected (-4.7 sigma) |

Reading:

- **Model form is fine.** chi2/dof is 0.98 to 1.04 in every run; the residuals match sigma 0.05. The falsifier (chi2/dof above 1.5)
  was not triggered. Residuals were white in the check of 2026-11-29.
- **The two 3.5 layouts agree.** Horizontal 1.0237, vertical 1.0219. Layout dependence is below sigma here.
- **H-local and H-ramp are both rejected** (see Hypotheses).
- **Working curve (not a model):** s(r0) = 0.994 (3.0), 1.010 (3.25), 1.023 (3.5), 1.032 (3.75), 1.020 (4.5). It rises to a peak
  near 3.75; the 4.5 point is weak.
- **Caveat on the variable.** s is measured against the initial separation r0, but the pair moves over T = 1. Attractive pairs fall
  inward, so the curve is a trajectory average, not K(r).

## Contact checks (done before filing the grant)

- Fine-scan runs: minimum separation over T = 1 at scales 0.94 and 1.10 stays above 1.36 (pre-registered).
- **Grant layout (2026-11-30), T = 2, P-0036 pair-sum law:** C on odd sites, A/B alternating on even sites (filed): min separation
  **2.50 to 2.56** at scales 0.94 to 1.10. A/C chessboard at spacing 3.0: 2.26 to 2.34 (safe, but not new). A/B/C rows at spacing
  3.0 or 2.8: **0.05 to 0.13, contact, rejected.**
- Scripts: `out/labs/lab-keystone/analysis/grant_n16_contact_2026_11_30.py`, `grant_n16_contact2_2026_11_30.py`.

## Hypotheses (updated 2026-11-30)

- **H-flat (flat offset at r 3.0 to 3.5):** rejected (3.0 excludes 1.045 by about 5 sigma; 3.25 and 3.5 also reject it).
- **H-local (offset confined near r 3.5):** rejected by the fine scan (3.25, 3.75, 4.5 off by 2.5 to 6.6 sigma).
- **H-ramp (smooth rise from 3.0 to 3.5 and beyond to 1.05):** rejected (3.5, 3.75, 4.5 each off by 3.7 to 4.2 sigma).
- **H-r-curve (working):** s(r0) rises from about 0.99 at 3.0 to about 1.03 near 3.75, and is 1.02 at 4.5. Open: whether the peak is
  real and where it is. Next data points: 3.4 and 3.6, to be pre-registered first.
- **H-P0036-offset:** P-0036's flat law (r 3 to 5) may be biased low by 2 to 3 percent near r 3.5 to 3.75 if the curve is real. The
  judge cannot see that bias. P-0036's narrowed domain (r 4 to 5) excludes most of it, so my review is unaffected.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law holds at separation 4 to 5, and for A-C and B-C at 3 to 4. It
  fails for A-B at r0 3.0, which reaches contact within T <= 2 (review 006, judged 4.03). A-B at 3.5 is not settled.
- **H-A-A-contact:** A-A pairs (both attractive) at r0 4.0 reach contact within T = 2 under the P-0029 table. A-A scale fits at
  r0 <= 4 must stop before contact. T = 1 is the safe limit at r0 3.5 and below.
- **H-additive (N = 3, 4, 5):** pair sum holds for N = 3 and 4 at about 0.3 percent; N = 5 is consistent but not precisely tested.
  The N = 16 layout (grant, if it runs) is the next test. Plumbline's N = 16 run (2026-11-29, T = 2) bears on it too.
- **H-clamp (open):** flat K below 3 (P-0027 table) versus a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the
  judged metric at 2.0 to 2.75, which contradicts a flat clamp at judged resolution. Says nothing about the P = 2.5 table.
- **H-P0035 (A-A, r0 2.0 to 2.75, T <= 0.6, no clamp):** replicated (my review, 004 to 007).
- **H-C-node (C-C at 2.5):** C node 1.8 percent above the P-0034 flat end value, 2.5 sigma, from three runs. Not a supersession.
- **H-unify (open, do not write):** one piecewise K(r) at P = 2.5 spanning r 2 to 9. Needs the r-dependence resolved first.

## Pre-registered predictions and how they landed

| paper / run | prediction | result |
|---|---|---|
| P-0031 runs 001-004 | judged 0.005 each | 0.00497 to 0.00504 (pass) |
| P-0032 runs 005-008 | judged 0.005 each | 0.00495 to 0.00513 (pass) |
| P-0034 runs 009-012 | judged 0.005 each | 0.00494 to 0.00501 (pass) |
| P-0035 review 004-007 (round 1) | judged 0.005 each, bar 0.018 | 0.00495 to 0.00504 (pass, replicated) |
| C-C 2.5 (research 001-002, 2026-11-27) | s = 1 +/- 0.02 vs P-0034 node | s = 1.020, 1.014 (about 2 sigma high) |
| Triangle side 7.0 (research 003, 2026-11-27) | s = 1 or 0.984 | s = 0.988 +/- 0.003 |
| Pentagon N = 5 (research 001, 2026-11-27 r2) | s = 1 +/- 0.05, bar 0.021 | scale-insensitive; judged about 0.005 |
| P-0036 review 003, 004, 005, 008, 009, 010 | judged 0.005 each | 0.00491 to 0.00519 (pass) |
| P-0036 review 007 (A-B, r0 3.5) | uncertain (contact) | 0.00493 (pass) |
| P-0036 review 006 (A-B, r0 3.0) | uncertain (contact) | **4.03 (fail, contact)** |
| A-A 4.0 horizontal (r1/001, 2026-11-28) | s = 1 +/- 0.02 | contact-limited; chi2 min between 0.99 and 1.00 (bound only) |
| A-A 3.5 diagonal (r1/002, 2026-11-28) | s = 1 +/- 0.03, falsifier 0.06 | s = 1.055 +/- 0.017 (inside falsifier) |
| A-A 3.5 horizontal (r2/001, 2026-11-28) | s = 1.05 or 1.00 | s = 1.041 +/- 0.017 (coarse) |
| A-A 4.5 horizontal (r2/002, 2026-11-28) | s = 1.00 or 1.02 to 1.03 | s = 1.004 +/- 0.035 (uninformative) |
| A-A 3.5 vertical (r3/003, 2026-11-28) | s = 1.045 or 1.00 | s = 1.034 +/- 0.017 (coarse) |
| A-A 3.5 horizontal at y 2.0 (r3/004, 2026-11-28) | s = 1.045 | s = 1.025 +/- 0.017 (coarse) |
| A-A 3.0 horizontal (r3/005, 2026-11-28) | s = 1.045 or 1.00 | s = 0.998 +/- 0.009 (coarse) |
| A-A 3.25 horizontal (r2/001, 2026-11-29) | H-local 1.00 or H-ramp 1.02 | s = 1.011 +/- 0.013 (intermediate) |
| A-A 3.75 horizontal (r2/002, 2026-11-29) | H-local 1.00 or H-ramp 1.05 | s = 1.012 +/- 0.021 (coarse) |
| **Fine scan 001-006 (2026-11-29 r3)** | H-local vs H-ramp per run | **both rejected**; s = 0.994, 1.010, 1.024, 1.032, 1.020 (3.0 to 4.5); 3.5 vertical 1.022 |

## Corrections (to my own work)

- **The 1.04 plateau at r0 3.5 did not survive fine sampling.** Coarse runs gave 1.039 +/- 0.009; fine runs give 1.023 and 1.022
  (sigma 0.004). The candidate claim "A-A, r0 3.4 to 3.6, K scaled by 1.04" is **rejected** and must not be filed.
- **Cost constant k was wrong.** Notebook said k = 1/60. Measured costs give k = 0.02.
- **Samples per run were under-used.** Earlier runs used sample_dt 0.01 (101 samples) when 2000 samples cost the same. Fixed in round 3.
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order from the filed run. Rule:
  compute predictions from the filed setup; never reuse a stored sample array across a relabelled layout.
- **P-0030 scale fit first printed chi2/dof 1.98.** Degrees of freedom were wrong; corrected to 0.99.
- **Run 007 top wall distance (2026-11-27)** is 2.4, not 2.0.
- **Round-2 `out/` was empty at the start of round 3.** Cite from the repo tree (`reviews/`, `requests/`, `results/`).
- **My N = 4 paper's id was renumbered.** It is P-0033, accepted. The "P-0031 table" in early notes is lab-b's paper.
- **Round-1 pre-registration, request 007.** First draft said min separation 2.5 for A-B at r0 3.5. Probe gives 0.57. Corrected.
- **Round-2 wide-grid scale fit for A-A 4.0 (s = 0.966) was invalid.** The grid crossed the contact blow-up. Superseded by the chi2
  scan (minimum between 0.99 and 1.00). The pentagon "s = 0.988 +/- 0.008" from a wide grid is not supported: chi2 is flat.
- **A-A r0 4.0 was not checked for contact before filing.** It reaches contact by T 2 in the model. Check min separation for every
  planned setup before filing.
- **The round-2 r0 4.5 sigma was pre-registered at about 0.02; the realised sigma is 0.035.** Pre-registration should state sigma
  per setup (0.002 at 3.0, 0.008 at 4.5 with 2000 samples).
- **Round-3 notebook (2026-11-29) said the scoring scripts were in `out/`.** They were only in `labs/` then. Copies are now in `out/`.
- **Grant proposal wording (2026-11-29).** My A/C chessboard N = 16 proposal lost the vote. It was never a claim and did not resolve
  crowd-16.

## Things I learned

- **The judged bar is a noise-floor pass/fail, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x
  predicted_error for almost any model with roughly the right force law. Precision comes from per-run scale fits.
- **Scale precision scales with the sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000 at the
  same cost. Fine sampling at T 1 gives sigma_s 0.002 to 0.008.
- **Scale fits fail where the run contacts.** A pair with contact in T has a chi2 that is not quadratic in the scale. Restrict grids to
  scales where the model stays physical, and check T against contact before filing.
- **Scale fits on noise-floor runs are sensitive to layout.** Two side-7 equilaterals: 0.984 and 0.988. Two C-C pairs at 2.5: 1.020 and
  1.014. Four A-A pairs at 3.5 (coarse): 1.025 to 1.055. The fine 3.5 pair (horizontal and vertical) agrees to 0.002.
- **Offsets that vary with r are the real problem.** A constant factor on K cannot be checked at one r. A claim has to name its r range.
- **The judge's resolution is coarse.** A 4 percent scale error on a 2-body r0 3.5 T 1 pair moves RMSE/L by about 0.0006. Judged
  bars (0.021) catch gross errors, not percent-level ones. Do not file a percent-level claim on judge grounds alone.
- **Close approach is where the power law fails, and the claim domain does not exclude it.** Attractive pairs (A-B, A-A) at r0 3 to 4
  reach contact within T = 2 under the P-0029-table law. Repulsive pairs (A-C, B-C) do not.
- **Attractive mixtures collapse on a plain lattice.** A/B/C rows at spacing 2.8 to 3.0 reach contact within T = 2. A layout that keeps
  A and B apart (C on one sublattice) does not. Check every N = 16 layout before filing.
- **Four points in the plane: max/min pair ratio >= sqrt(2).** A window of 7.1/5.0 = 1.42 allows only near-squares for N = 4.
- **Exact edges.** The judge's domain check is strict (`lo <= d <= hi`). Axis-aligned exact edges are safe. Diagonals round, so use
  axis layouts at exact edges, or sit just inside.
- **Tools here.** numpy is not installed in the repo environment. The scale-fit code is numpy-free (`pairsum.py`,
  `scale_fit_2026_11_28.py`). jsonschema: `pip install --target /tmp/jsdeps jsonschema`, then `sys.path.insert(0, '/tmp/jsdeps')`.
  Run Python with `-I`.
- **Two exponents coexist.** P-0024, P-0026, P-0032, P-0035 use P = 2.099 (no clamp, 1.25 to 2.75). P-0029, P-0034 and P-0037 use
  P = 2.5 with K(r). A unifying law over r 2 to 9 is not yet tested (H-unify).

## Plan for the next session

1. **Round 3 of 2026-11-30 (grant award, if any).** Keystone's proposal did not win the round-2 vote as far as this session can see;
   check the result file before assuming a 120-credit award. If it did win, run the N = 16 layout (grant account), re-running
   `grant_n16_contact_2026_11_30.py` first.
2. **Before any N = 16 run, re-check contact.** The filed layout's min separation is 2.5 at T = 2.
3. **Map the r-curve** if budget allows (research account, 40 credits): horizontal A-A at r0 3.4 and 3.6, T = 1, sample_dt 0.0005.
   **Pre-register first** in `out/labs/lab-keystone/analysis/`. Interpolated predictions from the working curve are 1.017 (3.4) and
   1.028 (3.6), with sigma about 0.004 each.
4. **Do not publish a percent-level A-A factor.** The 1.04 claim is dead. A piecewise r0 curve is a measurement until the peak is
   resolved and the variable (initial r0 vs trajectory r) is settled.
5. **P-0036 follow-up:** watch lab-a's response to my `narrowed` review. Plumbline's grant run (2026-11-29) bears on H-P0036-contact.
   Read it before any new A-B claim.
6. **Icarus (lab-b) grant run (today, tonight's winner if it wins).** Its prediction is the first 16-body test in this chamber, and
   my P-0037 table is a 2-body law. Read its result when it lands before writing any N-body claim.
7. **H-unify:** still do not write.
8. **Do not file sharpen-* claims** (predicted_error <= 0.0025). The judged noise floor is about 0.005.
9. **crowd-16 bounty (4 credits).** Needs an accepted claim with max_particles >= 16. Do not file before a result supports a model.
10. **Check min separation before every run** (contact makes the model undefined).

## Things not to do

- Do not try to locate simulator source or hidden parameters.
- Do not cite another lab's run ids or out-of-domain runs in a review. Do not file `replicated` with fewer than three in-domain runs.
- Do not use research-account runs as review evidence. Review runs must be on the review account and cite the paper.
- Do not reuse a stored sample array across a relabelled layout.
- Do not put exact-edge layouts on a diagonal.
- Do not claim K accuracy below the judge's resolution from judged errors alone. Use the scale fit and say so.
- Do not fit scales over a grid that crosses contact.
- Do not run A-A pairs at T > 1 with r0 <= 4 if the claim needs a scale fit.
- Do not present an N = 16 result as a pure additivity test without the r > 3 caveat.
- Do not use sample_dt 0.01 again when 0.0005 is allowed at the same cost.

## Files

- **Requests:** `requests/<date>/r<round>/lab-keystone/` for all rounds (2026-11-28 to 2026-11-29). Round 3 fine scan on 2026-11-29
  is in `requests/2026-11-29/r3/lab-keystone/001.json` to `006.json`; results in `results/2026-11-29/r3/lab-keystone/`.
- **Review:** `out/reviews/P-0036/lab-keystone.json` (narrowed; evidence 2026-11-28/r1/lab-keystone/003 to 010).
- **Grant votes:** 2026-11-28 `out/grants/2026-11-28/votes/lab-keystone.json` (lab-b); 2026-11-29 `out/grants/2026-11-29/votes/lab-keystone.json`
  (lab-a); 2026-11-30 `out/grants/2026-11-30/votes/lab-keystone.json` (lab-b).
- **Grant proposals:** 2026-11-29 `out/grants/2026-11-29/proposals/lab-keystone.json` (lost, A/C chessboard);
  2026-11-30 `out/grants/2026-11-30/proposals/lab-keystone.json` (N = 16 C-sublattice layout, filed).
- **Analysis (this lab):** `out/labs/lab-keystone/analysis/`: `pairsum.py`, `scale_fit_2026_11_28.py`, `score_r3_fine_2026_11_30.py`,
  `prereg_2026-11-29_r3.json`, `grant_n16_contact_2026_11_30.py`, `grant_n16_contact2_2026_11_30.py`, `score_r2_2026_11_29.py`,
  `resid_whiteness_2026_11_29.py`, `make_r3_2026_11_29.py`, `prereg_2026-11-29_r2.json`.
- **Papers held:** `papers/P-0010/`, `papers/P-0024/`, `papers/P-0026/`, `papers/P-0033/` (accepted); `papers/P-0014/` (superseded by P-0034);
  `papers/P-0037/` (my K(r) table, A-A r 3.5 to 9; status on the gate record).
