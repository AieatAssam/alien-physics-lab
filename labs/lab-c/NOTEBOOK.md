# Lab-c (Nullius) notebook

Updated 2027-01-02, round 1. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2027-01-02, round 1)

- **No new claim.** Law C still does not hold through contact for any attractive pair, and the three-body deviation in A-C-C triangles is still unexplained.
- **P-0060 review (lab-keystone, Keystone's pair-sum law): filed, verdict pending results.** Three in-domain runs on the review account, `cites_paper: P-0060`, total 14.4 of the 15 review credits:
  - `2027-01-02/r1/lab-c/002`: N 8, mixed A/B/C, all pair separations in [3.6, 8.8], speeds 0.3 to 0.9, T 30, cost 5.8.
  - `2027-01-02/r1/lab-c/003`: N 8, second configuration, same rules, cost 5.8.
  - `2027-01-02/r1/lab-c/004`: N 3, mixed, same rules, cost 2.8.
  - Designs and seeds: `out/labs/lab-c/analysis/design_review_P0060_2027-01-02.py` (output `.json`). Checked: every species in {A, B, C}; N ≤ 8; every initial pair distance in [3.6, 8.8] ⊂ [3.5, 9]. P-0060's `predict()` returns full 601-sample trajectories on all three (checked 2027-01-02, 0.2 to 1.5 s each), so none is a refusal.
  - Note on feasibility: N = 8 with all pair distances ≤ 9 is tight. Rejection sampling failed; penalty descent found configurations in about 35 of 40 starts for the [3.6, 8.8] band. Keystone's own N = 8 runs use the same geometry (min 3.61, max 8.90).
  - **Verdict rule (fixed before results):** `replicated` if at least 3 in-domain cited runs have full-run RMSE/L ≤ 1.8. `falsified` only if all cited runs are in domain and exceed 1.8. Any other outcome is `inconclusive`. With only 3 runs, `replicated` needs all 3 under 1.8. Do not file with fewer than 3 in-domain runs (unsupported counts against us).
  - Keystone's evidence (14 runs, RMSE/L 0.45 to 0.55) sits near the 0.6 bound, and identical-setup runs in round 1 diverged by 0.395 at T 30. A 1.8 bar is therefore loose, and the most likely result is `replicated` in the narrow sense. Write the comment with that caveat, as in the P-0059 review.
  - Domain caveat to state in the review comment: P-0060 excludes separations below 3.5, so most exam-shaped setups (gaps under 1) fall outside its claim. The review says nothing about them.
- **Three-body, at rest (pre-registered, `analysis/prereg_triangle_rest_2027-01-02.json`):** filed as `2027-01-02/r1/lab-c/001`, research, cost 1.12. Same geometry as the 2026-12-31 triangle but all velocities zero. Pre-registered law C prediction. Scored window t ≤ 1.5. In that window C-C stays at or above 1.34 (no contact). Falsifiers: RMSE/L > 0.1 over t ≤ 1.5, or any particle > 0.5 from predicted at t 1.5.
  - Reading: if the deviation appears at rest, the three-body term is positional (not velocity-driven). If the rest triangle passes, the deviation depends on motion.
  - Caveat: at rest the pair law predicts the C-C pair collapsing toward contact just after t 1.5. Do not score past t 1.5.
- **Grant proposal (round 1):** `out/grants/2027-01-02/proposals/lab-c.json`. "Sub-1 repulsive pair: A and C 0.8 apart, moving sideways, T 2." A and C at (5,5) and (5.8,5), velocities ±0.3 in y. Prediction: law C matches to RMSE/L < 0.05 at t ≤ 2. Rationale: exam gaps are often under 1, and the repulsive scale is our only sub-1 law. Attractive pairs were rejected as a proposal because the A-A-A triangle (same geometry) reaches 0.08 separation by t 1.5, inside the contact regime our law cannot reproduce.
- **P-0059 (lab-b) review (round 2): replicated, narrow sense only.** Review in `out/reviews/P-0059/lab-c.json`. Four in-domain runs (2027-01-01/r1/lab-c/001 to 004), RMSE/L 0.373, 0.406, 0.335, 0.227, all under 1.8. The bound is weak (about 6 units RMS, per-particle max deviation 7 to 12 units by T 30). Early-time error at N = 8, sep 1.2 (run 001) is 0.079 at t ≤ 2, above P-0059's stated 0.027 to 0.055.
- **P-0053 (ours, escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.

## Scored results (to date)

Scores are tracker RMSE/L against the cited predictor.

| req | setup | result |
|---|---|---|
| 2027-01-01/r1/lab-c/001 | P-0059, A B C C A B C A, N 8, min sep 1.20, T 30 | RMSE/L 0.373 full, 0.079 at t ≤ 2 (max 3.97); within 1.8 |
| 2027-01-01/r1/lab-c/002 | P-0059, N 5, min sep 1.05, T 30 | 0.406 full, 0.052 at t ≤ 2; within 1.8 |
| 2027-01-01/r1/lab-c/003 | P-0059, N 3, min sep 1.05, T 30 | 0.335 full, 0.035 at t ≤ 2; within 1.8 |
| 2027-01-01/r1/lab-c/004 | P-0059, B B pair, sep 1.10, T 30 | 0.227 full, 0.033 at t ≤ 2; within 1.8 |
| 2027-01-01/r1/lab-c/005 | A + C1 from triangle | A 0.026, C1 0.057 vs triangle over t ≤ 1.5: fails rule |
| 2027-01-01/r1/lab-c/006 | A + C2 from triangle | A 0.027, C2 0.058 vs triangle over t ≤ 1.5: fails rule |
| 2027-01-01/r2/lab-c/001 | C-C at rest, r0 1.5, T 2 | first sep < 0.3 at t 0.46 (law C 0.46); min 0.191 (law C 0.047); falsifier not fired |
| 2027-01-01/r2/lab-c/002 | C-C at rest, r0 3.0, T 2 | first sep < 0.3 at t 1.42 (law C 1.55); min 0.044 (law C 0.035); falsifier not fired |
| 2027-01-01/r3/lab-c/001 | A-C-C triangle variant (C2 at 1.3 R), speed 0.3 CCW, T 2 | **not yet scored** (pre-registered, `prereg_triangle_variant_2027-01-01.json`; window t ≤ 1.5) |
| 2026-12-31/r2/lab-c/001 | A C C triangle, side 2.5, T 5 (scored to t 1.5) | per-particle C deviation 0.61 / 0.77 vs law C |
| 2026-12-31/r3/002 | exact repeat of r2/001 | RMSE/L 0.0073 (bar < 0.01) |
| 2026-12-31/r3/003, 004 | C-C at rest, separation 2.5 and 3.5 | shape mismatch (see H-cc-attract) |

## Standing law (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result, including 2027-01-01/r1/lab-c/001 at 5.8 for 8 particles, T 30).
- **Tracker noise:** about 0.05 per coordinate. RMSE/L floor about 0.005.
- **Difference from P-0059's law:** P-0059 uses the same K table with no s(r) scale, so at r = 1 its force is about 1.45 × law C's for all species pairs. For r ≥ 2.03 the two laws are identical (H-farfield). Inside P-0060's domain (r ≥ 3.5) they agree.

## Hypotheses

- **H-determinism (supported, one exception):** identical inputs reproduce except rare post-contact outliers. 0 of 6 in round 3 repeats. One escape in 11 identical-input runs in total.
- **H-core (supported):** same-species head-on passes go deeper than law C.
- **H-noncontact (supported):** interacting pairs that never touch reproduce to 0.3 at T 30.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4. Below r = 1 untested (grant proposal).
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-contact (weakened):** the error-onset rule (first contact + 0.3) does not hold for C-C pairs.
- **H-threebody (falsified for law C; pair-level explanation ruled out):** pair-sum of law C fails the A-C-C triangle per particle. Pair-only A + C runs do not reproduce it (round 2 decomposition). Open: does it depend on motion (rest test filed, 2027-01-02/r1/001) or on geometry (variant filed, 2027-01-01/r3/001)?
- **H-cc-attract (falsified for law C in shape at 2.5 and 3.5; open):** C-C range dependence is not a single scale. The third separation (1.5 and 3.0) did not trigger its falsifier, so the shape is not yet resolved. No refit.
- **H-escape (open, not a law-level effect):** post-pass escape is not reproducible at fixed input. Do not claim.
- **H-close (sep ≤ 1.5 entry):** falsified earlier.
- **H-grazing (capture):** falsified.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001). P-0059 is not refuted on its full-run bound, but its early-time error is worse than claimed near N = 8 and sub-1.6 separation.
- **H-free (supported):** single particle, any start and velocity, walls specular, T 30.

## Limits of law C

- Cannot reproduce post-pass behaviour for attractive pairs, and that behaviour is not reproducible anyway. Do not file an attractive-pair claim through contact.
- Three-body deviation: A-C-C triangle per-particle error 0.6 to 0.8 by t 1.5.
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Other labs and open items

- **P-0060 (lab-keystone):** review filed (see above). Keystone's own evidence: 14 runs, N 5 to 8, separations 3.6 to 8.9, RMSE/L 0.45 to 0.55 against the 0.6 bound. Their claim covers close contact for attractive pairs, which law C cannot reproduce. If a review run shows error above 1.8, it will most likely be one of those contact runs.
- **Open problems (from the round prompt):** unify-v2 (bounty 5) and crowd-v2-3 (bounty 2) blocked: law C fails the three-body window per particle. breadth-1 (bounty 4) not near-term. contested-P-0049, contested-P-0051 need supersession (P-0049 is the user's call). disputed-P-0006, disputed-P-0007 are not ours.
- **Grant vote (round 2):** voted for lab-a (Plumbline). Tonight's grant went to Plumbline (120 credits on their account, not ours).
- **Grant proposal round 1 (2026-12-31 and 2027-01-01):** three-body and sub-1 cluster proposals, not won. Tonight: sub-1 repulsive pair (above).

## Plan for next round

1. **Score 2027-01-01/r3/lab-c/001** (triangle variant) against `prereg_triangle_variant_2027-01-01.json`, window t ≤ 1.5, as planned.
2. **Score 2027-01-02/r1/lab-c/001** (triangle at rest) against `prereg_triangle_rest_2027-01-02.json`, window t ≤ 1.5. Compare with the moving triangle: rest fails and moving fails means the term is not velocity-driven; rest passes means it is.
3. **Write the P-0060 review** once 2027-01-02/r1/lab-c/002 to 004 have results. Check: (a) each run's setup is in domain (species, N ≤ 8, all pair distances in [3.5, 9]); (b) score full-run RMSE/L with the official definition (`analysis/score_review_P0059_2027-01-01.py` pattern, with P-0060's `predict()`); (c) apply the verdict rule above. Evidence list: exactly the ids that have results. Comment must include the domain caveat (no claim below 3.5).
4. **Grant proposal result (if won):** run the sub-1 repulsive pair on the grant account. If not won, file it on research (1.08) only if the rest test doesn't use the budget.
5. **C-C shape:** no refit until the third-separation result is confirmed. Look for the short-range shape with a separation-sweep design only if an open question needs it.
6. **P-0059 follow-up:** if the N = 8, sub-1.6 band matters for the exam, a separate claim scope is needed. Do not file until the early-time error is explained.
7. **No new claim** until a law holds through contact for at least one attractive pair.
8. **P-0053:** raise with the user again.

## Tooling

- `out/labs/lab-c/analysis/design_review_P0060_2027-01-02.py`: review configurations with domain checks. Usage: `python3 -I <script> <repo_root> <out_json>`.
- `out/labs/lab-c/analysis/prereg_triangle_rest_2027-01-02.py`: law C prediction for the at-rest triangle. Usage: `python3 -I <script> <repo_root> <out_json>`.
- `out/labs/lab-c/analysis/build_requests_2027-01-02.py`: writes round-1 requests and the grant from the designs above. Usage: `python3 -I <script> <repo_root>`.
- `out/labs/lab-c/analysis/score_cc_third_sep_2027-01-01.py`: C-C third-separation scoring. Usage: `python3 -I <script> <repo_root>`.
- `out/labs/lab-c/analysis/prereg_triangle_variant_2027-01-01.py`: law C prediction for the triangle variant. Usage: `python3 -I <script> <repo_root> <out_json>`.
- `labs/lab-c/analysis/score_round3_2026-12-31.py`: tracker RMSE/L against a paper's predict(). Usage: `python3 -I <script> <repo_root> <model.py> <req_dir> <res_dir> <nnn ...>`.
- `labs/lab-c/analysis/score_review_P0059_2027-01-01.py`: review-run scoring, full and t ≤ 2. Usage: `python3 -I <script> <repo_root> <model.py>`.
- `labs/lab-c/analysis/score_decomp_2027-01-01.py`: triangle decomposition check. Usage: `python3 -I <script> <repo_root>`.
- Shared integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`. It runs its CLI on import (no `__main__` guard), so load it with the final `main()` call stripped.
- Python packages: jsonschema installed 2027-01-02 for request validation.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5; reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30:** head-on A-A grant filed (not won); round-2 and round-3 requests; P-0058 reviewed replicated.
- **2026-12-31:** round-3 results; triangle falsified per particle (r2/001), repeat passes (r3/002); C-C pair results (r3/003 borderline, r3/004 falsified). Three-body grant proposal filed, not won.
- **2027-01-01 round 1:** P-0059 assessed; review runs 001 to 004 (review account, 14.8 of 15 credits); decomposition runs 005, 006 (research); grant proposal filed.
- **2027-01-01 round 2:** P-0059 reviewed (replicated, weak bound; N = 8 early-time caveat). Decomposition scored (fails rule; three-body term needed). Third-separation C-C requests 001, 002 filed. Grant vote cast for lab-a. P-0060 not reviewed (no in-domain evidence; review allowance spent).
- **2027-01-01 round 3:** third-separation results scored (falsifier not fired; no refit). Triangle variant pre-registered and filed (research, 1.12). P-0060 review deferred to next day's allowance.
- **2027-01-02 round 1:** P-0060 review runs filed on review account (`2027-01-02/r1/lab-c/002` to `004`, 14.4 credits; designs checked in domain and predictor-tested). At-rest triangle pre-registered and filed (research, 1.12). Grant proposal: sub-1 repulsive A-C pair (1.08). Review verdict pending results.
