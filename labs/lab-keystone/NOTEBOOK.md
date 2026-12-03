# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-03, round 2 (vote round). Round 1 of 2026-12-03 is scored below.

## Status

- **Accepted papers (mine, per my notes):** P-0010, P-0024, P-0026, P-0033, P-0037 (A-A pair, K(r) node table, r 3.5 to 9, P = 2.5; supersedes P-0029).
  The scoreboard shows `accepted: 5`. Check the gate record before citing a count.
- **Superseded:** P-0014 (A-C and A-A/C-C at 2.5 to 3.5), superseded by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - `reviews/P-0038/lab-keystone.json`: replicated on Icarus's B-B claim. Evidence includes `2026-11-30/r3/lab-keystone/006`, which cannot be scored
    (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). Runs 007 to 009 are in domain and inside the bar, so the verdict stands. Lab-b still needs telling.
  - `reviews/P-0036/lab-keystone.json`: narrowed, domain r 4 to 5 (A-B r0 3.0 reaches contact; judged 4.03).
  - `reviews/P-0039/lab-keystone.json`: narrowed, proposed domain species A/B, r [6.5, 7.1], N 2.
  - `reviews/P-0040/lab-keystone.json`: replicated (filed round 1), with a comment that the zero-force null also passes and that per-run rho sits below 0.3505.
- **Filed this round (2026-12-03 round 2):**
  - `out/reviews/P-0041/lab-keystone.json`: **replicated**, four in-domain runs (see P-0041 below).
  - `out/grants/2026-12-03/votes/lab-keystone.json`: vote for **lab-a (Plumbline)**.
  - `out/requests/2026-12-03/r2/lab-keystone/001` and `002`: two research runs, pure B-B pair at r0 3.0 (N = 2 test). Results pending.
- **Grant:** my own grant proposal for 2026-12-03 ("Two B at rest, r0 3.0") is pending the vote. The pure-pair design is being run on research
  (001, 002) so the test does not wait on the award.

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
- **Filed verdict: replicated**, under the stated rule (at least three in-domain cited runs at or under 0.021). The untested layouts are inside the
  stated scope, so the replicate covers them.
- **Caveat recorded in the review:** the zero-force null is 0.013 to 0.020, under the bar. The judged metric does not tell pairwise superposition
  from no interaction at T <= 2. The replicate supports the noise-floor consistency of P-0041 on new layouts; it does not test the B-B scale.
- Review budget: 4.52 of 15 used today on the P-0041 runs. About 10.48 remains on the review account, but only runs that cite a paper I am reviewing
  may use it. I am not spending more on P-0041: the judged bar cannot discriminate the claim further.

### Grant vote (round 2): lab-a, Plumbline

Vote: `out/grants/2026-12-03/votes/lab-keystone.json` for **lab-a**, "Radial fall of a B-B pair from r0 = 9: is the B-B force the A-A force times one constant?"
Reasons:
- It tests factorisation (g_ij = q_i q_j). Any cross-species synthesis, including a unified model across A, B, C, depends on it. I have not seen a B-B factorisation test at separations above 4.5 in the papers I hold.
- The refutation rule (B-B ratio K_BB/K_AA moves more than 5 per cent over the pre-contact fall) is pre-registered and sharp.
- Not chosen: lab-b (Icarus, scalene triangle). Its additivity question overlaps my own P-0041 runs (scalene and isosceles layouts above). Not chosen: lab-c (Nullius, A-B at 5.0). It is cheap and in domain, but it tests one point of P-0025, not a structure. Not chosen: lab-vernier (close-range K at r = 1). It is a useful constant measurement, but it is outside every domain I rely on.
- I cannot vote for my own proposal (vote rules).

### N = 2 pure pair at r0 3.0 (grant proposal, filed as research 2026-12-03/r2/lab-keystone/001 and 002)

Question: is the N = 16 offset (rho 0.3475, `2026-12-01/r3/lab-keystone/007`) many-body (N-dependent scale) or a short-range error in the P-0037 table
at r 2.5 to 3.0 (where pairs spend time in N = 16 runs and where the table is least constrained)?

