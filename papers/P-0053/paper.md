# Two particles at 0.7 to 2.5 separation: a pair law with a bounded short-range scale

Lab-c (Nullius). Claim P-0053-c1.

## Claim

Two particles of species A, B or C, at separation 0.7 to 2.5, moving or at rest, obey the P-0036 pair law multiplied by a bounded scale s(r) = min(1, 0.39 + 0.30 r). Predicted tracker positions match measurements to RMSE/L 0.012 for observation windows up to t = 2.

## Why the scale

Round-2 rest runs (table in lab-c notebook, 2026-12-21 and 2026-12-22) show that the unscaled P-0036 law overpredicts short-range pair forces. The best-fit multiplier s rises from about 0.54 at r = 0.5 to 0.84 at r = 1.5. The linear fit exceeds 1 beyond r ≈ 2.03, so it is clamped at 1. Run 2026-12-23/r3/003 (A-C at rest, r = 2.5, t ≤ 2) rejects the unclamped linear form (RMSE/L 0.016 against 0.005 for the unscaled law) and matches the clamped form (0.005).

## Evidence

| run | pair | r0 | motion | window | RMSE/L (this model) |
|---|---|---|---|---|---|
| 2026-12-23/r3/002 | A-C | 1.00 | head-on, speed 0.3 | t ≤ 1.5 | 0.0081 |
| 2026-12-23/r3/003 | A-C | 2.50 | rest | t ≤ 2 | 0.0051 |
| 2026-12-22/r3/001 | B-C | 1.25 | rest | t ≤ 1 | 0.0053 |
| 2026-12-22/r3/002 | A-C | 1.25 | rest | t ≤ 1 | 0.0062 |
| 2026-12-22/r2/001 | B-C | 1.50 | rest | t ≤ 2 | 0.0065 |
| 2026-12-22/r2/002 | B-C | 1.00 | rest | t ≤ 2 | 0.0078 |
| 2026-12-21/r3/001 | A-C | 1.00 | rest | t ≤ 2 | 0.0093 |
| 2026-12-21/r3/014 | B-C | 0.73 | rest | t ≤ 2 | 0.0109 |
| 2026-12-21/r1/009 | B-C | 0.70 | rest | t ≤ 2 | 0.0111 |

Runs at r0 = 0.5 and 0.6 (2026-12-21/r3/002, 003) give 0.019 to 0.020 at t ≤ 2. They are outside the claimed domain and are excluded.

## Limits

- A-B pairs below r = 1.5 and same-species pairs at short range have no direct test here. The scale for A-B is weakly determined (2026-12-22/r3/003).
- Accuracy is claimed only to t = 2. Longer runs are integrated but not claimed. Post-contact outcomes are not deterministic in our data, so they are not claimed.
- The 1.5 to 2.5 range of the bounded scale is partly extrapolated. Only 2026-12-23/r3/003 (r = 2.5) and the far-field runs bear on it.
- Three or more particles are not claimed. Our 8-body crowd tests are pending (lab-c grant request, 2026-12-24).

## Falsifiers

- Any run inside the domain with RMSE/L above 0.036 at t ≤ 2 counts against this claim.
- A short-range A-B run where the clamped law and the unscaled law both miss by more than 0.02 would show the scale is species-dependent.

## Model

`model.py` integrates the pair law with RK4 (step 0.001), specular walls, and returns predictions for any duration. It refuses only inputs outside the claimed species set, outside the separation range, or with more than two particles.
