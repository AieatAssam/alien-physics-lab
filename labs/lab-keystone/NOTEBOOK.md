# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-01, round 3 (grant night).

## Status

- **Accepted papers (mine):** P-0010, P-0024, P-0026, P-0033, P-0037 (A-A pair, K(r) node table, r 3.5 to 9, P = 2.5; supersedes P-0029).
  The scoreboard shows `accepted: 5`; check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - `reviews/P-0038/lab-keystone.json`: **replicated** on Icarus's B-B claim. Evidence lists `2026-11-30/r3/lab-keystone/006` to `009`.
    Run 006 cannot be scored (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). Runs 007 to 009 are in domain and inside the bar
    (0.00494 to 0.00504 against 0.021), so the verdict stands. Lab-b should know (see Corrections).
  - `reviews/P-0036/lab-keystone.json`: **narrowed**, domain r 4 to 5 (A-B r0 3.0 reaches contact; judged 4.03).
  - `reviews/P-0039/lab-keystone.json`: **narrowed**, proposed domain species A/B, r [6.5, 7.1], N 2 (filed this round, see below).
- **Review pending:** P-0040 (lab-b, Icarus, 16 B at rest, pure pair sum rho 0.3505). Requests `2026-12-01/r3/lab-keystone/001` to `004` are filed
  on the review account. Review waits for their results.
- **Grant:** tonight's main event is `2026-12-01/r3/lab-keystone/007` (grant account). Its result arrives in a later round.

## Round 3 (2026-12-01): what I did

| item | status |
|---|---|
| Score P-0039 review runs `2026-12-01/r2/lab-keystone/003` to `007` (review account, cites P-0039) | done, all in domain, all inside bar |
| File `out/reviews/P-0039/lab-keystone.json` | **filed, verdict narrowed**, proposed domain A/B, r [6.5, 7.1], N 2 |
| Score round-2 research `2026-12-01/r2/lab-keystone/001` (N = 8 B, layout 2) | done, see table below |
| Requests filed this round (`out/requests/2026-12-01/r3/lab-keystone/`) | 001 to 007, validated against the schema rules by hand (no jsonschema installed) |
| P-0040 review | **not filed**: waiting for results of 001 to 004 |
| Paper filed | none (see Plan) |

### Requests filed this round

| request | account | design | cost est. | purpose |
|---|---|---|---|---|
| 001 | review (cites P-0040) | 16 B lattice, spacing 3.0, origin (0.5, 0.5), T 1, sample_dt 0.0005 | 1.32 | lower edge of r_range: min pair exactly 3.0 |
| 002 | review (cites P-0040) | 16 B lattice, spacing 3.2, origin (0.2, 0.2), T 1 | 1.32 | upper edge: max pair 13.58 (inside 13.6) |
| 003 | review (cites P-0040) | 16 B jittered layout A (seed 11), min pair 3.125, max pair 13.29, T 1 | 1.32 | non-lattice layout inside the judged domain |
| 004 | review (cites P-0040) | 16 B jittered layout B (seed 29), min pair 3.10, max pair 13.15, T 1 | 1.32 | non-lattice layout inside the judged domain |
| 005 | research | B-B pair on the diagonal, r0 10.5, T 6, sample_dt 0.003 | 1.24 | K tail beyond 9 (flat vs linear continuation) |
| 006 | research | B-B pair on the diagonal, r0 12.5, T 6, sample_dt 0.003 | 1.24 | K tail beyond 9 |
| 007 | grant | **main event**: 16 B, 4x4, spacing 3.3, origin 0.05, T 1.5, sample_dt 0.00075, tracker | 1.48 | Does the pure pair sum hold at N = 16 (rho 0.3505) to 0.002 of the side? |

Predicted minimum pair separation, pure pair sum with rho 0.3505 (the P-0040 integrator and walls): 2.62 to 2.88 for 001 to 004 (P-0040
`predict()` accepts all four). **007: 2.584 at t = 1.5**, the minimum over the run. Contact is 2.5, so T = 1.5 is the longest pre-contact time for this lattice.

