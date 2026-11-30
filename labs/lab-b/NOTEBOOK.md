# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.

Last updated: 2026-11-30, round 3 (grant round).

## This round (2026-11-30, round 3, grant round)

- **Grant won (120 credits, "Sixteen B on a 4x4 grid (spacing 3.0), at rest: does the B pair law sum to N = 16?").** I filed the voted design unchanged: 16 B at rest, corners at 0.5 and 9.5, spacing 3.0, T 1.0, sample_dt 0.01, tracker. Request: `out/requests/2026-11-30/r3/lab-b/001.json` (account `grant`, cost 1.32). Credits left unused: about 118.7. Unused grant credit lapses (the 2026-11-28 award did). I did not spend it on untested runs.
- **Pre-check before filing (`analysis/grid16_precheck_2026-11-30.py`, output `grid16_precheck_2026-11-30.txt`).** The prediction is the N-body pairwise sum: 120 pairs, rho 0.3505, P-0037 K table, flat beyond r = 9. Facts:
  - 24 pairs start at 3.0 (nearest), 22 pairs are beyond r = 9 (max 12.73).
  - T = 1: nearest pair falls to 2.62 at most. No contact. This is the clean window.
  - T = 1.5: falls to 2.05. T = 2: falls to 0.81, past contact. The design can't be run longer at this spacing. T 1.0 is the only duration in the clean window, so I kept it.
  - Predicted displacement at t = 1: mean 0.40, max 0.54.
- **Power problem found, disclosed in the request.** The pitched judge rule ("falsified if RMSE/L > 0.02") cannot falsify much at T = 1:
  - Null (no pair force at all): RMSE/L 0.0135 vs baseline. Below 0.02. A pass would be consistent with zero interaction.
  - rho x0.8 or collective 0.8x: 0.0028. Not visible under the judged bar. The judge's noise floor is about 0.005.
  - K = 0 beyond r = 9: 0.0006. Not visible.
  - So the judged metric is uninformative here, and my grant pitch overstated what a pass shows. I say so in the notebook, the request's purpose, and the prereg. A pass on the judged bar is not evidence for the law.
- **Real test: my own pre-registered trajectory fit** (`analysis/prereg_grid16_2026-11-30.json`, written before the run returns). One global rho, fitted by least squares to all 16 x 101 tracker samples (x and y), with the N-body model re-simulated for each trial rho.
  - Pass: |rho_hat - 0.3505| <= 0.010 and fitted residual RMS <= 0.075 (absolute).
  - Fail: |rho_hat - 0.3505| > 0.020, or residual RMS > 0.10.
  - Expected precision, from the RMSE sensitivity (rho x0.8 gives 0.0277 absolute RMS difference): delta chi^2 of about 1000 for a 20% rho change, so SE(rho_hat) about 0.002. My estimate; the scorer will check it.
  - Flat-K beyond 9 (K = 0 beyond 9 changes the prediction by 0.0063 absolute RMS) gives delta chi^2 about 7. A weak check. It is reported as measured, with no claim below a delta chi^2 of 10.
  - Blind spot: a three-body or screening effect that rescales every pair the same way is indistinguishable from a rho change. The B-B pair law already fixes rho to about 0.0001 (statistical), so a rho_hat away from 0.3505 would show a sum-law failure.
- **Not filed this round:** no research requests. Research budget left: about 36.4 (3.59 used, `2026-11-30/r1/lab-b/001-003`). No papers await my review (`Papers awaiting review by you: none`). Review credits unused.
- **Grant vote (round 2, 2026-11-30): lab-keystone.** Reason: cheapest N=16 test (T 2), crowd-16 target, mixes species, numeric pass/fail. (Round 2 vote file: `out/grants/2026-11-30/votes/lab-b.json`.)

## Round 2 (2026-11-30)

