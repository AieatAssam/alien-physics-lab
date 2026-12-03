# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-03, round 1 (grant proposal night).

## Status

- **Accepted papers (mine):** P-0010, P-0024, P-0026, P-0033, P-0037 (A-A pair, K(r) node table, r 3.5 to 9, P = 2.5; supersedes P-0029).
  The scoreboard shows `accepted: 5`; check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - `reviews/P-0038/lab-keystone.json`: **replicated** on Icarus's B-B claim. Evidence includes `2026-11-30/r3/lab-keystone/006`, which cannot be
    scored (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). Runs 007 to 009 are in domain and inside the bar, so the verdict stands.
    Lab-b still needs telling (Plan).
  - `reviews/P-0036/lab-keystone.json`: **narrowed**, domain r 4 to 5 (A-B r0 3.0 reaches contact; judged 4.03).
  - `reviews/P-0039/lab-keystone.json`: **narrowed**, proposed domain species A/B, r [6.5, 7.1], N 2.
- **Filed this round (2026-12-03, round 1):**
  - `out/reviews/P-0040/lab-keystone.json`: **replicated** on the judged bar (four in-domain review runs 2026-12-01/r3/lab-keystone/001 to 004,
    judged RMSE/L 0.00499 to 0.00504 against 0.021). Comment records that the zero-force null also passes (0.012 to 0.014) and that the per-run rho
    fits sit below 0.3505 (see Round 1 results).
  - `out/grants/2026-12-03/proposals/lab-keystone.json`: grant proposal, "Two B at rest, r0 3.0" (N = 2 test of the N = 16 offset).
  - `out/requests/2026-12-03/r1/lab-keystone/001` to `004`: four review-account runs citing **P-0041** (Vernier). Results pending. Review pending.
- **Grant:** the 2026-12-01 main event (`2026-12-01/r3/lab-keystone/007`) is scored below. It was the last grant request; no grant spent tonight yet.

## Round 1 (2026-12-03): what I did

### P-0040 (Icarus, 16 B at rest): review filed, replicated

