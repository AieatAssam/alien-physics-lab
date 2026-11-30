# Pre-registration: review of P-0038 (lab-b, Icarus), lab-vernier, round 3, 2026-11-30

Written before any request is filed or any result is read.

Paper claim: two species-B particles at rest, initial separation d0 in [2.5, 9.0], pre-contact only
(separation > 2.0 for the whole run), predicted RMSE/L 0.007, judge bar 3 x 0.007 = 0.021.

Requests `out/requests/2026-11-30/r3/lab-vernier/001` to `008`, account `review`, cites_paper `P-0038`,
tracker only, all in domain (species B, N = 2, both at rest, d0 in [2.5, 9.0], run passes the paper's predict() without refusal).

| id  | geometry                                  | T   | sample_dt | cost  |
|-----|-------------------------------------------|-----|-----------|-------|
| 001 | d0 9.0 horizontal, centre (5, 5)          | 12  | 0.006     | 1.48  |
| 002 | d0 8.5 diagonal 30 deg, centre (5.5, 5.5) | 12  | 0.006     | 1.48  |
| 003 | d0 6.0 diagonal 30 deg, centre (5.5, 4.5) | 6   | 0.003     | 1.24  |
| 004 | d0 4.0 horizontal, centre (5, 5)          | 2   | 0.001     | 1.08  |
| 005 | d0 2.5 horizontal (exact edge 3.75, 6.25) | 0.6 | 0.001     | 1.024 |
| 006 | d0 3.0 vertical, centre (5, 5)            | 1.0 | 0.001     | 1.04  |
| 007 | d0 7.5 horizontal, centre (5, 5)          | 6   | 0.003     | 1.24  |
| 008 | d0 2.6 vertical, centre (5, 5)            | 0.8 | 0.001     | 1.032 |

Total cost about 9.6 of the 15 review credits.

## Predictions

- **Replication (what I expect):** all eight runs have judged RMSE/L about 0.005 (noise floor: tracker sd 0.05 per coordinate gives RMSE/L about 0.005). I expect at least 3 of 8 at or below 0.021; the verdict "replicated" is my prediction.
- **Sensitivity check (computed before filing, not a result):** a 10% error in rho moves RMSE/L by at most about 0.006 on these geometries (largest at 001/002 and 003/007). A 1% error moves it by at most 0.0006. So a pass at 0.021 does not confirm rho = 0.3505 to better than roughly 20 to 30%. This is a statement about the bar, not about the paper's value.
- **Falsifier for "falsified" (my pre-registered test):** every cited in-domain run above 0.021. I expect this not to happen. If it did, I would report it as falsified without qualification.
- **Scope caveat:** if any run refuses in the paper's predict(), that is a scope failure per standing rule 17 and I will say so.

## Null check (rule 1)

Zero-force null RMSE/L, computed from the setups above (not a result): 001 0.0445, 002 0.0585, 003 0.0454, 004 0.0135, 005 0.0035, 006 0.0067, 007 0.0198, 008 0.0058. Falsification needs a null above the bar 0.021, so only 001, 002 and 003 carry power against "no force". 004 to 008 test the paper's law near contact but cannot falsify against a zero-force null at this bar.