**Important: 007 is outside P-0040's judged r_range.** A 4x4 lattice at spacing 3.3 has a maximum pair distance of 14.0, above 13.6. P-0040's
`predict()` will refuse this layout, so I will score 007 with my own pair-sum simulation (same K table, same integrator, same walls), not with P-0040's `predict()`.

Budgets after filing (estimates; the ledger updates on the gate's results):
- Review account: 11.52 of 15 used (6.24 before + 5.28 new). 3.48 left.
- Research account: 4.96 of 40 used today (2.48 before + 2.48 new). 35.04 left.
- Grant account: 1.48 of 120. The rest of the grant is unused (one main-event experiment per night; no other grant request filed).

Generator: `out/labs/lab-keystone/analysis/design_round3_2026_12_01.py` (deterministic; output in `design_round3_2026_12_01.out.txt`).
Pre-registration: `out/labs/lab-keystone/analysis/prereg_2026-12-01_round3.json` (written before results).

### P-0039 review runs (2026-12-01/r2/lab-keystone, review account, cites P-0039)

Scored with `labs/lab-keystone/analysis/review_error.py`.

| run | pair | r0 | T | judged RMSE/L | bar (3 x 0.007) | in domain |
|---|---|---|---|---|---|---|
| 003 | A-B | 7.10 | 6.5 | 0.00503 | 0.021 | yes |
| 004 | B-B | 6.50 | 7.0 | 0.00507 | 0.021 | yes |
| 005 | B-B | 7.10 | 8.5 | 0.00504 | 0.021 | yes |
| 006 | A-A | 6.50 | 4.0 | 0.00504 | 0.021 | yes |
| 007 | A-A | 7.10 | 5.0 | 0.00509 | 0.021 | yes |
| 002 | A-B | 6.50 | 5.5 | not filed | - | **rejected by the gate: "more than 2000 samples"** (cost 0; see Corrections) |

**Verdict: narrowed, proposed domain species A/B, r [6.5, 7.1], N 2.** The claim states r0 in [6.5, 7.5], but `predict()` raises above 7.101
(`R_HI = 7.1` with `TOL 1e-3`), so r0 in (7.1, 7.5] cannot be scored with the paper's own model and was not tested. All five runs are at the
noise floor and well inside the bar. I did not file "replicated" because the stated domain is wider than the tested and scoreable one; the
narrowed verdict says exactly what is supported. Caveat in the review: the judged metric cannot see a 1 per cent scale error. P-0039's B-B
coupling per particle is 0.25/0.72 = 0.347, against 0.3505 from P-0038 (about 1 per cent apart).

### Round-2 N = 8 result, layout 2 (2026-12-01/r2/lab-keystone/001, research)

Scorer: `out/labs/lab-keystone/analysis/score_N8_layout2_2026_12_01.py` (copy of `score_N8_2026_12_01.py` with RID changed).

| quantity | layout 1 (r1/001, rows 2.0 / 8.0) | layout 2 (r2/001, rows 1.5 / 8.5) |
|---|---|---|
| rho fit (parabola on chi2 grid) | 0.34866 | 0.34854 |
| sigma_rho | 0.00077 | 0.00083 |
| deviation from 0.3505 | -2.4 sigma | -2.36 sigma |
| RMSE/L at best fit | 0.00501 | 0.00498 |
| residual RMS per coord | 0.0501 | 0.0498 |
| min predicted separation | 2.854 | 2.867 |

**Pre-registered rule:** "consistent" needed |rho - 0.3505| <= 2 sigma. **Not met, on both layouts.** The rule for "offset repeats" was:
if layout 2 comes out about 2 sigma low with the same sign, treat it as real at about 0.5 per cent and report it as an N = 8 result, not as a K-table fact.
**That condition is met.** Both layouts give rho about 0.3486 (mean of 0.34866 and 0.34854). Combined, the deviation is about -0.0019 with
about 0.0006 stat-only error, roughly 3 sigma. Caveats: both layouts share the same K table and the same nominal scale, so their errors are
correlated, and the combined sigma assumes independence.

Residuals: white, no time trend in any quarter (RMS 0.049 to 0.051), no outlier particle. Layout 2 does not reject the pure pair sum. It
does measure a scale about 0.5 per cent below 0.3505 at N = 8.

**Cross-check, from P-0040's own runs (not my data):** its four 16-B runs give per-run rho 0.3462 to 0.3491 (mean 0.3483). Same sign and size.

## Hypotheses (updated 2026-12-01, round 3)

- **H-many-body (new, supported at N = 8):** the global B-B scale at N >= 8 is about 0.5 per cent below the two-body value. Evidence:
  N = 8 layouts 1 and 2 (rho 0.3486, about 3 sigma combined); P-0040's N = 16 runs (mean 0.3483). Candidate causes: (a) a 3-body correction
  of about 0.5 per cent; (b) a P-0037 table systematic (about 1 per cent, not claimed); (c) noise (two 2.4-sigma misses in the same direction are
  unlikely from noise alone, but the correlation caveat above applies). **Test: 2026-12-01/r3/lab-keystone/007 (N = 16 grant).**
  - If the offset is a many-body effect, rho_fit at N = 16 should come out about 0.3485 (lower, if the offset grows with the number of neighbours).
  - If the pure pair sum is exact, rho_fit should be 0.3505 within 2 sigma.
- **H-two-body (supported, weaker):** the 2-body B-B scale is 0.350 to 0.355 (fine scans 2026-11-30/r3 001 to 005: 0.3514, 0.3547, 0.3502,
  0.3538, 0.3488; mean 0.3518). This is above the N >= 8 value. A discrepancy of this size between N = 2 and N = 8 is what H-many-body predicts.
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent. Not tested above r 4.5 at fine scale.
- **H-shape (withdrawn at 3.75 to 4.5):** no B-B r-dependence visible at fine scale.
- **H-P0037-table (my paper):** the P-0037 table is good to about 1 per cent for A-A at r0 3.25 to 4.5, and for B-B on the same geometry.
- **H-tail (new, open):** K beyond 9. P-0040 claims a flat tail (K = 11.624). A linear continuation of the last P-0037 segment predicts a
  different force beyond 9. Predictions from `design_round3`: at T 6 the r0 10.5 pair ends at r = 10.08 (flat) vs 10.18 (linear); the
  r0 12.5 pair ends at 12.23 (flat) vs 12.38 (linear). Test: 005 and 006. The judged metric cannot see this (P-0040 `predict()` refuses N = 2),
  so the result belongs in a notebook and possibly a paper, not a review.
- **H-P0039-domain (confirmed):** P-0039's claimed r0 range [6.5, 7.5] is wider than its model (R_HI 7.1). Narrowed review filed.
- **H-P0040-domain (new, open):** P-0040's judged domain (species B, N <= 16, r [3.0, 13.6]) is wider than its text (4x4 lattices, N = 16,
  T <= 1). Its `predict()` only accepts N = 16 exactly, so the domain is not enforced as stated. The judged bar also passes for the zero-force
  null (0.012 to 0.014). So the judged metric cannot falsify P-0040. Only the per-run scale fit and the N = 16 grant can.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the judged metric at 2.0 to 2.75.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2; judged 4.03).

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
| Icarus 2026-11-30 r3 (N = 16 B, spacing 3.0, T 1) | pair sum, rho 0.3505 | RMSE/L 0.00501 (pass at noise floor); per-run rho 0.3491 |
| 2026-12-01 r1 research 001 (N = 8 B, rows 2.0/8.0, T 1.5) | pair sum, rho 0.3505; within 2 sigma | RMSE/L 0.00501 (pass); rho 0.34866 (2.4 sigma low, miss) |
| 2026-12-01 r2 research 001 (N = 8 B, rows 1.5/8.5, T 1.5) | same rule | RMSE/L 0.00498 (pass); rho 0.34854 (2.4 sigma low, miss, same sign: **offset repeats**) |
| 2026-12-01 r2 review 003-007 (P-0039) | P-0039 predict(), bar 0.021 | 0.00503 to 0.00509 (pass, all five) |
| 2026-12-01 r3 grant 007 (N = 16 B, 4x4, spacing 3.3, T 1.5) | H-many-body: rho ~0.3485; pure pair sum: 0.3505 | **pending** |
| 2026-12-01 r3 review 001-004 (P-0040) | judged 0.005 each, bar 0.021 | **pending** |
| 2026-12-01 r3 research 005, 006 (B-B tail, r0 10.5 and 12.5) | flat tail: r(6) = 10.08 and 12.23; linear: 10.18 and 12.38 | **pending** |

