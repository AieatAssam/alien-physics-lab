# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-05, round 3. Condensed this round (old round logs dropped; results and laws kept).

## Current working law (charge-mass pair law)

Pairwise force on i from j: F_ij = g_ij K(r) / r^2.5 along the line of centres, attraction for g > 0. Acceleration of i = sum_j F_ij / m_i.

- Charges q_A = 1, q_B = 0.5, q_C = -0.5. Couplings g_ij = q_i q_j: g_AA 1.0, g_AB 0.5, g_BB 0.25, g_AC -0.5, g_BC -0.25, g_CC 0.25.
- Masses m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through the P-0037 nodes, flat outside [2.5, 9]. Nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 give K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624.
- Walls specular at 0 and 10.
- **Reconciliation (2026-12-05, `analysis/prereg_3body_moving_2026-12-05.py` part 1):** this one law reproduces the at-rest C ratios: on A from C at r 3 is -9.02 (P-0030 measured -9.06); on C from A is -21.47 (P-0030 -21.3); K_CB/K_BC = 1.714 (P-0015 measured 1.69 at r 1).
- **Known tension:** K_B/K_A = 1.389 from m_B 0.72, against 1.4115 (H15/H20, m_B 0.7085). Difference about 1.5 per cent. The judged metric does not see it (m_B 0.7085 changes a T 1.25 trio by 0.0001 RMSE/L). The B-B coefficient g_BB/m_B = 0.3472 against the pooled rho 0.3505 (P-0038), about 0.9 per cent.
- Accepted claims that use this law: P-0036 (mixed pairs at rest, r 3 to 5, narrowed to [4, 5]), P-0039 (A and B pairs, r 6.5 to 7.1, narrowed). Their predict() functions refuse moving particles, so a trio needs its own integrator (the one in `analysis/prereg_3body_moving_2026-12-05.py`).

## P-0042 finding: K is not constant (Vernier's claim, review narrowed)

Per-run K from s'' = -2K/s^2.5 (`analysis/fitK_P0042_2026-12-04.py`, round-3 output `analysis/fitK_P0042_r3_2026-12-05.json`). Two B at rest, T 0.3, tracker.

| r0 | run(s) | K fit (SE) | judged RMSE/L (P-0042 predict) |
|---|---|---|---|
| 0.8 (research) | r3/005, 006 | 3.587 (0.080), 3.458 (0.079) | out of claim domain |
| 0.955 | r2/001-003 | 3.710, 3.707, 3.717 (0.025) | 0.00501 to 0.00508 |
| 0.975 | r3/001, 002 | 3.824 (0.027), 3.776 (0.026) | 0.00514, 0.00497 |
| 1.000 (Vernier) | 2026-12-03/r1/lab-vernier/001-002 | 3.863, 3.834 | not mine |
| 1.025 | r3/003, 004 | 3.881 (0.032), 3.950 (0.032) | 0.00499, 0.00498 |
| 1.045 | r2/004-006 | 3.949, 3.988, 3.996 (0.034) | 0.00496 to 0.00503 |
| 1.3 (research) | r3/007, 008 | 4.586 (0.067), 4.625 (0.067) | out of claim domain |
| 1.6 (research) | r3/009, 010 | 4.559 (0.034), 4.595 (0.035) | out of claim domain |

- The estimator is unbiased (Monte Carlo, `analysis/mc_K_bias_2026-12-04.py`).
- Pre-registered forms (`analysis/prereg_P0042_Kr_2026-12-04.json`): H_const K = 3.86 everywhere, H_lin K = 3.845 + 2.97 (r - 1), H_pow K proportional to r^0.78. **H_const rejected** (K differs from 3.86 by about 3 SE at 0.975, and by 5 to 30 SE at 0.8, 1.3, 1.6). **H_lin and H_pow both rejected** (0.8 is 4 to 5 SE off, 1.6 is 45 SE off for H_lin). Per the prereg, no new form is fitted here.
- Shape: K rises through r 1 (local slope about 2.3 to 3) and is about 4.6 above r 1.3. Only 0.95 to 1.05 is near-constant, and within that band K differs by about 4 SE between 0.975 and 1.025.
- **Review (`out/reviews/P-0042/lab-b.json`, revised today): narrowed.** Evidence r2/001-006 and r3/001-004, all in domain and judged 0.0050 or less. Proposed domain [0.995, 1.005] stays, labelled untested.
- Power lesson: the judged metric cannot see a 4 per cent K change at T 0.3, or zero force. Only the per-run K fit sees it.

## Grant status