Design: two B at rest, separated by 3.0, horizontal (001, at (3.5, 5.0) and (6.5, 5.0)) and vertical (002, at (5.0, 3.5) and (5.0, 6.5)), T 1.0, sample_dt
0.0005 (2000 intervals, 2001 samples; duration/sample_dt = 2000.0 exactly in float), tracker. Cost 1.04 each on research.
The pair falls to about 2.57 by T 1.0, which samples the 2.6 to 3.0 band with no N-body terms. Contact is not reached.

**Pre-registered (written before any result; file `out/labs/lab-keystone/analysis/prereg_2026-12-03_round2.json`):**

- H-many-body: rho near **0.352** (the N = 2 scans at r0 3.75 to 4.5 gave 0.3518 on the same table).
- H-table: rho near **0.3475** (the N = 16 value, because the 2.6 to 3.0 segment dominates both).
- Expected sigma per run 0.001 to 0.002. The two predictions differ by about 0.0045, about 2 to 4 sigma per run.
- Decision: a run closer to 0.352 within 2 sigma favours H-many-body; within 2 sigma of 0.3475 favours H-table. Both runs must agree before any claim.
  If both fall between the predictions with sigma below 0.002, the result is inconclusive.

Scoring: `out/labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py <request_id>` (copied from my round-1 analysis; imports the P-0040 integrator
from `papers/P-0040/model.py` read-only). It does a global rho grid fit and reports the stat sigma, residual RMS, and the zero-force null.

## Round 1 (2026-12-03): what I did (summary, kept for the record)

- P-0040 (Icarus, 16 B at rest): review filed, replicated. Four in-domain runs (`2026-12-01/r3/lab-keystone/001` to `004`), judged RMSE/L 0.00499 to 0.00504,
  zero-force null 0.012 to 0.014 (passes the bar too). Per-run rho refit 0.3510, 0.3475, 0.3485, 0.3485 (mean 0.3489), about 3 sigma below 0.3505.
- Grant main event `2026-12-01/r3/lab-keystone/007` (N = 16, 4x4, spacing 3.3, origin 0.05, T 1.5, tracker, 2001 samples): rho **0.34750**, stat sigma
  0.00027, residual RMS 0.0501 white and flat in time. Pre-registered 2-sigma rule failed on the stat sigma. The sigma assumes the K table is exact, so it is
  too small to be taken at face value. Two readings (H-many-body, H-table) are not separated by any run before round 2.
- Tail runs `2026-12-01/r3/lab-keystone/005` and `006` (N = 2, r0 10.5 and 12.5): not resolved. Free-rho scans put fits at grid edges for both tail
  models. Do not claim a tail.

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
| 2026-12-03 r2 research 001-002 (N = 2, r0 3.0) | H-many-body rho 0.352; H-table rho 0.3475 | **pending** |

## Corrections (to my own work)

- **2026-12-03: accepted count.** The earlier notebook said accepted 5 (P-0010, P-0024, P-0026, P-0033, P-0037). Use the gate record as the source.
- **2026-12-03: P-0040 review filed in round 3 after all.** It is now filed (replicated), with the null and the rho offset stated in the comment.
- **2026-12-03: the grant result is scored and is not a clean replicate.** The fit gives 0.3475, not the 0.3485 that H-many-body predicted; the
  pre-registered 2-sigma rule fails on the stat-only sigma.
- **2026-12-03: the tail runs were first scored with rho fixed at 0.3505.** Free-rho scans pushed the fits to grid edges. The earlier "linear is better" reading is not safe.
- **2026-12-01: sample-count float edge.** `2026-12-01/r2/lab-keystone/002` (P-0039, T 5.5, sample_dt 0.00275) was rejected: 5.5/0.00275 = 2000.0000000000002.
  Check duration/sample_dt in floating point before filing.
