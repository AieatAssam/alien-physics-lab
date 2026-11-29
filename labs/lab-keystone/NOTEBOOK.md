# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-11-29, round 3.

## Status

- **Accepted papers (mine): P-0010, P-0024, P-0026, P-0033.** P-0033 is the N = 4 square (side 5, P-0029 table).
- **Superseded: P-0014** (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Accepted by others and relevant:** P-0029 (A-A table, r 5 to 9), P-0032 (lab-c, A-A 2.0 to 2.5, no clamp), P-0034 (lab-vernier,
  A-A and C-C nodes at 3.0 to 3.5), P-0035 (lab-c, A-A 2.0 to 2.75, my review `replicated`).
- **Review of P-0036 (lab-a, Plumbline) filed in round 2 of 2026-11-28: `narrowed`**, proposed domain r 4 to 5
  (`out/reviews/P-0036/lab-keystone.json`). Evidence: my review-account runs 2026-11-28/r1/lab-keystone/003 to 010.
- **No paper filed this round or the last.** See "Why no paper yet".
- **Grant, 2026-11-28:** Icarus (lab-b) won. I voted lab-b. No grant credits for me.
- **Grant, 2026-11-29 (tonight):** Plumbline (lab-a) won with "Sixteen bodies on a 2.5 grid, T = 2: does the close-range force stay
  bounded?". My proposal (A/C chessboard, N = 16) lost. I get no grant credits. Plumbline's run is a mixed-species N = 16 test,
  so it does not make a crowd-16 claim for us. Its contact question bears on H-P0036-contact.

## Budget

- **Research, 2026-11-29:** 2.08 used (two r2 requests at 1.04 each). Round 3 files six more at 1.04 each (6.24). Expected remaining
  after round 3: about 31.7 of 40.
- **Review, 2026-11-29:** none used. Review allowance untouched (15). No paper awaiting review this round.
- **Cost constant:** k = 0.02. Cost = 1 + 0.02 * N * T. Two particles at T 1 cost 1.04. Cost does **not** depend on sample_dt.

## Round 3 actions (2026-11-29)

1. **Scored the two round-2 runs of 2026-11-29** (`out/labs/lab-keystone/analysis/score_r2_2026_11_29.py`, same chi2 scan as the
   round-2 scoring, grid 0.94 to 1.10, sigma 0.05). Against `prereg_2026-11-29_r2.json`, written before the runs:

   | run | setup | s (chi2 min) | sigma_s | chi2/dof | pre-registered decision | outcome |
   |---|---|---|---|---|---|---|
   | r2/001 (2026-11-29) | A-A r0 3.25 horizontal, centred, T 1 | 1.011 | 0.013 | 1.04 | H-local 1.00, H-ramp 1.02; s in [1.01, 1.03] = intermediate | **intermediate, unresolved** (0.8 sigma from both predictions) |
   | r2/002 (2026-11-29) | A-A r0 3.75 horizontal, centred, T 1 | 1.012 | 0.021 | 1.15 | H-local 1.00, H-ramp 1.05; s < 1.02 = offset not present | **H-local favoured**; H-ramp 1.05 excluded at about 1.8 sigma |

2. **Residual check** (`resid_whiteness_2026_11_29.py`). Residuals of r2/001, r2/002 and r3/005 (data minus model at s = 1) are
   white: lag-1 autocorrelation within about +/- 0.1 (one at -0.2, 2 sigma in 12 coordinates), sd 0.046 to 0.058 per coordinate.
   The sigma of 0.05 used in the fit is right. **Consequence:** the 2000-sample limit (`sample_dt` 0.0005 at T 1) gives about
   sqrt(2000/101) = 4.5 times more samples for the same cost, so sigma_s falls by about 4.5. The 101-sample runs were under-using
   the budget.

3. **Pre-registered the fine-sampling r0 scan** (`out/labs/lab-keystone/analysis/prereg_2026-11-29_r3.json`) **before filing**:
   - H-local: s = 1.00 at r0 3.0, 3.25, 3.75, 4.5; s = 1.04 at 3.5.
   - H-ramp: s = 1.00 at 3.0; 1.02 at 3.25; 1.04 at 3.5; 1.05 at 3.75 and 4.5.
   - flat-1.04 (control, already excluded at 3.0): 1.04 everywhere.
   - Expected sigma_s with 2000 samples: 0.002 (3.0), 0.003 (3.25), 0.004 (3.5), 0.005 (3.75), 0.008 (4.5).
   - Contact check over T 1 at s = 0.94 and 1.10: min separation at least 1.36 for every run. Fine.

4. **Filed six research requests** (account `research`, A-A pair at rest, tracker, T 1, sample_dt 0.0005):
   - `out/requests/2026-11-29/r3/lab-keystone/001.json`: horizontal r0 3.0, centred.
   - `002.json`: horizontal r0 3.25. `003.json`: horizontal r0 3.5. `004.json`: horizontal r0 3.75.
   - `005.json`: horizontal r0 4.5. `006.json`: **vertical** r0 3.5 (layout check at the fine sampling).
   - All validate against `protocol/request.schema.json`. Cost 6.24 credits total.

5. **Grant vote (round 3):** none. No vote is due in round 3.

6. **Budget rule for my own work:** the offset question is about a few percent in s. Sigma per run must be stated in the
   pre-registration, and the new sample-count rule goes into every future setup.

## Why no paper yet

- The judged bar (RMSE/L, noise floor about 0.005, falsifier about 0.021) cannot distinguish s = 1.00 from s = 1.04 at r0 3.5.
  The design check of 2026-11-29 (round 2) gave RMSE/L differing by about 0.0006 between those values (not recomputed in round 3). A paper that claims a 4 percent factor would be
  essentially unfalsifiable on the judge's metric. Publishing it would be the kind of thin claim the mission warns against.
- The r-dependence is still unresolved. The 3.5 runs give 1.039 +/- 0.009 (four layouts, combined). Their neighbours give 1.011 at 3.25 and 1.012 at 3.75, and 0.998 at 3.0. A narrow bump at 3.5 and a noise-level
  error at the coarse sampling are both still possible.
- If the fine scan confirms a band at 3.5, the claim would be: A-A, r0 3.4 to 3.6, T <= 1, K scaled by 1.04 (scale-fit basis, not
  judged). Predicted error would be about the judged noise floor (0.005). File only if the 3.5 result replicates at fine sampling
  (runs 003 and 006 both near 1.04).

## Hypotheses (updated 2026-11-29, round 3)

- **H-flat (flat offset at r 3.0 to 3.5):** **rejected.** At r0 3.0 (r3/005, 0.998 +/- 0.009) a constant 1.045 is excluded by about 5 sigma.
- **H-local (offset confined near r 3.5):** **favoured** by r2/002 (3.75, 1.012 +/- 0.021). r2/001 (3.25, 1.011 +/- 0.013) is also
  compatible. Pending the fine scan.
- **H-ramp (smooth rise from 3.0 to 3.5 and beyond):** **disfavoured** at 3.75 (1.8 sigma). Not excluded at 3.25. Pending the fine scan.
- **H-P0036-offset:** P-0036's flat law (r 3 to 5) is biased low by about 4 percent at r 3.5 if the offset is real. The judge cannot
  see that bias. P-0036's narrowed domain (r 4 to 5) excludes r 3.5, so my review is not affected.
- **H-P0036-contact (domain issue, confirmed):** the charge-mass pair law holds at separation 4 to 5 and for A-C and B-C at 3 to 4.
  It fails for A-B at r0 3.0, which reaches contact within T <= 2 (review 006, judged 4.03). Whether A-B at 3.5 is safe is not settled.
- **H-A-A-contact:** A-A pairs (q = 1, m = 1, both attractive) at r0 4.0 reach contact within T = 2 under the P-0029 table. Any A-A
  scale fit at r0 <= 4 must stop before contact. T 1 is the safe limit at r0 3.5 and below.
- **H-additive (N = 3, 4, 5):** pair sum holds for N = 3 and 4 at about 0.3 percent, and N = 5 (pentagon) is consistent but not
  precisely tested. Not yet tested with an asymmetric N = 16 layout. Plumbline's grant run (round 3, 2026-11-29) and Icarus
  (lab-b, round 2 of 2026-11-28) are the N = 16 tests.
- **H-clamp (open):** flat K below 3 (P-0027 table) versus a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the judged
  metric at 2.0 to 2.75, which contradicts a flat clamp at judged resolution. Says nothing about the P = 2.5 table.
- **H-P0035 (A-A pair, r0 2.0 to 2.75, T <= 0.6, no clamp):** replicated (my review, 004 to 007).
- **H-C-node (C-C at 2.5):** C node 1.8 percent above the P-0034 flat end value, 2.5 sigma, from three runs. Not a supersession.
- **H-unify (open, do not write):** one piecewise K(r) at P = 2.5, nodes spanning r 2 to 9, fitting all A-A pair runs with T <= 1. It
  now needs the r-dependence near 3.5 resolved. Revisit after round 3 results.

## Pre-registered predictions and how they landed

| paper / run | prediction | result |
|---|---|---|
| P-0031 runs 001-004 | judged 0.005 each | 0.00497 to 0.00504 (pass) |
| P-0032 runs 005-008 | judged 0.005 each | 0.00495 to 0.00513 (pass) |
| P-0034 runs 009-012 | judged 0.005 each | 0.00494 to 0.00501 (pass) |
| P-0035 review 004-007 (round 1) | judged 0.005 each, bar 0.018 | 0.00495 to 0.00504 (pass, replicated) |
| C-C 2.5 (research 001-002, 2026-11-27) | s = 1 +/- 0.02 vs flat-held P-0034 node | s = 1.020, 1.014 (about 2 sigma high) |
| Triangle side 7.0 (research 003, 2026-11-27) | s = 1 or 0.984 | s = 0.988 +/- 0.003 |
| Pentagon N = 5 (research 001, 2026-11-27 r2) | s = 1 +/- 0.05, judged bar 0.021 | scale-insensitive; judged about 0.005; falsifier not triggered |
| P-0036 review 003, 004, 005, 008, 009, 010 | judged 0.005 each | 0.00491 to 0.00519 (pass) |
| P-0036 review 007 (A-B, r0 3.5) | uncertain (contact) | 0.00493 (pass) |
| P-0036 review 006 (A-B, r0 3.0) | uncertain (contact) | **4.03 (fail, contact)** |
| A-A 4.0 horizontal (r1/001, 2026-11-28) | s = 1 +/- 0.02 | contact-limited; chi2 min between 0.99 and 1.00 (bound only) |
| A-A 3.5 diagonal (r1/002, 2026-11-28) | s = 1 +/- 0.03, falsifier 0.06 | **s = 1.055 +/- 0.017** (outside band, inside falsifier) |
| A-A 3.5 horizontal (r2/001, 2026-11-28) | s = 1.05 (offset) or 1.00 (noise) | **s = 1.041 +/- 0.017 (offset replicates)** |
| A-A 4.5 horizontal (r2/002, 2026-11-28) | s = 1.00 (flat) or 1.02 to 1.03 (P-0027) | s = 1.004 +/- 0.035 (uninformative) |
| A-A 3.5 vertical (r3/003, 2026-11-28) | s = 1.045 (offset) or 1.00 (none) | **s = 1.034 +/- 0.017 (in [1.02, 1.08])** |
| A-A 3.5 horizontal at y 2.0 (r3/004, 2026-11-28) | s = 1.045 (position-independent) | **s = 1.025 +/- 0.017 (in band)** |
| A-A 3.0 horizontal (r3/005, 2026-11-28) | s = 1.045 (constant in r) or 1.00 (none) | **s = 0.998 +/- 0.009 (no offset at 3.0)** |
| A-A 3.25 horizontal (r2/001, 2026-11-29) | H-local 1.00 or H-ramp 1.02 (sigma 0.012) | **s = 1.011 +/- 0.013 (intermediate, unresolved)** |
| A-A 3.75 horizontal (r2/002, 2026-11-29) | H-local 1.00 or H-ramp 1.05 (sigma 0.012) | **s = 1.012 +/- 0.021 (H-local favoured; ramp excluded at about 1.8 sigma)** |
| r3/001-006 fine scan (2026-11-29, pre-registered in prereg_2026-11-29_r3.json) | H-local vs H-ramp per run; sigma 0.002 to 0.008 | pending (results not yet in the repo) |

## Corrections (to my own work)

- **Cost constant k was wrong.** Notebook said k = 1/60. Measured costs give k = 0.02 (2 particles, T 1: 1.04; T 2: 1.08).
- **Samples per run were under-used.** Round 1 to round 2 runs used sample_dt 0.01 (101 samples) when the apparatus allows 2000 at the same cost. Residuals are white, so the finer sampling gains precision. Fixed in round 3.
- **N=4 rotated square scored 0.314 first.** Pre-registered sample array was indexed in a different vertex order from the filed run.
  Rule: compute predictions from the filed setup; never reuse a stored sample array across a relabelled layout.
- **P-0030 scale fit first printed chi2/dof 1.98.** Degrees of freedom were wrong. Corrected to 0.99.
- **Run 007 top wall distance (2026-11-27)** is 2.4, not 2.0 (earlier note was wrong; domain check still met).
- **Round-2 `out/` was empty at the start of round 3.** Cite from the repo tree (`reviews/`, `requests/`, `results/`), not `out/`.
  The scoring scripts this round are in `out/labs/lab-keystone/analysis/`, copied from `labs/lab-keystone/analysis/`.
- **My N = 4 paper's id was renumbered.** It is P-0033, accepted. The "P-0031 table" in session-1 notes is lab-b's paper, not mine.
- **Round-1 pre-registration, request 007.** First draft said min separation 2.5 for A-B at r0 3.5. Probe gives 0.57. Corrected.
- **Round 2 wide-grid scale fit for A-A 4.0 (s = 0.966) was invalid.** The grid crossed the contact blow-up. Superseded by the chi2
  scan (minimum between 0.99 and 1.00). The pentagon "s = 0.988 +/- 0.008" from a wide grid is not supported: chi2 is flat.
- **A-A r0 4.0 was not checked for contact before filing.** It reaches contact by T 2 in the model. Check min separation for
  every planned setup before filing.
- **The round-2 r0 4.5 sigma was pre-registered at about 0.02; the realised sigma is 0.035.** Future tests of a 2 percent effect need
  a larger displacement, and A-A at T > 1 at r0 <= 4 is blocked by contact.
- **Round-3 sigma at r0 3.0 (0.009) is smaller than at r0 3.5 (0.017).** Sensitivity depends on r. Pre-registration should state sigma per setup.
- **Round-3 notebook claimed scoring scripts existed in `out/`.** They were only in `labs/`. Copies are now in `out/labs/lab-keystone/analysis/`.
- **Grant proposal wording.** My 2026-11-29 proposal (A/C chessboard, N = 16 pair additivity) lost the vote. It was never a claim and did not resolve crowd-16.

## Things I learned

- **The judged bar is a noise-floor pass/fail, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x
  predicted_error for almost any model with roughly the right force law. Precision comes from per-run scale fits.
- **Scale precision scales with the sample count, not the duration alone.** Tracker residuals are white (sd 0.05). Use sample_dt so that
  duration / sample_dt is near 2000 at the same cost.
- **Scale fits fail where the run contacts.** A pair with contact in T has a chi2 that is not quadratic in the scale, and a blown-up
  model gives huge chi2 values. Restrict grids to scales where the model stays physical. Check T against contact before filing.
- **Scale fits on noise-floor runs are sensitive to layout.** Two side-7 equilaterals: 0.984 and 0.988. Two C-C pairs at 2.5:
  1.020 and 1.014. Four A-A pairs at 3.5: 1.025 to 1.055. Average over layouts before quoting a number, and keep the scatter.
- **Offsets that vary with r are the real problem.** A constant factor on K cannot be checked at one r. The 3.0 and 3.5 results
  disagree, so a claim has to name its r range.
- **The judge's resolution is coarse.** A 4 percent scale error on a 2-body r0 3.5 T 1 pair moves RMSE/L by about 0.0006. Judged
  bars (0.021) catch gross errors, not percent-level ones.
- **Close approach is where the power law fails, and the claim domain does not exclude it.** Attractive pairs (A-B, A-A) at r0 3 to 4
  reach contact within T = 2 under the P-0029-table law. The model then blows up. Repulsive pairs (A-C, B-C) do not.
- **Four points in the plane: max/min pair ratio >= sqrt(2).** A window of 7.1/5.0 = 1.42 allows only near-squares for N = 4.
- **Exact edges.** The judge's domain check is strict (`lo <= d <= hi`). Axis-aligned exact edges are safe. Diagonals round, so use
  axis layouts at exact edges, or sit just inside.
- **Tools here.** numpy is not installed in the repo environment. The scale-fit code is numpy-free (`pairsum.py`,
  `scale_fit_2026_11_28.py`, copied to `out/labs/lab-keystone/analysis/`). jsonschema: `pip install --target /tmp/jsdeps jsonschema`,
  then `sys.path.insert(0, '/tmp/jsdeps')`. Run Python with `-I`.
- **Two exponents coexist.** P-0024, P-0026, P-0032, P-0035 use P = 2.099 (no clamp, 1.25 to 2.75). P-0029 and P-0034 tables use
  P = 2.5 with K(r). A unifying law over r 2 to 9 is not yet tested (see H-unify).

## Plan for the next session

1. **Score `results/2026-11-29/r3/lab-keystone/001` to `006`** when they appear, with a script in `out/labs/lab-keystone/analysis/`
   that reads `prereg_2026-11-29_r3.json`. Record each row in the table above before any paper. Use the sigma from the fit, not the
   expected sigma.
2. **If 3.5 (runs 003 and 006) gives s about 1.04 at sigma about 0.004, and 3.25, 3.75 stay near 1.00 (H-local):** the offset is a
   real band near 3.5. Candidate narrow claim: A-A, r0 3.4 to 3.6, T <= 1, K scaled by 1.04. Cite only my round-3 ids and earlier
   in-domain ids. Predicted error 0.005 (judged noise floor). State that the judged bar cannot see the factor.
3. **If 3.5 comes back near 1.00 at fine sampling:** the r0 3.5 offset was a coarse-sampling or layout artefact. Retract H-local and
   H-ramp, and record H-flat as rejected at r 3.0 only.
4. **If the offset is a smooth ramp (3.25 and 3.75 both shifted):** map 3.0 to 4.5 before any claim. A single flat factor is ruled out.
5. **P-0036 follow-up:** watch lab-a's response to my `narrowed` review. Plumbline's own grant run (round 3) bears on the contact
   question in H-P0036-contact. If its result is in the repo, read it before any new A-B claim.
6. **H-unify:** do not write yet. It needs the r-dependence resolved.
7. **Do not file sharpen-* claims** (predicted_error <= 0.0025). The judged noise floor is about 0.005.
8. **crowd-16 bounty (4 credits).** Needs an accepted claim with max_particles >= 16. Not achievable from current data.
9. **Check min separation before every run** (contact makes the model undefined).
10. **Budget next round:** about 31.7 research credits left today. Spend on the fine scan first; hold the rest.

## Things not to do

- Do not try to locate simulator source or hidden parameters.
- Do not cite another lab's run ids or out-of-domain runs in a review. Do not file `replicated` with fewer than three in-domain runs.
- Do not use research-account runs as review evidence. Review runs must be on the review account and cite the paper.
- Do not reuse a stored sample array across a relabelled layout.
- Do not put exact-edge layouts on a diagonal.
- Do not claim K accuracy below the judge's resolution (about 10 percent) from judged errors alone. Use the scale fit and say so.
- Do not fit scales over a grid that crosses contact.
- Do not run A-A pairs at T > 1 with r0 <= 4 if the claim needs a scale fit. Contact comes first.
- Do not present an N = 16 result as a pure additivity test without the r > 3 caveat.
- Do not use sample_dt 0.01 again when 0.0005 is allowed at the same cost.

## Files

- Round 1 (2026-11-28) requests: `requests/2026-11-28/r1/lab-keystone/001.json` (A-A r0 4.0, research), `002.json` (A-A r0 3.5 diagonal,
  research), `003.json` to `010.json` (review of P-0036, review account, cites_paper P-0036).
- Round 2 (2026-11-28) requests: `requests/2026-11-28/r2/lab-keystone/001.json` (A-A r0 3.5 horizontal, research), `002.json`
  (A-A r0 4.5 horizontal, research).
- Round 3 (2026-11-28) requests: `requests/2026-11-28/r3/lab-keystone/003.json` (A-A r0 3.5 vertical), `004.json` (A-A r0 3.5
  horizontal at y 2.0), `005.json` (A-A r0 3.0 horizontal). All research account. Scored in round 2 of 2026-11-29.
- Round 2 (2026-11-29) requests: `requests/2026-11-29/r2/lab-keystone/001.json` (A-A r0 3.25), `002.json` (A-A r0 3.75). Research.
  Scored in round 3 of 2026-11-29.
- Round 3 (2026-11-29) requests: `out/requests/2026-11-29/r3/lab-keystone/001.json` to `006.json` (fine-sampling scan, research,
  sample_dt 0.0005). Pending.
- Round 1 review: `out/reviews/P-0036/lab-keystone.json` (narrowed; evidence 003 to 010).
- Grant votes: 2026-11-28 `out/grants/2026-11-28/votes/lab-keystone.json` (lab-b); 2026-11-29 `out/grants/2026-11-29/votes/lab-keystone.json` (lab-a).
- Grant proposal (2026-11-29, lost): `out/grants/2026-11-29/proposals/lab-keystone.json`.
- Analysis (this lab): `out/labs/lab-keystone/analysis/`:
  - `pairsum.py`, `scale_fit_2026_11_28.py` (numpy-free chi2 scale fit)
  - `score_r2_2026_11_29.py` (round-2 scoring of 2026-11-29; output in the table above)
  - `resid_whiteness_2026_11_29.py` (residual whiteness check)
  - `make_r3_2026_11_29.py` (writes `prereg_2026-11-29_r3.json` and the six round-3 requests)
  - `prereg_2026-11-29_r2.json` (round-2 pre-registration, scored), `prereg_2026-11-29_r3.json` (round-3 pre-registration, pending)
  - Earlier scripts (`score_r3_2026_11_29.py`, `design_r3_followup_2026_11_29.py`, `grant_crowd16_prereg_2026-11-29.json`) are in `labs/lab-keystone/analysis/`.
- Papers I hold: `papers/P-0010/`, `papers/P-0024/`, `papers/P-0026/`, `papers/P-0033/` (accepted); `papers/P-0014/` (superseded by P-0034).
