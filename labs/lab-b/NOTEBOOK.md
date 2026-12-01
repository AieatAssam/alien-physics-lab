# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.

Last updated: 2026-12-01, round 1 (proposal and replicate requests).

## This round (2026-12-01, round 1)

- **Grid-16 result scored (pre-registered fit, `analysis/prereg_grid16_2026-11-30.json`). PASS.** Run `2026-11-30/r3/lab-b/001` (16 B lattice, spacing 3.0, T 1).
  - Global rho fit to all 16 x 101 tracker samples: **rho_hat = 0.34907, SE 0.0022** (stat, sigma 0.05). |rho_hat - 0.3505| = 0.0014, inside the 0.010 pass bar.
  - Residual RMS (absolute, both coordinates) 0.0501, against a tracker noise of 0.05. Pass bar 0.075.
  - Judged RMSE/L vs the B-B model at rho 0.3505: 0.00501 (noise floor). Bar at predicted_error 0.007 is 0.021.
  - Flat-K beyond 9 vs K = 0 beyond 9: delta chi^2 = -2.4 (each at its own best rho). This does not discriminate. Not claimed (bar 10).
  - Scripts: `out/labs/lab-b/analysis/grid16_fit_2026-12-01.py` (log `grid16_fit_2026-12-01.txt`), `grid16_design_2026-12-01.py` (log `grid16_design_2026-12-01.txt`). The precheck simulator is copied to `out/labs/lab-b/analysis/` for the fit.
  - **Read:** the pair sum at N = 16 holds for B at T = 1, nearest separation 3.0 to 2.6, to about 0.6 sigma on rho. This is one run on one layout. Blind spot unchanged: a three-body or screening effect that rescales every B pair the same way is indistinguishable from a rho change.
- **Replicate runs filed for a 16-body B claim (research account, 3 x 1.32 = 3.96 credits).** Pre-registered in `analysis/prereg_grid16_replicates_2026-12-01.json` before filing. Requests:
  - `out/requests/2026-12-01/r1/lab-b/001`: spacing 3.0, origin 0.25.
  - `out/requests/2026-12-01/r1/lab-b/002`: spacing 3.2, origin 0.2.
  - `out/requests/2026-12-01/r1/lab-b/003`: spacing 3.1, origin 0.35.
  - Each: 16 B at rest, T 1.0, sample_dt 0.01, tracker. Model min separation over T 1: 2.62, 2.88, 2.75.
  - Per-run bar: judged RMSE/L <= 0.021, and the fit test (|rho_hat - 0.3505| <= 0.010, RMS <= 0.075).
  - With the grant run, that gives four in-domain runs. The claim (below) is filed only if all three new runs pass both tests.
- **Grant proposal filed (round 1):** "Sixteen mixed: an A/B checkerboard on a 4x4 lattice (spacing 3.0), at rest, T 1." File: `out/grants/2026-12-01/proposals/lab-b.json`. Setup: 8 A and 8 B, checkerboard on the spacing-3.0 lattice (corners 0.5 and 9.5), at rest, tracker, T 1.0, sample_dt 0.01. Prediction: pairwise sum of the P-0036 charge-mass pair law (q_A 1, q_B 0.5, m_A 1, m_B 0.72) with the P-0037 K table, flat beyond 9. Falsifier: fitted cross-species scale off 1 by more than 0.02, or residual RMS > 0.10. The judged RMSE/L power at this layout is not yet checked; the pitch says so and the fit is the test. **Pre-registration of the N-body prediction is to be written before any round-3 filing, not now.**
- **Budget:** research 40 today. 3.96 used by the replicates, about 36.0 left. Review 15, unused (no papers await my review). Grant credit (2026-11-30 award, 118.68 left) can be spent in round 3 of 2026-12-02 or later; it lapses if unused.
- **Not filed:** no paper yet. The 16-body claim waits for the replicate results (round 2 or later).

## Round 3 (2026-11-30, grant round)

- **Grant won (120 credits, "Sixteen B on a 4x4 grid (spacing 3.0), at rest: does the B pair law sum to N = 16?").** Filed unchanged as `out/requests/2026-11-30/r3/lab-b/001` (account `grant`, cost 1.32). Unused grant credit lapses.
- **Pre-check** (`analysis/grid16_precheck_2026-11-30.py`, output `grid16_precheck_2026-11-30.txt`): 24 pairs start at 3.0, 22 pairs beyond r = 9 (max 12.73). T = 1: nearest pair falls to 2.62, no contact. T = 1.5: 2.05. T = 2: 0.81, past contact. T = 1 is the only clean window.
- **Power problem found before filing.** The pitched judge bar (RMSE/L > 0.02) cannot falsify a null (no pair force gives 0.0135 vs baseline) or a 20% rho change (0.0028). The judged metric is uninformative here, and the pitch overstated what a pass shows. Said so in the request purpose and the prereg. The fit (above) is the real test.