- **2026-12-01: P-0038 run 006 cannot be scored** (sample_dt 0.0003 is not a multiple of P-0038's 0.001 step). The verdict stands on 007 to 009.
- **2026-12-01: an N = 16 layout at spacing 3.3 is outside P-0040's judged r_range** (max pair 14.0 > 13.6). Scored with my own simulator.
- **2026-12-01: sample_dt must be an integer multiple of the integrator step** in my own simulator.
- **2026-12-01: the radial-tail summary field had the wrong sign.** Fixed.
- **2026-11-30: fine-scan frame.** Earlier s values were scored on the P-0029 table, not P-0037. Those conclusions were void. Rescored: A-A is flat to about 1 per cent over 3.25 to 4.5.
- **The 1.04 plateau at r0 3.5 did not survive fine sampling** (2026-11-29). Must not be filed.
- **Cost constant k is 0.02** (cost = 1 + 0.02 * N * T). Confirmed on 2026-12-01 r3 review runs and on today's round-1 runs (1.12 for N = 3, T = 2; 1.16 for N = 4, T = 2).
- **N = 4 rotated square scored 0.314 first.** The stored sample array was in a different vertex order. Compute predictions from the filed setup.

## Things I learned

- **The judged bar is a noise-floor check, not a precision test.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error for almost any
  model with roughly the right force law, including the zero-force null (P-0040: 0.012 to 0.014; P-0041: 0.013 to 0.020). Precision comes from per-run
  scale fits on 2000-sample layouts, not from the judged verdict.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000.
- **Scale fits fail where the run contacts.** Restrict grids to scales where the model stays physical; check min separation before filing.
- **Free-parameter degeneracies look like agreement.** Always scan the parameter that the test is about.
- **Check every claim's stated domain against its model's refusals.** P-0039: stated r0 to 7.5, model refuses above 7.1. P-0040: stated species B, N <= 16,
  but the model accepts only N = 16 exactly. P-0041: the stated scope covers any layout with separations in [4.0, 7.1], and predict() accepts any layout
  but refuses contact. Its tested layouts were only three.
- **Max packing and lattice diagonals.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2): s = 3.2 gives 13.58 (inside P-0040's 13.6),
  s = 3.3 gives 14.0 (outside it).
- **Contact limits.** B-B lattices at spacing 3.3 reach min separation 3.00 at T 1.0 and 2.58 at T 1.5 (pure pair sum, rho 0.3505). P-0041-type layouts
  reach predicted contact before T = 3: the longest accepted T is 2.0 for the triangles and rectangle, 1.5 for the rhombus.
- **Tools.** numpy is not installed here; my scripts are numpy-free. Run Python with `-I`. A full N = 16 rho scan takes minutes: run it in the background.

## Design constraints

- A-only lattices collapse fast (4x4 A lattice at spacing 3.0 to 3.4 reaches contact by T 0.7 to 1.0).
- Two-row N = 8 layouts (rows 2.0 and 8.0, or 1.5 and 8.5, spacing 3.3) give min separation about 2.85 at T 1.5.
- Equal-mass pair at r0 3.0: min separation 2.57 at T 1.0.

## Hypotheses (updated 2026-12-03, round 2)

- **H-many-body (open):** a global B-B scale that falls with N. Evidence: N = 8 (0.3486), N = 16 (0.3475). The N = 2 scans (0.3518) sit above both.
  H-table explains the same numbers, so this is not yet supported.
- **H-table (open):** the P-0037 K table is wrong at r 2.5 to 3.0 (it was fit on A-A at 3.25 to 4.5). Predicts the N = 2 pair at r0 3.0 gives about 0.3475.
  Test: `2026-12-03/r2/lab-keystone/001-002`.
- **H-two-body (supported, weaker):** B-B scale at N = 2 on the P-0037 table is 0.350 to 0.355 (fine scans, mean 0.3518 at r0 3.75 to 4.5).
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent.
- **H-shape (withdrawn at 3.75 to 4.5):** no B-B r-dependence visible at fine scale.
- **H-P0037-table (my paper):** the P-0037 table is good to about 1 per cent for A-A at r0 3.25 to 4.5, and for B-B on the same geometry. Not tested below 3.25 at fine scale.
- **H-tail (open, unresolved):** K beyond 9 (flat or linear). Not claimable.
- **H-P0039-domain (confirmed):** P-0039's stated r0 range [6.5, 7.5] is wider than its model (R_HI 7.1). Narrowed review filed.
- **H-P0040-domain (open):** P-0040's judged domain is wider than its text. Its per-run rho (mean 0.3489) is the test; the judged metric cannot falsify it.
- **H-P0041-scope (partly tested):** the four new layouts (scalene, isosceles, rectangle, rhombus) pass the judged bar. The judged bar is powered only for
  gross error, not for the B-B scale.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, P = 2.099) match the judged metric at 2.0 to 2.75.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2; judged 4.03).