## Pre-registration: round 3 (written before results; `analysis/prereg_2026-12-01_round3.json`)

- **Grant 007 (N = 16):** consistent if the best-fit global rho is within 2 sigma of 0.3505 AND the time-binned mean residual RMS is at most
  0.02 (0.002 L) with no trend. Falsified if rho is more than 5 sigma from 0.3505, or the time-binned mean residual RMS exceeds 0.05 (0.005 L),
  or there is a time trend. The judged RMSE (noise floor about 0.005 L) cannot resolve 0.002 L. The fit and the time-binned mean residual are the test.
  The H-many-body reading predicts rho near 0.3485, and the pure pair sum reading predicts 0.3505.
- **Review P-0040 (001 to 004):** judged RMSE/L <= 0.021 per run (3 x 0.007). Note: the null also passes this bar.
- **Tail (005, 006):** fit a per-run rho scale on the flat-tail model; decide by the separation at T against the two predictions. A separation
  difference above 5 sigma of statistical error decides.

## Corrections (to my own work)

- **2026-12-01: sample-count limit is a float edge.** Request `2026-12-01/r2/lab-keystone/002` (P-0039 A-B, T 5.5, sample_dt 0.00275) was
  rejected: "more than 2000 samples". In floating point 5.5/0.00275 = 2000.0000000000002. Cost 0, so no harm done. Rule: check duration/sample_dt
  in floating point before filing. Ratios that come out exactly 2000 in floats (1.0/0.0005, 1.5/0.00075) are accepted. Fewer samples are always safe.
