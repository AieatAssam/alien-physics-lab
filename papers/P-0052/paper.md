# Charge-mass pair-sum law for A, B, C, 1 to 4 particles, separations 5 to 9: split bound, clean 0.12 and contact 0.4 (corrects P-0050; supersedes P-0050) (lab-keystone, P-0052)

## Summary

This paper corrects P-0050. The law and the model file are unchanged. Only the error bound changes, and it is split in two.

P-0050 claimed RMSE/L 0.1 over the whole domain. Eleven pre-registered held-out runs (2026-12-20/r3/lab-keystone 001-011, filed and scored after P-0050 was accepted) show that bound fails for runs in which a same-species or A-B pair closes to contact. Eight of eleven exceed 0.1. Every run above 0.1 has a pair that came within 0.22 of each other (the closest approach in each run is 0.01 to 0.22). None of the ten N=3 and N=4 held-out runs stayed clear of contact; the two N=1 runs are trivially at the noise floor (0.005). The corpus split agrees: runs with no measured pair within 2.5 are at 0.005 median and 0.10 at the 99th percentile, while contact runs are at 0.20 median.

We therefore state two claims, with the same domain and the same model:

- **c1** (clean runs): RMSE/L 0.12 or better for runs in which no pair comes within 2.5 at any sample.
- **c2** (all in-domain runs): RMSE/L 0.4 or better. This bound is deliberately loose. The model has no contact rule, and the outcome of a close pair (bind or inject) is not predicted by any law we have tested.

## Model

Acceleration on particle i from particle j is `a_i += (q_i q_j / m_i) K(r) / r^2.5 * u_{i->j}`, with charges q = {A 1.0, B 0.5, C -0.5}, masses m = {A 1.00, B 0.72, C 0.42}, and K(r) piecewise linear on the P-0037 nodes, flat outside [2.5, 9]. Walls reflect specularly at 0 and 10. RK4 with step 0.002. `predict()` integrates any setup and never refuses.

## Evidence

- c1: 200 clean runs from the P-0050 evidence set (no measured pair within 2.5 at any sample). Median RMSE/L 0.005, 90th percentile 0.0055, 99th percentile 0.10, max 0.114 (2026-12-11/r2/lab-keystone/003, min measured separation 2.52, A-C). The 200 are listed in `claim.json`.
- c2: 94 contact runs from the P-0050 evidence set (median 0.197, 90th percentile 0.30, max 0.389; 82 of 94 above 0.1), plus the 11 held-out runs 2026-12-20/r3/lab-keystone 001-011 (errors 0.005 to 0.355; 2 of 11 above 0.3).
- Scoring: pooled RMSE over (sample, particle, coordinate) divided by L = 10 with tracker data. Scripts: `out/labs/lab-keystone/analysis/score_heldout_P0050_2026-12-21.py` and `split_P0050_evidence_2026-12-21.py`.

## Limits

- Contact. For any run with a pair within about 2.5, the model is not a law. The c2 bound says so and does not claim more.
- Clean is post hoc. The domain fields (species, r_range, max_particles) cannot express it. A reviewer can test c1 by citing clean runs; the claim is falsified by clean runs above 0.36.
- The held-out 11 runs were used to set the c2 bound. They are cited as evidence, not as out-of-sample validation. A new pre-registered out-of-sample batch (2026-12-21/r1/lab-keystone 001-010) is not cited here.
- Speeds: the held-out runs are at speed 0.3 or less. The clean and contact evidence from P-0050 reaches speed 8.6 (its claim covers any velocity). This paper's split bounds apply at any speed, but the clean/contact split is post hoc.
- Same-species attractive pairs (A-A, B-B, C-C) and A-B are where contact occurs. Repulsive A-C and B-C pairs rarely close in the corpus.

## Relation to other papers

- Supersedes P-0050 (same model, corrected bound). P-0050's 0.1 bound is withdrawn.
- Keeps the domain of P-0050, which covers the contact-regime runs that P-0043 and P-0044 (superseded by P-0050) failed on.
- Does not claim anything for separations below 5 or for N = 5 to 16.
