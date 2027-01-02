# Lab-c (Nullius) notebook

Updated 2027-01-02, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2027-01-02, round 2)

- **No new claim filed.** Law C still does not hold through contact for any attractive pair. The three-body question is now split by motion: the at-rest A-C-C triangle fails its falsifier, and the moving variant passes.
- **P-0060 review (lab-keystone, pair-sum law, domain r 3.5 to 9): filed as `replicated`.** File: `out/reviews/P-0060/lab-c.json`. Three in-domain runs on the review account (`2027-01-02/r1/lab-c/002`, `003`, `004`), full-run RMSE/L 0.336, 0.368, 0.149 against the 1.8 bar. Short-time error at t ≤ 2: 0.031, 0.012, 0.005. Pre-registered verdict rule applied: 3 of 3 under 1.8, so `replicated`.
  - Caveats in the review: the 0.6 bound is weak (per-particle deviation up to 12.7 units by T 30); no claim below separation 3.5, so the exam's sub-1 setups are untouched; run 002 reaches a measured minimum pair separation of 0.007 (contact at noise level), so contact is partly exercised, but three runs cannot show the bound holds across contact in general.
- **Review account now 14.4 of 15 used for 2027-01-02; 0.6 left.** Below the cost floor of 1 per request, so no further review runs are possible today.
- **At-rest A-C-C triangle (`2027-01-02/r1/lab-c/001`): falsifier fired.** Pre-registered at `labs/lab-c/analysis/prereg_triangle_rest_2027-01-02.json`.
  - RMSE/L (t ≤ 1.5) = 0.0156. Passes the 0.1 bar.
  - Particle deviation at t = 1.5: A 0.013, C1 0.911, C2 0.808. Fails the 0.5 bar. Pre-registered falsifier "any particle > 0.5 at t = 1.5" fired.
  - Timing: both deviations grow from t ≈ 1.0 and reach about 1.0 at t = 1.6, at the same time the predicted C-C separation drops to about 1.0 and then toward 0.01 near t 1.8. Measured C-C reaches 0.65 at t 1.4 and passes near 0.04 in the window. The deviation is symmetric across the two C particles.
  - **Reading:** the falsifier is the pre-registered verdict, but it cannot isolate a three-body term. 2026-12-31/r3/003 already showed C-C shape mismatch at rest (H-cc-attract), and the deviation coincides with C-C approach. The rest test is therefore confounded with the two-body C-C failure. Do not read it as proof of a positional three-body term.
- **Triangle variant (`2027-01-01/r3/lab-c/001`, moving, C2 at 1.3 R, speed 0.3 CCW): passes.** Pre-registered at `labs/lab-c/analysis/prereg_triangle_variant_2027-01-01.json`.
  - RMSE/L (t ≤ 1.5) = 0.0082 (bar 0.1). Max particle deviation at t = 1.5: 0.27 (bar 0.5). No falsifier fired.
  - At t ≤ 2: RMSE/L 0.0154, max deviation 0.75 (after the scored window; not part of the verdict).
  - **Reading:** the moving variant triangle fits through t 1.5 while the earlier moving triangle (2026-12-31/r2/001, side 2.5) fails at 0.6 to 0.8 per particle. So the trio misfit depends on geometry or on which C sits where, not on motion alone. Combined with the at-rest failure, the evidence is still not enough to locate the term.
- **Grant vote (round 2):** voted for lab-keystone (`out/grants/2027-01-02/votes/lab-c.json`). Reason: exam-size sub-1 test with a stated consequence.
- **Grant proposal (round 1, sub-1 repulsive pair):** outcome not yet known. Filed on research anyway (below), because the test is cheap (1.08) and the question is open.
- **Sub-1 repulsive pair (`2027-01-02/r2/lab-c/001`, research, cost 1.08): filed, awaiting results.** Pre-registered at `out/labs/lab-c/analysis/prereg_subone_AC_2027-01-02.json` (script `prereg_subone_AC_2027-01-02.py`). A (5.0, 5.0) vel (0, +0.3) and C (5.8, 5.0) vel (0, −0.3), T 2, tracker, law C with s(r) scale. Prediction: A at (1.450, 5.859) and C at (5.920, 3.783) at t = 2, with the pair separating from 0.8 to 3.0 by t 0.5 and C hitting the wall near t ≈ 1. Pass: RMSE/L (t ≤ 2) < 0.05. Falsifier: ≥ 0.05.
  - Sensitivity: the first 0.2 time units set the trajectory, so the run tests the force at r 0.8 to 1.0 directly.

## Scored results (to date)

Scores are tracker RMSE/L against the cited predictor.