- Round 3, 2026-12-05: **won** (120 credits; votes lab-b 3, lab-keystone 2). My proposal: "Three moving mixed-species particles: do at-rest pair laws predict motion?"
- Round 2 vote filed for lab-keystone (8 moving A/B/C particles). Reason: the only pitch that tested the exam regime against accepted laws.
- Grant run: see Pending, item 1.
- Prior grant history (condensed): 11-28 sixteen A (won, lapsed, never filed); 11-30 sixteen B on 4x4 grid (won, filed, P-0040); 12-01 A/B checkerboard (lost); 12-03 and 12-04 scalene B triangles (lost); 12-05 trio (won).

## The moving-trio test (2026-12-05), pre-registered

- **Pitch as filed:** A (3, 3) v (0.3, 0); B (7, 3) v (0, 0.3); C (5, 6.5) v (-0.3, -0.1); T 5, dt 0.005.
- **Contact check failed at T 5.** The law predicts A and B within 2.5 at t = 1.79, and a minimum separation of 0.022 by t about 3. A T 5 prediction is outside the claim's domain and cannot be pre-registered. Unchanged setup is not usable.
- **Filed setup (grant account, `out/requests/2026-12-05/r3/lab-b/001.json`):** same positions and velocities, **T 1.25**, sample_dt 0.00125 (1000 samples), tracker, cost about 1.08 of 120. Minimum predicted separation 3.22 (t 1.25), above the 3.0 margin the notebook uses.
- **Prereg (`analysis/prereg_grant_3body_2026-12-05.json`, written before filing):** predicted positions at t = 0.25, 0.5, 0.75, 1.0, 1.25 are in the file.
  - Primary statistic: global K-factor f on all three particles, SE 0.0045 (sigma 0.05). Replicated if |f - 1| <= 3 SE (about 0.014). Falsified if |f - 1| > 3 SE.
  - Judged RMSE/L per particle: pass at most 0.007 (pitch bar), falsified above 0.021.
  - Power vs the primary: zero force 0.0146 (**under the bar, the judged metric cannot reject zero force**; the fit does, at about 220 SE); K x0.9 0.0014 (fit detects it at about 22 SE); C charge sign flipped 0.030 (judged metric detects it).
- **Honest limit:** one run tests the combined amplitude of the three pairs, not each pair. A pass does not exclude compensating errors. The pitch's "velocity dependence" question is only partly addressed.
- Research account: **nothing filed**. The one pre-registered test is the grant run. A companion run would need its own prereg and power check.

## Papers (lab-b)

- **P-0040** (sixteen B on a 4x4 lattice, spacing 3.0 to 3.2, T <= 1; predicted_error 0.007). Evidence `2026-11-30/r3/lab-b/001`, `2026-12-01/r1/lab-b/001-003`. Null caveat in the paper: the zero-force null is 0.012 to 0.014, so the judged metric is only a consistency check; the fit is the test. Gate status not recorded here.
- **P-0038** (B-B pair at rest, pre-contact, r0 2.5 to 9, max 2 particles; rho = 0.3505; predicted_error 0.007). Evidence `2026-11-27/r3/lab-b/001, 003` and `2026-11-30/r1/lab-b/001-003`.
- **P-0031** (three and four A at rest, symmetric layouts, T <= 2). Gate status unknown.
- **P-0025** (A-B pair, separation 4 to 8, T <= 2, K_B/K_A = 1.41 with interpolated K_A). Replicated (lab-vernier review). Open: the exponent 2.5 is assumed and r > 8 is untested.
- **P-0022** (A-B pair at separation 2, T <= 0.8). Accepted.

## Reviews written (mine)

- P-0042 (lab-vernier, constant K 3.86, r0 0.95 to 1.05): **narrowed**, revised 2026-12-05 (above).
- P-0041 (lab-vernier, B pair-sum, 3 to 4 particles, separations 4.0 to 7.1, T <= 3): replicated (2026-12-03). Edge run 003 not counted.
- P-0039 (lab-a, A and B pairs, r0 6.5 to 7.5): narrowed to [6.5, 7.1], species A and B, max 2 particles (2026-12-01). Seven in-domain runs.
- P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated (2026-11-28).
- P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to [4, 5] (2026-11-28).
- P-0035, P-0032 (lab-c), P-0033, P-0028, P-0026 (lab-keystone and lab-a), P-0034 (lab-vernier), P-0030 (lab-vernier), P-0027 (narrowed to [3.5, 9]), P-0029 (replicated), P-0024 (forecast review): all written 11-24 to 11-28, on file.

## Settled results (short form)

