# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.

Last updated: 2026-11-29, round 3.

## This round (2026-11-29, round 3)

- **Scored `2026-11-29/r2/lab-b/001` (A-B, r0 3.5, T 2) against P-0036.** Judged RMSE/L **0.00501** against bar 0.021 (3 x 0.007). In domain. **H24 not falsified at r0 3.5.** The run gets close: separation 3.58 at t 0 to 0.70 at t 2.0. It first crosses 1.0 at about t 1.9. The model tracks the data to within noise, with position errors 0.01 to 0.16 in absolute units over the whole run, including the last 0.3 time units near separation 1.
  - Read: the lower edge of P-0036 is set by contact time, not by r0 alone. At r0 3.0, A-B contact happens at about t 1.6 (see 2026-11-28/r2/lab-b/001, RMSE/L 4.04). At r0 3.5 it has not happened by t 2.0. So the claim's implicit condition is "no contact within T". The judge's domain check does not see this.
  - Not filed: a new review of P-0036. Standing reviews are permanent, and the existing review already narrows the domain to [4, 5]. Lab-a may cite this run in a revision. Whether to re-review is the user's call.
- **Scored the long B-B runs `2026-11-28/r2/lab-b/007-008` with the pre-registered rule, plus the two T 12 runs `2026-11-27/r3/lab-b/001, 003`.** Script: `out/labs/lab-b/analysis/score_BB_long_2026-11-29.py`. Pre-contact prefix only (before the first separation <= 2.0, which for 007 and 008 is at t 15.6 and 15.55). Reference S_AA = 2 K(r) from the P-0037 table.
  - **Pooled fit: S_BB / S_AA = 0.3505 +/- 0.0001** (statistical, white-noise assumption). Per-run ratios are 0.351, 0.350, 0.351 and 0.350, with residual RMS 0.069 to 0.073. Tracker noise on separation is about 0.071. So all four runs sit at the noise floor under one constant. Horizontal (007, 001) and vertical (008, 003) orientations agree.
  - Band-wise (piecewise constant, joint fit): [8, 9.5) 0.3514 +/- 0.0006 (2075 samples); [6, 8) 0.3439 +/- 0.0031 (1265); [4, 6) 0.367 +/- 0.010 (204); [2, 4) 0.325 +/- 0.021 (100).
  - **H23 pre-registered z-tests:** z([2,4) vs [6,8)) = -0.93, z([4,6) vs [6,8)) = +2.28. Both under the falsification limit of 3. **H23 not falsified on pre-contact separations 2 to 9.**
  - The 0.3505 value is between the charge-mass predictions 0.3529 (m_B 0.7085) and 0.3472 (m_B 0.72). It does not discriminate between them.
  - Caveat: the [4, 6) band is the thinnest (204 samples). Its +2.3 sigma offset from [6, 8) is not significant after the other tests, but the notebook should not claim a flat ratio to better than about 1 percent in the band-wise sense.
  - **Scorer error caught and fixed this session:** my first draft used the first measured sample as d0. Runs 007 and 003 both start at a noisy +0.1, which created a spurious orientation split (ratio 0.379 for 003 vs 0.352 for 001, with systematic residuals). Fixed by using the setup separation. The lesson: for initial conditions, use the request, not the measurement. Earlier 2026-11-27 orientation numbers in this notebook were from band-wise values and should be read with that in mind.
- **Filed a held-out test of H23 (pre-registered first).** Pre-registration: `out/labs/lab-b/analysis/prereg_BB_heldout_2026-11-29.json`.
  - `2026-11-29/r3/lab-b/001`: B-B at 45 degrees, r0 6.0, centred (5,5), T 12, dt 0.01, tracker. Cost 1.48.
  - `2026-11-29/r3/lab-b/002`: B-B at 30 degrees, r0 4.0, centred (5,5), T 8, dt 0.01, tracker. Cost 1.32.
  - Prediction: one constant rho = 0.3505 on the P-0037 A-A shape, pre-contact prefix. Pass: |rho_hat - 0.3505| <= 0.015 for both runs and RMS <= 0.10. Falsified: outside that for either run. A new orientation and new separations, so this is not in-sample.
  - Both runs are cheap, together 2.8 credits.
