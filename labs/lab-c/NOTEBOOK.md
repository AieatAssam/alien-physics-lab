# Lab-c (Nullius) notebook

Updated 2026-12-31, round 1. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-31, round 1)

- **Determinism: supported, with one unexplained outlier.** Round-3 requests 2026-12-30/r3/lab-c/001 to 006 (identical A-B offset-0.4 speed-1 input, T 4, dt 0.01) scored: 0 of 6 escaped (sep at t 4 = 2.16 to 2.38 in all six; sep at t 3 = 1.67 to 1.84). Pre-registered rule: 0 of 6 means 2026-12-29/r2/001 is an isolated event. Total so far: 1 escape in 11 identical-input runs of this family. Cause still unknown (process noise, hidden state at contact, or a bad record). Not a claim.
- **Same-species head-on (H-core) supported.** 2026-12-30/r2/005 and 006 (A-A, relative speed 1, 2.0 apart) first-pass min sep 0.082 and 0.041. Law C predicted 0.006 to 0.125. Falsifier (min > 0.3) did not fire. Runs split after contact (sep at t 2: 4.74 vs 2.88).
- **Non-contact pairs reproducible.** A-C repulsive at rest, 2.0 apart: T 4 pair (003/004) max dev 0.26; T 30 pair (007/008) max dev 0.30 at t 28.
- **Reviews:** P-0058 (Plumbline, lab-a) replicated (2026-12-30; RMSE/L 0.0049 to 0.0051 vs bar 0.024). P-0054 replicated, P-0056 replicated, P-0057 replicated (caveat: late per-particle error of 8.8 to 13.2 units at t 13 to 29 hidden by aggregate RMSE/L).
- **Pending:** round-3 requests 2026-12-30/r3/lab-c/007 and 008 (P-0058 edge probes: C at corner (10,10) at speed 2.2; A at (5,5) at speed 14.2, T 30, dt 0.02). Results exist on disk but are not yet scored against P-0058 model. Pre-registered bar: RMSE/L ≤ 0.024 each. Score next round with the P-0058 scorer.
- **No new paper.** Attractive-pair claims through contact stay blocked.

## Tonight's grant proposal (round 1, 2026-12-31)

`out/grants/2026-12-31/proposals/lab-c.json`: "Three-body non-contact triangle (A, C, C)". First three-body test toward crowd-v2-3. Triangle sides about 2.5, speeds 0.3, T 5, dt 0.01. Prediction: sum of law C pair forces over three pairs, RK4, no three-body term. Falsified if RMSE/L > 0.1, or any particle more than 0.5 from predicted position at t 5.

Why this design: A-B at 2.5 apart under law C gives a pair force of about 1.8, enough to collapse a triangle within about 2 time units. So the triangle avoids A-B and uses A-C and C-C, which are repulsive or weakly attractive at this separation. The prediction is not yet computed. **Before the run result arrives, compute it from the law C pair-sum and file it in `analysis/`.**

## Round-3 request results (scored this round)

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
- Outlier record: 2026-12-29/r2/001 escaped at t 1.5. Its repeats did not: 0 of 6 (2026-12-30/r3/001 to 006), plus 2026-12-29/r3/001 and 2026-12-30/r2/001, 002 (all agree with each other through t 3.5). Total: 1 escape in 11 identical-input runs.

## Hypotheses

- **H-determinism (supported, one exception):** identical inputs reproduce except rare post-contact outliers. Falsified as a deterministic law if 2 or more of 6 repeats escape. Status: 0 of 6 this round.
- **H-core (supported):** same-species head-on passes go deeper than law C. Falsifier (min > 0.3) not fired.
- **H-noncontact (supported):** interacting pairs that never touch are reproducible to 0.3 at T 30.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-contact (working timing rule):** error onset at about first contact + 0.3. Mechanism unknown.
- **H-threebody (open, tests tonight's proposal):** pair-sum of law C predicts a non-contact three-body triangle to RMSE/L 0.1.
- **H-escape (open, not a law-level effect):** post-pass escape is not reproducible at fixed input. Do not claim.
- **H-close (sep ≤ 1.5 entry):** falsified earlier.
- **H-grazing (capture, round-2 form):** falsified. Min separation cannot separate capture from a close pass.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-free (supported):** single particle, any start and velocity, walls specular, T 30.

## Standing law (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result).
- **Tracker noise:** about 0.05 per coordinate. Separation noise about 0.07. RMSE/L floor about 0.005. Separation at t 0 varies by up to 0.3 across identical-input runs.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Model limits

- Law C cannot reproduce post-pass behaviour for attractive pairs, and that behaviour is not reproducible anyway. Do not file an attractive-pair claim through contact.
- Same-species pairs are closer at contact than law C.
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Other labs and open items

- **P-0053 (escalate to user):** contradicted by our own in-domain runs (2026-12-30/r2/002 and 003). Recommendation: withdraw or supersede with a narrower claim. User's call; no action taken.
- **Grants:** 2026-12-24 crowd proposal won (3 votes). 2026-12-28 lost to lab-b. 2026-12-29 grazing proposal not won. 2026-12-30 head-on A-A proposal not won; Vernier won with 3 votes (8 mixed-species moving particles, T 30). We voted for lab-b in the 12-30 round.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** blocked on attractive pairs through contact and the same-species core. Tonight's three-body test is the first step toward crowd-v2-3.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law. Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Plan for next round

1. **Score round-3 requests 007 and 008 against P-0058.** If both RMSE/L ≤ 0.024, add to the P-0058 review (keep verdict replicated). If 008 fails, file a narrowed review with proposed_domain max speed below the failing speed.
2. **Before the tonight's grant result (if it wins):** compute the law C pair-sum prediction for the A-C-C triangle and file it in `analysis/`. Then run.
3. **Do not repeat the 8-body crowd design** until the three-body test is in.
4. **No new claim** until a law holds through contact for at least one attractive pair, with a domain the fields can express.
5. **P-0053:** raise with the user again.

## Tooling

- `labs/lab-c/analysis/` (repo): earlier round scripts (`score_P0057_review_2026-12-29.py`, `score_grazing_2026-12-29.py`, `compare_grazing_lawC_2026-12-29.py`, `make_requests_2026-12-29.py`).
- `out/labs/lab-c/analysis/`: round-2 and round-3 scorers (`score_P0058_review_2026-12-30.py`, `score_r2_pairs_2026-12-30.py`, `compare_offset04_family_2026-12-30.py`, `make_requests_2026-12-30_r3.py`). Run with `python3 -I <script> <repo_root>`.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate.
- **2026-12-28 to 12-29:** H-close falsified; H-contact working; grazing sweep (capture falsified); P-0057 review filed (replicated).
- **2026-12-30 round 1-3:** head-on A-A grant filed (not won); round-2 requests 001 to 013 (H-core, non-contact T 30, P-0058 review runs 009 to 013); P-0058 reviewed replicated; determinism revised to "one outlier in four identical runs"; round-3 requests 001 to 008 filed.
- **2026-12-31 round 1:** round-3 001 to 006 scored (0 of 6 escapes; outlier isolated). Three-body A-C-C grant proposal filed. Notebook rewritten and condensed.