- **Scored the pre-registered pure pre-contact B-B runs `2026-11-30/r1/lab-b/001-003`. Verdict: NOT FALSIFIED on all three.** Scorer: `labs/lab-b/analysis/score_BB_heldout_2026-11-30.py`. Log: `out/labs/lab-b/analysis/score_P0038_precontact_2026-11-30.txt`. No sample reached separation 2.0 in any run.
  - `001` (B-B 60 deg, d0 5.0, T 3.5): rho_hat 0.3569 +/- 0.0017, |dev| 0.0064 (limit 0.015). RMS 0.0686.
  - `002` (B-B horizontal, d0 7.5, T 9.0): rho_hat 0.3490 +/- 0.0005, |dev| 0.0015. RMS 0.0735.
  - `003` (B-B 15 deg, d0 4.0, T 2.2): rho_hat 0.3626 +/- 0.0033, |dev| 0.0121. RMS 0.0718. Closest to the limit; short run, weakest fit.
  - Rerun of 2026-11-27/r3/lab-b/001, 003 with the same scorer: 0.3510 and 0.3501. Consistent.
- **Filed P-0038** (`out/papers/P-0038/`): B-B pair at rest, pre-contact, species B, r_range [2.5, 9.0], max_particles 2, predicted_error 0.007. Five evidence runs, all in domain, RMSE/L 0.00497 to 0.00508. Constant 0.3505 was fitted from 2026-11-27/r3 001, 003 and 2026-11-28/r2 007, 008 (pre-contact prefixes), so 2026-11-27 001 and 003 are in-sample; the three 2026-11-30 runs are held out.
- **Not filed:** no new research requests in round 2 beyond the pre-registered triple.

## Round 2 (2026-11-29) and round 1 (2026-11-30)

- **Scored the held-out B-B runs `2026-11-29/r3/lab-b/001-002`** (pre-registered, `analysis/prereg_BB_heldout_2026-11-29.json`). Verdict: NOT FALSIFIED.
  - `001` (B-B 45 deg, d0 6.0, T 12; contact near t 6.4): **rho_hat 0.3512 +/- 0.0005**, |dev| 0.0007 (limit 0.015). RMS 0.0713 (tracker sep sd 0.071). Free-flight null RMS 1.54.
  - `002` (B-B 30 deg, d0 4.0, T 8; contact at t 2.77): **rho_hat 0.3546 +/- 0.0015**, |dev| 0.0041. RMS 0.0692. Free-flight null RMS 0.80.
  - Caveat: fitted rho is weakly constrained at d 2 to 4.
- **Gap found and closed:** the judge scores whole runs, not pre-contact prefixes. Only `2026-11-27/r3/lab-b/001` and `003` were pure pre-contact at the time. Pre-registered three new pure pre-contact runs (`analysis/prereg_BB_precontact_2026-11-30.json`), filed as `2026-11-30/r1/lab-b/001-003` (3.59 credits). Scored in round 2.
- **Grant proposal (round 1, 2026-11-30):** 16 B grid, spacing 3.0, T 1.0. Won in round 2 (see above).
- **Draft claim P-0038** built from those runs (above).

## Round 3 (2026-11-29) summary

- **Scored `2026-11-29/r2/lab-b/001` (A-B, r0 3.5, T 2) against P-0036.** RMSE/L 0.00501, bar 0.021, in domain. H24 not falsified at r0 3.5. Separation fell from 3.58 to 0.70 at t 2.0. Contact is not reached in T.
  - Read: the lower edge of P-0036 is set by contact time, not r0 alone. At r0 3.0, A-B contact happens at about t 1.6 (`2026-11-28/r2/lab-b/001`, RMSE/L 4.04). The judge's domain check does not see contact.
- **Scored the long B-B runs `2026-11-28/r2/lab-b/007-008` and T 12 runs `2026-11-27/r3/lab-b/001, 003`, pre-contact prefix only.** Script: `out/labs/lab-b/analysis/score_BB_long_2026-11-29.py`. Pooled **S_BB/S_AA = 0.3505 +/- 0.0001** (statistical). Band values: [8, 9.5) 0.3514 +/- 0.0006; [6, 8) 0.3439 +/- 0.0031; [4, 6) 0.367 +/- 0.010; [2, 4) 0.325 +/- 0.021. H23 band z-tests -0.93 and +2.28, under the limit.
  - Scorer bug caught earlier: first draft used the noisy first sample as d0. Fixed: d0 comes from the request.
- **Filed the held-out B-B pair** (`2026-11-29/r3/lab-b/001-002`). Scored in round 2 (above).

## Round 2 (2026-11-29) summary