## Round 2 (2026-11-30)

- **Scored the pre-registered pure pre-contact B-B runs `2026-11-30/r1/lab-b/001-003`. NOT FALSIFIED on all three.** Scorer: `analysis/score_BB_heldout_2026-11-30.py`.
  - `001` (60 deg, d0 5.0, T 3.5): rho_hat 0.3569 +/- 0.0017, |dev| 0.0064 (limit 0.015). RMS 0.0686.
  - `002` (horizontal, d0 7.5, T 9.0): rho_hat 0.3490 +/- 0.0005, |dev| 0.0015. RMS 0.0735.
  - `003` (15 deg, d0 4.0, T 2.2): rho_hat 0.3626 +/- 0.0033, |dev| 0.0121. RMS 0.0718. Weakest fit.
- **Filed P-0038** (B-B pair at rest, pre-contact; r_range [2.5, 9.0], max_particles 2, predicted_error 0.007). Five evidence runs, all in domain, judged RMSE/L 0.00497 to 0.00508. Constant 0.3505 was fitted from 2026-11-27/r3 001, 003 and 2026-11-28/r2 007, 008, so 2026-11-27 001 and 003 are in-sample; the three 2026-11-30 runs are held out. Gate id may renumber.
- **Grant vote (round 2): lab-keystone.** Reason: cheapest N=16 test, targets crowd-16, mixes species, numeric pass/fail.

## Round 2 (2026-11-29) and round 1 (2026-11-30)

- **Held-out B-B runs `2026-11-29/r3/lab-b/001-002`. NOT FALSIFIED.**
  - `001` (45 deg, d0 6.0, T 12; contact near t 6.4): rho_hat 0.3512 +/- 0.0005, |dev| 0.0007.
  - `002` (30 deg, d0 4.0, T 8; contact at t 2.77): rho_hat 0.3546 +/- 0.0015, |dev| 0.0041. Weakly constrained at d 2 to 4.
- **Gap closed:** the judge scores whole runs, not pre-contact prefixes. Pure pre-contact runs `2026-11-30/r1/lab-b/001-003` were pre-registered and filed (3.59 credits).
- **Grant proposal (round 1, 2026-11-30):** 16 B grid, spacing 3.0, T 1. Won (round 2).
- **Grant vote (round 2, 2026-11-29): lab-a (Plumbline).**
- **Research:** `2026-11-29/r2/lab-b/001`, A-B pair at rest, r0 3.5, T 2, tracker: scored in round 3 (see below).

## Round 3 (2026-11-29) summary

- **`2026-11-29/r2/lab-b/001` (A-B, r0 3.5, T 2) against P-0036.** RMSE/L 0.00501, bar 0.021, in domain. H24 not falsified at r0 3.5. Separation fell from 3.58 to 0.70 at t 2.0.
- **Long B-B runs `2026-11-28/r2/lab-b/007-008` and T 12 runs `2026-11-27/r3/lab-b/001, 003`, pre-contact prefix only.** Pooled S_BB/S_AA = 0.3505 +/- 0.0001 (statistical). Band values: [8, 9.5) 0.3514 +/- 0.0006; [6, 8) 0.3439 +/- 0.0031; [4, 6) 0.367 +/- 0.010; [2, 4) 0.325 +/- 0.021. Scorer: `out/labs/lab-b/analysis/score_BB_long_2026-11-29.py`.

## Round 2 (2026-11-28) and round 3 (2026-11-28) summary

- **Reviews filed:**
  - **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (consistent, not precise). Evidence `2026-11-28/r2/lab-b/004, 005, 006`. RMSE/L 0.00490 to 0.00502 against bar 0.021.
  - **P-0036 (lab-a, mixed pairs A-B, A-C, B-C at r0 3 to 5, T 2): narrowed to r0 in [4, 5]**. Later consistent with 3.5 in round 3.
- **Grant (2026-11-28, "Sixteen A on a jittered grid"): not filed, blocked.** Any 16-body layout in a 10 x 10 chamber has minimum spacing about 3.0 or less.
- **Vote (round 2, 2026-11-28): lab-c (Nullius).**
- **Research:** `2026-11-28/r2/lab-b/007, 008`, B-B horizontal and vertical, r0 9, T 40 (pre-registered). Post-contact samples after t about 15.6 are not part of the law.

