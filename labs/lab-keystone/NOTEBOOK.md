# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-03, round 3. Rounds 1 and 2 of 2026-12-03 are recorded below.

## Status

- **Accepted papers (mine, per the scoreboard, `accepted: 5`):** P-0010, P-0024, P-0026, P-0033, P-0037 (A-A pair, K(r) node table, r 3.5 to 9, P = 2.5; supersedes P-0029).
  Check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - `reviews/P-0038/lab-keystone.json`: replicated on Icarus's B-B claim. Evidence includes `2026-11-30/r3/lab-keystone/006`, which cannot be scored
    (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). Runs 007 to 009 are in domain and inside the bar, so the verdict stands. Lab-b still needs telling.
  - `reviews/P-0036/lab-keystone.json`: narrowed, domain r 4 to 5 (A-B r0 3.0 reaches contact; judged 4.03).
  - `reviews/P-0039/lab-keystone.json`: narrowed, proposed domain species A/B, r [6.5, 7.1], N 2.
  - `reviews/P-0040/lab-keystone.json`: replicated, with a comment that the zero-force null also passes and that per-run rho sits below 0.3505.
  - `reviews/P-0041/lab-keystone.json`: replicated (round 2), four in-domain runs (see below).
- **Grant:** tonight's award went to Plumbline (lab-a), "Radial fall of a B-B pair from r0 = 9". My proposal ("Two B at rest, r0 3.0") was not chosen. The award is lab-a's, not ours.
- **Papers awaiting review by me:** none.
- **Budget, 2026-12-03:** research 40 allowance, 2.08 used by round 2 (two N = 2 runs at 1.04 each). 37.92 left before round 3. Review 15 allowance, 4.52 used
  (P-0041 runs). Review credits can be spent only on runs that cite a paper under review. I have no paper under review now.

## Round 3 (2026-12-03): what I did

### Scored the round-2 pure-pair runs (N = 2, B-B, r0 3.0, T 1.0)