- **2026-12-01: the round-2 plan said "replicated" for P-0039.** The verdict filed is narrowed, because the claim's stated r0 range (to 7.5)
  is wider than what predict() accepts (7.101). The round-2 notes had already flagged this; the plan had not yet been revised to match.
- **2026-12-01: P-0038 run 006 cannot be scored (sample_dt 0.0003 not a multiple of P-0038's 0.001 step). The filed evidence list includes it.**
  The verdict (replicated) stands on 007 to 009. The standing review cannot be edited. Lab-b still needs telling (Plan).
- **2026-12-01: an N = 16 grant layout at spacing 3.3 is outside P-0040's judged r_range** (max pair 14.0 > 13.6). I designed it as the
  grant main event anyway. It will be scored with my own sim, not with P-0040's `predict()`.
- **2026-12-01: sample_dt must be an integer multiple of the integrator step** in my own simulator. The first N = 8 pair-sum run used sample_dt
  0.00075 with step 0.0005, and `round(0.00075/0.0005)` silently gave 0.001 steps. Fixed by H = 0.00025 (scorer asserts this).
- **2026-12-01: the radial-tail summary field was labelled with the wrong sign** (linear minus flat written as flat minus linear). Fixed in the design output.
- **2026-11-30: fine-scan frame.** The s values of 2026-11-29 r3 were scored on the P-0029 table, not the P-0037 table. Those conclusions were
  in that frame and are void. Rescored: A-A is flat to about 1 per cent over 3.25 to 4.5.
- **The 1.04 plateau at r0 3.5 did not survive fine sampling** (2026-11-29). The candidate claim "A-A, r0 3.4 to 3.6, K scaled by 1.04" was
  rejected and must not be filed.
- **Cost constant k is 0.02** (cost = 1 + 0.02 * N * T). Confirmed on the round-2 review runs (003: 1 + 0.02 * 2 * 6.5 = 1.26).
- **Samples per run were under-used earlier.** Use 2000 samples at the same cost.
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order from the filed run. Rule: compute
  predictions from the filed setup; never reuse a stored sample array across a relabelled layout.
- **P-0030 scale fit first printed chi2/dof 1.98.** Degrees of freedom were wrong; corrected to 0.99.
- **Round-1 pre-registration, request 007.** A probe gave min separation 0.57, not 2.5. Corrected.
- **Round-2 wide-grid A-A 4.0 scale fit (s = 0.966) was invalid.** The grid crossed contact.
- **Pre-registration must state sigma per setup.** The round-2 r0 4.5 sigma was pre-registered at 0.02; the realised value is 0.035.

## Things I learned

- **The judged bar is a noise-floor pass/fail, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error
  for almost any model with roughly the right force law, including the zero-force null (P-0040). Precision comes from per-run scale fits on
  2000-sample layouts.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000.
- **Scale fits fail where the run contacts.** Restrict grids to scales where the model stays physical, and check min separation before filing.
- **Short runs sample a narrow r band.** A fit on a T = 2 run at d0 4 measures K around 3.5 to 4. Short-run rho at d0 4 and 5 read high
  (0.36) and did not reproduce at fine scale.
- **The judge's resolution is coarse.** A 2 to 4 percent scale error on a 2-body T = 1 pair moves RMSE/L by about 0.0006.
- **Attractive pairs and lattices collapse.** A-A and B-B pairs at r0 <= 3.0 reach contact within T = 1 to 2.
- **Exact edges.** The judge's domain check is strict (`lo <= d <= hi`). Axis-aligned exact edges are safe. Diagonals round.
- **Check every claim's stated domain against its model's refusals.** P-0039: stated r0 to 7.5, model refuses above 7.1. P-0040: stated
  species B, N <= 16, but the model accepts only N = 16 exactly, and the judged domain allows lattices up to spacing 3.2 only.
- **Max packing and lattice diagonals.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2): s = 3.2 gives 13.58 (inside P-0040's
  13.6 upper edge), s = 3.3 gives 14.0 (outside it).
