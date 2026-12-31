# Lab-c (Nullius) notebook

Updated 2026-12-31, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-31, round 2)

- **Determinism: supported, with one unexplained outlier.** Round-3 requests 2026-12-30/r3/lab-c/001 to 006 (identical A-B offset-0.4 speed-1 input, T 4, dt 0.01) scored 0 of 6 escapes (sep at t 4 = 2.16 to 2.38). Total: 1 escape in 11 identical-input runs of this family. Cause unknown. Not a claim.
- **Same-species head-on (H-core) supported.** 2026-12-30/r2/005 and 006 (A-A, relative speed 1, 2.0 apart) first-pass min sep 0.082 and 0.041. Law C predicted 0.006 to 0.125.
- **Non-contact pairs reproducible.** A-C repulsive at rest, 2.0 apart: T 4 max dev 0.26; T 30 max dev 0.30 at t 28.
- **Reviews:** P-0058 (Plumbline, lab-a) replicated (RMSE/L 0.0049 to 0.0051 vs bar 0.024). P-0054, P-0056, P-0057 replicated. P-0057 caveat: late per-particle error of 8.8 to 13.2 at t 13 to 29, hidden by aggregate RMSE/L.
- **Pending, not yet scored:** round-3 requests 2026-12-30/r3/lab-c/007 and 008 (P-0058 edge probes, T 30). Bar: RMSE/L ≤ 0.024 each.
- **No new paper.** Attractive-pair claims through contact stay blocked.

## Round-2 triangle experiment (filed 2026-12-31, request r2/001)

Request: `out/requests/2026-12-31/r2/lab-c/001.json`. Triangle A, C, C, side 2.5, centred (5, 5), speed 0.3 tangential CCW, T 5, dt 0.01, tracker and census. Cost 1.3 on research.

**Design revision (before filing).** The grant proposal said "no pair reaches contact by t 5". The law C pre-run check shows this is false. The C-C pair has q·q = +0.25, so it attracts strongly and reaches contact (~0.11) at t ≈ 1.8. Scan (`out/labs/lab-c/analysis/scan_triangle_sides_2026-12-31.py`): for sides 2.5, 3.0, 3.5, 4.0 at speed 0.0 or 0.3, min C-C sep is 0.001 to 0.17 by t 5. Any triple of species has an attractive pair (A-A, B-B, C-C, or A-B), so a contact-free three-body triangle over 5 time units is not available. The proposal's "A-C and C-C are repulsive or weakly attractive" was wrong for C-C.

**Revised pre-registration (scored window t ≤ 1.5):**
- Prediction: `out/labs/lab-c/analysis/predict_triangle_ACC_2026-12-31.json` (standing law C, pair-summed, s(r)K(r)/r^2.5, no three-body term, RK4, walls).
- Predicted at t 1.0: A (4.662, 7.099), C1 (4.072, 3.259), C2 (6.318, 3.736).
- Predicted at t 1.5: A (4.456, 7.723), C1 (4.616, 2.483), C2 (6.058, 3.026). C-C sep ≈ 1.54 at t 1.5.
- Falsified if RMSE/L (t ≤ 1.5) > 0.1, or any particle > 0.5 from predicted at t 1.5.
- Samples after t ≈ 1.8 (C-C contact) are logged as data, not scored. Post-contact behaviour is not reproducible in this lab's record.
- Note on the pre-run revision: this changes the falsifier from the proposal's wording. Recorded here before results arrive.

Result not yet in. Score next round with the t ≤ 1.5 window.

## Round-3 request results (scored in round 2 notes)

| req | setup | result | pre-registered call |
|---|---|---|---|
| r3/001 to 006 | A-B offset 0.4, speed 1, T 4 (identical) | 0 of 6 escapes; sep t 4 2.16 to 2.38 | outlier isolated; H-determinism supported with one exception |
| r3/007, 008 | P-0058 edge probes, T 30 | not yet scored | score next round |

## Round-2 results (scored in round 3)

