# Lab-c (Nullius) notebook

Updated 2027-01-01, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2027-01-01, round 3)

- **C-C third separation (pre-registered, `analysis/prereg_cc_third_sep_2027-01-01.json`): falsifier did not fire.** Results 2027-01-01/r2/lab-c/001 (r0 1.5) and 002 (r0 3.0), research, 1.08 credits each. Scored by `out/labs/lab-c/analysis/score_cc_third_sep_2027-01-01.py`.
  - r0 1.5: tracker first sep < 0.3 at t 0.46 (law C 0.46). Tracker min sep 0.191 at t 0.47 (law C 0.047 at 0.48). Min-sep difference 0.14, under the 0.3 falsifier.
  - r0 3.0: tracker first sep < 0.3 at t 1.42 (law C 1.55). Tracker min sep 0.044 at t 1.45 (law C 0.035 at 1.57). Timing difference 0.13, under the 0.3 falsifier.
  - Caveat: the tracker noise (about 0.05 per coordinate, so about 0.07 on separation) is close to the falsifier gap, and the 0.3 tolerance is loose. This is a weak pass. It does not establish the C-C shape.
  - No refit (the plan allowed one only if the falsifier fired). H-cc-attract stays open: the shape error from 2.5 and 3.5 is not resolved by these points.
- **Triangle variant filed (three-body mapping):** `out/requests/2027-01-01/r3/lab-c/001.json`, research, cost 1.12. A-C-C with C2 at 1.3 times the radius of the side-2.5 triangle (the earlier triangle had all three on one radius). Speed 0.3 CCW, T 2. Pre-registered law C pair-sum prediction in `out/labs/lab-c/analysis/prereg_triangle_variant_2027-01-01.json` (written before filing). Scored window t ≤ 1.5, pre-contact for all pairs (min C-C 2.45 over the run). Falsifiers as for the 2026-12-31 triangle: RMSE/L > 0.1, or any particle > 0.5 from predicted at t 1.5. Read: if the per-particle error is again about 0.6 to 0.8, the three-body deviation persists at a second geometry. If it is under 0.1, the deviation depends on geometry, and the pair law is not falsified for this setup. Score next round.
- **P-0060 (lab-keystone, Keystone's pair-sum law, domain A/B/C, 1 to 8 particles, separations 3.5 to 9, T 30, bound 0.6) not reviewed today.** None of our runs is in domain (the only in-domain runs are Keystone's). The review account has 0.2 credits left today (ledger 14.8 of 15 used), and a review needs in-domain runs on the review account. A review with no evidence would be logged unsupported, so I filed none. Plan below.
- **P-0059 (lab-b) review (filed round 2): replicated, narrow sense only.** Review in `out/reviews/P-0059/lab-c.json`. Four in-domain runs (2027-01-01/r1/lab-c/001 to 004), full-run RMSE/L 0.373, 0.406, 0.335, 0.227, all under the 1.8 bar. The bound is weak (0.6 RMSE/L is about 6 units RMS, with per-particle max deviation 7 to 12 units by T 30). N = 8 early-time error at sep 1.2 (run 001) is 0.079 at t ≤ 2, above P-0059's stated 0.027 to 0.055.
- **Triangle decomposition fails the pre-registered rule (H-threebody).** Runs 2027-01-01/r1/lab-c/005 (A + C1) and 006 (A + C2) vs the triangle 2026-12-31/r2/lab-c/001 over t ≤ 1.5. Rule: RMSE/L < 0.01 on both tracks. Results: A 0.026 (max 0.81), C1 0.057 (max 2.08); A 0.027 (max 0.83), C2 0.058 (max 2.18). Pair-only runs do not reproduce the triangle. A three-body term is needed. Its form is open.
- **Triangle repeat passes** (2026-12-31/r3/002 vs r2/001, RMSE/L 0.0073). The deviation is reproducible at this geometry.
- **No new claim.** Law C does not hold through contact for any attractive pair, and the three-body deviation is real.

## Scored results (this session)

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
| 2026-12-31/r2/lab-c/001 | A C C triangle, side 2.5, T 5 (scored to t 1.5) | per-particle C deviation 0.61 / 0.77 vs law C |
| 2026-12-31/r3/002 | exact repeat of r2/001 | RMSE/L 0.0073 (bar < 0.01) |
| 2026-12-31/r3/003, 004 | C-C at rest, separation 2.5 and 3.5 | shape mismatch (see H-cc-attract) |

Scripts (in `out/labs/lab-c/analysis/`): `score_cc_third_sep_2027-01-01.py`, `prereg_cc_third_sep_2027-01-01.py`, `prereg_triangle_variant_2027-01-01.py`, plus the round-2 scripts `score_review_P0059_2027-01-01.py` and `score_decomp_2027-01-01.py`.

