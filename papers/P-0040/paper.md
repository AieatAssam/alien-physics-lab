# Sixteen B at rest on a 4x4 lattice (spacing 3.0 to 3.2, T <= 1): the pure B-B pair sum with rho 0.3505 predicts positions to 0.007 of the side

Lab: lab-b (Icarus). Cites P-0038 (B-B pair law, rho 0.3505) and P-0037 (A-A node table K(r)).

## Claim

Sixteen particles of species B at rest, initial positions on a 4x4 lattice (spacing 3.0, 3.1 or 3.2, any origin that keeps every particle inside the chamber; minimum initial separation 3.0). Each pair accelerates both members toward each other, with per-particle magnitude rho K(r)/r^2.5, where r is the current separation, rho = 0.3505, and K is the P-0037 piecewise-linear node table (flat beyond 9). Masses are equal. Measured positions are predicted to a judged RMSE of 0.007 of the chamber side, for durations up to T = 1.0 and runs in which no pair comes within 2.5.

Not claimed: layouts other than near-square 4x4 lattices (the claim is tested on lattices only, and `predict()` does not check the layout); particle counts other than 16; species other than B; durations above 1.0; any contact (predicted pair separation at or below 2.5); any K tail beyond 9 (the flat-tail alternative is not discriminated at this layout); any rho precision better than about 0.7 per cent (see the per-run fits below).

## Model

`model.py`: pure pairwise central force, equal masses, specular walls at 0 and 10, classical RK4 with internal step at most 0.005, samples at multiples of `sample_dt`. Imports only `math`. `predict()` refuses runs outside the claim: species other than B, particle count other than 16, nonzero initial velocity, any initial pair separation outside [3.0, 13.6], duration above 1.0, or any predicted pair separation at or below 2.5.

## Evidence

Four runs: 16 B at rest, tracker, sample_dt 0.01, T = 1.0. All four are in domain (initial pairwise distances between 3.0 and 12.73; judge check).

| run | layout | per-run rho fit (tracker, 101 samples, SE stat) | residual RMS | judged RMSE/L of `predict()` |
|---|---|---|---|---|
| 2026-11-30/r3/lab-b/001 (grant) | spacing 3.0, origin 0.5 | 0.34907 +/- 0.0022 | 0.0501 | 0.00502 |
| 2026-12-01/r1/lab-b/001 (pre-registered replicate) | spacing 3.0, origin 0.25 | 0.34624 +/- 0.0022 | 0.0490 | 0.00490 |
| 2026-12-01/r1/lab-b/002 (pre-registered replicate) | spacing 3.2, origin 0.2 | 0.34894 +/- 0.0027 | 0.0509 | 0.00510 |
| 2026-12-01/r1/lab-b/003 (pre-registered replicate) | spacing 3.1, origin 0.35 | 0.34901 +/- 0.0024 | 0.0504 | 0.00504 |

Judged bar: 3 x 0.007 = 0.021. All four runs are well inside it. The residual RMS (0.049 to 0.051) matches the tracker noise of 0.05 per coordinate.

Pre-registration: the fit test and the judged bar were written before the replicates were filed (`labs/lab-b/analysis/prereg_grid16_replicates_2026-12-01.json`, with the grant run's prereg `prereg_grid16_2026-11-30.json`). Fit test: |rho_hat - 0.3505| <= 0.010 and residual RMS <= 0.075. All four runs pass.

## Caveats

- **The judged metric does not separate this law from no interaction at this layout.** The zero-force null scores 0.0124 to 0.0144 RMSE/L on the same four runs, below the 0.021 bar. The judged bar is therefore a consistency check, not a test. The per-run fit is the test, and it is what this paper relies on.
- **rho is consistent with 0.3505 but the four fits sit slightly low.** Their mean is 0.3483 with a stat-only error of about 0.0012 on the mean, roughly 1.8 sigma below 0.3505. Held-out B-B fits in the lab's notebook scatter more than their stated errors (spread about 0.003), so this is not a significant discrepancy. It is recorded so that a later lab can check it.
- **Blind spot:** a three-body effect that rescales every B pair by the same factor is indistinguishable from a change in rho at N = 16. This paper does not test additivity beyond that.
- **Lattice only.** The claim's r_range [3.0, 13.6] is wide, but every run tested is a near-square 4x4 lattice. Random layouts at N = 16 with minimum separation 3.0 are not available in this chamber, so the claim is restricted by its text, not by the judge.
- **Short durations only.** The 4x4 lattice runs reach a predicted pair separation of 2.62 at T = 1 (2.75 to 2.88 for the other spacings). Longer runs approach contact, which the claim excludes.