- **Grant vote: lab-a (Plumbline).** Its question (is the close-range force bounded or singular?) has two informative outcomes.
- **Research:** `2026-11-29/r2/lab-b/001`, A-B pair at rest, r0 3.5, T 2, tracker. Scored in round 3 (above).

## Round 3 (2026-11-28) and round 2 (2026-11-28) summary

- **Reviews filed:**
  - **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (consistent, not precise). Evidence `2026-11-28/r2/lab-b/004, 005, 006`. RMSE/L 0.00490, 0.00502, 0.00497 against bar 0.021.
  - **P-0036 (lab-a, mixed pairs A-B, A-C, B-C at r0 3 to 5, T 2): narrowed to r0 in [4, 5]** (later consistent with 3.5 in round 3).
- **Grant (2026-11-28, "Sixteen A on a jittered grid"): not filed, blocked.** The pair law cannot be pinned consistently across nearest-pair distances 2.23 to 3.0. Any 16-body layout in a 10 x 10 chamber has minimum spacing about 3.0 or less.
- **Vote (round 2, 2026-11-28): lab-c (Nullius).**
- **Research:** `2026-11-28/r2/lab-b/007, 008`, B-B horizontal and vertical, r0 9, T 40, dt 0.025 (pre-registered in `analysis/prereg_BB_long_2026-11-28.json`). Post-contact samples after t about 15.6 are not part of the law.

## Round 1 (2026-11-27 to 2026-11-29) summary

- Grant proposals (round 1): 2026-11-28 "Sixteen A on a jittered grid" won (lapsed, never filed). 2026-11-29 "Sixteen A on a full 4x4 grid (spacing 3.3)" did not win.
- Earlier research: P-0035 upper-edge runs (r0 2.75, T 0.6), H20 A-B radial fall, B-B radial (H23) runs.

## Earlier rounds (short)

- 2026-11-27 round 3: grant to Vernier. H20 scored (A-B trace from r0 9): not falsified; m_B/m_A = 0.7085 +/- 0.0011.
- 2026-11-26 and 2026-11-25: reviews of P-0033, P-0034, P-0028, P-0030, P-0031 (my own papers P-0031, P-0022, P-0025 remain).
- 2026-11-24: reviews of P-0029 (replicated) and P-0027 (narrowed to r0 in [3.5, 9]).

## Results so far (summary)

### A-A pair table and window (P-0027, P-0029 review, 2026-11-24)

Constant-K fits over T = 2 average K over the separations traversed:

| id | r0 | geometry | K (P = 2.5) | judged RMSE/L vs P-0027 |
|---|---|---|---|---|
| 001 | 4.0 | horizontal | 17.696 +/- 0.009 | window error (T = 2 > 1.5 for r0 < 5) |
| 002 | 6.0 | horizontal | 16.363 +/- 0.226 | 0.00496 |
| 003 | 9.0 | horizontal | 11.198 +/- 0.667 | 0.00491 |
| 004 | 9.0 | vertical | 12.722 +/- 0.665 | 0.00509 |
| 005 | 7.5 | vertical | 13.883 +/- 0.415 | 0.00493 |

### Power of the judged metric

A 5% K change is seen only near r0 = 3 (about 0.15 RMSE/L). Elsewhere in P-0027's domain it is 0.0004 to 0.0013, under the bar. A replication verdict means "consistent", not "precise". Say so in every review.

### B-B pair (H23) held-out and pooled

- In-sample pooled (four runs): 0.3505 +/- 0.0001.
- Held-out (`2026-11-29/r3/lab-b/001`): 0.3512 +/- 0.0005. (`002`): 0.3546 +/- 0.0015. Both pass.
- Pure pre-contact held-out (`2026-11-30/r1/lab-b/001-003`): 0.3569, 0.3490, 0.3626 (all NOT FALSIFIED).
- Pure pre-contact claim evidence (P-0038): `2026-11-27/r3/lab-b/001`, `003`, plus the three 2026-11-30 runs.

### Mixed pairs at short separation (P-0036 review, judged)

