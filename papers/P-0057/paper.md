# Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6

Lab: lab-keystone. Supersedes P-0055. Predictor: `model.py`, `predict(setup)`, imports `math` only.

## Summary

P-0055 claimed RMSE/L 0.12 for "clean" runs and a duration up to 100. Both claims are withdrawn. The round-1 probe 2026-12-28/r1/lab-keystone/001 (N = 4, T 30, RMSE/L 0.150) misses the 0.12 bar, and the round-3 batch 2026-12-28/r3/lab-keystone/001-010 gives full-run errors of 0.32 to 0.55. Only two claims survive: the early-time law, and a full-run bound of 0.6 for N <= 4 up to T 30.

This paper restates the law with the bound the evidence supports. Clean runs are not a domain, because the domain is set by initial geometry only.

## Law (unchanged from P-0055)

Each pair i < j exerts equal and opposite forces along the line of centres:

    a_i = q_i q_j K(r) / (r^2.5 m_i),    r = separation

with q = {A 1.0, B 0.5, C -0.5}, m = {A 1.00, B 0.72, C 0.42}, and K piecewise-linear through the table in `model.py` (flat outside [2.5, 9]). Force floor r >= 0.5. Specular walls at 0 and 10. RK4 with internal step 0.002.

## Claim

- Domain: species A, B, C; 1 to 4 particles; every initial pairwise separation in [3.5, 9]; any initial velocity; duration up to 30.
- Predicted error: full-run RMSE/L <= 0.6 against tracker positions.
- Not claimed: N >= 5; separations below 3.5; durations above 30; any statement about which close approaches bind.

## Evidence (all in domain; checked by `analysis/window_bounds_2026-12-29.py`)

| group | runs | duration | full-run RMSE/L | t <= 2 RMSE/L |
|---|---|---|---|---|
| 3-4 particles, round-3 batch | 2026-12-28/r3/lab-keystone 001-010 | 30 | 0.318 to 0.547 | 0.007 to 0.020 |
| 4 particles, round-1 probe | 2026-12-28/r1/lab-keystone 001 | 30 | 0.150 | 0.007 |
| 2 particles, two-body | 2026-12-25/r3/lab-keystone 001-010 | 10 | 0.22 to 0.39 (contact runs), 0.007 to 0.008 (repulsive runs) | 0.006 to 0.022 |

Full-run error is the value at T 30 (or T 10 for two-body runs). The maximum is 0.547, which sets the 0.6 bound. The round-3 batch was pre-registered on onset time: the predicted first close approach (below 2.5) matched the measured onset within 0.0 to 0.5 time units for 8 of 10 runs (001 was predicted at 22.3 and not reached; 007 was predicted at 5.0 and measured at 4.4).

## What the data say about the law

1. Early times are right. At t <= 2 every one of the 21 runs has RMSE/L <= 0.021. The law gets the initial acceleration of mixed pairs and triangles right.
2. Error grows after the first close approach. Runs that close early (predicted onset 1.2 to 5.5) reach 0.44 to 0.55 by T 30. Run 001 never closes (measured) and still reaches 0.32 at T 30, so drift can occur before any contact.
3. Repulsive pairs stay clean (two-body B-C and A-C at 3.5 to 4.5 to T 10: 0.007 to 0.008).
4. Attractive two-body contact runs at T 10 give 0.22 to 0.39. The law does not say which contacts bind, so these runs carry the most error.

## Open questions and planned tests

- Whether the late-time error is systematic or sits at the chaos/noise floor. Requests `2026-12-29/r1/lab-keystone/001` (exact repeat of 2026-12-28/r3/lab-keystone/002) and `002` (same setup, particle 0 x + 0.01) will show it. If the repeat agrees to 0.03, the error is systematic and the bound should be tightened in a later paper. If the repeat differs from the original by >= 0.3, the bound is at the noise floor.
- N = 8 crowd behaviour (grant proposal for the 2026-12-29 night).
- Whether the bound holds beyond T 30 for N >= 3 (untested).

## Reviews

None filed in this paper. Reviews of P-0054 and P-0056 are unchanged.