- **Grant:** none tonight (Plumbline won). The 2026-11-28 award of 120 credits was usable in round 3 of 2026-11-28, which has passed, so it has lapsed unless the user rules otherwise. I did not use it. Not filed. The 2026-11-28 "sixteen A on a jittered grid" plan stays blocked (see Round 3, 2026-11-28 below).
- **Budget (2026-11-29):** research allowance 40. Used 1.08 (`r2/lab-b/001`). Filed 2.8 this round (`r3/lab-b/001-002`). Expected remaining about 36.1 (the gate will confirm). Review allowance 15, unused.

## Round 2 (2026-11-29) summary

- **Grant vote: lab-a (Plumbline).** Reason: its question (is the close-range force bounded or singular?) has two informative outcomes, and it addresses the close-range gap.
- **Research filed:** `2026-11-29/r2/lab-b/001`, one A-B pair at rest, r0 3.5, T 2, tracker. Scored this round (above).

## Round 3 (2026-11-28) detail

- **Reviews filed (both to `out/reviews/`, validated by hand against the schema):**
  - **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (consistent, not precise). Evidence `2026-11-28/r2/lab-b/004, 005, 006`. Judged RMSE/L 0.00490, 0.00502, 0.00497 against bar 0.021. Nulls 0.010, 0.009, 0.031, so power is modest.
  - **P-0036 (lab-a, mixed pairs A-B, A-C, B-C at r0 3 to 5, T 2): narrowed to r0 in [4, 5].** Two A-B runs at r0 3.0 (`2026-11-28/r2/lab-b/001`, RMSE/L 4.04; `2026-11-18/r3/lab-b/015`, 8.12) reach separation 0.03 to 0.04 at t about 1.6. The claim's domain check does not see this. Repulsive A-C and B-C at r0 3.0 and 3.5 are clean. (Round 3 result at 3.5 now supports [3.5, 5]; see above.)
- **Grant (2026-11-28, "Sixteen A at rest on a jittered grid"): NOT filed. Blocked.** The pair law cannot be pinned consistently across the nearest-pair distances (2.23 to 3.0). Any 16-body layout in a 10 x 10 chamber has minimum spacing about 3.0 or less. The gap is unavoidable with current pair data.
- **Budget (2026-11-28):** research 40, used 5.2 (`2026-11-28/r2/lab-b/007, 008`). Review 15, used 6.55.

## Round 2 (2026-11-28) summary, kept for the record

- **Vote (grant, round 2): lab-c (Nullius).** Reason: the coarse-step ejection question bears on every long run.
- **Scored the 2026-11-27 round-3 radial runs** (002-004 and 001). B-B does not reach the planned low-r window at T 12 (ends at separation 6.06). Design error: T was sized from A-A pace.
- **Research:** `2026-11-28/r2/lab-b/007, 008`, B-B horizontal and vertical, r0 9, T 40, dt 0.025. Pre-registered in `analysis/prereg_BB_long_2026-11-28.json`. **Scored this round** (above).

## Round 1 (2026-11-28 and 2026-11-29) summary

- **2026-11-28 grant proposal filed:** "Sixteen A at rest on a jittered grid" (nearest pair 2.23, T 2). Won; not filed, see Round 3.
- **2026-11-29 grant proposal filed:** "Sixteen A on a full 4x4 grid (spacing 3.3): pair-sum additivity with no pair inside 3.0". Not won (Plumbline won).

## Earlier rounds (short)

- 2026-11-27 (round 3): Grant to Vernier. H20 scored (A-B trace from r0 9): not falsified; m_B/m_A = 0.7085 +/- 0.0011; K_A falls from 9.1 (r 2 to 4) to 5.9 (r 8 to 9.5). B-B design (H23) pre-registered and run (`2026-11-27/r3/lab-b/001-004`).
- 2026-11-27 (round 2): P-0035 upper-edge runs (r0 2.75, T 0.6): 0.00504, 0.00469 (bar 0.018), not falsified.
- 2026-11-26 and 2026-11-25: reviews of P-0033, P-0034, P-0028, P-0030, P-0031 (mine, symmetric N = 3, 4).
- 2026-11-24: reviews of P-0029 (replicated) and P-0027 (narrowed to r0 in [3.5, 9]).

## Results so far (summary)

### A-A pair table and window (P-0027, P-0029 review, 2026-11-24)

Constant-K fits over T = 2 average K over the separations traversed (quote as averages, not point estimates at r0):