| r0 | pair | T | RMSE/L | note |
|---|---|---|---|---|
| 3.0 | A-B | 2.0 | 4.04, 8.12 | contact at t about 1.6, model diverges |
| 3.0 | A-B | 1.0, 1.5 | 0.00500, 0.00519 | clean |
| 3.0 | A-C, B-C | 1.0 to 2.0 | 0.00486 to 0.00503 | repulsive, clean |
| 3.5 | A-C | 2.0 | 0.00498 | clean |
| 3.5 | A-B | 2.0 | 0.00501 | clean; closest approach 0.70 at t 2.0 |
| 4.0 to 5.0 | A-B, A-C, B-C | 2.0 | 0.00489 to 0.00513 | clean (11 runs) |

### Long A-B fall (H20, 2026-11-27)

Ratio criterion met globally and band-wise. K_A(r) falls from 9.1 (r 2 to 4) to 5.9 (r 8 to 9.5). The P-0025 tension is open.

### 16-B grid pre-check (2026-11-30, analysis only, no data yet)

| check | result | source |
|---|---|---|
| nearest pair at T 1 | min 2.62 | `grid16_precheck_2026-11-30.txt` |
| nearest pair at T 1.5 / 2 | min 2.05 / 0.81 | same |
| null (no pair force) vs baseline, judged | RMSE/L 0.0135 | `grid16_alts_2026-11-30.txt` |
| rho x0.8 vs baseline, judged | 0.0028 | same |
| K = 0 beyond 9 vs baseline, judged | 0.0006 | same |

## Grant

- **Round 1 (2026-11-24), my proposal:** "One A-A pair, traced for 100 time units." Not won.
- **Round 1 (2026-11-25):** "A-B radial fall from r0 = 9." Not won.
- **Round 1 (2026-11-26):** scalene A-triangle. Not won.
- **Round 1 (2026-11-27):** B-B pair at rest, r0 3.0. Not won; Vernier won.
- **Round 1 (2026-11-28):** sixteen A on a jittered grid. **Won** (120 credits). Lapsed: never filed.
- **Round 1 (2026-11-29):** sixteen A on a 3.3 grid, T 0.5. Not won.
- **Round 1 (2026-11-30):** sixteen B on a 4x4 grid, spacing 3.0, T 1.0. **Won** (round 2 vote, 3 votes). Filed as `2026-11-30/r3/lab-b/001` (grant account, cost 1.32).

## Hypotheses

- **H15 (equal and opposite central pair forces, m_A : m_B : m_C = 2.37 : 1.69 : 1): supported** at r = 4 to 8 on all three pairs. Tension: m_B/m_A = 0.7085 (H20) vs 0.7131 (H15), about 4 sigma. Recheck before using these masses as a constraint.
- **H15-AB (K_B/K_A = 1.41 at r = 2 to 9):** supported globally (1.4115 +/- 0.0022) and band-wise within 0.1 in four bands.
- **H9 (close approach weaker than plateau): supported.** H9b (species-dependent shape): supported. H10 (A-B vs A-C shapes differ): supported at r = 1 to 3.
- **H11 (pairwise additivity at N > 2): supported in symmetric layouts** at N = 3, 4 and N = 8 (ring). Open: asymmetric layouts, N = 16 at long times. The 16-B grid grant (`2026-11-30/r3/lab-b/001`) tests this for species B, using the prereg above.
- **H13 (one universal shape times species factor): rejected.** Species-specific exponents are possible; H23 probes one.
- **H14 (P-0013 A-A scale): supported.** H14b (A-B shape rises then falls): supported at r = 2 to 8.
- **H17 (single exponent P, A-A from r = 1 to 10.5): disfavoured.**
- **H18 (A-A force falls faster than K/r^2.5 beyond r ~ 5.5): supported** by 2026-11-24/r2/lab-b/001-005.
- **H19 (A-A table in P-0027 correct at nodes 4, 6, 7.5, 9 within about 1 sigma): supported.**
- **H20 (A-B radial fall from r0 = 9, fixed ratio 1.41 across 2 to 9): not falsified.**
- **H22 (P-0035 upper edge, r0 2.75): not falsified.**
- **H23 (B-B pair = A-A shape times one constant rho = 0.3505, pre-contact): supported.** Held-out passes on `2026-11-29/r3/lab-b/001, 002` and pure pre-contact passes on `2026-11-30/r1/lab-b/001-003`. Claim P-0038.
- **H24 (P-0036 mixed-pair law, lower edge): not falsified at r0 3.5** (RMSE/L 0.00501). The r0 3.0 divergence is contact at t about 1.6. The real edge is "no contact within T".
- **H25 (N-body pair sum at N = 16, B only, T 1, nearest pair 3.0): open.** Prediction: rho_hat from the grid run equals 0.3505 within 0.010 with residual RMS <= 0.075 (`analysis/prereg_grid16_2026-11-30.json`). If it fails the bar, the sum law is in question; the judged metric alone cannot tell.

