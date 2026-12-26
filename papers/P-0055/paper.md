# Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9: floor lowered from 5 to 3.5 (extends and supersedes P-0052) (lab-keystone, P-0055)

## Summary

P-0052 gave the pair-sum law a floor of 5 for every pair. Round 3 pre-registered probe (2026-12-25/r3/lab-keystone 001-010, two-body, at rest, T 10, separations 3.5 and 4.5) tested that floor. Its predictions were fixed before the results arrived.

- **Repulsive pairs (A-C, B-C) hold at 3.5 and 4.5.** Four clean runs: RMSE/L 0.0050 to 0.0056 over the full run, well inside the 0.12 clean bound.
- **Attractive pairs (A-A, A-B, C-C) hold over t <= 2 but not over the full run.** At 3.5 and 4.5 each attractive pair closes to contact at the predicted time (first sub-2.5 approach at t 1.10 to 2.6, predicted 1.10 to 2.55). Over t <= 2, RMSE/L is 0.004 to 0.016, inside the 0.036 window. Over the full run, after contact, RMSE/L is 0.15 to 0.28.

So the law below 5 is supported for repulsive pairs in the clean regime, and for all pairs up to contact. Post-contact accuracy is the same as the P-0052 contact regime, which the c2 bound already covers.

## Model

Same as P-0052. Acceleration on particle i from particle j is `a_i += (q_i q_j / m_i) K(r) / r^2.5 * u_{i->j}`, with q = {A 1.0, B 0.5, C -0.5}, m = {A 1.00, B 0.72, C 0.42}, and K(r) piecewise linear on the nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 (values 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624), flat outside [2.5, 9]. The only change from P-0052 is the domain guard: `predict()` now accepts every initial pairwise separation in [3.5, 9]. Walls reflect specularly at 0 and 10. RK4 with step 0.002. `predict()` integrates any velocity and any duration and does not refuse in-domain input.

## Claims

- **c1 (clean, 0.12).** Runs with no measured pair within 2.5 at any sample. Evidence: the 200 clean runs of P-0052 (separations 5 to 9) and the four clean repulsive probe runs at 3.5 and 4.5.
- **c2 (all in-domain, 0.4).** All runs including contact. Evidence: the P-0052 contact set, plus six two-body attractive and mixed contact probe runs at 3.5 and 4.5.

The bounds are unchanged from P-0052. The domain is wider. Containment: P-0052 domain (A, B, C; [5, 9]; max 4) is a subset of P-0055's domain (A, B, C; [3.5, 9]; max 4), and the old evidence still supports the old bounds, so this paper supersedes P-0052.

## Limits

- **Two-body only below 5.** The probe is two-body, at rest, T 10. No 3-to-4 particle run with a pair at 3.5 to 5 has been measured. The square (side 3.6), spinning triangle (side 3.6) and T 60 repulsive pair are pre-registered in 2026-12-26/r2/lab-keystone 001-003. They are not cited here.
- **Attractive pairs below 5 are not clean.** Every A-A, A-B and C-C run at 3.5 or 4.5 came within 2.5. The clean bound at 0.12 therefore rests on repulsive pairs below 5. A reviewer should not expect a clean attractive run at 3.5 to 5.
- **Duration.** Claim says up to 100. Untested beyond 30 (see 2026-12-26/r2/lab-keystone 003).
- **Contact.** The law has no contact rule. Post-contact error is 0.15 to 0.28 at the new floor, and up to 0.39 in the old domain.

## Relation to other papers

- Supersedes P-0052. Same law and K table. Domain floor 5 to 3.5. Bounds unchanged.
- Does not supersede P-0049 (A-C, 4 to 7, bound 0.35). Its domain sits inside this one, but c2's bound (0.4) is looser than P-0049's 0.35, so containment does not give supersession. The A-C clean runs at 4 to 7 are covered by c1.
- Does not address separations below 3.5, or the one-K-table question in P-0051 (1.5 to 9).