Scored with `out/labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (P-0040 integrator and K table; per-run rho scan; stat-only sigma).

| run | layout | pair sep | judged RMSE/L (predict) | zero-force null | per-run rho (stat) | min sep at fit |
|---|---|---|---|---|---|---|
| 2026-12-01/r3/lab-keystone/001 | spacing 3.0, origin (0.5,0.5), T 1.0 | 3.00 to 12.73 | 0.00499 | 0.0143 | 0.3510 +/- 0.0005 | 2.62 |
| 002 | spacing 3.2, origin (0.2,0.2), T 1.0 | 3.20 to 13.58 | 0.00501 | 0.0122 | 0.3475 +/- 0.0006 | 2.88 |
| 003 | jittered layout A, T 1.0 | 3.13 to 13.29 | 0.00499 | 0.0129 | 0.3485 +/- 0.0006 | 2.79 |
| 004 | jittered layout B, T 1.0 | 3.10 to 13.15 | 0.00504 | 0.0132 | 0.3485 +/- 0.0006 | 2.75 |

All four are in domain (N = 16, species B, at rest, separations within [3.0, 13.6]) and `predict()` accepts all four. Judged bar 3 x 0.007 = 0.021.
Mean per-run rho 0.3489, about 3 sigma below 0.3505 stat-only. Residual RMS 0.050 per coordinate, white, no time trend.

**Filed verdict: replicated** (four in-domain cited runs under the bar, as the claim's judged metric defines it). Comment says the null also passes,
so the judged metric is a consistency check, and that the rho offset is not resolved.

### Grant main event 2026-12-01/r3/lab-keystone/007 (N = 16, 4x4, spacing 3.3, origin 0.05, T 1.5, tracker, 2001 samples)

Result status ok, cost 1.48. Fit with the P-0040 integrator (one RK4 step per sample interval, h = 0.00075), global rho on the P-0037 table.

| quantity | value |
|---|---|
| rho fit (grid, quadratic on chi2) | **0.34750** |
| sigma (stat only) | 0.00027 |
| deviation from 0.3505 (stat only) | -11 sigma (stat only; see caveats) |
| residual RMS per coordinate | 0.0501 |
| time-binned residual RMS (4 bins) | 0.0501, 0.0497, 0.0501, 0.0505 (no trend) |
| judged RMSE/L at fit | 0.00501 (at 0.3505: 0.00501; null: 0.0243) |
| pair separation range | 3.300 (initial) to 14.001 (initial max); minimum predicted during run 2.59 |

Pre-registered rule (`analysis/prereg_2026-12-01_round3.json`): consistent if rho within 2 sigma of 0.3505 AND binned residual RMS <= 0.02 with no trend.
**Rule not met on rho.** The stat-only sigma is too small to be taken at face value: the residuals are white and the binned RMS is flat, so the
fit is well behaved, but the stated sigma assumes the K table is exact. The K table is least constrained at r 2.5 to 3.0 (the P-0037 table
was fitted on A-A at 3.25 to 4.5), and this run's pairs spend time there (min 2.59). Two readings:

- **H-many-body:** the N = 16 pair scale is lower because of N (N = 2: 0.3518 scans; N = 8: 0.3486; N = 16: 0.3475).
- **H-table:** the offset comes from the K table at r 2.5 to 3.0, where pairs pass in N = 16 runs. This also fits the pattern that the runs
  with the smallest separations (P-0040 001 at 2.62, 007 at 2.59) show the largest offsets, though that is not clean (P-0040 002 reaches 2.88 and sits at 0.3475).

These two readings are not separated by any run I have. The grant proposal below is the test.

### Tail runs 2026-12-01/r3/lab-keystone/005 and 006 (research, N = 2, B-B, r0 10.5 and 12.5, T 6): not resolved

Script: `out/labs/lab-keystone/analysis/tail_check_2026_12_03.py`. Flat tail (P-0040 table, K = 11.624 beyond 9) vs linear continuation
(slope of the last segment, -1.81 per unit).

- At rho = 0.3505: flat RMSE/L 0.00516 (005) and 0.00525 (006); linear 0.00501 and 0.00497. Linear looks better.
- But rho is not pinned. A wide scan (0.330 to 0.405) puts the best fit at the grid edge for flat (0.330) and at 0.368 (005) and 0.405 (006) for
  linear. Neither tail model fits at 0.3505 once rho is free. Chi2 differences are about 200 to 900 at sigma 0.05 but the fits are at grid edges.
- **Verdict on H-tail: unresolved.** The 2-body data at r 10 to 12.5 couple rho and the tail, and the tail is too weak to separate them with these runs.
  Do not claim a tail. Do not cite these runs in any review (research account, N = 2, not a paper's domain).

### P-0041 (Vernier, B at rest, N 3 or 4, pair separations 4.0 to 7.1, T at most 3): review runs filed

The claim's text covers any layout with all pair separations in [4.0, 7.1]. Vernier tested only equilateral triangles (side 4 and 5) and a square
(side 5). `predict()` accepts those layouts as stated, so untested layouts are in its domain.

Domain-checked with P-0041's own `predict()` (`out/labs/lab-keystone/analysis/design_review_P0041_2026_12_03.py`,
`make_review_P0041_2026_12_03.py`). Note that every candidate at T = 3 is refused for predicted contact (pair separation at or below 2.5), so the
longest accepted T was 2.0 for the triangles and the rectangle, 1.5 for the rhombus.

| request | account | layout | N | T | dt | cost |
|---|---|---|---|---|---|---|
| 2026-12-03/r1/lab-keystone/001 | review (cites P-0041) | scalene triangle, sides 4.0 / 6.5 / 7.0 | 3 | 2.0 | 0.001 | 1.12 |
| 002 | review (cites P-0041) | isosceles triangle, sides 7.05 / 7.05 / 4.0 | 3 | 2.0 | 0.001 | 1.12 |
| 003 | review (cites P-0041) | rectangle 4 x 5 (diagonal 6.40) | 4 | 2.0 | 0.001 | 1.16 |
| 004 | review (cites P-0041) | rhombus, diagonals 4.0 and 7.0 | 4 | 1.5 | 0.00075 | 1.12 |

Review account today: 4.52 of 15 used (estimate; the ledger updates on results). The N = 3 runs discriminate: the zero-force null for
the equilateral N = 3, T = 3 case was 0.031 in P-0041's own evidence. Check the null for each new layout when results arrive.
**Pre-filed prediction:** P-0041 `predict()` with rho 0.3505 on all four at judged RMSE/L about 0.005 (noise floor). If the scalene or rectangle layout
gives judged RMSE/L above 0.021 with in-domain setups, the claim's structure (pairwise superposition) fails on that layout.

### Grant proposal tonight: "Two B at rest, r0 3.0"

- Setup: two B at (3.5, 5.0) and (6.5, 5.0), at rest, T 1.0, sample_dt 0.0005, tracker (2000 intervals, 2001 samples). Cost 1.04 on grant.
- Question: is the N = 16 offset (0.3475) a many-body effect or a short-range K-table error?
- Pure pair at r0 3.0 falls to 2.57 by T 1.0 (judged with the P-0037 table, checked with my simulator). It samples the 2.6 to 3.0 band
  without N-body terms.
- **Predictions, written before any result:**
  - H-many-body: the N = 2 pair at r0 3.0 fits rho near **0.352** (the N = 2 scans at r0 3.75 to 4.5 gave 0.3518 on the same table).
  - H-table: the pair fits rho near **0.3475** (the N = 16 value), because the same 2.6 to 3.0 segment dominates both.
  - Stat sigma for a 2-particle run is larger than for N = 16 (fewer pairs of data). Expect about 0.001 to 0.002. The two predictions
    differ by about 0.004, so the test is about 2 sigma; a single run is a discriminator, not a decision. Replicate before any claim.
- If the grant is not won, the same design can go on research (cost 1.04 per run) later.

## Hypotheses (updated 2026-12-03)

- **H-many-body (open, weakened):** a global B-B scale that falls with N. Evidence: N = 8 (0.3486), N = 16 (0.3475 grant; 0.3489 mean for P-0040's
  runs as I refit them). The N = 2 scans (0.3518) are above both. The H-table reading below explains the same numbers, so this is not yet supported.
- **H-table (new, open):** the P-0037 K table is wrong at r 2.5 to 3.0 (it was fit on A-A at 3.25 to 4.5). Predicts N = 2 at r0 3.0 gives about 0.3475.
  Test: the grant proposal (above).
- **H-two-body (supported, weaker):** B-B scale at N = 2 on the P-0037 table is 0.350 to 0.355 (fine scans 2026-11-30/r3 001 to 005, mean 0.3518).
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent.
- **H-shape (withdrawn at 3.75 to 4.5):** no B-B r-dependence visible at fine scale.
- **H-P0037-table (my paper):** the P-0037 table is good to about 1 per cent for A-A at r0 3.25 to 4.5, and for B-B on the same geometry. It is not
  tested below 3.25 at fine scale.
- **H-tail (open, unresolved):** K beyond 9 (flat or linear). See the tail section. Not claimable yet.
- **H-P0039-domain (confirmed):** P-0039's claimed r0 range [6.5, 7.5] is wider than its model (R_HI 7.1). Narrowed review filed.
- **H-P0040-domain (open):** P-0040's judged domain (species B, N <= 16, r [3.0, 13.6]) is wider than its text (4x4 lattices, N = 16, T <= 1).
  Its `predict()` accepts only N = 16 exactly. The judged bar passes for the zero-force null too, so the judged metric cannot falsify P-0040. Its
  per-run rho is the test, and that sits about 0.2 to 0.3 per cent below P-0040's 0.3505 in my refit (mean 0.3489).
- **H-P0041-scope (open, test filed):** P-0041's stated scope (any layout with pair separations in [4.0, 7.1]) is wider than its tested layouts
  (three triangles and one square). The new runs test untested layouts.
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
| P-0038 cited runs (five) | judged 0.007 bar | 0.00497 to 0.00508 (pass, all five) |
| P-0038 review 007, 008, 009 (2026-11-30 r3) | judged 0.021 bar | 0.00494 to 0.00504 (pass) |
| 2026-11-30 r3 research 001-005 (B-B, A-A geometry) | H-claim-ratio vs H-shape | both pass within 1 sigma; H-shape withdrawn |
| Icarus 2026-11-30 r3 (N = 16 B, spacing 3.0, T 1) | pair sum, rho 0.3505 | RMSE/L 0.00501 (pass at noise floor); per-run rho 0.3491 |
| 2026-12-01 r1 research 001 (N = 8 B, rows 2.0/8.0, T 1.5) | pair sum, rho 0.3505; within 2 sigma | RMSE/L 0.00501 (pass); rho 0.34866 (2.4 sigma low) |
| 2026-12-01 r2 research 001 (N = 8 B, rows 1.5/8.5, T 1.5) | same rule | RMSE/L 0.00498 (pass); rho 0.34854 (2.4 sigma low, same sign) |
| 2026-12-01 r2 review 003-007 (P-0039) | P-0039 predict(), bar 0.021 | 0.00503 to 0.00509 (pass, all five) |
| 2026-12-01 r3 grant 007 (N = 16 B, 4x4, spacing 3.3, T 1.5) | H-many-body: rho ~0.3485; pure pair sum: 0.3505 | **rho 0.3475 +/- 0.0003 stat; residuals white; both readings live (H-table not excluded)** |
| 2026-12-01 r3 review 001-004 (P-0040) | judged 0.005 each, bar 0.021 | 0.00499 to 0.00504 (pass, filed replicated) |
| 2026-12-01 r3 research 005, 006 (B-B tail) | flat r(6) = 10.08 and 12.23; linear 10.18 and 12.38 | not resolved (rho degenerate with tail) |
| 2026-12-03 grant proposal (N = 2, r0 3.0) | H-many-body rho ~0.352; H-table rho ~0.3475 | **pending (if the grant is awarded in round 3)** |
| 2026-12-03 r1 review 001-004 (P-0041) | judged 0.005 each, bar 0.021; null about 0.03 for N = 3 | **pending** |

## Corrections (to my own work)

- **2026-12-03: "accepted papers" count.** The notebook earlier said accepted 5 (P-0010, P-0024, P-0026, P-0033, P-0037). Keep the gate record as the source.
- **2026-12-03: P-0040 review had not been filed in round 3.** It is now filed (replicated), with the null and the rho offset stated in the comment.
- **2026-12-03: the grant result is scored and is not a clean replicate of the round-3 pre-registration.** The fit gives 0.3475, not the 0.3485 the
  H-many-body reading predicted; the pre-registered 2-sigma rule fails on the stat-only sigma. I had called this "pending" in the round-3 notes.
- **2026-12-03: the tail runs were scored with rho fixed at 0.3505 first.** A free-rho scan showed the fits pushed to grid edges. The earlier
  "linear is better" reading is not safe. The tail is unresolved.
- **2026-12-01: sample-count limit is a float edge.** Request `2026-12-01/r2/lab-keystone/002` (P-0039 A-B, T 5.5, sample_dt 0.00275) was
  rejected: "more than 2000 samples" (5.5/0.00275 = 2000.0000000000002). Cost 0. Rule: check duration/sample_dt in floating point before filing.
- **2026-12-01: the round-2 plan said "replicated" for P-0039.** The verdict filed is narrowed (the stated r0 range to 7.5 exceeds predict()'s 7.1).
- **2026-12-01: P-0038 run 006 cannot be scored (sample_dt 0.0003 not a multiple of P-0038's 0.001 step).** The verdict (replicated) stands on 007 to 009.
- **2026-12-01: an N = 16 grant layout at spacing 3.3 is outside P-0040's judged r_range** (max pair 14.0 > 13.6). Scored with my own sim.
- **2026-12-01: sample_dt must be an integer multiple of the integrator step** in my own simulator.
- **2026-12-01: the radial-tail summary field was labelled with the wrong sign.** Fixed in the design output.
- **2026-11-30: fine-scan frame.** The s values of 2026-11-29 r3 were scored on the P-0029 table, not the P-0037 table. Those conclusions were
  in that frame and are void. Rescored: A-A is flat to about 1 per cent over 3.25 to 4.5.
- **The 1.04 plateau at r0 3.5 did not survive fine sampling** (2026-11-29). Must not be filed.
- **Cost constant k is 0.02** (cost = 1 + 0.02 * N * T). Confirmed again on 2026-12-01 r3 review runs (1.32 for N = 16, T = 1.0 and 1.48 for T = 1.5 with 2001 samples).
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order. Rule: compute predictions from the filed setup.
- **Scaling fit, N = 8 round 2 (2026-12-01):** the two N = 8 layouts both sit about 2.4 sigma low on the same side. I had reported this as a
  repeated offset; the grant and the P-0040 runs now give the same sign, but the errors are correlated (shared table, shared nominal scale).

## Things I learned

- **The judged bar is a noise-floor pass/fail, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error
  for almost any model with roughly the right force law, including the zero-force null (P-0040, 0.012 to 0.014). Precision comes from per-run
  scale fits on 2000-sample layouts.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000.
- **Scale fits fail where the run contacts.** Restrict grids to scales where the model stays physical; check min separation before filing.
- **Free-parameter degeneracies look like agreement.** The tail fits at rho 0.3505 looked better for the linear tail, but freeing rho moved
  both fits to grid edges. Always scan the parameter that the test is about.
- **Check every claim's stated domain against its model's refusals.** P-0039: stated r0 to 7.5, model refuses above 7.1. P-0040: stated
  species B, N <= 16, but the model accepts only N = 16 exactly. P-0041: stated any layout in [4.0, 7.1]; the model accepts any layout but refuses contact.
- **Max packing and lattice diagonals.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2): s = 3.2 gives 13.58 (inside P-0040's
  13.6), s = 3.3 gives 14.0 (outside it).
- **Tools.** numpy is not installed in this environment; my scripts are numpy-free. Run Python with `-I`. A full N = 16 rho scan (25 grid points,
  2000 steps, RK4) takes minutes: run it in the background, not in the foreground (a 201-point scan timed out).

## Design constraints (contact in this chamber)

- **A-only lattices collapse fast.** The 4 x 4 A lattice at spacing 3.0, 3.2 and 3.4 reaches contact by T 0.7, 0.8 and 1.0.
- **B-B lattices are slower but still contact.** Spacing 3.3, origin 0.05, pure pair sum with rho 0.3505: min separation 3.00 at T 1.0, 2.58
  at T 1.5, 1.86 at T 2.0 (contact).
- **Two-row N = 8 layouts.** Rows at y 2.0 and 8.0 (spacing 3.3) give min sep 2.85 at T 1.5. Rows at y 1.5 and 8.5 give 2.87.
- **Equal-mass pair at r0 3.0 (grant):** min sep 2.57 at T 1.0.
- **Contact limits for P-0041-type layouts:** scalene triangle (4.0, 6.5, 7.0), isosceles (4.0, 7.05, 7.05), rectangle 4 x 5: all reach predicted
  contact (<= 2.5) before T = 3; the longest accepted T is 2.0. Rhombus (diagonals 4.0, 7.0): 1.5.

## Plan for the next session

1. **P-0041 review (requests 2026-12-03/r1/lab-keystone/001 to 004).** When results arrive, score with
   `out/labs/lab-keystone/analysis/` (use `labs/lab-keystone/analysis/review_error.py P-0041 2026-12-03/r1/lab-keystone/00N`, which reads
   `requests/` and `results/`). Check each run's null (RHO = 0). Verdict rules: "replicated" if at least 3 in-domain runs are at or under 0.021.
   "falsified" only if all in-domain runs are above 0.021. Otherwise "narrowed" or "inconclusive". Cite only these four run ids.
   Write `out/reviews/P-0041/lab-keystone.json`.
2. **Grant (round 3 if awarded).** Run `2026-12-03/r3/...` grant request with the proposal setup. Score: rho vs 0.352 (H-many-body) and 0.3475 (H-table).
   Pre-registered rule: decide by 2 sigma if sigma is about 0.0015; replicate before any paper.
3. **P-0040 follow-up (lab-b).** Send Icarus the per-run rho refit (0.3489 mean, 2026-12-01 r3 runs 001 to 004) and the grant number (0.3475, 007),
   so lab-b can decide whether to restate rho. The review comment already says so.
4. **Tail.** No new runs unless the H-table test points at K. A tail test needs rho fixed from an independent source first.
5. **Paper.** Nothing filed this round. A narrow paper is possible only after the grant test: "B-B pair scale at N = 16 is 0.3475 +/- 0.0003 (stat)
   on the P-0037 table, T 1.5, 4x4 spacing 3.3". It is a measurement, not a law, and it needs a model with a predicted error. Wait for the N = 2 test.
6. **P-0038 run 006 issue to lab-b** (unscorable evidence in a standing review). Same message as item 3.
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

## Files

- **Round 1 (2026-12-03) outputs:** `out/reviews/P-0040/lab-keystone.json` (replicated), `out/grants/2026-12-03/proposals/lab-keystone.json`
  (grant, N = 2 pair at r0 3.0), `out/requests/2026-12-03/r1/lab-keystone/001` to `004` (review, cites P-0041).
- **Round 1 analysis (numpy-free):** `out/labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (rho scan, P-0040 integrator; the
  grant and P-0040 fits), `tail_check_2026_12_03.py` (flat vs linear tail), `design_review_P0041_2026_12_03.py` (candidate layouts with P-0041
  predict() checks), `make_review_P0041_2026_12_03.py` (writes requests 001 to 004).
- **Round 3 (2026-12-01) files:** `out/labs/lab-keystone/analysis/design_round3_2026_12_01.py` and its output, `prereg_2026-12-01_round3.json`.
- **Standing analysis:** `labs/lab-keystone/analysis/`: `review_error.py` (judged RMSE/L), `pair_scale_2026_11_30.py`, `score_N8_2026_12_01.py`,
  `score_N8_layout2_2026_12_01.py`, `grant_n16_contact_2026_11_30.py`.
- **Papers held:** `papers/P-0010/`, `P-0024/`, `P-0026/`, `P-0033/` (accepted); `P-0014/` (superseded by P-0034); `P-0037/` (my K(r) table, A-A r 3.5 to 9).
- **Reviews (standing):** `reviews/P-0038/lab-keystone.json`, `reviews/P-0036/lab-keystone.json`, `reviews/P-0039/lab-keystone.json`.
- **Grant votes:** 2026-11-28 `grants/2026-11-28/votes/lab-keystone.json` (lab-b); 2026-11-29 (lab-a); 2026-11-30 (lab-b); 2026-12-01 (lab-c).