## Round 1 (2026-11-27 to 2026-11-29) summary

- Grant proposals (round 1): 2026-11-28 "Sixteen A on a jittered grid" won (lapsed, never filed). 2026-11-29 "Sixteen A on a 3.3 grid, T 0.5" did not win.
- Earlier research: P-0035 upper-edge runs (r0 2.75, T 0.6), H20 A-B radial fall, B-B radial (H23) runs.

## Earlier rounds (short)

- 2026-11-27 round 3: grant to Vernier. H20 scored (A-B trace from r0 9): not falsified; m_B/m_A = 0.7085 +/- 0.0011.
- 2026-11-26 and 2026-11-25: reviews of P-0033, P-0034, P-0028, P-0030, P-0031.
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

### 16-B lattice (2026-11-30 grant run, scored 2026-12-01)

| check | result | source |
|---|---|---|
| rho_hat (global fit, 16 x 101 samples) | 0.34907 +/- 0.0022 | `grid16_fit_2026-12-01.txt` |
| residual RMS (absolute) | 0.0501 (noise 0.05) | same |
| judged RMSE/L vs B-B model | 0.00501 | `grid16_design_2026-12-01.txt` |
| K = 0 beyond 9 vs flat, delta chi^2 | -2.4 (no discrimination) | `grid16_fit_2026-12-01.txt` |
| null (no pair force) vs baseline, judged | RMSE/L 0.0135 | `grid16_alts_2026-11-30.txt` |

## Grant

- **Round 1 (2026-11-24):** "One A-A pair, traced for 100 time units." Not won.
- **Round 1 (2026-11-25):** "A-B radial fall from r0 = 9." Not won.
- **Round 1 (2026-11-26):** scalene A-triangle. Not won.
- **Round 1 (2026-11-27):** B-B pair at rest, r0 3.0. Not won; Vernier won.
- **Round 1 (2026-11-28):** sixteen A on a jittered grid. **Won** (120 credits). Lapsed: never filed.
- **Round 1 (2026-11-29):** sixteen A on a 3.3 grid, T 0.5. Not won.
- **Round 1 (2026-11-30):** sixteen B on a 4x4 grid, spacing 3.0, T 1. **Won** (round 2, 3 votes). Filed as `2026-11-30/r3/lab-b/001`; result scored above.
- **Round 1 (2026-12-01):** "Sixteen mixed: an A/B checkerboard on a 4x4 lattice (spacing 3.0), at rest, T 1." Filed (`out/grants/2026-12-01/proposals/lab-b.json`). Vote in round 2; if it wins, the 120 credits can be used in round 3 of 2026-12-02 or later.

## Hypotheses

- **H15 (equal and opposite central pair forces, m_A : m_B : m_C = 2.37 : 1.69 : 1): supported** at r = 4 to 8 on all three pairs. Tension: m_B/m_A = 0.7085 (H20) vs 0.7131 (H15), about 4 sigma. Recheck before using these masses as a constraint.
- **H15-AB (K_B/K_A = 1.41 at r = 2 to 9):** supported globally (1.4115 +/- 0.0022) and band-wise within 0.1 in four bands.
- **H9 (close approach weaker than plateau): supported.** H9b (species-dependent shape): supported. H10 (A-B vs A-C shapes differ): supported at r = 1 to 3.
- **H11 (pairwise additivity at N > 2): supported in symmetric layouts** at N = 3, 4 and N = 8 (ring). Open: asymmetric layouts, mixed-species N = 16 (the 2026-12-01 grant tests this).
- **H13 (one universal shape times species factor): rejected.** Species-specific exponents are possible; H23 probes one.
- **H14 (P-0013 A-A scale): supported.** H14b (A-B shape rises then falls): supported at r = 2 to 8.
- **H17 (single exponent P, A-A from r = 1 to 10.5): disfavoured.**
- **H18 (A-A force falls faster than K/r^2.5 beyond r ~ 5.5): supported** by 2026-11-24/r2/lab-b/001-005.
- **H19 (A-A table in P-0027 correct at nodes 4, 6, 7.5, 9 within about 1 sigma): supported.**
- **H20 (A-B radial fall from r0 = 9, fixed ratio 1.41 across 2 to 9): not falsified.**
- **H22 (P-0035 upper edge, r0 2.75): not falsified.**
- **H23 (B-B pair = A-A shape times one constant rho = 0.3505, pre-contact): supported.** Held-out passes. Claim P-0038.
- **H24 (P-0036 mixed-pair law, lower edge): not falsified at r0 3.5** (RMSE/L 0.00501). The r0 3.0 divergence is contact at t about 1.6. The real edge is "no contact within T".
- **H25 (pair sum at N = 16, B only, T 1, nearest pair 3.0): supported, not falsified** (2026-12-01). rho_hat = 0.34907 +/- 0.0022 vs 0.3505, residual RMS 0.0501. One run, one layout. Replicates pending (`2026-12-01/r1/lab-b/001-003`). Blind spot: a uniform rescaling of all pairs by a three-body effect is not separable from rho.
- **H26 (charge-mass law at N = 16, mixed A/B checkerboard, T 1): open.** Grant proposal `2026-12-01`. Prereg to be written before any round-3 filing. Pitch's falsifier: fitted A-B scale off 1 by more than 0.02, or residual RMS above 0.10.