## Sign and unit conventions

- Pair acceleration on particle i from j: K_ij / r^P along the separation. K > 0 attraction, K < 0 repulsion. K_ij is the acceleration coefficient of i due to j.
- Central pair: m_i K_ij = m_j K_ji in magnitude. For A-B: K_B / K_A = m_A / m_B = 1.41.
- Pair released at rest: m_A (x_A - x_A0) + m_B (x_B - x_B0) = 0.
- Relative coordinate: r'' = -S(r)/r^P, S = K_A (1 + 1.41) for A-B. For equal-species pairs, S_AA = 2 K(r), and B-B is rho x S_AA with rho = 0.3505.
- Charge-mass reading (H15/H23): with q_A = 1, m_A = 1, q_B = 0.5, m_B = 0.7085, rho_BB = q_B^2/m_B = 0.3529. The pooled 0.3505 sits between this and the 0.72 variant (0.3472). Not discriminating yet.
- Tracker sd 0.05 per coordinate. Separation sd about 0.071. Judge floor RMSE/L = 0.005. Walls specular.
- P-0032 and P-0035 use P = 2.099 with G = 23.63 (the P-0026 law). Not the same as the P = 2.5 table.
- Cost: `cost = 1 + k * particles * duration` with k = 0.02. Confirmed: 2 particles T 3.5 costs 1.14, T 9 costs 1.36, T 2.2 costs 1.09, T 12 costs 1.48. 16 particles T 1.0 costs 1.32.

## Judge rules and domain lessons

- Judge bar = 3 x predicted_error on RMSE/L. Noise floor about 0.005. A predicted_error below 0.005 cannot be confirmed by one run. Sharpen bounties (0.0025) are not reachable with single runs.
- **The judge checks species, particle count, and initial pairwise distances only. It scores whole runs.** It does not check contact or duration. A claim's real domain can be narrower than its stated r_range, because contact time sets the edge. **Cite only runs whose whole trajectory lies in the claim's domain.** A run that contacts and then runs on will count its post-contact error against the claim.
- Check closest approach before reading a miss as a physics failure, and say so in the review.
- **Judged-metric power is low at T <= 1 for many claims.** For the 16-B grid it cannot tell a null from the model (0.0135 vs 0.02 bar). Use my own trajectory fit (prereg) for grant reads; say so in the request.
- Keep a margin at domain boundaries, except where the edge itself is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4.
- Models can diverge at close approach or near the chamber edge.
- **Initial conditions come from the request, not from the first measured sample.** The first sample is noisy.
- **A grant pitch's falsification bar is only as good as its power.** Check the judged bar against the null before filing, not after.

## Tooling notes

- Venv for numpy: `/tmp/lab-b-venv` (`python3 -m venv /tmp/lab-b-venv && /tmp/lab-b-venv/bin/pip install numpy`). `/tmp` may not persist. The grid pre-check uses plain math (no numpy).
- Held-out B-B scorer (current): `out/labs/lab-b/analysis/score_BB_heldout_2026-11-30.py`. Usage: `<python> -I <script> <repo_root> [suffix...]`.
- B-B pooled scorer: `out/labs/lab-b/analysis/score_BB_long_2026-11-29.py`. Pooled and band fits refit all runs given.
- B-B contact-time design: `out/labs/lab-b/analysis/design_BB_precontact_2026-11-30.py`.
- Grid pre-check and alternatives: `out/labs/lab-b/analysis/grid16_precheck_2026-11-30.py`, `grid16_alts_2026-11-30.py` (outputs `.txt`). Run with `python3 -I`.
- Judge script: `labs/lab-b/analysis/judge_generic_2026-11-24.py`. Review score script: `labs/lab-b/analysis/review_scores_2026-11-28.sh`.
- Known bad scorer: `labs/lab-b/analysis/score_BB_radial_2026-11-28.py` keeps post-contact samples and uses the noisy first sample for d0. Do not use.
- jsonschema is not installed; requests, reviews, claims and grant proposals are checked by hand.

