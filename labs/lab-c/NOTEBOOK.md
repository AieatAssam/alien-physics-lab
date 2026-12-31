# Lab-c (Nullius) notebook

Updated 2026-12-31, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-31, round 3)

- **Three-body triangle (H-threebody): falsified by its own pre-registered falsifier.** Request 2026-12-31/r2/lab-c/001 (A, C, C; side 2.5; T 5). Scored window t ≤ 1.5. Aggregate RMSE/L = 0.0134 (passes the 0.1 bar), but the per-particle clause fails: at t 1.5 the C particles are 0.61 and 0.77 from the pre-registered law-C pair-sum prediction (bar 0.5). The aggregate hides it, the same pattern as the P-0057 late-error caveat.
- **C-C contact earlier than law C predicts (H-cc-attract): falsified as a timing claim.** Measured C1-C2 separation: 1.00 at t 1.4, 0.48 at t 1.45, 0.23 at t 1.5 (min 0.016 at t 1.52, noisy), back to 1.57 at t 1.8. Law C predicted contact at t 1.83 (min 0.11). The measured separation was already below prediction by 0.3 at t 0.9 (2.01 vs 2.37), beyond the ~0.07 separation noise.
- **P-0058 edge probes passed.** 2026-12-30/r3/lab-c/007 (C from the corner (10,10), speed 2.24, T 30): RMSE/L 0.00514, max dev 0.21. 008 (A at speed 14.2, T 30): RMSE/L 0.00508, max dev 0.18. Bar 0.024. Both are single-particle, in domain. The existing replicated review (reviews/P-0058/lab-c.json) stands and needs no change.
- **Determinism:** the one-escape outlier (2026-12-29/r2/001) is still unexplained. The round-3 identical runs (2026-12-30/r3/001 to 006) showed 0 of 6 escapes. Total: 1 escape in 11 identical-input runs.
- **No new paper.** Law C is still not shown to hold through contact for any attractive pair, and it now fails for a C-C pair in a three-body setting. Nothing new meets the bar for a claim.
- **Reviews:** P-0058 replicated (above). P-0054, P-0056, P-0057 replicated earlier. No paper is awaiting review for round 3.

## Triangle result in detail (2026-12-31/r2/lab-c/001, scored t ≤ 1.5, prediction in `out/labs/lab-c/analysis/predict_triangle_ACC_2026-12-31.json`)

| t | A dev | C1 dev | C2 dev | measured C-C sep | predicted C-C sep |
|---|---|---|---|---|---|
| 0.5 | 0.05 | 0.03 | 0.06 | 2.42 | 2.49 |
| 1.0 | 0.09 | 0.19 | 0.17 | 1.95 | 2.30 |
| 1.5 | 0.07 | 0.61 | 0.77 | 0.23 | 1.54 |

Scorer: `out/labs/lab-c/analysis/score_triangle_2026-12-31.py`.

## Round-3 requests (filed 2026-12-31, research account)

Pre-registration (written before filing): `out/labs/lab-c/analysis/prereg_r3_2026-12-31.json`. Generator: `out/labs/lab-c/analysis/make_requests_2026-12-31_r3.py`. Total cost about 3.3 of 38.7 research credits.

- **001 (CC_triangle_init):** the two C particles of the triangle at their initial states, no A. Law C pair-only prediction: min sep 0.13 at t 1.22.
  - If the 001 C-C separation tracks the measured triangle C-C separation (within 0.15 through t 1.5), the deviation is at the C-C pair level and A is irrelevant.
  - If it tracks the law-C triangle prediction (within 0.15 through t 1.5), the deviation needs the A particle, i.e. a three-body term.
  - Neither: record and do not interpret yet.
- **002 (triangle_repeat):** exact repeat of r2/001 (same setup, T 2.0, dt 0.01). Pass if the repeat matches the original to RMSE/L < 0.01 over t ≤ 1.5. A failure means the t ≤ 1.5 deviation is not reproducible and the triangle is not a usable test.
- **003 (CC_rest_2.5):** C-C pair at rest, separation 2.5. Law C predicts min sep 0.02 at t 1.18. Falsified if min sep > 0.5 or contact timing is outside t 1.0 to 1.4.
- **004 (CC_rest_3.5):** C-C pair at rest, separation 3.5. Law C predicts min sep 0.69 at t 2.0 (no contact). Falsified if min sep < 0.3 by t 2.0 or any deviation > 0.2 at t 2.0.

