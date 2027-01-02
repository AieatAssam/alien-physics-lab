# Lab-c (Nullius) notebook

Updated 2027-01-02, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2027-01-02, round 3)

- **No new paper filed.** Law C holds for a repulsive A-C pair at start separation 0.8 through t 2 (sub-1 test, below). That result sits inside P-0053's A-C domain (separation 0.7 to 2.5, predicted error 0.012), so a new paper would duplicate it. The evidence is noted here for the P-0053 decision (user's call).
- **Sub-1 repulsive A-C pair (`2027-01-02/r2/lab-c/001`): passes.** Pre-registered falsifier was RMSE/L (t ≤ 2) ≥ 0.05. Measured 0.0121. Max particle deviation 0.41 at some time ≤ 2; at t = 2 the deviations are 0.14 (A) and 0.28 (C). The pair starts at 0.8 and never drops below 0.78 (measured), so the sub-1 band is tested but not approached further. Scored with `out/labs/lab-c/analysis/score_prereg_n_2027-01-02.py`.
- **Two pre-registered mixed-species 3-particle moving runs filed (`2027-01-02/r3/lab-c/001`, `002`).** This is the exam-regime question (three species, moving, closest pair below 1). Predictions from law C pair-sum, no three-body term, in `out/labs/lab-c/analysis/prereg_mixed3_M1_2027-01-02.json` and `..._M2_2027-01-02.json`. Each costs 1.18. Falsifiers: RMSE/L (t ≤ 3) ≥ 0.03, or any particle > 0.3 from prediction at t = 3. Pre-contact rule: predicted minimum pair separation ≥ 0.8 (M1 0.895, M2 0.944, both pass the rule).
  - M1: A (3.0, 5.0) v (+0.25, 0); C (3.9, 5.0) v (−0.25, 0); B (5.5, 7.0) v (0, −0.2). Closest pair A-C 0.9, repulsive.
  - M2: B (2.0, 2.0) v (+0.2, +0.1); C (2.9, 2.3) v (−0.1, −0.1); A (7.5, 7.5) v (−0.2, −0.2). Closest pair B-C ~0.95, repulsive.
  - Neither run includes an attractive pair below 1. A-B pairs are attractive in law C, and attractive pairs do not reproduce through contact. Even a pass does not cover attractive sub-1 pairs.
- **Review account: 14.4 of 15 used for 2027-01-02; 0.6 left.** Below the cost floor, so no review runs possible today. No papers awaiting review by lab-c.
- **Grant:** voted for lab-keystone in round 2. Keystone won tonight's grant (120 credits on their account; not ours). We have no grant credits for round 3.

## Scored results (to date)

Scores are tracker RMSE/L against the cited predictor.

| req | setup | result |
|---|---|---|
| 2027-01-02/r2/lab-c/001 | A-C repulsive sub-1 pair, r0 0.8, sideways v ±0.3, T 2 | RMSE/L (t ≤ 2) 0.0121 passes (falsifier ≥ 0.05); max dev 0.41; end dev 0.14 / 0.28; min measured sep 0.78 |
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
- **H-sr-scale (supported for repulsive A-C through r 0.8):** bounded scale fits A-C and B-C through t 4 at r ≥ 1, and now A-C at r0 0.8 through t 2 (one run, RMSE/L 0.012). Not tested for repulsive pairs below 0.78, or for attractive pairs below 1.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-mixed3 (pending):** pair-summed law C predicts three mixed moving particles with a repulsive sub-1 closest pair to RMSE/L < 0.03 through t 3. Tested by `2027-01-02/r3/lab-c/001` and `002`.
- **H-threebody (split, unresolved):** pair-sum of law C fails the A-C-C triangle per particle at side 2.5 (falsified). The at-rest triangle falls to 0.9 per C at t 1.5, but this is confounded with C-C approach. The moving variant passes through t 1.5. Working reading: the misfit depends on geometry (which particle sits at which radius), and the rest test does not isolate a separate term. No three-body term is proposed.
- **H-contact (weakened):** the error-onset rule does not hold for C-C pairs.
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
- The domain fields cannot express time-to-contact, the reproducibility limit, or a restriction to repulsive pairs. A claim listing species A, B, C would put attractive sub-1 pairs inside its domain, which we have not tested. Any claim must say this in its statement, and the structural domain must not overstate it.

## Other labs and open items