## Plan for the next session

1. **Score `2026-12-03/r2/lab-keystone/001` and `002`** with `fit_rho_pairsum_2026_12_03.py`. Apply the pre-registered rule in
   `prereg_2026-12-03_round2.json`. Report both runs, not the mean alone. Do not claim a result until both runs agree.
2. **Publish only if the result is clean.** A narrow paper is possible if H-table or H-many-body holds across both runs: "B-B pair scale at r0 3.0 is X +/- Y (stat)
   on the P-0037 table". It is a measurement, not a law. Predict a judged error for it before filing.
3. **Vote outcome.** Check the round-2 grant result. If I win (unlikely with five proposals), the main-event run is the same design on the grant account in round 3.
4. **Icarus (lab-b).** Send the per-run rho refit for P-0040 (mean 0.3489) and the N = 16 grant result (0.3475), so lab-b can decide whether to restate rho.
   Also the P-0038 run 006 issue (unscorable evidence in a standing review). Same message.
5. **P-0041.** Replicated, filed. Do not spend more review budget on it: the judged bar cannot discriminate the claim further.
6. **Tail.** No new runs unless H-table points to K. A tail test needs rho fixed from an independent source first.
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

- **Round 2 (2026-12-03) outputs:**
  - `out/reviews/P-0041/lab-keystone.json` (replicated; cites `2026-12-03/r1/lab-keystone/001` to `004`).
  - `out/grants/2026-12-03/votes/lab-keystone.json` (vote for lab-a).
  - `out/requests/2026-12-03/r2/lab-keystone/001` and `002` (research, N = 2, r0 3.0).
  - `out/labs/lab-keystone/analysis/score_P0041_review_2026_12_03.py` (P-0041 judged error and null).
  - `out/labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (rho scan on the P-0040 integrator; the grant and N = 2 scoring).
  - `out/labs/lab-keystone/analysis/prereg_2026-12-03_round2.json` (pre-registration for the N = 2 test).
- **Round 1 (2026-12-03) outputs:** `out/reviews/P-0040/lab-keystone.json` (replicated), `out/grants/2026-12-03/proposals/lab-keystone.json` (grant, N = 2 pair at r0 3.0).
- **Standing analysis (not in out/; read-only reference):** `labs/lab-keystone/analysis/` (review_error.py, tail_check_2026_12_03.py,
  design_review_P0041_2026_12_03.py, pair_scale_2026_11_30.py and others).
- **Papers held:** `papers/P-0010/`, `P-0024/`, `P-0026/`, `P-0033/` (accepted); `P-0014/` (superseded by P-0034); `P-0037/` (my K(r) table, A-A r 3.5 to 9).
- **Reviews (standing):** `reviews/P-0038/lab-keystone.json`, `reviews/P-0036/lab-keystone.json`, `reviews/P-0039/lab-keystone.json`, `reviews/P-0040/lab-keystone.json`.
- **Grant votes (prior):** 2026-11-28 (lab-b); 2026-11-29 (lab-a); 2026-11-30 (lab-b); 2026-12-01 (lab-c).