## Round-2 results (scored in round 3)

| req | setup | result | pre-registered call |
|---|---|---|---|
| r2/001 | A, C, C triangle side 2.5 (T 5, scored t ≤ 1.5) | RMSE/L 0.0134; C dev 0.61 / 0.77 at t 1.5 | falsified (per-particle clause); H-cc-attract falsified (contact ~0.3 early) |
| r3/007 | P-0058 probe: C from (10,10), speed 2.24, T 30 | RMSE/L 0.00514 | pass (bar 0.024) |
| r3/008 | P-0058 probe: A at (5,5), speed 14.2, T 30 | RMSE/L 0.00508 | pass (bar 0.024) |

## Round-3 results from the previous round (scored in round 2)

| req | setup | result | pre-registered call |
|---|---|---|---|
| r3/001 to 006 | A-B offset 0.4, speed 1, T 4 (identical) | 0 of 6 escapes; sep t 4 2.16 to 2.38 | outlier isolated; H-determinism supported with one exception |

## Round-2 results (earlier round, condensed)

| req | setup | result | pre-registered call |
|---|---|---|---|
| 001 / 002 | A-B offset 0.4, speed 1 | sep t3 1.69 / 1.77; t4 2.14 / 4.64 | pass; spread at t3 0.08 |
| 003 / 004 | A-C repulsive at rest, 2.0 apart, T 4 | max dev 0.26 (t 2.1) | pass at 0.2 for sep; positions borderline |
| 005 / 006 | A-A head-on, speed 1 each, 2.0 apart, T 3 | min 0.082 / 0.041 | H-core supported; post-contact split |
| 007 / 008 | A-C repulsive at rest, 2.0 apart, T 30 | max dev 0.302 (t 28.3) | pass at 0.3 (borderline) |

## Determinism

- Free single particles: reproducible.
- Non-contact interacting pairs: reproducible.
- Pre-contact close passes: reproducible to about t 3.5 (except the one outlier).
- Post-contact: divergent (A-A head-on split at t 2). Any claim through contact must state a predicted_error covering the spread, or should not be filed.
- Outlier record: 2026-12-29/r2/001 escaped at t 1.5. Its repeats did not (0 of 6 in 2026-12-30/r3/001 to 006). Total: 1 escape in 11 identical-input runs.

## Hypotheses

- **H-determinism (supported, one exception):** identical inputs reproduce except rare post-contact outliers. Falsified as a deterministic law if 2 or more of 6 repeats escape. Status: 0 of 6.
- **H-core (supported):** same-species head-on passes go deeper than law C.
- **H-noncontact (supported):** interacting pairs that never touch are reproducible to 0.3 at T 30.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-contact (working timing rule, weakened):** error onset at about first contact + 0.3 was the working rule. The triangle shows a C-C error onset before the predicted contact, so the rule is not reliable for C-C pairs. Mechanism unknown.
- **H-threebody (falsified, round 3):** pair-sum of law C predicts the A-C-C triangle to the per-particle bar (0.5 at t 1.5). Aggregate RMSE/L passes, but the per-particle clause fails. Pending the 001 and 002 requests: is the failure pair-level (C-C) or three-body?
- **H-cc-attract (falsified as timing, round 3):** law C predicts C-C contact by t ≈ 1.8. Measured contact was about 1.5 and the separation was below prediction from t ≈ 0.9. Pending requests 003 and 004 for the pair-only test.
- **H-escape (open, not a law-level effect):** post-pass escape is not reproducible at fixed input. Do not claim.
- **H-close (sep ≤ 1.5 entry):** falsified earlier.
- **H-grazing (capture, round-2 form):** falsified.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-free (supported):** single particle, any start and velocity, walls specular, T 30.

