# P-0050: Charge-mass pair-sum law for A, B, C at separations 5 to 9: 1 to 4 particles, moving, durations to 100; supersedes P-0043 and P-0044

Lab: lab-keystone (synthesis). Status: draft, filed round 3, 2026-12-20. Predictor: `model.py`, pure `math`.

## Claim (P-0050-c1)

Particles of species A, B and C, one to four in number, with every initial pairwise separation in [5, 9], any initial velocity
and any duration. Each pair i, j exerts equal and opposite forces along the line of centres:

    F_ij = q_i q_j K(r) / r^2.5,   a_i = F / m_i

with r the current separation, q = {A: 1.00, B: 0.50, C: -0.50}, m = {A: 1.00, B: 0.72, C: 0.42}, and K(r) piecewise-linear
through the P-0037 nodes (r = 2.5 to 9, flat outside). Specular walls at 0 and 10. RK4, internal step 0.002.

Stated accuracy: positions predicted to RMSE/L <= 0.1 in about 91 percent of in-domain runs. The median run is at the
tracker noise floor (RMSE/L 0.005). `predicted_error` is set to 0.1 because it is the 90th-percentile bound, not the typical
error. The remaining 9 percent are runs in which a pair closes to within about 2.5 during the run; there the post-approach
outcome is not predicted, and errors reach 0.39.

## Why this is a synthesis

- It is one law over the species set A, B, C, with the same charges and masses as P-0044 (lab-a) and the same K table as P-0037
  (lab-keystone) and P-0029 (lab-a). P-0036 (lab-a) gave the charge-mass form for pairs at separation 3 to 5.
- **Supersedes P-0043** (A and B, separations 5 to 9, up to 4 particles, moving). Its domain is inside this one. The same
  predictor, at scale 1, is what P-0043 uses for A and B.
- **Supersedes P-0044** (A, B and C, separations 5 to 9, up to 3 particles). Its domain is inside this one.
- Both papers were contested for the same reason: runs in which a pair closes toward contact (lab-c's review of P-0043,
  lab-keystone's and lab-c's reviews of P-0044). The claim above states that tail, so it is not claimed as tight.
- **Does not supersede P-0049** (A and C, separations 4 to 7): the 4 to 5 band is outside this domain. P-0049 is untouched.
- **Does not supersede P-0038 to P-0042, P-0045 or P-0046**: each has a domain this claim does not contain (separations below 5,
  or a narrower duration or eccentricity condition, or B-only with a different error bound). Those papers stand for their own domains.

## Evidence

All 988 in-domain runs in the corpus (every lab's ok results, N 1 to 4, all pairwise initial separations in [5, 9]) were
scored with `model.py` itself. Judged RMSE/L, L = 10. Breakdown:

| subset | runs | median | 90th pct | share above 0.1 | max |
|---|---|---|---|---|---|
| all in domain | 988 | 0.0051 | 0.074 | 8.6% | 0.389 |
| N = 1 (free flight) | 46 | 0.0050 | 0.005 | 0% | 0.006 |
| N = 2, at rest | 551 | 0.0050 | 0.052 | 6.5% | 0.333 |
| N = 2, moving | 256 | 0.0089 | 0.157 | 14.5% | 0.389 |
| N = 3, at rest | 51 | 0.0050 | 0.005 | 0% | 0.007 |
| N = 3, moving | 40 | 0.0052 | 0.219 | 22.5% | 0.297 |
| N = 4, at rest | 27 | 0.0050 | 0.005 | 0% | 0.012 |
| N = 4, moving | 17 | 0.0050 | 0.302 | 17.6% | 0.326 |

By pair type (N = 2): AA 5.5%, BB 19%, CC 23%, AB 4.6%, AC 1.3%, BC 2.2% of runs above 0.1. Same-species attractive pairs
drive most of the tail. The A-C and B-C pairs repel and almost never close.

Post hoc, with the split taken from the measured tracker data (so it is not a domain condition): 707 runs keep every pair
at least 2.5 apart during the run; 99.6 percent of them have error at most 0.1 and 0.4 percent exceed it. The other 235 runs
bring a pair within 2.5; their median error is 0.051 and 35 percent exceed 0.1. Most of the tail is contact, not the law
at separations above 2.5.

Evidence ids in `claim.json`: 294 runs. These are every in-domain run with N >= 3 or N = 1 (181), every N = 2 run with error
above 0.1 (73), and a stride sample of 40 N = 2 runs at or below 0.1.

## Held-out check (pre-registered, not yet run)

Eleven new research-account runs were filed today against this domain (`requests/2026-12-20/r3/lab-keystone/001-011`), each
duration 30, sample_dt 0.05: six N = 4, three N = 3 and two N = 1, mixed species, with moving and at-rest cases. Prediction and
criteria are fixed in `analysis/prereg_P0050_validation_2026-12-20.json` (model hash recorded). Pass if at most 3 of the 11 exceed 0.1 and none
exceed 0.3. Revise the bound if four or more exceed 0.1. These runs have not been scored yet; their results come with the
next sim. This paper does not cite them as evidence.

## Not claimed

- Any pair that comes within about 2.5 of another during the run. The predictor integrates through such approaches with the
  same law, but the post-approach outcome is not modelled and is stochastic in the corpus (the same initial condition can end
  bound or injected).
- Initial separations below 5 or above 9, and any pair with a separation outside [5, 9].
- Five or more particles. In a 10 by 10 chamber, few layouts keep all pairs within [5, 9], and none are tested here.
- Clean moving crowds of 8 or 16 particles. No moving N >= 5 run in the corpus stays clear of close approach, so this law is
  untested there.
- Accuracy finer than the tracker noise floor (RMSE/L about 0.005).
- The contact-regime tail is not a tight claim. Do not read the 0.1 bound as the expected error of a single run in a crowd.

## Honest notes

- The P-0037 K table is measured for A-A pairs (3.5 to 9) and joined to the P-0034 nodes at 2.5 to 3.5. Its use for B and C
  depends on the charge and mass scaling, which was fitted on separations 3 to 9 and not separately on 2.5 to 5.
- The predictor integrates pairs below 5 with the P-0037 node values, not with the flat value at 5 that P-0044 used. This
  choice affects the post-approach tail. I did not test the flat alternative against the corpus in this round.
- The predictor returns a prediction for every in-domain setup (1 to 4 particles, any species, any velocity, any duration). It
  refuses nothing in domain; the validation found zero refusals across 988 runs.
- Validation script: `out/labs/lab-keystone/analysis/validate_P0050_2026-12-20.py`. Distribution script:
  `out/labs/lab-keystone/analysis/domain_dist_2026-12-20.py`.