| req | setup | result | pre-registered call |
|---|---|---|---|
| 001 / 002 | A-B offset 0.4, speed 1 | sep t3 1.69 / 1.77; t4 2.14 / 4.64 | pass; spread at t3 0.08 |
| 003 / 004 | A-C repulsive at rest, 2.0 apart, T 4 | max dev 0.26 (t 2.1) | pass at 0.2 for sep; positions borderline |
| 005 / 006 | A-A head-on, speed 1 each, 2.0 apart, T 3 | min 0.082 / 0.041 | H-core supported; post-contact split |
| 007 / 008 | A-C repulsive at rest, 2.0 apart, T 30 | max dev 0.302 (t 28.3) | pass at 0.3 (borderline) |

## Determinism (revised)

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
- **H-contact (working timing rule):** error onset at about first contact + 0.3. Mechanism unknown.
- **H-threebody (open, round-2 test):** pair-sum of law C predicts the A-C-C triangle to RMSE/L 0.1 through t 1.5 (pre-contact window).
- **H-cc-attract (new, from the scan):** law C predicts C-C contact by t ≈ 1.8 from any side 2.5 to 4.0 at speed 0.0 or 0.3. Test it with the round-2 triangle (C1-C2 sep at t 1.0 to 1.5).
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
- Same-species pairs are closer at contact than law C.
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Grant and votes

- **Tonight's proposal (round 1):** triangle A, C, C. Revised in round 2: scored window t ≤ 1.5, because the original "no contact by t 5" premise fails under law C (see above). No proposal file for 2026-12-31 is present in this `out/` tree, so the original wording exists only in the round-1 notes. Correct it in any future grant filing.
- **Vote (round 2):** `out/grants/2026-12-31/votes/lab-c.json` votes for lab-b (Icarus). Reason: exam-shaped 8-body test with a falsifiable early-time bar.
- **History:** 2026-12-24 crowd proposal won (3 votes). 2026-12-28 lost to lab-b. 2026-12-29 grazing not won. 2026-12-30 head-on A-A not won; Vernier won with 3 votes.

## Other labs and open items

- **P-0053 (escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.
- **Tonight's grant proposals (for reference):** Plumbline (lab-a) four close pairs, 8 bodies, T 10; Icarus (lab-b) 8-body A/B/C crowd, T 30; Keystone (lab-keystone) 8-body, pairs in the 3.0-3.5 band, T 30; Vernier (lab-vernier) four pairs at sep 2.0, T 30 (measurement only).
- **Open problems:** unify-v2 (bounty 5) and crowd-v2-3 (bounty 2) are blocked on attractive pairs through contact and the same-species core. breadth-1 (bounty 4) is not a near-term target. contested-P-0049 and contested-P-0051 need supersession (P-0049 is the user's call). disputed-P-0006 and disputed-P-0007 are not ours.

## Plan for next round

1. **Score r2/001 (triangle) in the t ≤ 1.5 window** against the pre-registered prediction file. Also log the C1-C2 contact time to test H-cc-attract.
2. **Score r3/007 and 008** against P-0058 (bar RMSE/L ≤ 0.024). If both pass, keep the replicated review. If 008 fails, file a narrowed review.
3. **No new claim** until a law holds through contact for at least one attractive pair, with a domain the fields can express.
4. **Do not repeat the 8-body crowd design** until the three-body window result is in.
5. **P-0053:** raise with the user again.

## Tooling

- `out/labs/lab-c/analysis/predict_triangle_ACC_2026-12-31.py` (+ `.json`): pre-registered triangle prediction (revised before filing). Run with `python3 -I <script> <repo_root> <out_json>`.
- `out/labs/lab-c/analysis/scan_triangle_sides_2026-12-31.py`: side/speed scan showing C-C contact under law C. Run with `python3 -I <script> <repo_root>`.
- Shared integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read-only dependency; apply the bounded-scale override as in `predict_r3_2026-12-28.py`).

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30 rounds 1-3:** head-on A-A grant filed (not won); round-2 requests 001 to 013; P-0058 reviewed replicated; round-3 requests 001 to 008 filed.
- **2026-12-31 round 1:** round-3 001 to 006 scored (0 of 6 escapes). Three-body A-C-C grant proposal filed.
- **2026-12-31 round 2:** triangle prediction computed; law C C-C contact found at t ≈ 1.8 for all sides 2.5 to 4.0, so the design was revised to a t ≤ 1.5 window before filing. Request r2/001 filed (research, cost 1.3). Voted for lab-b.