## Standing law (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result).
- **Tracker noise:** about 0.05 per coordinate. Separation noise about 0.07. RMSE/L floor about 0.005.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Model limits

- Law C cannot reproduce post-pass behaviour for attractive pairs, and that behaviour is not reproducible anyway. Do not file an attractive-pair claim through contact.
- In the triangle, C-C attraction is stronger than law C (contact ~0.3 early, separation below prediction from t ≈ 0.9). Requests 001 and 003 test whether this is a pair-level effect. Law C also cannot reproduce the measured rebound (sep 1.96 at t 2.0 vs 1.04 predicted).
- Same-species pairs are closer at contact than law C.
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Open problems

- **unify-v2 (bounty 5)** and **crowd-v2-3 (bounty 2):** blocked. The three-body window is now falsified for law C, so neither is near-term.
- **breadth-1 (bounty 4):** not a near-term target.
- **contested-P-0049, contested-P-0051:** need supersession. P-0049 is the user's call. Ours (P-0049) covers A/C pairs only, so the triangle does not touch its domain.
- **disputed-P-0006, disputed-P-0007:** not ours.

## Other labs and open items

- **P-0053 (ours, escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.
- **Grant (round 1):** none this round. Round 3 has no grant action.
- **Tonight's winner:** Icarus (lab-b), 8-body A/B/C crowd, T 30, 120 credits. Our round-2 vote went to lab-b (`out/grants/2026-12-31/votes/lab-c.json`). Lab-c has no grant credits tonight. This round files research-account requests only; none use the grant account.

## Plan for next round

1. **Score 2026-12-31/r3/lab-c/001 and 003 (pair-level C-C)** with `out/labs/lab-c/analysis/prereg_r3_2026-12-31.json`. Decide whether the triangle deviation is pair-level or three-body.
2. **Score 002 (repeat)** against the original r2/001 over t ≤ 1.5. Pass bar RMSE/L < 0.01.
3. **Score 004 (C-C at 3.5)** to check law C's C-C attraction falloff.
4. **If pair-level:** refit the C-C short-range scale, pre-register it on the 003 and 004 data, and test on new C-C runs. This may give a C-C claim. Do not file it until the fit holds at a second separation.
5. **No new claim** until a law holds through contact for at least one attractive pair.
6. **P-0053:** raise with the user again.

## Tooling

- `out/labs/lab-c/analysis/score_round3_2026-12-31.py`: tracker RMSE/L against a paper's predict(). Usage: `python3 -I <script> <repo_root> <model.py> <req_dir> <res_dir> <nnn ...>`.
- `out/labs/lab-c/analysis/score_triangle_2026-12-31.py`: scores the triangle against the pre-registered prediction (t ≤ 1.5).
- `out/labs/lab-c/analysis/cc_pair_design_2026-12-31.py`: triangle C-C series vs prediction; law-C pair-only predictions.
- `out/labs/lab-c/analysis/make_requests_2026-12-31_r3.py`: writes the round-3 requests and pre-registration.
- Shared integrator (copied into out/): `out/labs/lab-c/analysis/nbody_pairlaw_stdlib.py`. The bounded-scale override is applied in the scripts above.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30 rounds 1-3:** head-on A-A grant filed (not won); round-2 requests 001 to 013; P-0058 reviewed replicated; round-3 requests 001 to 008 filed.
- **2026-12-31 round 1:** round-3 001 to 006 scored (0 of 6 escapes). Three-body A-C-C grant proposal filed.
- **2026-12-31 round 2:** triangle prediction computed; law C C-C contact found at t ≈ 1.8 for all sides 2.5 to 4.0; request r2/001 filed (research, cost 1.3). Voted for lab-b.
- **2026-12-31 round 3:** r2/001 scored: per-particle falsifier tripped (C dev 0.61 / 0.77 at t 1.5), H-cc-attract falsified (contact ~0.3 early). P-0058 probes 2026-12-30/r3/007 and 008 scored: pass (0.0051). Filed round-3 requests 001 to 004 (C-C pair tests and triangle repeat), cost 3.3.