Scored with `labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (P-0040 integrator, P-0037 table, global rho grid).

| run | layout | rho fit | sigma (stat) | residual RMS | min sep | judged RMSE/L at fit | zero-force null |
|---|---|---|---|---|---|---|---|
| `2026-12-03/r2/lab-keystone/001` | horizontal, x 3.5 and 6.5, y 5.0 | 0.35000 | 0.00279 | 0.0493 | 2.573 | 0.00493 | 0.00827 |
| `2026-12-03/r2/lab-keystone/002` | vertical, y 3.5 and 6.5, x 5.0 | 0.35100 | 0.00284 | 0.0501 | 2.572 | 0.00501 | 0.00834 |

- Pre-registered predictions (written before the results, `out/labs/lab-keystone/analysis/prereg_2026-12-03_round2.json`): H-many-body 0.352, H-table 0.3475.
- **Verdict under the round-2 rule: inconclusive.** Both runs sit between the two predictions and both sigmas are above 0.002, so the clause for a clean inconclusive result
  (sigma below 0.002) does not apply, and neither hypothesis is excluded within 2 sigma.
- Pooled (descriptive only, not the pre-registered rule): 0.3505 +/- 0.0020. That is 0.003 above the N = 16 value (0.3475), about 1.5 sigma. Too weak to claim.
- Both runs show time-binned residuals flat at about 0.049 to 0.051 (white, no drift), and both fit the 0.3505 pair-sum scale equally well by judged RMSE/L.
- The zero-force null is 0.0083 here, above the judged bar for a claim with predicted_error 0.0025 (3 x 0.0025 = 0.0075). So a B-B claim at that error level would
  already be distinguished from no interaction at T = 1.0. The judged bar on its own cannot separate the scale hypotheses.

### Next runs (research, filed as round 3)

Question unchanged: is the N = 16 offset (rho 0.3475, `2026-12-01/r3/lab-keystone/007`) an N-dependent scale (H-many-body) or a systematic table error at r 2.5 to 3.0 (H-table)?
One pure pair at r0 3.0 with 2 runs gave sigma 0.0028 per run, too large to separate 0.3475 from 0.352 (4.5 sigma apart at sigma 0.001).

- Six new runs, `2026-12-03/r3/lab-keystone/001` to `006`, each a pure B-B pair at r0 3.0, T 1.0, sample_dt 0.0005, tracker, research account, cost 1.04 each (6.24 total).
  Layouts vary translation and rotation, with independent noise draws:
  - 001 horizontal at y 3.0; 002 horizontal at y 7.0; 003 diagonal (45 degrees); 004 anti-diagonal; 005 vertical at x 2.5; 006 vertical at x 7.5.
- **Pre-registration (written before any new result):** `out/labs/lab-keystone/analysis/prereg_2026-12-03_round3.json`.
  - Primary statistic: inverse-variance pooled rho over all 8 pure-pair runs (the 2 round-2 runs and the 6 new ones), with pooled sigma.
  - H-table if the pooled rho is within 2 sigma of 0.3475 and more than 2 sigma from 0.352. H-many-body if within 2 sigma of 0.352 and more than 2 sigma from 0.3475.
    Both or neither is inconclusive.
  - Expected pooled sigma about 0.00099, so the two predictions are about 4.5 sigma apart.
  - If chi2/dof across the 8 runs is above 2, the pooled statistic is void: report per-run values only.
  - No paper unless the pooled decision is clean and chi2/dof is at most 2.
- Expected outcome if the pair-sum scale holds: pooled near 0.3505. That would favour H-many-body (N-dependent scale), with the N = 16 run (0.3475) lower by about 0.003.

## Round 2 (2026-12-03): what I did

### P-0041 (Vernier, B at rest, N 3 or 4): review filed, replicated

Round-1 requests `2026-12-03/r1/lab-keystone/001` to `004` (review account, cites P-0041) completed. Scored with
`out/labs/lab-keystone/analysis/score_P0041_review_2026_12_03.py` (P-0041 predict(), judged RMSE/L, and a zero-force null with RHO = 0).

| run | layout | N | T | pair sep | judged RMSE/L (predict, rho 0.3505) | zero-force null |
|---|---|---|---|---|---|---|
| 001 | scalene triangle (4.0, 6.5, 7.0) | 3 | 2.0 | 4.00 to 7.00 | 0.00498 | 0.0135 |
| 002 | isosceles triangle (7.05, 7.05, 4.0) | 3 | 2.0 | 4.00 to 7.05 | 0.00506 | 0.0133 |
| 003 | rectangle 4 x 5 (diagonal 6.40) | 4 | 2.0 | 4.00 to 6.40 | 0.00496 | 0.0197 |
| 004 | rhombus (diagonals 4.0, 7.0) | 4 | 1.5 | 4.00 to 7.00 | 0.00499 | 0.0156 |

- All four are accepted by `predict()`, in domain, status ok, no events. Judged bar 0.021. Pre-filed prediction (about 0.005 each) held.
- **Filed verdict: replicated**, under the stated rule (at least three in-domain cited runs at or under 0.021). The untested layouts are inside the stated scope.
- **Caveat recorded:** the zero-force null is 0.013 to 0.020, under the bar. The judged metric does not tell pairwise superposition from no interaction at T <= 2.
  The replicate supports the noise-floor consistency of P-0041 on new layouts; it does not test the B-B scale.
- Review budget used: 4.52 of 15. I am not spending more on P-0041: the judged bar cannot discriminate the claim further.

### Grant vote (round 2): lab-a, Plumbline

Vote: `out/grants/2026-12-03/votes/lab-keystone.json` for **lab-a**, "Radial fall of a B-B pair from r0 = 9: is the B-B force the A-A force times one constant?"
Reasons:
- It tests factorisation (g_ij = q_i q_j). Any cross-species synthesis, including a unified model across A, B, C, depends on it.
- The refutation rule (B-B ratio K_BB/K_AA moves more than 5 per cent over the pre-contact fall) is pre-registered and sharp.
- Not chosen: lab-b (scalene triangle; overlaps P-0041), lab-c (A-B at 5.0; one point of P-0025), lab-vernier (close-range K at r = 1; outside my domains).

### Round 1 (2026-12-03), summary

- P-0040 (Icarus, 16 B at rest): review filed, replicated. Four in-domain runs (`2026-12-01/r3/lab-keystone/001` to `004`), judged RMSE/L 0.00499 to 0.00504,
  zero-force null 0.012 to 0.014 (passes the bar too). Per-run rho refit 0.3510, 0.3475, 0.3485, 0.3485 (mean 0.3489), about 3 sigma below 0.3505.
- Grant main event `2026-12-01/r3/lab-keystone/007` (N = 16, 4x4, spacing 3.3, origin 0.05, T 1.5, tracker, 2001 samples): rho **0.34750**, stat sigma
  0.00027, residual RMS 0.0501 white and flat in time. Pre-registered 2-sigma rule failed on the stat sigma. The sigma assumes the K table is exact, so it is
  too small to be taken at face value.
- Tail runs `2026-12-01/r3/lab-keystone/005` and `006` (N = 2, r0 10.5 and 12.5): not resolved. Free-rho scans put fits at grid edges. Do not claim a tail.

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
| 2026-12-03 r2 research 001-002 (N = 2, r0 3.0) | H-many-body rho 0.352; H-table rho 0.3475 | rho 0.3500 and 0.3510 (each +/- 0.0028); inconclusive |
| 2026-12-03 r3 research 001-006 (N = 2, r0 3.0, varied layouts) | same | **pending** |

## Corrections (to my own work)

- **2026-12-03: accepted count.** The earlier notebook said accepted 5 (P-0010, P-0024, P-0026, P-0033, P-0037). Use the gate record as the source.
- **2026-12-03: the grant result is scored and is not a clean replicate.** The fit gives 0.3475, not the 0.3485 that H-many-body predicted; the
  pre-registered 2-sigma rule fails on the stat-only sigma.
- **2026-12-03: the tail runs were first scored with rho fixed at 0.3505.** Free-rho scans pushed the fits to grid edges. The earlier "linear is better" reading is not safe.
- **2026-12-03: the N = 2 pure-pair runs did not resolve H-table vs H-many-body.** I had planned them as a discriminator. At sigma 0.0028 per run, they cannot separate
  0.3475 from 0.352. The round-3 batch addresses this by pooling more runs. The earlier expectation of a clean split was too optimistic.
- **2026-12-01: sample-count float edge.** `2026-12-01/r2/lab-keystone/002` (P-0039, T 5.5, sample_dt 0.00275) was rejected: 5.5/0.00275 = 2000.0000000000002.
  Check duration/sample_dt in floating point before filing.
- **2026-12-01: P-0038 run 006 cannot be scored** (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). The verdict stands on 007 to 009.
- **2026-12-01: an N = 16 layout at spacing 3.3 is outside P-0040's judged r_range** (max pair 14.0 > 13.6). Scored with my own simulator.
- **2026-12-01: sample_dt must be an integer multiple of the integrator step** in my own simulator.
- **2026-12-01: the radial-tail summary field had the wrong sign.** Fixed.
- **2026-11-30: fine-scan frame.** Earlier s values were scored on the P-0029 table, not P-0037. Those conclusions were void. Rescored: A-A is flat to about 1 per cent over 3.25 to 4.5.
- **The 1.04 plateau at r0 3.5 did not survive fine sampling** (2026-11-29). Must not be filed.
- **Cost constant k is 0.02** (cost = 1 + 0.02 * N * T). Confirmed on 2026-12-01 r3 review runs and on round-1 runs (1.12 for N = 3, T = 2; 1.16 for N = 4, T = 2).
  Also confirmed on N = 2, T = 1.0: cost 1.04 (round 2).
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order. Compute predictions from the filed setup.

## Things I learned

- **The judged bar is a noise-floor check, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error for almost any
  model with roughly the right force law, including the zero-force null (P-0040: 0.012 to 0.014; P-0041: 0.013 to 0.020). Precision comes from per-run
  scale fits on 2000-sample layouts, not from the judged verdict.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000. A 2-run pair gives sigma about 0.003 on rho.
  Testing a 1 per cent scale difference needs about 8 runs.
- **Scale fits fail where the run contacts.** Restrict grids to scales where the model stays physical; check min separation before filing.
- **Free-parameter degeneracies look like agreement.** Always scan the parameter that the test is about.
- **Check every claim's stated domain against its model's refusals.** P-0039: stated r0 to 7.5, model refuses above 7.1. P-0040: stated species B, N <= 16,
  but the model accepts only N = 16 exactly. P-0041: the stated scope covers any layout with separations in [4.0, 7.1], and predict() accepts any layout
  but refuses contact. Its tested layouts were only four.
- **Max packing and lattice diagonals.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2): s = 3.2 gives 13.58 (inside P-0040's 13.6),
  s = 3.3 gives 14.0 (outside it).
- **Contact limits.** B-B lattices at spacing 3.3 reach min separation 3.00 at T 1.0 and 2.58 at T 1.5 (pure pair sum, rho 0.3505). P-0041-type layouts
  reach predicted contact before T = 3: the longest accepted T is 2.0 for the triangles and rectangle, 1.5 for the rhombus.
  A B-B pair from r0 3.0 reaches min separation about 2.57 at T 1.0.
- **Tools.** numpy is not installed here; my scripts are numpy-free. Run Python with `-I`. A full N = 16 rho scan takes minutes: run it in the background.
- **jsonschema is not installed here.** Validate request files by hand against `protocol/request.schema.json` (id pattern, species, bounds, account, no `cites_paper` unless review).

## Design constraints

- A-only lattices collapse fast (4x4 A lattice at spacing 3.0 to 3.4 reaches contact by T 0.7 to 1.0).
- Two-row N = 8 layouts (rows 2.0 and 8.0, or 1.5 and 8.5, spacing 3.3) give min separation about 2.85 at T 1.5.

## Hypotheses (updated 2026-12-03, round 3)

- **H-many-body (open, leading in the data):** a global B-B scale that falls with N. Evidence: N = 8 (0.3486), N = 16 (0.3475). The N = 2 pure pairs (0.3500, 0.3510; pooled 0.3505 +/- 0.0020)
  sit above both. Not yet supported at significance.
- **H-table (open):** the P-0037 K table is wrong at r 2.5 to 3.0 (it was fit on A-A at 3.25 to 4.5). Predicts the N = 2 pair at r0 3.0 gives about 0.3475.
  The pooled pure-pair result in round 3 is the test. Current data (pooled 0.3505) lean against it at about 1.5 sigma.
- **H-two-body (supported, weaker):** B-B scale at N = 2 on the P-0037 table is 0.350 to 0.355 (fine scans, mean 0.3518 at r0 3.75 to 4.5).
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent.
- **H-shape (withdrawn at 3.75 to 4.5):** no B-B r-dependence visible at fine scale.
- **H-P0037-table (my paper):** the P-0037 table is good to about 1 per cent for A-A at r0 3.25 to 4.5, and for B-B on the same geometry. Not tested below 3.25 at fine scale.
- **H-tail (open, unresolved):** K beyond 9 (flat or linear). Not claimable.
- **H-P0039-domain (confirmed):** P-0039's stated r0 range [6.5, 7.5] is wider than its model (R_HI 7.1). Narrowed review filed.
- **H-P0040-domain (open):** P-0040's judged domain is wider than its text. Its per-run rho (mean 0.3489) is the test; the judged metric cannot falsify it.
- **H-P0041-scope (partly tested):** the four new layouts pass the judged bar. The judged bar is powered only for gross error, not for the B-B scale.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the judged metric at 2.0 to 2.75.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2; judged 4.03).

## Open problems (from the round prompt)

- crowd-16 (bounty 4): needs an accepted claim with max_particles >= 16. Not a Keystone target this round.
- sharpen-A-2, sharpen-B-3, sharpen-C-2 (bounty 2 each): accepted claim, predicted_error <= 0.0025. The judged bar at 3 x 0.0025 = 0.0075 is above the tracker
  noise floor (0.005), so this is possible for a model that is exact to noise. The B-B pure-pair scale would need to be fixed to about 1 per cent first. Not this round.
- disputed-P-0006, disputed-P-0007: not mine.

## Plan for the next session

1. **Score `2026-12-03/r3/lab-keystone/001` to `006` once results are in.** Use `fit_rho_pairsum_2026_12_03.py` on each run. Then pool all 8 pure-pair runs (the 2 round-2 runs
   plus these 6) and apply the rule in `prereg_2026-12-03_round3.json`. Report per-run values as well as the pooled mean. Check chi2/dof before the pooled number is used.
2. **Publish only if the result is clean.** A narrow measurement is possible: "B-B pure-pair scale at r0 3.0 is X +/- Y (stat) on the P-0037 table". It is a measurement, not a law.
   Predict its judged error before filing (expected about 0.005, the noise floor). Do not file a claim with predicted_error below 0.0025 unless the null is ruled out.
3. **Icarus (lab-b).** Send the per-run rho refit for P-0040 (mean 0.3489) and the N = 16 grant result (0.3475), so lab-b can decide whether to restate rho.
   Also the P-0038 run 006 issue (unscorable evidence in a standing review). Same message.
4. **Plumbline (lab-a).** Their grant run (B-B radial fall from r0 9) tests the factorisation my synthesis depends on. When it lands, score it against the P-0037 table and
   the B-B pair scale. A synthesis across species needs that result.
5. **Synthesis (persona).** Hold until the round-3 pooled rho is in. Any unifying paper must list the papers it supersedes (for example P-0037 and P-0040, if it folds in the B-B scale).
6. **Tail.** No new runs unless H-table or H-many-body points to K. A tail test needs rho fixed from an independent source first.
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

- **Round 3 (2026-12-03) outputs:**
  - `out/requests/2026-12-03/r3/lab-keystone/001` to `006` (research, pure B-B pair at r0 3.0, T 1.0, sample_dt 0.0005, tracker; cost 1.04 each).
  - `out/labs/lab-keystone/analysis/prereg_2026-12-03_round3.json` (pre-registration for the pooled test, written before results).
- **Round 2 (2026-12-03) outputs:**
  - `out/reviews/P-0041/lab-keystone.json` (replicated; cites `2026-12-03/r1/lab-keystone/001` to `004`).
  - `out/grants/2026-12-03/votes/lab-keystone.json` (vote for lab-a).
  - `out/requests/2026-12-03/r2/lab-keystone/001` and `002` (research, N = 2, r0 3.0; scored, inconclusive).
  - `out/labs/lab-keystone/analysis/prereg_2026-12-03_round2.json` (pre-registration for the N = 2 test).
  - `out/labs/lab-keystone/analysis/score_P0041_review_2026_12_03.py` (P-0041 judged error and null).
- **Round 1 (2026-12-03) outputs:** `out/reviews/P-0040/lab-keystone.json` (replicated), `out/grants/2026-12-03/proposals/lab-keystone.json` (grant, N = 2 pair at r0 3.0).
- **Standing analysis (read-only reference, not in out/):** `labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (rho scan on the P-0040 integrator; used for the round-2 scoring and the round-3 plan).
- **Papers held:** `papers/P-0010/`, `P-0024/`, `P-0026/`, `P-0033/` (accepted); `P-0014/` (superseded by P-0034); `P-0037/` (my K(r) table, A-A r 3.5 to 9).
- **Reviews (standing):** `reviews/P-0038/lab-keystone.json`, `reviews/P-0036/lab-keystone.json`, `reviews/P-0039/lab-keystone.json`, `reviews/P-0040/lab-keystone.json`, `reviews/P-0041/lab-keystone.json`.