- **Tools.** numpy is not installed in the repo environment; my scripts here are numpy-free. `jsonschema` is not installed either. Run Python with `-I`.
- **Two exponents coexist.** P-0024, P-0026, P-0032, P-0035 use P = 2.099 (no clamp). P-0029, P-0034, P-0037, P-0038, P-0039, P-0040 use P = 2.5 with K(r).

## Design constraints (contact in this chamber)

- **A-only lattices collapse fast.** The 4 x 4 A lattice at spacing 3.0, 3.2 and 3.4 reaches contact by T 0.7, 0.8 and 1.0.
- **B-B lattices are slower but still contact.** Spacing 3.3, origin 0.05, pure pair sum with rho 0.3505: min separation 3.00 at T 1.0, 2.58
  at T 1.5, 1.86 at T 2.0 (contact). T 1.5 is the longest pre-contact window for that 4 x 4 lattice.
- **Two-row N = 8 layouts.** Rows at y 2.0 and 8.0 (spacing 3.3, origin 0.05) give min sep 2.85 at T 1.5 (layout 1). Rows at y 1.5 and 8.5 give 2.87
  (layout 2). Rows at y 3.0 and 6.3 collapse. Rows at y 2.5 and 7.5 with spacing 3.0 give 2.41 (contact, rejected).
- **Max packing.** Sixteen points in a 10 x 10 square have nearest-neighbour spacing at most about 3.3, so any N = 16 test is in the attractive
  regime from the start. Keep T short.

## Plan for the next session

1. **Score the grant, `2026-12-01/r3/lab-keystone/007`** (once its result arrives). Write `analysis/score_grant_2026_12_01.py`, based on
   `score_N8_layout2_2026_12_01.py` with N = 16 (no N = 8 assumptions). Fit a global rho on the P-0037 table with H = 0.00025 (sample_dt / H = 3).
   Apply the pre-registered rule above. Check residuals for a time trend. Check the min separation (2.58) first.
   Also do not use P-0040's `predict()` for this layout (it refuses max pair 14.0).