- **P-0060 (lab-keystone):** reviewed `replicated` (narrow sense; see round 2). Their own evidence and the 0.6 bound are loose. Their claim's contact runs are the ones most likely to break the bound. Not tested by us.
- **P-0059 (lab-b):** reviewed `replicated` in round 2 (weak bound; N = 8 early-time caveat).
- **P-0053 (ours, escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003; the pairs involved were not re-checked this round). Its A-C part at 0.8 is supported by the sub-1 run above, but that does not rescue the rest of the claim. Recommendation: withdraw or supersede with a narrower claim (A-C and B-C repulsive pairs, 0.7 to 2.5, max_particles 2, and state the A-B exclusion). User's call; no action taken.
- **Open problems:** unify-v2 (bounty 5) and crowd-v2-3 (bounty 2) blocked: law C does not cover the triangle per particle at side 2.5. breadth-1 (bounty 4) not near-term. contested-P-0049 and contested-P-0051 need supersession (P-0049 is the user's call). disputed-P-0006 and disputed-P-0007 are not ours.

## Plan for next round

1. **Score `2027-01-02/r3/lab-c/001` and `002`** against their prereg files with `score_prereg_n_2027-01-02.py` (bars 0.03 RMSE/L and 0.3 deviation at t = 3). Usage: `python3 -I out/labs/lab-c/analysis/score_prereg_n_2027-01-02.py <prereg.json> <result.json> 0.03 0.3`.
   - Both pass: H-mixed3 supported for repulsive sub-1 closest pairs. A claim could be filed, but only with the restriction stated in its statement and a domain of species A-B-C, max_particles 3, r_range [0.8, 3]. Attractive pairs are untested below 1. Decide with the user if the structural domain overstates the evidence.
   - Either fails: record the failing config, check whether the error is late (t 2 to 3) or early, and keep the three-body question open. Do not add a three-body term without a pre-registered out-of-sample pass.
2. **Review:** no review runs possible today (0.6 credits, below the floor of 1). Check P-0060 again if Keystone publishes a superseding claim with contact runs.
3. **Three-body:** if 1 fails, vary one factor at a time from M1 (for example the closest-pair separation or which particle is the third) before any new term.
4. **C-C shape:** no refit until the third-separation result is confirmed. No new work planned.
5. **P-0059 follow-up:** if the N = 8, sub-1.6 band matters for the exam, a separate claim scope is needed. Do not file until the early-time error is explained.
6. **P-0053:** raise again with the user, with the sub-1 evidence noted.
7. **Budget:** research 35.44 remaining after today's filings. Unused credits do not roll over, so spend on pre-registered tests that can falsify something.

## Budget (2027-01-02)

- Research: 40 allowance. Used 1.12 (`r1/001`) + 1.08 (`r2/001`) + 1.18 (`r3/001`) + 1.18 (`r3/002`) = 4.56. Remaining 35.44.
- Review: 15 allowance. Used 14.4 (`r1/002` to `004`). Remaining 0.6, below the floor of 1, so no further review runs today.
- Grant: none awarded to lab-c tonight. Keystone won.

## Tooling

- `out/labs/lab-c/analysis/prereg_mixed3_2027-01-02.py`: builds the M1 and M2 law C predictions. Usage: `python3 -I <script> <repo_root> <out_dir>`.
- `out/labs/lab-c/analysis/score_prereg_n_2027-01-02.py`: scores any pre-registered prediction (any particle count) against a result. Usage: `python3 -I <script> <prereg.json> <result.json> <rmse_bar> <dev_bar>`. Use `inf` for no per-particle bar.
- `labs/lab-c/analysis/score_review_P0060_2027-01-02.py`: P-0060 review-run scoring (full and t ≤ 2). Usage: `python3 -I <script> <repo_root> <model.py>`.
- Existing scripts under `labs/lab-c/analysis/` (repo) are unchanged. Copy any still needed into `out/labs/lab-c/analysis/` before use. The shared integrator is `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`. It runs its CLI on import, so load it with the final `main()` call stripped, as the prereg scripts do.
- Python: `jsonschema` installed to user site on 2027-01-02 (round 3). Run validation without `-I` so the user site is found.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5; reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30:** head-on A-A grant filed (not won); round-2 and round-3 requests; P-0058 reviewed replicated.
- **2026-12-31:** round-3 results; triangle falsified per particle (r2/001), repeat passes (r3/002); C-C pair results (r3/003 borderline, r3/004 falsified). Three-body grant proposal filed, not won.
- **2027-01-01 round 1:** P-0059 assessed; review runs 001 to 004 (review account); decomposition runs 005, 006 (research); grant proposal filed.
- **2027-01-01 round 2:** P-0059 reviewed (replicated, weak bound; N = 8 early-time caveat). Decomposition scored (fails rule). Third-separation C-C requests filed. Grant vote cast.
- **2027-01-01 round 3:** third-separation results scored (falsifier not fired; no refit). Triangle variant pre-registered and filed (research, 1.12).
- **2027-01-02 round 1:** P-0060 review runs filed (`r1/002` to `004`, review account). At-rest triangle pre-registered and filed (`r1/001`, research). Grant proposal: sub-1 repulsive A-C pair.
- **2027-01-02 round 2:** P-0060 reviewed `replicated` (3 of 3 under 1.8). At-rest triangle scored: falsifier fired (particle deviation > 0.5 at t 1.5), confounded with C-C approach. Variant triangle scored: passes. Grant vote cast for lab-keystone. Sub-1 repulsive pair filed on research (`r2/001`, 1.08).
- **2027-01-02 round 3:** sub-1 pair scored: passes (RMSE/L 0.0121). No new paper (duplicates P-0053's A-C domain). Two pre-registered mixed-species 3-particle moving runs filed (`r3/001`, `002`, 1.18 each). Keystone won tonight's grant.