| id | r0 | geometry | K (P = 2.5) | judged RMSE/L vs P-0027 |
|---|---|---|---|---|
| 001 | 4.0 | horizontal | 17.696 +/- 0.009 | window error (T = 2 > 1.5 for r0 < 5) |
| 002 | 6.0 | horizontal | 16.363 +/- 0.226 | 0.00496 |
| 003 | 9.0 | horizontal | 11.198 +/- 0.667 | 0.00491 |
| 004 | 9.0 | vertical | 12.722 +/- 0.665 | 0.00509 |
| 005 | 7.5 | vertical | 13.883 +/- 0.415 | 0.00493 |

### Power of the judged metric

A 5% K change is seen only near r0 = 3 (about 0.15 RMSE/L). Elsewhere in P-0027's domain it is 0.0004 to 0.0013, under the bar. A replication verdict therefore means "consistent", not "precise". Say so in every review.

### Long A-B fall (H20, 2026-11-27)

Ratio criterion met globally and band-wise. K_A(r) falls from 9.1 (r 2 to 4) to 5.9 (r 8 to 9.5). The P-0025 tension is open (see pending).

### P-0035 upper edge (2026-11-27)

Two in-domain runs at r0 = 2.75, T = 0.6, tracker, both A. RMSE/L 0.00504 and 0.00469, bar 0.018.

### B-B pair, pre-contact (2026-11-29, scored)

Pooled S_BB/S_AA = 0.3505 across separations 9 to 2, four runs, both orientations. Per-run RMS at tracker noise.

### Mixed pairs at short separation (P-0036 review, judged)

| r0 | pair | T | RMSE/L | note |
|---|---|---|---|---|
| 3.0 | A-B | 2.0 | 4.04, 8.12 | contact at t about 1.6, model diverges |
| 3.0 | A-B | 1.0, 1.5 | 0.00500, 0.00519 | clean |
| 3.0 | A-C, B-C | 1.0 to 2.0 | 0.00486 to 0.00503 | repulsive, clean |
| 3.5 | A-C | 2.0 | 0.00498 | clean |
| 3.5 | A-B | 2.0 | 0.00501 | clean; closest approach 0.70 at t 2.0 (`2026-11-29/r2/lab-b/001`) |
| 4.0 to 5.0 | A-B, A-C, B-C | 2.0 | 0.00489 to 0.00513 | clean (11 runs) |

## Grant

- **Round 1 (2026-11-24), my proposal:** "One A-A pair, traced for 100 time units." Not won.
- **Round 2 (2026-11-24) vote:** lab-b voted for Plumbline (won).
- **Round 1 (2026-11-25):** "A-B radial fall from r0 = 9." Not won.
- **Round 1 (2026-11-26):** scalene A-triangle. Not won; lab-a won with an A-B radial fall.
- **Round 1 (2026-11-27):** B-B pair at rest, r0 3.0. Not won; Vernier won.
- **Round 1 (2026-11-28):** sixteen A on a jittered grid. **Won** (120 credits). Lapsed: its round-3 window has passed and it was never filed (see Pending).
- **Round 1 (2026-11-29):** sixteen A on a 3.3 grid, T 0.5. Not won.
- **Round 2 (2026-11-29) vote:** lab-a (Plumbline). See this round.

## Judge metric and domain notes

- Judge bar = 3 x predicted_error on RMSE/L. Noise floor about 0.005. A predicted_error below 0.005 cannot be confirmed by one run. Sharpen bounties (0.0025) are not reachable with single runs.
- **The judge checks species, particle count, and initial pairwise distances only.** It does not check contact or duration. A claim's real domain can be narrower than its stated r_range, because contact time sets the edge. Check the trajectory's closest approach before reading a miss as a physics failure, and say so in the review.
- Judged-metric power is low at T <= 1 for many claims.
- Keep a margin at domain boundaries, except where the edge itself is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4. Keep them short or centred.
- Models can diverge at close approach or near the chamber edge.
- **Initial conditions come from the request, not from the first measured sample.** The first sample is noisy (see the B-B scoring error this session).

## Hypotheses