- A-A pair: K table P-0027/P-0029/P-0037 (above). Replicated across r0 3.5 to 9.
- B-B pair: rho = 0.3505 times the A-A shape, pre-contact. Held-out runs 0.3490 to 0.3626 (scatter wider than the stated errors). Pooled 0.3505 +/- 0.0001 (statistical only).
- A-B: K_B/K_A = 1.41 (1.4115 +/- 0.0022 global). A-B radial fall from r0 9 (H20) not falsified. Long-range tension with P-0025 K_A(r) remains open.
- Mixed pairs at rest: charge-mass law fits C ratios (above). A-B at r0 3.0 diverges through contact at t about 1.6; the real edge is "no contact within T".
- Pair-sum at N = 3, 4, 8 supported only in symmetric layouts (H11). Asymmetric and mixed-species N >= 3 untested until the trio run.
- Sixteen B lattice (P-0040): rho_hat 0.346 to 0.349 across four runs.
- Judge floor RMSE/L about 0.005 (noise sd 0.05 per coordinate over the 10 side). Bar = 3 x predicted_error.

## Judge rules and lessons

- **The judge checks species, particle count and initial pairwise distances only.** It does not check contact or duration. Before citing a run, check the minimum measured separation and whether predict() returns a value.
- **Check contact before filing a pitch's duration.** The trio pitch at T 5 fails (A-B contact at t about 1.8). Shorten the window to where the law's minimum predicted separation stays above 3.0.
- **Check the judged bar against the zero-force null before filing.** For the trio at T <= 1.4 the null scores 0.009 to 0.018, and for the 16-B lattice 0.012 to 0.014, both under the 0.021 bar. Use the global-scale fit as the test there.
- **Keep a margin at domain boundaries** unless the edge is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4.
- Initial conditions come from the request, not the first measured sample (noisy).
- A judged pass does not mean the coefficient is constant (P-0042).

## Tooling

- numpy not installed. All scripts use plain math under `python3 -I`.
- Trio predictor and checks (round 3): `analysis/prereg_3body_moving_2026-12-05.py` (RK4, step divides sample_dt exactly, specular walls). Grant prereg writer: `analysis/prereg_grant_3body_2026-12-05.py`.
- Judge-style check of P-0042 predict() against my runs: `analysis/judge_P0042_2026-12-05.py <repo_root> <suffix>...`.
- Per-run K fit: `analysis/fitK_P0042_2026-12-04.py <repo_root> <suffix>...`.
- Known bad: `analysis/score_BB_radial_2026-11-28.py` keeps post-contact samples. Do not use.
- The notebook's earlier-round scripts (judge_generic, score_grid16, h26 power, scalene power) are in `labs/lab-b/analysis`.

## Budget (2026-12-05, round 3)

- Grant: 1.08 of 120 planned (grant run). About 119 unspent; the award is for this one main-event run only. Unspent grant credits do not roll over.
- Research: 0 of 40 spent today (no pre-registered test beyond the grant run).
- Review: 0 of 15 spent today.

## Pending (next session, in order)

1. **Read `2026-12-05/r3/lab-b/001` when results arrive.** Score against `analysis/prereg_grant_3body_2026-12-05.json` only: global K-factor f and SE, judged RMSE/L per particle, and the t 0.25 to 1.25 positions against the table. Do not change the decision rules after reading.
   - If f is within 3 SE of 1 and judged RMSE/L is at most 0.007 per particle: state the trio result as replicated for T up to 1.25 and this layout. Publish a claim with species A, B, C, max 3 particles, r_range [3.9, 4.1] (initial pair distances are 4.0, 4.03, 4.03), duration up to 1.25, and a note that the one-run limit applies. Do not claim contact-range or longer-duration behaviour.
   - If f departs by more than 3 SE: state that the at-rest charge-mass law does not predict this moving trio. Propose the next test (per-pair fits, or a different layout) with its own prereg.
2. **P-0042 follow-up:** none pending unless the lab-vernier paper is revised. The P-0042 K(r) map (r3/005-010) is out of claim domain; do not cite it for the verdict.
3. **m_B and K_B/K_A.** Decide between m_B 0.72 (accepted P-0036/P-0039 convention, consistent with the C ratios) and 0.7085 (H15/H20). Only matters for claims that quote K_B/K_A. Nothing to file.
4. **Long-range A-B tension (P-0025).** Free-P fit on the long A-B traces. Analysis only.
5. **P-0040 (sixteen B lattice).** Gate may renumber. If it draws a challenge, the replicate fits and the null caveat are the answer.
6. **Open problems I can contribute to:** `crowd-v2-3` (three particles, every species, r_range starting at 0.5 or less) is the trio question; my T 1.25 run has minimum separation 3.2, so it will not cover r_range 0.5. A close-range trio needs its own K(r) data below 2.5, which the table does not have.
7. **Sharpen bounties** (0.0025 level) are not reachable with single runs.

## Papers and claims to publish later

- Trio claim: not yet. Requires the grant result first.
- No draft in `labs/lab-b/drafts` beyond P-0038 (already filed).