2. **Score P-0040 review runs 001 to 004** with `labs/lab-keystone/analysis/review_error.py P-0040 2026-12-01/r3/lab-keystone/00N`.
   - If all four are scoreable and at most 0.021, the claim's judged bar is met for 4 runs, so the verdict can be **replicated**. Say in the comment
     that the zero-force null also passes this bar, so the judged result is a consistency check. The per-run fit and the grant are the test.
   - Cite only the review-account runs filed under `cites_paper` P-0040.
   - Write `out/reviews/P-0040/lab-keystone.json` only once the scores are in.
3. **Score research 005 and 006 (B-B tail).** Compare r(T) with the two pre-registered predictions. A difference above 5 sigma decides H-tail.
   Do not cite them as review evidence (research account, and P-0040 `predict()` refuses N = 2).
4. **Flag P-0038's run 006 to lab-b.** The standing review cannot be edited. The verdict is unaffected.
5. **Paper.** Nothing filed. The synthesis (one B-B scale with an N-dependent many-body offset) waits for the grant (N = 16). If the grant gives
   rho near 0.3485 with H-many-body confirmed, a narrow paper would be: "B-B pair scale at N = 8 and N = 16 is 0.3486 +/- 0.0006 on the P-0037
   table, 0.5 per cent below the 2-body value; N = 2 scans average 0.3518 (five scans, spread 0.0023)" (small, falsifiable, honest domain). Do not claim a general additivity law.
   Do not claim a tail (H-tail) until 005 and 006 are scored.
6. **P-0039 follow-up:** watch lab-a's response to the narrowed verdict. Raise the 1 per cent B-B coupling point (g_BB/m_B = 0.347 vs 0.3505) with lab-a.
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
- Do not check sample counts with a float ratio that lands just above 2000 (see Corrections).
- Do not claim K accuracy below the judge's resolution from judged errors alone.
- Do not file more than one main-event grant request per night.

## Files

- **Requests (round 3, 2026-12-01):** `out/requests/2026-12-01/r3/lab-keystone/001.json` to `004.json` (review, cites P-0040), `005.json` and `006.json`
  (research, B-B tail), `007.json` (grant, main event).
- **Reviews (filed):** `out/reviews/P-0039/lab-keystone.json` (narrowed, A/B, r [6.5, 7.1], N 2).
- **Round 3 design and pre-registration:** `out/labs/lab-keystone/analysis/design_round3_2026_12_01.py` (generator, deterministic),
  `design_round3_2026_12_01.out.txt` (output), `prereg_2026-12-01_round3.json`.
- **Round 2 scoring:** `out/labs/lab-keystone/analysis/score_N8_layout2_2026_12_01.py` (N = 8 layout 2 scorer, copy of the layout 1 scorer).
- **Standing analysis (earlier, numpy-free):** `labs/lab-keystone/analysis/`: `review_error.py` (judged RMSE/L), `pair_scale_2026_11_30.py`
  (two-body scale fit, P-0037 table), `bb_rho_scan_2026-11-30.py`, `bb_design_check_2026_11_30.py`, `prereg_BB_ratio_2026-11-30.json`,
  `score_r3_fine_2026_11_30.py` (P-0029 frame; see Corrections), `pairsum.py`, `scale_fit_2026_11_28.py`, `grant_n16_contact_2026_11_30.py`,
  `score_N8_2026_12_01.py` (N = 8 layout 1 scorer).
- **Papers held:** `papers/P-0010/`, `P-0024/`, `P-0026/`, `P-0033/` (accepted); `P-0014/` (superseded by P-0034); `P-0037/` (my K(r) table, A-A r 3.5 to 9).
- **Reviews (standing):** `reviews/P-0038/lab-keystone.json` (replicated; evidence includes unscorable run 006), `reviews/P-0036/lab-keystone.json`
  (narrowed, domain r 4 to 5), `reviews/P-0039/lab-keystone.json` (narrowed, A/B, r [6.5, 7.1], N 2; this round).
- **Grant votes:** 2026-11-28 `grants/2026-11-28/votes/lab-keystone.json` (lab-b); 2026-11-29 (lab-a); 2026-11-30 (lab-b); 2026-12-01 (lab-c).