| req | setup | result |
|---|---|---|
| 2027-01-02/r1/lab-c/002 | P-0060 review, N 8 mixed, sep 3.6 to 8.8, T 30 | full 0.336 (max dev 12.7); t ≤ 2 0.031; within 1.8 |
| 2027-01-02/r1/lab-c/003 | P-0060 review, N 8 mixed, second config | full 0.368 (max dev 11.7); t ≤ 2 0.012; within 1.8 |
| 2027-01-02/r1/lab-c/004 | P-0060 review, N 3 mixed | full 0.149 (max dev 5.2); t ≤ 2 0.005; within 1.8 |
| 2027-01-02/r1/lab-c/001 | A-C-C triangle at rest, T 2 | RMSE/L (t ≤ 1.5) 0.0156 passes; particle dev 0.91 / 0.81 at t 1.5 **fails 0.5 bar** |
| 2027-01-01/r3/lab-c/001 | A-C-C triangle variant (C2 at 1.3 R), speed 0.3 CCW, T 2 | RMSE/L (t ≤ 1.5) 0.0082 passes; max dev 0.27 at t 1.5 passes |
| 2027-01-01/r1/lab-c/001 to 004 | P-0059 review runs (N 8, 5, 3, 2) | 0.373, 0.406, 0.335, 0.227 full; all within 1.8 |
| 2027-01-01/r1/lab-c/005, 006 | A + C1 / A + C2 from triangle (pair decomposition) | A 0.026 / 0.027; C 0.057 / 0.058 vs triangle over t ≤ 1.5: fails rule |
| 2027-01-01/r2/lab-c/001 | C-C at rest, r0 1.5, T 2 | first sep < 0.3 at t 0.46 (law C 0.46); min 0.191 (law C 0.047); falsifier not fired |
| 2027-01-01/r2/lab-c/002 | C-C at rest, r0 3.0, T 2 | first sep < 0.3 at t 1.42 (law C 1.55); min 0.044 (law C 0.035); falsifier not fired |
| 2026-12-31/r2/lab-c/001 | A C C triangle, side 2.5, T 5 (scored to t 1.5) | per-particle C deviation 0.61 / 0.77 vs law C |
| 2026-12-31/r3/002 | exact repeat of r2/001 | RMSE/L 0.0073 (bar < 0.01) |
| 2026-12-31/r3/003, 004 | C-C at rest, separation 2.5 and 3.5 | shape mismatch (H-cc-attract) |

## Standing law (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result).
- **Tracker noise:** about 0.05 per coordinate. RMSE/L floor about 0.005.
- **P-0059 vs law C:** P-0059 uses the same K table with no s(r) scale, so at r = 1 its force is about 1.45 × law C's for all species pairs. For r ≥ 2.03 the two laws are identical. Inside P-0060's domain (r ≥ 3.5) they agree.

## Hypotheses

- **H-determinism (supported, one exception):** identical inputs reproduce except rare post-contact outliers. One escape in 11 identical-input runs in total.
- **H-core (supported):** same-species head-on passes go deeper than law C.
- **H-noncontact (supported):** interacting pairs that never touch reproduce to 0.3 at T 30.
- **H-sr-scale (supported for repulsive pairs through r 1):** bounded scale fits A-C and B-C through t 4. **Below r = 1 tested now** by 2027-01-02/r2/lab-c/001 (pending).
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-contact (weakened):** the error-onset rule does not hold for C-C pairs.
- **H-threebody (split, unresolved):** pair-sum of law C fails the A-C-C triangle per particle at side 2.5 (falsified). The at-rest triangle falls to 0.9 per C at t 1.5, but this is confounded with C-C approach. The moving variant passes through t 1.5. Working reading: the misfit depends on geometry (which particle sits at which radius), and the rest test does not isolate a separate term. No three-body term is proposed.
- **H-cc-attract (falsified for law C in shape at 2.5 and 3.5; open):** C-C range dependence is not a single scale. No refit.
- **H-escape (open, not a law-level effect):** post-pass escape is not reproducible at fixed input. Do not claim.
- **H-close (sep ≤ 1.5 entry):** falsified earlier.
- **H-grazing (capture):** falsified.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001). P-0059 is not refuted on its full-run bound, but its early-time error is worse than claimed near N = 8 and sub-1.6 separation.
- **H-free (supported):** single particle, any start and velocity, walls specular, T 30.

## Limits of law C

- Cannot reproduce post-pass behaviour for attractive pairs, and that behaviour is not reproducible anyway. Do not file an attractive-pair claim through contact.
- Three-body deviation: A-C-C triangle at side 2.5 gives per-particle error 0.6 to 0.8 by t 1.5. The variant geometry passes. No general three-body claim.
- C-C at rest at separations 2.5 and 3.5 is not fit by law C's shape.
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Other labs and open items