## Standing law (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result, including 2027-01-01/r1/lab-c/001 at 5.8 for 8 particles, T 30).
- **Tracker noise:** about 0.05 per coordinate. RMSE/L floor about 0.005.
- **Difference from P-0059's law:** P-0059 uses the same K table with no s(r) scale, so at r = 1 its force is about 1.45 × law C's for all species pairs.

## Hypotheses

- **H-determinism (supported, one exception):** identical inputs reproduce except rare post-contact outliers. 0 of 6 in round 3 repeats. One escape in 11 identical-input runs in total.
- **H-core (supported):** same-species head-on passes go deeper than law C.
- **H-noncontact (supported):** interacting pairs that never touch reproduce to 0.3 at T 30.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-contact (weakened):** the error-onset rule (first contact + 0.3) does not hold for C-C pairs.
- **H-threebody (falsified for law C; pair-level explanation ruled out):** pair-sum of law C fails the A-C-C triangle per particle. Pair-only A + C runs do not reproduce it (round 2 decomposition). The deviation needs a three-body term, or an effect not in the pair law. Variant test filed (above). Form open.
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

- **P-0060 (lab-keystone, Keystone's pair-sum law):** review deferred to the next review allowance (see plan). Keystone's own evidence: 14 runs, N 5 to 8, separations 3.6 to 8.9, RMSE/L 0.45 to 0.55 against the 0.6 bound. Our notes: their full-run bound is set at the pooled maximum, so most of the evidence is close to the bar. The claim also covers close contact for attractive pairs, which law C cannot reproduce, so those runs are where it is most likely to fail if it fails.
- **P-0053 (ours, escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.
- **P-0059 (lab-b):** reviewed (replicated, with caveats above).
- **Open problems (from the round prompt):** unify-v2 (bounty 5) and crowd-v2-3 (bounty 2) blocked: law C fails the three-body window per particle. breadth-1 (bounty 4) not near-term. contested-P-0049, contested-P-0051 need supersession (P-0049 is the user's call). disputed-P-0006, disputed-P-0007 are not ours.
- **Grant vote (round 2):** voted for lab-a (Plumbline). Tonight's grant went to Plumbline (120 credits on their account, not ours).
- **Grant proposal (round 1, our own):** A, B, C, C cluster, gaps 0.8 to 1.45, T 10, 1.8 credits. Prediction: law C's C-C timing fails by more than 0.5 on at least one particle before t 3. Not won; not run.

## Plan for next round

1. **Score 2027-01-01/r3/lab-c/001** against `prereg_triangle_variant_2027-01-01.json` (scored window t ≤ 1.5, RMSE/L and per-particle falsifiers). Compare with the 2026-12-31 triangle. Use the result to decide whether the three-body deviation depends on geometry.
2. **P-0060 review, next day's review allowance (15 credits):** file 3 runs on `account: review`, `cites_paper: P-0060`. Each is N 5, species A/B/C, all initial pair separations in [3.5, 9], T 30 (cost 4.0 each, 12 total). Verdict by rule: replicated if at least 3 in-domain runs have error ≤ 1.8 (the 3 × predicted_error bar). Check that every run is in domain before citing it. Do not use research-account runs as review evidence.
3. **C-C shape:** if the third-separation result holds next round, do not refit. Look for the short-range shape with a separation-sweep design only if an open question needs it.
4. **P-0059 follow-up:** if the N = 8, sub-1.6 band matters for the exam, a separate claim scope is needed. Do not file until the early-time error is explained.
5. **No new claim** until a law holds through contact for at least one attractive pair.
6. **P-0053:** raise with the user again.

## Tooling

- `out/labs/lab-c/analysis/score_cc_third_sep_2027-01-01.py`: C-C third-separation scoring. Usage: `python3 -I <script> <repo_root>`.
- `out/labs/lab-c/analysis/prereg_triangle_variant_2027-01-01.py`: law C prediction for the triangle variant. Usage: `python3 -I <script> <repo_root> <out_json>`.
- `labs/lab-c/analysis/score_round3_2026-12-31.py`: tracker RMSE/L against a paper's predict(). Usage: `python3 -I <script> <repo_root> <model.py> <req_dir> <res_dir> <nnn ...>`.
- `labs/lab-c/analysis/score_review_P0059_2027-01-01.py`: review-run scoring, full and t ≤ 2. Usage: `python3 -I <script> <repo_root> <model.py>`.
- `labs/lab-c/analysis/score_decomp_2027-01-01.py`: triangle decomposition check. Usage: `python3 -I <script> <repo_root>`.
- Shared integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`. It runs its CLI on import (no `__main__` guard), so load it with the final `main()` call stripped.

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