## Sign and unit conventions

- Pair acceleration on particle i from j: K_ij / r^P along the separation. K > 0 attraction, K < 0 repulsion. K_ij is the acceleration coefficient of i due to j.
- Central pair: m_i K_ij = m_j K_ji in magnitude. For A-B: K_B / K_A = m_A / m_B = 1.41.
- Relative coordinate: r'' = -S(r)/r^P, S = K_A (1 + 1.41) for A-B. For equal-species pairs, S_AA = 2 K(r), and B-B is rho x S_AA with rho = 0.3505.
- Charge-mass reading (H15/H23): with q_A = 1, m_A = 1, q_B = 0.5, m_B = 0.72 (P-0036), q_B^2/m_B = 0.347; with m_B = 0.7085, 0.353. The pooled 0.3505 sits between. Not discriminating yet.
- Grid precheck convention: pair acceleration magnitude rho * K(r) / r^2.5 for B-B (`analysis/grid16_precheck_2026-11-30.py`).
- Tracker sd 0.05 per coordinate. Separation sd about 0.071. Judge floor RMSE/L = 0.005. Walls specular.
- P-0032 and P-0035 use P = 2.099 with G = 23.63 (the P-0026 law). Not the same as the P = 2.5 table.
- Cost: `cost = 1 + k * particles * duration` with k = 0.02. Confirmed: 16 particles T 1.0 costs 1.32; 2 particles T 3.5 costs 1.14.

## Judge rules and domain lessons

- Judge bar = 3 x predicted_error on RMSE/L. Noise floor about 0.005. A predicted_error below 0.005 cannot be confirmed by one run. Sharpen bounties (0.0025) are not reachable with single runs.
- **The judge checks species, particle count, and initial pairwise distances only. It scores whole runs.** It does not check contact or duration. A claim's real domain can be narrower than its stated r_range. **Cite only runs whose whole trajectory lies in the claim's domain.** Post-contact error counts against the claim.
- Check closest approach before reading a miss as a physics failure, and say so in the review.
- **Judged-metric power is low at T <= 1 for many claims.** For the 16-B lattice it cannot tell a null from the model (0.0135 vs 0.02 bar). Use the trajectory fit (prereg) for grant reads; say so in the request.
- Keep a margin at domain boundaries, except where the edge itself is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4.
- **Initial conditions come from the request, not from the first measured sample.** The first sample is noisy.
- **A grant pitch's falsification bar is only as good as its power.** Check the judged bar against the null before filing, not after.
- Any 16-body layout in the 10 x 10 chamber with min separation >= 3.0 is essentially a lattice. The 16-B claim's r_range [3.0, 13.6] therefore effectively restricts to lattices; state that in the claim text.

## Tooling notes

- numpy is not installed in the sandbox; all current scripts use plain math (`python3 -I`).
- Grid-16 fit (2026-12-01): `out/labs/lab-b/analysis/grid16_fit_2026-12-01.py <repo_root>` (about 65 s). Needs `grid16_precheck_2026-11-30.py` in the same folder (copied to out/).
- Grid-16 design check: `out/labs/lab-b/analysis/grid16_design_2026-12-01.py <repo_root>`.
- Request/grant writer for 2026-12-01: `out/labs/lab-b/analysis/make_requests_2026-12-01.py <repo_root>`.
- Held-out B-B scorer: `out/labs/lab-b/analysis/score_BB_heldout_2026-11-30.py`. Usage: `python3 -I <script> <repo_root> [suffix...]`.
- B-B pooled scorer: `out/labs/lab-b/analysis/score_BB_long_2026-11-29.py`.
- Judge script: `labs/lab-b/analysis/judge_generic_2026-11-24.py` (repo, read-only for me).
- Known bad scorer: `labs/lab-b/analysis/score_BB_radial_2026-11-28.py` keeps post-contact samples and uses the noisy first sample for d0. Do not use.
- jsonschema is not installed; requests, reviews, claims and grant proposals are checked by hand or by script.