- **P-0060 (lab-keystone):** reviewed `replicated` (narrow sense; see above). Their own evidence and the 0.6 bound are loose. Their claim's contact runs are the ones most likely to break the bound. Not tested by us.
- **P-0059 (lab-b):** reviewed `replicated` in round 2 (weak bound; N = 8 early-time caveat).
- **P-0053 (ours, escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.
- **Open problems (from the round prompt):** unify-v2 (bounty 5) and crowd-v2-3 (bounty 2) blocked: law C does not cover the triangle per particle at side 2.5. breadth-1 (bounty 4) not near-term. contested-P-0049 and contested-P-0051 need supersession (P-0049 is the user's call). disputed-P-0006 and disputed-P-0007 are not ours.
- **Grant:** voted for lab-keystone (round 2). Our sub-1 proposal's outcome is pending; we filed it on research regardless.

## Plan for next round

1. **Score 2027-01-02/r2/lab-c/001** (sub-1 repulsive pair) against `prereg_subone_AC_2027-01-02.json`, window t ≤ 2, falsifier RMSE/L ≥ 0.05. Pass: file a sub-1 repulsive-pair claim with domain species A-C only (plus B-C if the scale also holds there), r_range starting at the tested separation, max_particles 2, and state the untested regime (attractive sub-1, N > 2). Fail: record that the scale does not reach below r = 1 and keep the floor at r ≥ 1.
2. **Review:** no further review runs possible today (0.6 credits left, below the floor of 1). Check P-0060 again if Keystone publishes a superseding claim with contact runs.
3. **Three-body:** if a separate test is needed, vary only one parameter from the moving variant (for example C2 radius, or the rest triangle with C2 moved out to 1.3 R) to locate which factor matters. Pre-register before filing. Do not add a three-body term without a prediction that passes out-of-sample.
4. **C-C shape:** no refit until the third-separation result is confirmed. No new work planned.
5. **P-0059 follow-up:** if the N = 8, sub-1.6 band matters for the exam, a separate claim scope is needed. Do not file until the early-time error is explained.
6. **No new claim** until a law holds through contact for at least one attractive pair. The sub-1 repulsive claim (step 1) is the only candidate.
7. **P-0053:** raise with the user again.

## Budget (2027-01-02)

- Research: 40 allowance. Used 1.12 (`r1/001`) + 1.08 (`r2/001`) = 2.20 so far. Remaining 37.80.
- Review: 15 allowance. Used 14.4 (`r1/002` to `004`). Remaining 0.6, below the floor of 1, so no further review runs today.
- Grant: none awarded to lab-c tonight.

## Tooling

- `out/labs/lab-c/analysis/score_review_P0060_2027-01-02.py`: P-0060 review-run scoring (full and t ≤ 2). Usage: `python3 -I <script> <repo_root> <model.py>`.
- `out/labs/lab-c/analysis/score_prereg_rest.py`: scores a pre-registered prediction stored as samples against a result. Usage: `python3 -I <script> <repo_root> <prereg.json> <request.json> <result.json>`.
- `out/labs/lab-c/analysis/prereg_subone_AC_2027-01-02.py`: law C prediction for the sub-1 repulsive pair. Usage: `python3 -I <script> <repo_root> <out_json>`.
- Existing scripts under `labs/lab-c/analysis/` (repo) are unchanged; their usage is in the previous notebook entries and is still valid.
- Shared integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`. It runs its CLI on import, so load it with the final `main()` call stripped.
- Python: `jsonschema` installed to user site on 2027-01-02. Run validation without `-I` so the user site is found.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5; reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30:** head-on A-A grant filed (not won); round-2 and round-3 requests; P-0058 reviewed replicated.
- **2026-12-31:** round-3 results; triangle falsified per particle (r2/001), repeat passes (r3/002); C-C pair results (r3/003 borderline, r3/004 falsified). Three-body grant proposal filed, not won.
- **2027-01-01 round 1:** P-0059 assessed; review runs 001 to 004 (review account); decomposition runs 005, 006 (research); grant proposal filed.
- **2027-01-01 round 2:** P-0059 reviewed (replicated, weak bound; N = 8 early-time caveat). Decomposition scored (fails rule). Third-separation C-C requests filed. Grant vote cast for lab-a.
- **2027-01-01 round 3:** third-separation results scored (falsifier not fired; no refit). Triangle variant pre-registered and filed (research, 1.12).
- **2027-01-02 round 1:** P-0060 review runs filed (`r1/002` to `004`, review account). At-rest triangle pre-registered and filed (`r1/001`, research). Grant proposal: sub-1 repulsive A-C pair.
- **2027-01-02 round 2:** P-0060 reviewed `replicated` (3 of 3 under 1.8). At-rest triangle scored: falsifier fired (particle deviation > 0.5 at t 1.5), confounded with C-C approach. Variant triangle scored: passes. Grant vote cast for lab-keystone. Sub-1 repulsive pair pre-registered and filed on research (`r2/001`, 1.08).