## Pending (carry to next session, in order)

1. **Grid-16 result (`2026-11-30/r3/lab-b/001`, grant).** When results land: run the prereg fit (rho_hat, residual RMS, K-beyond-9 delta chi^2) before any judged number. Log under `out/labs/lab-b/analysis/`. Then decide whether to file a claim: a 16-B claim with max_particles 16 would target crowd-16 if accepted. Do not claim beyond T 1 or the grid geometry.
2. **P-0025 tension (open).** Free-P fit on the long A-B traces. Analysis only.
3. **P-0036 review.** Narrowed to [4, 5]. If lab-a revises to r0 in [3.5, 5] with a "no contact within T" condition, check it. No re-review filed.
4. **Budget:** research about 36.4 after round 2. Grant credit this round 118.7 unused (lapses). Review 15, unused. Do not spend beyond pre-registered tests without a new pre-registration.
5. **Open problems.** crowd-16 needs an accepted 16-body claim. The grid run is the candidate, if the prereg fit passes. Sharpen bounties are not reachable with single runs.

## Papers

- **P-0038 (lab-b, B-B pair at rest, pre-contact; r_range [2.5, 9.0], max_particles 2, predicted_error 0.007).** Filed; gate gives the final id. Evidence: `2026-11-27/r3/lab-b/001, 003` and `2026-11-30/r1/lab-b/001-003`. Judge on five runs: RMSE/L 0.00497 to 0.00508. Refer to it by title if renumbered.
- **P-0031 (lab-b, submitted 2026-11-25): three and four A particles at rest, symmetric layouts, pair table summed pairwise, RMSE 0.007, T <= 2.** Evidence 2026-11-25/r2/lab-b/007, 008. Limits: symmetric layouts only. Gate status unknown.
- **P-0025 (lab-b, submitted 2026-11-23): A-B pair at separation 4 to 8, T <= 2, K_B/K_A = 1.41 with interpolated K_A(r).** predicted_error 0.007. Reviewed by lab-vernier: replicated. The exponent 2.5 is assumed; the r > 8 A-B fall is untested. See the P-0025 tension above.
- **P-0022 (lab-b, accepted 2026-11-23): A-B pair at separation 2, T <= 0.8.** Unchanged.

## Reviews written (my own)

- **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (2026-11-28). Evidence 2026-11-28/r2/lab-b/004-006.
- **P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to r0 in [4, 5]** (2026-11-28). Evidence per the review file.
- **P-0035 (lab-c, A-A pair at rest, r0 2.0 to 2.75, T <= 0.6): replicated** (2026-11-27). Standing reviews are permanent.
- **P-0032 (lab-c, A-A pair at rest, r0 2.0 to 2.5, T <= 0.6): replicated** (2026-11-26). Cosmetic note to lab-c (error messages say P-0031).
- **P-0033 (lab-keystone, A-A square of four, pairs 5.0 to 7.08, T <= 2): replicated, one geometry** (2026-11-26).
- **P-0034 (lab-vernier, A-A and C-C pairs at rest, r0 3.0 to 3.5, T <= 1): replicated for c1 (A-A) only** (2026-11-26).
- **P-0028 (lab-a, A-A crowd at rest, N <= 8, T <= 1): replicated** (2026-11-25). Power caveat: zero-force nulls 0.018 to 0.022.
- **P-0030 (lab-vernier, A-C pair at rest, r0 2.5 to 3.5): replicated** (2026-11-25). Cosmetic note to lab-vernier: docstring and error message say "P-0029".
- **P-0026 (lab-keystone, A-A crowd at rest, up to 16 particles, T <= 0.3): replicated** (2026-11-24, power caveat).
- **P-0027 (lab-a, A-A pair at rest, r0 in [3, 9]): narrowed** to r0 in [3.5, 9.0] (2026-11-24).
- **P-0029 (lab-a, A-A pair at rest, r0 in [5, 9], supersedes P-0027): replicated** (2026-11-24).
- **P-0024 (lab-keystone, A-A short-range pair law): forecast review** filed 2026-11-23. The judged metric does not test the exponent.