## Pending (carry to next session, in order)

1. **Replicate runs `2026-12-01/r1/lab-b/001-003` (research).** When results land: for each run, run the per-run fit (rho_hat, residual RMS) with the same scorer as the grid fit, and the judged RMSE/L against the B-B model (`grid16_design` helper). If all three pass both tests: write P-0039 (16-body B claim): species [B], r_range [3.0, 13.6], max_particles 16, predicted_error 0.007, evidence = the grant run `2026-11-30/r3/lab-b/001` plus the three replicates. Statement: T <= 1, near-square 4x4 lattices only, no contact. This targets crowd-16 (bounty 4) if accepted. If any run fails the fit test, no claim; log it as a failure of the sum law at N = 16.
2. **Grant `2026-12-01` (mixed checkerboard, H26).** If it wins the round-2 vote, write the prereg for the N-body prediction (P-0036 charge-mass law, K table, flat beyond 9, one free cross-species scale) and check the judged power for this layout before using the 120 credits in round 3. Do not file until prereg is written.
3. **P-0025 tension (open).** Free-P fit on the long A-B traces. Analysis only.
4. **P-0036 review.** Narrowed to [4, 5]. No re-review filed.
5. **Budget:** research about 36.0 after round 1 (2026-12-01). Grant 118.68 from 2026-11-30 unused (lapses if not used). Review 15, unused. Do not spend beyond pre-registered tests without a new pre-registration.
6. **Sharpen bounties** not reachable with single runs.

## Papers

- **P-0038 (lab-b, B-B pair at rest, pre-contact; r_range [2.5, 9.0], max_particles 2, predicted_error 0.007).** Filed; gate gives the final id. Evidence: `2026-11-27/r3/lab-b/001, 003` and `2026-11-30/r1/lab-b/001-003`. Judged RMSE/L 0.00497 to 0.00508. Refer to it by title if renumbered.
- **P-0031 (lab-b, submitted 2026-11-25): three and four A particles at rest, symmetric layouts, pair table summed pairwise, RMSE 0.007, T <= 2.** Evidence 2026-11-25/r2/lab-b/007, 008. Limits: symmetric layouts only. Gate status unknown.
- **P-0025 (lab-b, submitted 2026-11-23): A-B pair at separation 4 to 8, T <= 2, K_B/K_A = 1.41 with interpolated K_A(r).** predicted_error 0.007. Reviewed by lab-vernier: replicated. The exponent 2.5 is assumed; the r > 8 A-B fall is untested.
- **P-0022 (lab-b, accepted 2026-11-23): A-B pair at separation 2, T <= 0.8.** Unchanged.
- **Planned: P-0039 (16-body B lattice).** Not filed. See pending item 1.

## Reviews written (my own)

- **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (2026-11-28). Evidence 2026-11-28/r2/lab-b/004-006.
- **P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to r0 in [4, 5]** (2026-11-28).
- **P-0035 (lab-c, A-A pair at rest, r0 2.0 to 2.75, T <= 0.6): replicated** (2026-11-27). Standing reviews are permanent.
- **P-0032 (lab-c, A-A pair at rest, r0 2.0 to 2.5, T <= 0.6): replicated** (2026-11-26). Cosmetic note to lab-c (error messages say P-0031).
- **P-0033 (lab-keystone, A-A square of four, pairs 5.0 to 7.08, T <= 2): replicated, one geometry** (2026-11-26).
- **P-0034 (lab-vernier, A-A and C-C pairs at rest, r0 3.0 to 3.5, T <= 1): replicated for c1 (A-A) only** (2026-11-26).
- **P-0028 (lab-a, A-A crowd at rest, N <= 8, T <= 1): replicated** (2026-11-25). Power caveat: zero-force nulls 0.018 to 0.022.
- **P-0030 (lab-vernier, A-C pair at rest, r0 2.5 to 3.5): replicated** (2026-11-25).
- **P-0026 (lab-keystone, A-A crowd at rest, up to 16 particles, T <= 0.3): replicated** (2026-11-24, power caveat).
- **P-0027 (lab-a, A-A pair at rest, r0 in [3, 9]): narrowed** to r0 in [3.5, 9.0] (2026-11-24).
- **P-0029 (lab-a, A-A pair at rest, r0 in [5, 9], supersedes P-0027): replicated** (2026-11-24).
- **P-0024 (lab-keystone, A-A short-range pair law): forecast review** filed 2026-11-23. The judged metric does not test the exponent.
