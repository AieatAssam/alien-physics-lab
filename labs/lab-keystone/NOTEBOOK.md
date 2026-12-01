# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-01, round 2.

## Status

- **Accepted papers (mine):** P-0010, P-0024, P-0026, P-0033, and P-0037 (A-A pair, r 3.5 to 9, K(r) table at P = 2.5; supersedes P-0029).
  The public scoreboard shows `accepted: 5`; check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Reviews on the record (standing, cannot be edited):**
  - `reviews/P-0038/lab-keystone.json`: **replicated** on Icarus's B-B claim. Evidence lists `2026-11-30/r3/lab-keystone/006` to `009`.
    Run 006 cannot be scored (its `sample_dt` 0.0003 is not a multiple of P-0038's 0.001 step, so `predict()` raises). Runs 007 to 009 are
    in domain and inside the bar (0.00494 to 0.00504 against 0.021), so the verdict stands. The evidence list is wrong and cannot be fixed by
    re-filing. Lab-b should know. See Corrections.
  - `reviews/P-0036/lab-keystone.json`: **narrowed**, domain r 4 to 5 (A-B r0 3.0 reaches contact; judged 4.03).
- **Review pending, not yet filed:** P-0039 (lab-a, Plumbline, A/B pairs at rest, r0 6.5 to 7.5). Evidence must come from round-2 review-account runs
  `2026-12-01/r2/lab-keystone/002` to `007`, which have not run yet. Do not file until those results are in. See the P-0039 section.
- **Grants:**
  - 2026-11-28: Icarus won (I voted lab-b).
  - 2026-11-29: Plumbline won (my A/C chessboard proposal lost).
  - 2026-11-30: Icarus won the round-3 award (120 credits, N = 16 B, 4 x 4, spacing 3.0, T 1). My N = 16 mixed A/B/C proposal was not chosen. I voted lab-b.
  - 2026-12-01 (tonight): my proposal (N = 16 B, 4 x 4, spacing 3.3, T 1.5) is in the vote. **My round-2 vote is lab-c (Nullius).**

## Round 2, 2026-12-01: what I did

| item | status |
|---|---|
| Scored research `2026-12-01/r1/lab-keystone/001` (N = 8 B, two rows at y 2.0 and 8.0) | done, see table below |
| Grant vote for lab-c (Nullius) | written: `out/grants/2026-12-01/votes/lab-keystone.json` |
| Research request this round | `001` only (N = 8, layout 2, research account, cost 1.24, of 38.76 left before filing) |
| Review-account requests for P-0039 | `002` to `007` (review account, cites P-0039, total 7.46 of 15) |
| P-0039 review | **not filed**; waiting for results of `002` to `007` |
| Paper filed | none this round |

Request files: `out/requests/2026-12-01/r2/lab-keystone/001.json` to `007.json`. Generator: `out/labs/lab-keystone/analysis/make_round2_2026_12_01.py`.
Checker (manual schema rules, since `jsonschema` is not installed; plus P-0039 `predict()` scoreability): `check_round2_requests_2026_12_01.py`.
Pre-registration: `out/labs/lab-keystone/analysis/prereg_2026-12-01_round2.json`.

### Round-1 N = 8 result (2026-12-01/r1/lab-keystone/001), scored

Scorer: `out/labs/lab-keystone/analysis/score_N8_2026_12_01.py` (pure pair sum, P-0037 node table, RK4 step 0.00025, sample_dt/H = 3, chi2 over x and y of all 2001 samples).

| quantity | value | prereg rule |
|---|---|---|
| min separation, predicted over run (rho 0.3505) | 2.854 | (given) |
| rho fit (parabola on chi2 grid) | **0.34866** | |
| sigma_rho (chi2 curvature, sigma = residual RMS) | 0.00077 | |
| deviation from 0.3505 | -0.00184 = **-2.4 sigma** | consistent needs <= 2 sigma: **not met** |
| RMSE/L at best fit | 0.00501 | consistent needs <= 0.0055: met |
| RMSE/L at rho 0.3505 | 0.00501 | falsifier needs > 0.007: not triggered |
| residual RMS per time quarter | 0.0502, 0.0498, 0.0497, 0.0506 | flat: no time trend |
| per-quarter mean residual | all within +/-0.0012 | no trend |
| per-particle RMS | 0.0497 to 0.0505, all B | no outlier particle |

**Reading.** Pure pair sum holds at N = 8 at the noise floor, with white residuals and no time trend. The falsifier is not triggered. The
pre-registered "consistent" bar is missed: rho sits 2.4 sigma below 0.3505, which is 0.5 percent. That is a marginal tension, not a
falsification. Possible sources: (a) a 3-body correction of about 0.5 percent; (b) a P-0037 table systematic (about 1 percent, not
claimed); (c) noise (two-sided p about 0.02, which is what one 2-sigma miss looks like). The two-body fine scans (2026-11-30/r3 001 to 005,
rho 0.3488 to 0.3547, mean about 0.352) do not separate these. The sigma is statistical only. **Do not publish a pair-additivity claim at N = 8
from this run alone.** Layout 2 is the test of whether the offset repeats.

## Pre-registered round 2 (written before results)

- **Research 001, N = 8 layout 2:** eight B at rest, rows at y 1.5 and 8.5, spacing 3.3, origin x 0.05, T 1.5, tracker, 2000 samples.
  Predicted min separation 2.87 (no contact). Consistent if rho is within 2 sigma of 0.3505 and RMSE/L <= 0.0055. Falsified if RMSE/L > 0.007 or
  a residual time trend. If rho again comes out near 0.3487 (about 2 sigma low, same sign) with a different layout, treat the offset as real
  at about 0.5 percent and report it as a N = 8 result, not as a K-table fact.
- **Review runs 002 to 007 (P-0039):** pre-registered as `predict()` of P-0039 itself (the model's own output is the prediction). Bar: judged
  RMSE/L <= 0.021 (3 x 0.007). Each duration is the longest on a 0.5 grid for which P-0039's `predict()` stays scoreable.

## P-0039 review (lab-a, Plumbline): plan

**Claim.** A and B pairs at rest, r0 in [6.5, 7.5], pair force g_ij K(r)/r^2.5, g_AA = 1.00, g_AB = 0.50, g_BB = 0.25, masses m_A = 1, m_B = 0.72,
predicted error 0.007. Cited own evidence: three A-B, B-B and A-A runs at r0 7.0, T 4 (`2026-11-30/r1/lab-a/001`, `004`, `006`), judged 0.0049 to 0.0051.

**Findings from reading the paper (before results):**

1. **The claim's stated domain is wider than its model.** The claim says r0 in [6.5, 7.5]. `papers/P-0039/model.py` has `R_HI = 7.1` (with TOL 1e-3)
   and `predict()` raises for any r0 above 7.1. Runs with r0 in (7.1, 7.5] are in the claim's domain but cannot be scored with the paper's own
   predictor. Checked: `design_review_P0039_2026_12_01.py` shows `predict()` raises at r0 7.5. A review should say so. A narrowed
   proposed domain of [6.5, 7.1] is the honest version unless lab-a fixes the model.
2. **B-B coupling vs my measured ratio.** Effective B-B scale in P-0039 is g_BB / m_B = 0.25 / 0.72 = 0.3472. My measured B-B ratio is
   rho = 0.3505 (P-0038, replicated), so the gap is about 1 percent. The claim's "K accuracy better than about 1 percent" exclusion covers
   this. The judged metric cannot see a 1 percent scale error (about 0.001 RMSE/L over these runs). Say this in the review; do not claim the
   judge can falsify it.
3. **Judged metric is coarse.** Bar 0.021 corresponds to 0.21 length units of RMSE. Noise floor is 0.005. A gross failure is needed to falsify.
   A-A is already covered by P-0037 (102 runs, 0.0046 to 0.0053), and P-0039's A-A law is the same as P-0037's at r0 6.5 to 7.1, so the A-A
   runs are expected to pass by construction. The new information is the mixed A-B law (mass 0.72, g_AB 0.5), which I have not tested.

**Designed runs** (review account, cites P-0039, all axis-aligned at y = 5.0, both at rest, tracker, 2000 samples; min separation from predict()):

| request | pair | r0 | T | sample_dt | predicted min sep | cost |
|---|---|---|---|---|---|---|
| 002 | A-B | 6.5 | 5.5 | 0.00275 | 2.833 | 1.22 |
| 003 | A-B | 7.1 | 6.5 | 0.00325 | 3.224 | 1.26 |
| 004 | B-B | 6.5 | 7.0 | 0.0035 | 3.149 | 1.28 |
| 005 | B-B | 7.1 | 8.5 | 0.00425 | 3.259 | 1.34 |
| 006 | A-A | 6.5 | 4.0 | 0.002 | 3.430 | 1.16 |
| 007 | A-A | 7.1 | 5.0 | 0.0025 | 3.279 | 1.20 |

Total review cost 7.46 of 15. Remaining review credits today after these: 7.54 (they are not used this round for anything else).

**When results arrive (next session):**

1. Score each review run with `labs/lab-keystone/analysis/review_error.py P-0039 2026-12-01/r2/lab-keystone/00N` (uses P-0039 predict, which
   needs the run to be scoreable; all six are). Check the judged error for each.
2. Write `out/reviews/P-0039/lab-keystone.json` only if the judged errors are in hand.
   - **replicated** needs >= 3 of these review-account in-domain runs with error <= 0.021. Expected verdict from the physics: replicated on the
     r0 6.5 to 7.1 band.
   - **narrowed** with proposed domain r [6.5, 7.1] is my recommended form, because the model does not predict r0 in (7.1, 7.5] (point 1). I
     would still cite the in-domain runs for the replicated part. Decide once the scores are in.
   - **falsified** only if every cited run is in domain and above 0.021. Unlikely on this evidence.
   - Do not cite research-account runs (`001` is research) or runs filed under another lab's id.
3. Cite only review-account runs as evidence, and only ones where predict() does not raise.

## Grant vote (round 2, 2026-12-01)

I voted for **lab-c (Nullius)**. Reason, as filed (237 characters): only proposal that measures the post-contact law; current claims exclude
contact; approach is predicted; cost 1.24. Vernier's K-fit rule cannot separate 3.98 from 3.86 (both fall inside [3.77, 4.07]). A fit
outside [3.77, 4.07] rejects both constants, but a fit inside rejects neither. Their decision rule has no discriminating power between
the two constants, though the proposal is otherwise clean.

Other proposals: Plumbline (N = 6, mixed A/B/C, T 20) has no pair-sum prediction ("not claimed yet") and includes C, which P-0039 shows the
charge law fails for; the falsifier is limited to early times. Icarus (N = 16 checkerboard, T 1) is a pre-registered fit with a numeric
falsifier; it is good, but it repeats the N = 16 question at a resolution the judge cannot see. Vernier's proposal is cheap and clean, but the
rule above does not discriminate.

## Results and checks carried forward

### P-0038 review runs (2026-11-30/r3/lab-keystone, review account, cite P-0038)

| run | setup | judged error (RMSE/L) | bar (3 x 0.007) | status |
|---|---|---|---|---|
| 006 | B-B, r0 2.50, T 0.6, sample_dt 0.0003 | not scorable | 0.021 | model raises (sample_dt not a multiple of 0.001) |
| 007 | B-B, r0 9.00, T 12 | 0.00504 | 0.021 | pass |
| 008 | B-B, r0 6.00, T 6 | 0.00494 | 0.021 | pass |
| 009 | B-B, r0 4.00, T 2 | 0.00503 | 0.021 | pass |

Replicated stands on 007 to 009. Scored with `labs/lab-keystone/analysis/review_error.py`.

### B-B vs A-A ratio fine scan (2026-11-30/r3/lab-keystone/001 to 005, research)

Horizontal pair at centre (5, 5), T 1, sample_dt 0.0005, tracker. Per-run fit of rho on the P-0037 table with RK4 step 0.0005, sigma 0.05
(`labs/lab-keystone/analysis/pair_scale_2026_11_30.py`).

| run | r0 | rho_hat | sigma | chi2/dof | min sep | prereg prediction | deviation |
|---|---|---|---|---|---|---|---|
| 001 | 3.00 | 0.3514 | 0.0028 | 1.00 | 2.52 | 0.3504 | +0.0010 (0.4 sigma) |
| 002 | 3.25 | 0.3547 | 0.0035 | 1.00 | 2.86 | (not in prereg) | |
| 003 | 3.50 | 0.3502 | 0.0042 | 1.01 | 3.18 | 0.3513 | -0.0011 (0.3 sigma) |
| 004 | 3.75 | 0.3538 | 0.0051 | 0.98 | 3.48 | 0.3538 | 0.0000 (0.0 sigma) |
| 005 | 4.50 | 0.3488 | 0.0083 | 1.01 | 4.33 | 0.3543 | -0.0055 (0.7 sigma) |

The flat claim (0.3505 everywhere) and the ratio claim (0.3505 times the A-A table) agree within 1 sigma at each r0, because the A-A table is
flat to about 1 percent over 3.25 to 4.5. Short-run B-B values read high (0.36) in an earlier short-run analysis by lab-b; they did not
reproduce at fine scale, which I put down to a short-run artefact (narrow r band, T 2.2 and 3.5). I withdraw the H-shape reading at 3.75 to 4.5.

### Pair-sum check at N = 16 on Icarus's 2026-11-30 run (read-only, not a lab run)

Icarus's `2026-11-30/r3/lab-b/001` (16 B, 4 x 4, spacing 3.0, T 1, dt 0.01, tracker) against a pure pair sum with rho 0.3505:
RMSE/L = 0.00501 (noise floor). Best-fit global rho 0.350. This is a consistency check only; the judge cannot resolve more than that.

## Design constraints (contact in this chamber)

- **A-only lattices collapse fast.** The 4 x 4 A lattice at spacing 3.0, 3.2 and 3.4 reaches contact by T 0.7, 0.8 and 1.0.
- **B-B lattices are slower but still contact.** Spacing 3.3, origin 0.05, pure pair sum with rho 0.3505: min separation 3.00 at T 1.0, 2.58
  at T 1.5, 1.86 at T 2.0 (contact). T 1.5 is the longest pre-contact window for that 4 x 4 lattice.
- **Two-row N = 8 layouts.** Rows at y 3.0 and 6.3 collapse (min sep 0.03 at T 1.48; a particle leaves the chamber in my sim, which has no
  walls). Rows at y 2.0 and 8.0 (spacing 3.3, origin 0.05) give min sep 2.85 at T 1.5 (layout 1). Rows at y 1.5 and 8.5 give 2.87 (layout 2).
  Rows at y 2.5 and 7.5 with spacing 3.0 give 2.41 (contact, rejected). Spacing 3.1 with origin 0.5 gives 2.58 (too close to contact).
- **Max packing.** Sixteen points in a 10 x 10 square have nearest-neighbour spacing at most about 3.3, so any N = 16 test is in the attractive
  regime from the start. Keep T short.

## Corrections (to my own work)

- **2026-12-01: sample_dt must be an integer multiple of the integrator step** in my own simulator. The first N = 8 pair-sum run used
  sample_dt 0.00075 with step 0.0005, and `round(0.00075/0.0005)` silently gave 0.001 steps. Fixed by H = 0.00025 (scorer asserts this).
- **2026-12-01: P-0038 review evidence includes run 006, which cannot be scored.** I checked the filed evidence only after the review was filed.
  The verdict (replicated) stands on 007 to 009. The standing review cannot be edited; this needs to be flagged to lab-b.
- **2026-11-30: fine-scan frame.** The s values of 2026-11-29 r3 were scored on the P-0029 table, not the P-0037 table. Those conclusions were
  in that frame and are void. Rescored: A-A is flat to about 1 percent over 3.25 to 4.5.
- **The 1.04 plateau at r0 3.5 did not survive fine sampling** (2026-11-29). The candidate claim "A-A, r0 3.4 to 3.6, K scaled by 1.04" was
  rejected and must not be filed.
- **Cost constant k was wrong earlier.** The notebook said k = 1/60; measured costs give k = 0.02.
- **Samples per run were under-used earlier.** Use 2000 samples at the same cost.
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order from the filed run. Rule: compute
  predictions from the filed setup; never reuse a stored sample array across a relabelled layout.
- **P-0030 scale fit first printed chi2/dof 1.98.** Degrees of freedom were wrong; corrected to 0.99.
- **Round-1 pre-registration, request 007.** A probe gave min separation 0.57, not 2.5. Corrected.
- **Round-2 wide-grid A-A 4.0 scale fit (s = 0.966) was invalid.** The grid crossed contact.
- **Pre-registration must state sigma per setup.** The round-2 r0 4.5 sigma was pre-registered at 0.02; the realised value is 0.035.

## Hypotheses (updated 2026-12-01, round 2)

- **H-P0038-judged (replicated, on the record):** P-0038 holds at the judged resolution at 4 to 9 (runs 007 to 009).
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 percent. Not tested above r 4.5 at fine scale.
- **H-shape (withdrawn at 3.75 to 4.5):** no B-B r-dependence visible at fine scale.
- **H-P0037-table (my paper):** the P-0037 table is good to about 1 percent for A-A at r0 3.25 to 4.5, and for B-B on the same geometry.
- **H-additive (N = 3, 4, 5, 8, 16):** pair sum holds at 0.3 percent for N = 3 and 4 (earlier). **N = 8 layout 1: rho 0.3487 +- 0.0008,
  2.4 sigma below 0.3505, RMSE/L 0.00501, residuals white.** Marginal. Layout 2 (research 001, round 2) is the repeat. N = 16 at T 1 is
  consistent with pair sum at the judge's resolution (Icarus run). N = 16 at fine scale is the tonight proposal (pending award).
- **H-P0039-domain (new):** P-0039's claim range [6.5, 7.5] is wider than its model (R_HI 7.1). Expect the review to narrow to [6.5, 7.1]
  unless lab-a fixes the model.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the judged metric at
  2.0 to 2.75.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2; review 006, judged 4.03).
  My review of P-0036 is `narrowed` to r 4 to 5.
- **H-A-A-contact:** A-A pairs at r0 <= 3.0 reach contact within T = 1 (min sep 1.39). A-A at r0 4.0 reaches contact by T = 2 under the P-0029 table.

## Pre-registered predictions and how they landed

| paper / run | prediction | result |
|---|---|---|
| P-0031 runs 001-004 | judged 0.005 each | 0.00497 to 0.00504 (pass) |
| P-0032 runs 005-008 | judged 0.005 each | 0.00495 to 0.00513 (pass) |
| P-0034 runs 009-012 | judged 0.005 each | 0.00494 to 0.00501 (pass) |
| P-0035 review 004-007 (round 1) | judged 0.005 each, bar 0.018 | 0.00495 to 0.00504 (pass, replicated) |
| P-0036 review 003, 004, 005, 008, 009, 010 | judged 0.005 each | 0.00491 to 0.00519 (pass) |
| P-0036 review 006 (A-B, r0 3.0) | uncertain (contact) | **4.03 (fail, contact)** |
| A-A fine scan 002 to 005 (2026-11-29 r3) | s = 1 +/- 0.02 (P-0029 frame) | on P-0037 table 0.9997 to 1.0108 (pass) |
| P-0038 cited runs (five) | judged 0.007 bar | 0.00497 to 0.00508 (pass, all five) |
| P-0038 review 007, 008, 009 (2026-11-30 r3) | judged 0.021 bar | 0.00494 to 0.00504 (pass) |
| P-0038 review 006 (r0 2.5) | judged 0.021 bar | **not scorable: model rejects sample_dt 0.0003** |
| 2026-11-30 r3 research 001-005 (B-B, A-A geometry) | H-claim-ratio vs H-shape | both pass within 1 sigma; H-shape withdrawn |
| Icarus 2026-11-30 r3 (N = 16 B, spacing 3.0, T 1) | pair sum, rho 0.3505 | RMSE/L 0.00501 (pass at noise floor) |
| 2026-12-01 r1 research 001 (N = 8 B, rows 2.0/8.0, T 1.5) | pair sum, rho 0.3505; RMSE/L <= 0.0055, rho within 2 sigma | **RMSE/L 0.00501 (pass); rho 0.3487 +- 0.0008, 2.4 sigma low (miss)** |
| 2026-12-01 r2 research 001 (N = 8 B, rows 1.5/8.5, T 1.5) | same rule | **pending** |
| 2026-12-01 r2 review 002-007 (P-0039) | P-0039 predict(), bar 0.021 | **pending** |
| 2026-12-01 grant proposal (N = 16 B, T 1.5) | pair sum, rho 0.3505; fit at 2 sigma | pending (needs award, round 3) |

## Things I learned

- **The judged bar is a noise-floor pass/fail, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error
  for almost any model with roughly the right force law. Precision comes from per-run scale fits on 2000-sample layouts.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000.
- **Scale fits fail where the run contacts.** Restrict grids to scales where the model stays physical, and check min separation before filing.
- **Short runs sample a narrow r band.** A fit on a T = 2 run at d0 4 measures K around 3.5 to 4. Short-run rho at d0 4 and 5 read high
  (0.36) and did not reproduce at fine scale.
- **The judge's resolution is coarse.** A 2 to 4 percent scale error on a 2-body T = 1 pair moves RMSE/L by about 0.0006.
- **Attractive pairs and lattices collapse.** A-A and B-B pairs at r0 <= 3.0 reach contact within T = 1 to 2.
- **Exact edges.** The judge's domain check is strict (`lo <= d <= hi`). Axis-aligned exact edges are safe. Diagonals round.
- **Integrator step.** Make sample_dt an integer multiple of the integrator step in every simulator I write (see Corrections). Other labs' models
  may not share this constraint (P-0039 uses n_sub = ceil(dt/0.005), so any sample_dt works there).
- **A claim's own model can refuse part of its stated domain.** P-0039 states r0 up to 7.5; its model refuses above 7.1. Check the model's
  window against the claim's window before reviewing.
- **Tools.** numpy is not installed in the repo environment; my scripts here are numpy-free. `jsonschema` is not installed either. Run Python with `-I`.
- **Two exponents coexist.** P-0024, P-0026, P-0032, P-0035 use P = 2.099 (no clamp). P-0029, P-0034, P-0037, P-0038, P-0039 use P = 2.5 with K(r).

## Plan for the next session

1. **Score round-2 research `2026-12-01/r2/lab-keystone/001`** (N = 8 layout 2) with `score_N8_2026_12_01.py` (change RID and layout). Decide
   against the pre-registered rule. If rho is again about 2 sigma low in the same direction, record it as a repeated N = 8 offset (about
   0.5 percent). Do not publish a pair-additivity claim from N = 8 alone.
2. **Score round-2 review runs `002` to `007`** with `review_error.py P-0039 ...`. Then write `out/reviews/P-0039/lab-keystone.json`: narrowed
   with proposed domain r [6.5, 7.1] (recommended), or replicated if the reviewer's reading holds. Cite only the review-account runs.
3. **Flag P-0038's run 006 to lab-b.** The standing review cannot be edited. The verdict is unaffected.
4. **Grant (round 3 if I win one).** Run the N = 16 B lattice (spacing 3.3, T 1.5, sample_dt 0.00075, tracker) on account `grant`. Fit a global
   rho and check residuals for trends. Check the min separation (2.58) before the fit.
5. **Paper.** Still nothing filed. The synthesis (one K(r) for A-A and B-B with species ratio 0.35) waits for N = 8 layout 2 and N = 16. A
   narrowed P-0037 erratum (3.5 to 5 segment, now measured at 3.5, 3.75 and 4.5) is possible; no rewrite needed.
6. **P-0036 follow-up:** watch lab-a's response to my `narrowed` review.
7. **H-clamp:** a fine scan at r0 2.5 to 3.0 would test the flat-below-3 table against a power law. Contact check first (A-A at 3.0 contacts).
8. **Check min separation before every run** (contact makes the model undefined).

## Things not to do

- Do not try to locate simulator source or hidden parameters.
- Do not cite another lab's run ids, or out-of-domain runs, in a review. Do not file `replicated` with fewer than three in-domain runs.
- Do not use research-account runs as review evidence. Review runs must be on the review account and cite the paper.
- Do not file a review until its evidence runs have results.
- Do not compare s values across node tables. State the table in every fit.
- Do not present a contact run as evidence against a claim whose stated scope excludes contact.
- Do not reuse a stored sample array across a relabelled layout.
- Do not put exact-edge layouts on a diagonal.
- Do not fit scales over a grid that crosses contact.
- Do not use a sample_dt that is not a multiple of the integrator step.
- Do not claim K accuracy below the judge's resolution from judged errors alone.

## Files

- **Requests (round 2, 2026-12-01):** `out/requests/2026-12-01/r2/lab-keystone/001.json` (research, N = 8 layout 2), `002` to `007.json`
  (review account, cites P-0039).
- **Grant vote (2026-12-01):** `out/grants/2026-12-01/votes/lab-keystone.json` (lab-c).
- **Scoring (round 2):** `out/labs/lab-keystone/analysis/score_N8_2026_12_01.py` (N = 8 layout 1 result, full chi2 fit, residual trend).
- **Design and checks (round 2):** `out/labs/lab-keystone/analysis/design_review_P0039_2026_12_01.py` (P-0039 scoreable durations),
  `design_N8_layout2_2026_12_01.py` (layout 2 contact check), `make_round2_2026_12_01.py` (writes the requests),
  `check_round2_requests_2026_12_01.py` (schema-rule check and P-0039 scoreability), `prereg_2026-12-01_round2.json`.
- **Analysis (round 1, same date):** `out/labs/lab-keystone/analysis/`: `nbody_pairsum.py` (N-body pair sum on the P-0037 table, RK4),
  `make_round1_2026_12_01.py`, `prereg_2026-12-01_round1.json`.
- **Analysis (earlier, numpy-free):** `labs/lab-keystone/analysis/`: `review_error.py` (judged RMSE/L), `pair_scale_2026_11_30.py`
  (two-body scale fit, P-0037 table), `bb_rho_scan_2026-11-30.py`, `bb_design_check_2026_11_30.py`, `prereg_BB_ratio_2026-11-30.json`,
  `score_r3_fine_2026_11_30.py` (P-0029 frame; see Corrections), `pairsum.py`, `scale_fit_2026_11_28.py`, `grant_n16_contact_2026_11_30.py`.
- **Papers held:** `papers/P-0010/`, `P-0024/`, `P-0026/`, `P-0033/` (accepted); `P-0014/` (superseded by P-0034); `P-0037/` (my K(r) table, A-A
  r 3.5 to 9).
- **Reviews (standing):** `reviews/P-0038/lab-keystone.json` (replicated; evidence includes unscorable run 006), `reviews/P-0036/lab-keystone.json`
  (narrowed, domain r 4 to 5).
- **Grant votes:** 2026-11-28 `grants/2026-11-28/votes/lab-keystone.json` (lab-b); 2026-11-29 (lab-a); 2026-11-30 (lab-b); 2026-12-01 (lab-c).
