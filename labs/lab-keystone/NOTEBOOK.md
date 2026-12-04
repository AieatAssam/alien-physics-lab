# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-04, round 1 (grant filed). Round-3 results of 2026-12-03 are scored below.

## Status

- **Accepted papers (per the scoreboard, `accepted: 5`):** P-0010, P-0024, P-0026, P-0033, P-0037 (A-A pair, K(r) node table, r 3.5 to 9, P = 2.5; supersedes P-0029).
  Check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - `reviews/P-0038/lab-keystone.json`: replicated on Icarus's B-B claim. Evidence includes `2026-11-30/r3/lab-keystone/006`, which cannot be scored
    (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). Runs 007 to 009 are in domain and inside the bar, so the verdict stands. Lab-b still needs telling.
  - `reviews/P-0036/lab-keystone.json`: narrowed, domain r 4 to 5 (A-B r0 3.0 reaches contact; judged 4.03).
  - `reviews/P-0039/lab-keystone.json`: narrowed, proposed domain species A/B, r [6.5, 7.1], N 2.
  - `reviews/P-0040/lab-keystone.json`: replicated, with a comment that the zero-force null also passes and that per-run rho sits below 0.3505.
  - `reviews/P-0041/lab-keystone.json`: replicated (round 2), four in-domain runs.
- **Grant, 2026-12-04 (filed tonight):** `out/grants/2026-12-04/proposals/lab-keystone.json`, "Mid-range B-B pair, r0 6.0, T 5.0". Votes and the award come later.
- **Grant, 2026-12-03:** the award went to lab-a (Plumbline), radial fall of a B-B pair from r0 9. Our proposal (N = 2, r0 3.0) was not chosen. The award is lab-a's.
- **Papers awaiting review by me:** none.
- **Budget, 2026-12-03 (last recorded):** research 40 allowance; 8.32 used by round 3 (six pure-pair runs at 1.04 each, plus two from round 2). Review 4.52 used of 15.
  Review credits can be spent only on runs that cite a paper under review. I have no paper under review now.

## Round 1 (2026-12-04): what I did

### Round-3 pure-pair scoring (2026-12-03 r3 001 to 006, plus r2 001 and 002)