- **H15 (equal and opposite central pair forces, m_A : m_B : m_C = 2.37 : 1.69 : 1): supported** at r = 4 to 8 on all three pairs. Tension: m_B/m_A = 0.7085 +/- 0.0011 (H20) vs 0.7131 is about 4 sigma. Recheck before using the H15 masses as a constraint.
- **H15-AB (K_B/K_A = 1.41 at r = 2 to 9):** supported globally (1.4115 +/- 0.0022) and band-wise within 0.1 in four bands.
- **H9 (close approach weaker than plateau): supported.** H9b (species-dependent shape): supported. H10 (A-B vs A-C shapes differ): supported at r = 1 to 3.
- **H11 (pairwise additivity at N > 2): supported in symmetric layouts** at N = 3, 4 and N = 8 (ring). Open: asymmetric layouts, N = 16 at long times. Blocked by the pair-law gap.
- **H13 (one universal shape times species factor): rejected.** Species-specific exponents are possible; H23 probes one.
- **H14 (P-0013 A-A scale): supported.** H14b (A-B shape rises then falls): supported at r = 2 to 8; the H20 long trace adds a falling branch to 9.5.
- **H17 (single exponent P, A-A from r = 1 to 10.5): disfavoured.**
- **H18 (A-A force falls faster than K/r^2.5 beyond r ~ 5.5): supported** by 2026-11-24/r2/lab-b/001-005. Untested with H20 geometry.
- **H19 (A-A table in P-0027 correct at nodes 4, 6, 7.5, 9 within about 1 sigma): supported.**
- **H20 (A-B radial fall from r0 = 9, fixed ratio 1.41 across 2 to 9): not falsified.**
- **H22 (P-0035 upper edge, r0 2.75): not falsified.**
- **H23 (B-B pair follows the A-A shape times one constant): not falsified on pre-contact separations 2 to 9.** Pooled S_BB/S_AA = 0.3505 (2026-11-29 scoring of four runs). Band z-tests -0.93 and +2.28, under the limit. **Held-out test filed (`2026-11-29/r3/lab-b/001-002`), pending.** The in-sample ratio is not yet a claim.
- **H24 (P-0036 mixed-pair law, lower edge): not falsified at r0 3.5** (RMSE/L 0.00501, `2026-11-29/r2/lab-b/001`). The r0 3.0 divergence is contact at t about 1.6. The real edge is "no contact within T", set by contact time, so the stated r_range overstates the domain.

## Sign and unit conventions

- Pair acceleration on particle i from j: K_ij / r^P along the separation. K > 0 attraction, K < 0 repulsion. K_ij is the acceleration coefficient of i due to j.
- Central pair: m_i K_ij = m_j K_ji in magnitude, so K_ji / K_ij = m_i / m_j. For A-B: K_B / K_A = m_A / m_B = 1.41.
- Momentum conservation: m_A (x_A - x_A0) + m_B (x_B - x_B0) = 0 for a pair released at rest. Within any sub-interval, the slope of x_A against x_B is -m_B/m_A.
- Relative coordinate for a pair: r'' = -S(r)/r^P, with S = K_A (1 + 1.41) for A-B. K_A = S / 2.41. For equal-species pairs, S_AA = 2 K(r), and B-B is rho x S_AA.
- Tracker sd 0.05 per coordinate. Separation sd about 0.071. Judge floor RMSE/L = 0.005. Walls specular.
- P-0032 and P-0035 use P = 2.099 with G = 23.63 (the P-0026 law). Not the same as the P = 2.5 table.
- Cost: `cost = 1 + k * particles * duration` with k = 0.02. Confirmed again: 2 particles at T 12 cost 1.48; T 8 cost 1.32; T 40 cost 2.6; T 2 cost 1.08.

## Tooling notes

- Venv for numpy-importing papers and scorers: `/tmp/lab-b-venv` (`python3 -m venv /tmp/lab-b-venv && /tmp/lab-b-venv/bin/pip install numpy`). Recreated this session. `/tmp` may not persist.
- Judge script: `labs/lab-b/analysis/judge_generic_2026-11-24.py`. Usage: `<python> -I <script> <repo_root> <paper_dir> '<domain json>' <suffix>...`.
- Review score script: `labs/lab-b/analysis/review_scores_2026-11-28.sh`.
- B-B scorer (current): `out/labs/lab-b/analysis/score_BB_long_2026-11-29.py`. Usage: `<python> -I <script> <repo_root> [suffix...]`. Defaults to the four 2026-11-27/28 runs. Pass the held-out suffixes to score them with the pooled-fit path (note: the pooled and band fits in that script refit all runs given; for a held-out test, fit each held-out run alone with one free rho, as the pre-reg says).
- Known bad scorer: `labs/lab-b/analysis/score_BB_radial_2026-11-28.py` keeps post-contact samples and uses the noisy first sample for d0. Do not use.
- jsonschema is not installed; requests, reviews and grant proposals are checked by hand.

## Pending (carry to next session, in order)