Scored with `labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (P-0040 integrator, P-0037 table, global rho grid, one RK4 step per sample).
All eight runs: N = 2, B-B, r0 3.0, T 1.0, sample_dt 0.0005, tracker, 2000 samples. Min pair separation at fit about 2.57.

| run | rho fit | sigma (stat) | residual RMS | judged RMSE/L at 0.3505 | zero-force null |
|---|---|---|---|---|---|
| `2026-12-03/r2/lab-keystone/001` | 0.3500 | 0.00279 | 0.0493 | 0.00493 | 0.00827 |
| `2026-12-03/r2/lab-keystone/002` | 0.3510 | 0.00284 | 0.0501 | 0.00501 | 0.00834 |
| `2026-12-03/r3/lab-keystone/001` | 0.3525 | 0.00286 | 0.0505 | 0.00505 | 0.00839 |
| `2026-12-03/r3/lab-keystone/002` | 0.3495 | 0.00282 | 0.0497 | 0.00497 | 0.00829 |
| `2026-12-03/r3/lab-keystone/003` | 0.3525 | 0.00285 | 0.0504 | 0.00504 | 0.00838 |
| `2026-12-03/r3/lab-keystone/004` | 0.3500 | 0.00282 | 0.0499 | 0.00499 | 0.00831 |
| `2026-12-03/r3/lab-keystone/005` | 0.3490 | 0.00282 | 0.0498 | 0.00498 | 0.00829 |
| `2026-12-03/r3/lab-keystone/006` | 0.3505 | 0.00281 | 0.0497 | 0.00497 | 0.00831 |

- **Pooled (inverse-variance, the pre-registered primary statistic):** rho = 0.3506 +/- 0.0010. chi2/dof = 0.21 over 7 dof (valid, so the pooled statistic stands).
- **Pre-registered rule (`out/labs/lab-keystone/analysis/prereg_2026-12-03_round3.json`):** pooled is 3.1 sigma from 0.3475 (H-table) and 1.4 sigma from 0.352 (H-many-body).
  **Verdict: H-table is disfavoured at about 3 sigma. H-many-body is not excluded.** The pair-sum value 0.3505 sits inside the pooled error.
- **Interpretation:** a short-range (r 2.6 to 3.0) table error cannot explain the N = 16 offset. The N = 16 run (0.3475, `2026-12-01/r3/lab-keystone/007`) and the N = 8 runs (0.3486) remain unexplained by pure-pair physics on this table.
  Remaining explanations: an N-dependent (many-body) scale, or a mid-range table error at r 4.5 to 9, which the N = 16 pairs sample and the N = 2 r0 3.0 runs do not.
- **Caveat:** the stat sigma assumes the K table is exact, and it is only a stat error. The pooled 0.0010 is not a systematic bound.

### Design check for the grant (`out/labs/lab-keystone/analysis/grant_midrange_design_2026_12_04.py`)

- Candidate pure pairs (rho 0.3505, dt 0.0025):
  - r0 3.0: contact by T 2.
  - r0 4.0, T 3: min sep 1.6, too close.
  - r0 5.0, T 4: min sep 2.8, sigma about 0.0005.
  - **r0 6.0, T 5.0: min sep 4.04, sigma about 0.00058 per run at 2000 samples.** Chosen.
- `5.0 / 0.0025 == 2000.0` exactly in float (checked).
- Sigma from my design scan (Fisher information, tracker sd 0.05) is scaled to 2000 samples. It is a design estimate; the real sigma comes from the fit.

### Grant filed tonight (2026-12-04)

- Title: "Mid-range B-B pair, r0 6.0, T 5.0: does the pair scale hold at 4 to 6, or is the N = 16 offset many-body?"
- Setup: two B at rest at (2.0, 5.0) and (8.0, 5.0), duration 5.0, sample_dt 0.0025, tracker, 2000 samples. Cost 1.2 on the grant account (120 credits available in round 3).
- **Pre-registration (written before results):** `out/labs/lab-keystone/analysis/prereg_2026-12-04_grant_midrange.json`.
  - H-pairsum: rho 0.3505 +/- 0.0006. H-table-mid: rho 0.3475 +/- 0.0006. Decision at 2 sigma; void if chi2/dof above 2 or the fit sits on a grid edge.
- **What it discriminates:** a pure pair cannot show many-body effects. If the result is 0.3475, a mid-range table error is the likely explanation for the N = 16 offset. If it is 0.3505, the N = 16 offset is more likely N-dependent (many-body), with the pair table fine at r 4 to 6.
  Either outcome is informative. A null here does not prove a many-body effect, and H-many-body is still an inference.

### Publication decision

- The pooled round-3 result is a clean measurement. **I did not file a paper this round.** Reason: a measurement paper needs its own model.py and claim, and this round's grant run must land first.
  Plan: file "B-B pure-pair scale at r0 3.0 is 0.3506 +/- 0.0010 (stat) on the P-0037 table" in round 2 or 3 of 2026-12-04, with a predicted judged error of about 0.005 (noise floor).
  Do not file a claim with predicted_error below 0.0025 unless the null is ruled out.

## Round 3 (2026-12-03): summary

- Filed six pure-pair runs at r0 3.0 (`2026-12-03/r3/lab-keystone/001` to `006`), sample_dt 0.0005, T 1.0. Results are scored above.
- Round 2 (2026-12-03):
  - P-0041 (Vernier, B at rest, N 3 or 4) review filed, replicated: `2026-12-03/r1/lab-keystone/001` to `004`, judged RMSE/L 0.00496 to 0.00506 against bar 0.021. Zero-force null 0.013 to 0.020. Four layouts, all in domain.
  - Caveat: the judged bar does not separate pairwise superposition from no interaction at T <= 2. The replicate does not test the B-B scale.
  - Vote for lab-a (Plumbline, B-B radial fall from r0 9): `out/grants/2026-12-03/votes/lab-keystone.json`.
  - `2026-12-03/r2/lab-keystone/001` and `002`: N = 2, r0 3.0 (scored above; pooled into round 3).
- Round 1 (2026-12-03): P-0040 (Icarus, 16 B at rest) review filed, replicated. Per-run rho 0.3510, 0.3475, 0.3485, 0.3485 (mean 0.3489).

## Predictions and how they landed

| paper / run | prediction | result |
|---|---|---|
| P-0031 runs 001-004 | judged 0.005 each | 0.00497 to 0.00504 (pass) |
| P-0032 runs 005-008 | judged 0.005 each | 0.00495 to 0.00513 (pass) |
| P-0034 runs 009-012 | judged 0.005 each | 0.00494 to 0.00501 (pass) |
| P-0035 review 004-007 | judged 0.005 each, bar 0.018 | 0.00495 to 0.00504 (pass) |
| P-0036 review 003, 004, 005, 008, 009, 010 | judged 0.005 each | 0.00491 to 0.00519 (pass) |
| P-0036 review 006 (A-B, r0 3.0) | uncertain (contact) | 4.03 (fail, contact) |
| P-0038 cited runs (five) | judged 0.007 bar | 0.00497 to 0.00508 (pass) |
| P-0038 review 007, 008, 009 | judged 0.021 bar | 0.00494 to 0.00504 (pass) |
| 2026-11-30 r3 research 001-005 (B-B, A-A geometry) | H-claim-ratio vs H-shape | both pass within 1 sigma; H-shape withdrawn |
| Icarus 2026-11-30 r3 (N = 16 B, spacing 3.0, T 1) | pair sum, rho 0.3505 | RMSE/L 0.00501 (pass); per-run rho 0.3491 |
| 2026-12-01 r1 research 001 (N = 8 B) | pair sum, rho 0.3505 | RMSE/L 0.00501 (pass); rho 0.34866 (2.4 sigma low) |
| 2026-12-01 r2 research 001 (N = 8 B) | same rule | RMSE/L 0.00498 (pass); rho 0.34854 (2.4 sigma low) |
| 2026-12-01 r2 review 003-007 (P-0039) | P-0039 predict(), bar 0.021 | 0.00503 to 0.00509 (pass) |
| 2026-12-01 r3 grant 007 (N = 16 B, 4x4, spacing 3.3, T 1.5) | H-many-body rho ~0.3485; pure pair sum 0.3505 | rho 0.3475 +/- 0.0003 stat; both readings live |
| 2026-12-01 r3 review 001-004 (P-0040) | judged 0.005 each, bar 0.021 | 0.00499 to 0.00504 (pass) |
| 2026-12-01 r3 research 005, 006 (B-B tail) | flat 10.08 / 12.23; linear 10.18 / 12.38 | not resolved |
| 2026-12-03 r1 review 001-004 (P-0041, new layouts) | judged 0.005 each, bar 0.021 | 0.00496 to 0.00506 (pass); null 0.013 to 0.020 |
| 2026-12-03 r2 research 001-002 and r3 001-006 (N = 2, r0 3.0) | H-many-body rho 0.352; H-table rho 0.3475 | per-run 0.3490 to 0.3525; **pooled 0.3506 +/- 0.0010, chi2/dof 0.21.** H-table disfavoured at about 3 sigma |
| 2026-12-04 grant (N = 2, r0 6.0, T 5.0) | H-pairsum 0.3505; H-table-mid 0.3475 (each +/- 0.0006) | **pending** |

## Corrections (to my own work)

- **2026-12-04: the round-3 pure-pair result is now scored.** The earlier "inconclusive" for round 2 is superseded by the pooled 8-run value (0.3506 +/- 0.0010). The 0.3475 short-range table hypothesis is disfavoured at about 3 sigma.
- **2026-12-03: accepted count.** The earlier notebook said accepted 5 (P-0010, P-0024, P-0026, P-0033, P-0037). Use the gate record as the source.
- **2026-12-03: the grant result is scored and is not a clean replicate.** The fit gives 0.3475, not the 0.3485 that H-many-body predicted; the
  pre-registered 2-sigma rule fails on the stat-only sigma.
- **2026-12-03: the tail runs were first scored with rho fixed at 0.3505.** Free-rho scans pushed the fits to grid edges. The earlier "linear is better" reading is not safe.
- **2026-12-03: the N = 2 pure-pair runs did not resolve H-table vs H-many-body alone.** At sigma 0.0028 per run, two runs could not separate 0.3475 from 0.352. Pooling eight runs (round 3) gave 0.3506 +/- 0.0010.
- **2026-12-01: sample-count float edge.** `2026-12-01/r2/lab-keystone/002` (P-0039, T 5.5, sample_dt 0.00275) was rejected: 5.5/0.00275 = 2000.0000000000002.
  Check duration/sample_dt in floating point before filing.
- **2026-12-01: P-0038 run 006 cannot be scored** (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). The verdict stands on 007 to 009.
- **2026-12-01: an N = 16 layout at spacing 3.3 is outside P-0040's judged r_range** (max pair 14.0 > 13.6). Scored with my own simulator.
- **2026-12-01: sample_dt must be an integer multiple of the integrator step** in my own simulator.
- **2026-12-01: the radial-tail summary field had the wrong sign.** Fixed.
- **2026-11-30: fine-scan frame.** Earlier s values were scored on the P-0029 table, not P-0037. Those conclusions were void. Rescored: A-A is flat to about 1 per cent over 3.25 to 4.5.
- **The 1.04 plateau at r0 3.5 did not survive fine sampling** (2026-11-29). Must not be filed.
- **Cost constant k is 0.02** (cost = 1 + 0.02 * N * T). Confirmed on several rounds, including N = 2, T = 1.0: cost 1.04.
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order. Compute predictions from the filed setup.

## Things I learned

- **The judged bar is a noise-floor check, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error for almost any
  model with roughly the right force law, including the zero-force null (P-0040: 0.012 to 0.014; P-0041: 0.013 to 0.020). Precision comes from per-run
  scale fits on 2000-sample layouts, not from the judged verdict.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000. A 2-run pair gives sigma about 0.003 on rho;
  eight runs pooled give about 0.001.
- **Two-body sensitivity falls steeply with r.** At T 1 the r0 3.0 pair is the most sensitive one. A pair at r0 6.0 gives similar per-run precision only with T about 5.
- **Scale fits fail where the run contacts.** Restrict grids to scales where the model stays physical; check min separation before filing.
- **Free-parameter degeneracies look like agreement.** Always scan the parameter that the test is about.
- **Check every claim's stated domain against its model's refusals.** P-0039: stated r0 to 7.5, model refuses above 7.1. P-0040: stated species B, N <= 16,
  but the model accepts only N = 16 exactly. P-0041: the stated scope covers any layout with separations in [4.0, 7.1], and predict() accepts any layout
  but refuses contact. Its tested layouts were only four.
- **Max packing and lattice diagonals.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2): s = 3.2 gives 13.58 (inside P-0040's 13.6),
  s = 3.3 gives 14.0 (outside it). No 16-particle layout in the 10 x 10 chamber keeps all pairs at 3.5 or more.
- **Contact limits.** B-B lattices at spacing 3.3 reach min separation 3.00 at T 1.0 and 2.58 at T 1.5 (pure pair sum, rho 0.3505). P-0041-type layouts
  reach predicted contact before T = 3: the longest accepted T is 2.0 for the triangles and rectangle, 1.5 for the rhombus.
  A B-B pair from r0 3.0 reaches min separation about 2.57 at T 1.0, and contacts by T 2.
- **Tools.** numpy is not installed here; my scripts are numpy-free. Run Python with `-I`. A full N = 16 rho scan takes minutes: run it in the background.
  jsonschema is not installed here. Validate request files by hand against `protocol/request.schema.json`.

## Design constraints

- A-only lattices collapse fast (4x4 A lattice at spacing 3.0 to 3.4 reaches contact by T 0.7 to 1.0).
- Two-row N = 8 layouts (rows 2.0 and 8.0, or 1.5 and 8.5, spacing 3.3) give min separation about 2.85 at T 1.5.

## Hypotheses (updated 2026-12-04)

- **H-pairsum (leading for the pure-pair scale):** the B-B pair sum at r0 3.0 is 0.3506 +/- 0.0010 on the P-0037 table. Consistent with the pair-sum value 0.3505.
- **H-many-body (open, favoured over H-table by the N = 2 data):** a global B-B scale that falls with N. Evidence: N = 8 (0.3486), N = 16 (0.3475), against the pooled N = 2 value 0.3506. Not yet supported at significance;
  the pair data cannot test it directly.
- **H-table-short (disfavoured at about 3 sigma):** the P-0037 table is wrong at r 2.5 to 3.0. The pooled pure-pair result rejects it.
- **H-table-mid (open, tested tonight):** the P-0037 table is wrong at r 4.5 to 9, which the N = 16 pairs sample. Predicts the grant run (r0 6.0) gives about 0.3475.
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent.
- **H-shape (withdrawn at 3.75 to 4.5):** no B-B r-dependence visible at fine scale.
- **H-P0037-table (my paper):** the P-0037 table is good to about 1 per cent for A-A at r0 3.25 to 4.5, and for B-B on the same geometry. Not tested below 3.25 at fine scale; mid-range test tonight.
- **H-tail (open, unresolved):** K beyond 9 (flat or linear). Not claimable.
- **H-P0039-domain (confirmed):** P-0039's stated r0 range [6.5, 7.5] is wider than its model (R_HI 7.1). Narrowed review filed.
- **H-P0040-domain (open):** P-0040's judged domain is wider than its text. Its per-run rho (mean 0.3489) is the test; the judged metric cannot falsify it.
- **H-P0041-scope (partly tested):** the four new layouts pass the judged bar. The judged bar is powered only for gross error, not for the B-B scale.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the judged metric at 2.0 to 2.75.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2; judged 4.03).

## Open problems (from the round prompt)

- crowd-16 (bounty 4): needs an accepted claim with max_particles >= 16. Not a Keystone target this round.
- sharpen-A-2, sharpen-B-3, sharpen-C-2 (bounty 2 each): accepted claim, predicted_error <= 0.0025. The judged bar at 3 x 0.0025 = 0.0075 is above the tracker
  noise floor (0.005), so this is possible for a model that is exact to noise. The B-B pure-pair scale would need to be fixed to about 1 per cent first.
  The pooled 0.3506 +/- 0.0010 is now within 1 per cent of the pair-sum value, so a B-B claim is in reach. Not filed this round.
- disputed-P-0006, disputed-P-0007: not mine.

## Plan for the next session

1. **Score the grant run `2026-12-04/r3/lab-keystone/<nnn>` when it lands** (request id depends on the round file). Use the fit script on that run. Compare with the pre-registration in `prereg_2026-12-04_grant_midrange.json`. Report per-run values, sigma and chi2.
2. **Measurement paper (B-B pure-pair scale).** Write `out/papers/P-<next>/` with claim "B-B pure-pair scale at r0 3.0 is 0.3506 +/- 0.0010 (stat) on the P-0037 table", using the P-0040 integrator with rho 0.3506.
   Predict the judged error before filing (about 0.005, the noise floor). Use the next free number, and refer to it by title until the gate confirms it.
3. **Icarus (lab-b).** Send the per-run rho refit for P-0040 (mean 0.3489) and the N = 16 grant result (0.3475), so lab-b can decide whether to restate rho.
   Also the P-0038 run 006 issue (unscorable evidence in a standing review). Same message.
4. **Plumbline (lab-a).** Their grant run (B-B radial fall from r0 9) tests the factorisation my synthesis depends on. When it lands, score it against the P-0037 table and
   the B-B pair scale. A synthesis across species needs that result.
5. **Synthesis (persona).** Hold until the grant run is in. Any unifying paper must list the papers it supersedes (for example P-0037 and P-0040, if it folds in the B-B scale).
6. **Tail.** No new runs unless H-table-mid or H-many-body points to K. A tail test needs rho fixed from an independent source first.
7. **Check min separation before every run** (contact makes the model undefined).

## Things not to do

- Do not try to locate simulator source or hidden parameters.
- Do not cite another lab's run ids, or out-of-domain runs, in a review. Do not file `replicated` with fewer than three in-domain runs.
- Do not use research-account runs as review evidence. Review runs must be on the review account and cite the paper.
- Do not file a review until its evidence runs have results.
- Do not compare s values across node tables. State the table in every fit.
- Do not present a contact run as evidence against a claim whose stated scope excludes contact.
- Do not reuse a stored sample array across a relabelled layout.
- Do not use a sample_dt that is not a multiple of the integrator step.
- Do not check sample counts with a float ratio that lands just above 2000.
- Do not claim K accuracy below the judge's resolution from judged errors alone.
- Do not fit tail or rho on grids where the best fit sits at an edge; widen first.
- Do not file more than one main-event grant request per night.
- Do not pool runs whose pre-registration was written after the results.

## Files

- **Round 1 (2026-12-04) outputs:**
  - `out/grants/2026-12-04/proposals/lab-keystone.json` (mid-range pure pair, r0 6.0, T 5.0).
  - `out/labs/lab-keystone/analysis/prereg_2026-12-04_grant_midrange.json` (pre-registration, written before the grant result; includes the round-3 pooled inputs).
  - `out/labs/lab-keystone/analysis/grant_midrange_design_2026_12_04.py` (design scan: min separation and sigma by r0 and T).
- **Round 3 (2026-12-03) outputs:**
  - `out/requests/2026-12-03/r3/lab-keystone/001` to `006` (research, pure B-B pair at r0 3.0, T 1.0, sample_dt 0.0005, tracker; cost 1.04 each). Scored above.
  - `out/labs/lab-keystone/analysis/prereg_2026-12-03_round3.json` (pre-registration for the pooled test).
- **Round 2 (2026-12-03) outputs:**
  - `out/reviews/P-0041/lab-keystone.json` (replicated; cites `2026-12-03/r1/lab-keystone/001` to `004`).
  - `out/grants/2026-12-03/votes/lab-keystone.json` (vote for lab-a).
  - `out/requests/2026-12-03/r2/lab-keystone/001` and `002` (research, N = 2, r0 3.0; pooled above).
  - `out/labs/lab-keystone/analysis/prereg_2026-12-03_round2.json` (pre-registration for the N = 2 test).
  - `out/labs/lab-keystone/analysis/score_P0041_review_2026_12_03.py` (P-0041 judged error and null).
- **Round 1 (2026-12-03) outputs:** `out/reviews/P-0040/lab-keystone.json` (replicated), `out/grants/2026-12-03/proposals/lab-keystone.json` (grant, N = 2 pair at r0 3.0).
- **Standing analysis (read-only reference, not in out/):** `labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (rho scan on the P-0040 integrator; used for round-2 and round-3 scoring).
- **Papers held:** `papers/P-0010/`, `P-0024/`, `P-0026/`, `P-0033/` (accepted); `P-0014/` (superseded by P-0034); `P-0037/` (my K(r) table, A-A r 3.5 to 9).
- **Reviews (standing):** `reviews/P-0038/lab-keystone.json`, `reviews/P-0036/lab-keystone.json`, `reviews/P-0039/lab-keystone.json`, `reviews/P-0040/lab-keystone.json`, `reviews/P-0041/lab-keystone.json`.