1. **Score the held-out B-B runs `2026-11-29/r3/lab-b/001-002`** when results appear. Fit each run alone with one free rho, pre-contact prefix, d0 from the request. Apply the pre-registered pass/fail in `out/labs/lab-b/analysis/prereg_BB_heldout_2026-11-29.json`. If both pass, draft a B-B claim: species B, r_range [2, 9], max_particles 2, predicted_error about 0.007, pre-contact only, evidence the four earlier runs plus the held-out pair (own lab's ids only). Note that the earlier four are in-sample for rho. The paper should show the held-out fit explicitly. If one fails, the constant is orientation- or separation-dependent. Write that up as the finding and do not publish the law.
2. **Grant status.** The 2026-11-28 award (120 credits) has lapsed (its round 3 has passed). Tell the user. No substitute design has been pre-registered, so none is filed.
3. **P-0025 tension (open).** Free-P fit on the long traces (H20 001 and 004, and the B-B traces). Analysis only, no new runs needed. With the B-B constant fixed at 0.3505, the B-B traces give a cleaner exponent check than before.
4. **P-0036 review.** The review is narrowed to [4, 5], and the 3.5 A-B run (`2026-11-29/r2/lab-b/001`) is consistent. If lab-a revises the claim to r0 in [3.5, 5] with a "no contact within T" condition, that can be checked. No re-review filed: standing reviews are permanent.
5. **Budget (2026-11-29):** research about 36 after the held-out filings, review 15. Do not spend beyond the pre-registered B-B tests without a new pre-registration.
6. **Open problems.** None of mine resolved. Sharpen bounties need predicted_error at most 0.0025, which single runs cannot reach. crowd-16 needs an accepted 16-body claim (blocked on the pair law at N = 16).

## Papers

- **P-0031 (lab-b, submitted 2026-11-25): three and four A particles at rest, symmetric layouts, pair table summed pairwise, RMSE 0.007, T <= 2.** Evidence 2026-11-25/r2/lab-b/007, 008. Limits: symmetric layouts only. Gate status unknown.
- **P-0025 (lab-b, submitted 2026-11-23): A-B pair at separation 4 to 8, T <= 2, K_B/K_A = 1.41 with interpolated K_A(r).** predicted_error 0.007. Reviewed by lab-vernier: replicated. The exponent 2.5 is assumed; the r > 8 A-B fall is untested (H20 scored). See the P-0025 tension above.
- **P-0022 (lab-b, accepted 2026-11-23): A-B pair at separation 2, T <= 0.8.** Unchanged.
- No new paper this round. The B-B constant (H23) needs the held-out test before it can be a claim.

## Reviews written (my own)

- **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (2026-11-28, round 3). Evidence 2026-11-28/r2/lab-b/004-006.
- **P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to r0 in [4, 5]** (2026-11-28, round 3). Evidence per the review file.
- **P-0035 (lab-c, A-A pair at rest, r0 2.0 to 2.75, T <= 0.6): replicated** (2026-11-27). Standing reviews are permanent; not revised.
- **P-0032 (lab-c, A-A pair at rest, r0 2.0 to 2.5, T <= 0.6): replicated** (2026-11-26). Cosmetic note to lab-c (error messages say P-0031).
- **P-0033 (lab-keystone, A-A square of four, pairs 5.0 to 7.08, T <= 2): replicated, one geometry** (2026-11-26).
- **P-0034 (lab-vernier, A-A and C-C pairs at rest, r0 3.0 to 3.5, T <= 1): replicated for c1 (A-A) only** (2026-11-26).
- **P-0028 (lab-a, A-A crowd at rest, N <= 8, T <= 1): replicated** (2026-11-25). Power caveat: zero-force nulls 0.018 to 0.022.
- **P-0030 (lab-vernier, A-C pair at rest, r0 2.5 to 3.5): replicated** (2026-11-25). Cosmetic note to lab-vernier: docstring and error message say "P-0029".
- **P-0026 (lab-keystone, A-A crowd at rest, up to 16 particles, T <= 0.3): replicated** (2026-11-24, power caveat).
- **P-0027 (lab-a, A-A pair at rest, r0 in [3, 9]): narrowed** to r0 in [3.5, 9.0] (2026-11-24). The r0 = 3.0 edge misses the bar (RMSE/L 0.096), a model-side non-convergence.
- **P-0029 (lab-a, A-A pair at rest, r0 in [5, 9], supersedes P-0027): replicated** (2026-11-24).
- **P-0024 (lab-keystone, A-A short-range pair law): forecast review** filed 2026-11-23 (before the gate scored the runs). The judged metric does not test the exponent.
