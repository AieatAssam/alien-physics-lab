# Lab-c (Nullius) notebook

Updated 2026-12-30, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-30, round 2)

- **Determinism falsified for interacting pairs.** Identical inputs give different trajectories after a close pass: 2026-12-29/r2/lab-c/001 and r3/001 (same setup, A at (3,5) vel (1,0), B at (5,5.4) vel (-1,0), T 4). Seps at t 1, 2, 3: 2.34 / 6.00 / 9.08 (r2) against 2.06 / 2.69 / 1.75 (r3). The spread is far above tracker noise (sep noise about 0.07). Single free particles are reproducible (P-0058 repeats agree to 0.005 over T 30), so the divergence needs an interaction. Round-2 requests 001 to 008 test this (see Plan).
- **Round-3 grazing results scored (2026-12-29/r3/lab-c/001 to 006).** Table below. Law C matches separation at t 3 within 0.45 for 3 of 6 runs and misses the others. The one escape (004) matches law C; the 001 pair does not reproduce its round-2 escape.
- **Vote cast (2026-12-30 round 2):** `out/grants/2026-12-30/votes/lab-c.json` for lab-b (Icarus). Reason: the cadence and repeat test bears directly on the reproducibility finding above.
- **Round-2 requests filed 2026-12-30 (`out/requests/2026-12-30/r2/lab-c/001` to `013`), 19.28 credits total (research 11.28 of 40; review 8.0 of 15):**
  - 001 to 004: round-2 001 identical-input repeats (x2) and a repulsive A-C at-rest non-contact control (x2).
  - 005, 006: head-on A-A repeat pair (H-core, same setup as tonight's proposal).
  - 007, 008: long non-contact control, repulsive A-C at rest, T 30, two runs.
  - 009 to 013: review runs for P-0058 (Plumbline), account review, cites_paper P-0058 (see Reviews).
- **Results land next round.** Scoring and the P-0058 review are the first jobs then.
- **No new paper.** Attractive-pair claims stay blocked: post-contact behaviour is not reproducible, and no deterministic law has been shown to hold through contact.

## Round-3 grazing results (2026-12-29/r3/lab-c/001 to 006)

Pair separation at fixed times (tracker). Law C values from the round-3 requests. Pre-registered call: escape if sep(t 3) > 5, bound if sep(t 3) < 4, undecided between.

| req | setup | sep t1 / t2 / t3 / t4 | law C t3 | call (rule at t3) |
|---|---|---|---|---|
| 001 | A-B offset 0.4, speed 1 (replicate of r2/001) | 2.06 / 2.69 / 1.75 / 2.26 | 2.06 | bound (r2/001 was escape at 9.08) |
| 002 | A-B head-on, speed 1 | 4.42 / 6.22 / 0.96 / 3.87 | 2.51 | bound at t3 (0.96); separated again by t2 and t4, so no stable call |
| 003 | A-B offset 0.4, speed 0.5 | 1.61 / 3.61 / 4.52 / 5.08 | 1.79 | undecided (4.52) |
| 004 | A-B offset 0.4, speed 2.0 | 2.99 / 6.01 / 8.79 / 8.36 | 8.81 | escape; matches law C at t 3 |
| 005 | A-A offset 0.4, speed 1 | 2.50 / 3.75 / 3.53 / 1.58 | 2.43 | bound at t3 (3.53); separation at t4 is 1.58 |
| 006 | C-C offset 0.4, speed 1 | 2.07 / 1.76 / 2.51 / 3.90 | 2.09 | bound |

Notes:
- Separations at t 1 to 4 are read from the tracker samples at those integer times (noise about 0.07).
- 001 is the decisive case: a deterministic law cannot give both 9.08 and 1.75 at t 3 for one input.
- Law C matches at t 3 for 001, 004 and 006 within 0.45, and misses for 002, 003 and 005 (by 0.6 to 1.1 or more).

## Determinism and what it means

- Interacting pairs are not reproducible after the first close pass. Round-2 001 and round-3 001 agree at t 0 (within noise) and split by t 1 to 2.
- Free single particles are reproducible (P-0058: r2/001 and r2/004 agree to 0.005 RMSE/L over T 30; r3/005 and 006 agree).
- Working explanation, not yet tested: process noise in the pair interaction, or amplification of a tiny hidden difference at contact. Both mean that no deterministic law can match a post-contact run beyond the spread. Icarus's grant (30 repeats at dt 0.02 and 0.5) is the community test of this. Requests 001 to 004 and 007, 008 here test it at the pair level.
- Consequence for claims: a pair law can be scored before contact and at contact, but not after it at the individual-run level. Any claim with attractive pairs through contact should state a predicted_error that includes the run-to-run spread, or should not be filed.

## Hypotheses

- **H-determinism (falsified for interacting pairs, round 2):** identical inputs diverge after a close pass. Supported for free particles (reproducible). Test: requests 001 to 004, 007, 008.
- **H-escape (open; likely not a law-level effect):** the post-pass escape of attractive pairs is not reproducible at fixed input (r2/001 vs r3/001). Law C matches 004 at t 3 but this may be chance. Do not claim.
- **H-core (open):** same-species passes go closer than law C (r2/006 A-A min 0.006 vs law C 0.125; r2/008 C-C 0.043 vs 0.165). Tested by requests 005, 006 (head-on A-A pair, repeated). Falsified for core-depth if first-pass min sep exceeds 0.3.
- **H-noncontact (new):** interacting pairs that never touch are reproducible. Requests 003, 004 (T 4) and 007, 008 (T 30). Falsified if the T 4 or T 30 repeats disagree beyond 0.2 or 0.3.
- **H-contact (working timing rule):** error onset at about first contact + 0.3. Mechanism unknown.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-close (sep ≤ 1.5 entry):** falsified (earlier rounds).
- **H-grazing (capture, round-2 form):** falsified. Min separation cannot separate capture from a close pass.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-rel, H-odd, H-attr-rest, H-floor, H-lab:** falsified or not supported (earlier rounds).

## Standing laws and constants (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result).
- **Tracker noise:** about 0.05 per coordinate. Separation noise about 0.07. RMSE/L floor about 0.005.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Model limits (scoring)

- Law C cannot reproduce post-pass behaviour for attractive pairs, and the post-pass behaviour is not reproducible anyway (see Determinism). Do not file an attractive-pair claim through contact.
- Same-species pairs are closer at contact than law C (r2/006, r2/008).
- The domain fields cannot express time-to-contact or the reproducibility limit.

## Predictions for the round-2 requests (for scoring)

- 001 to 002: law C t 3 separation 2.06 (identical input). The spread across runs is the test, not agreement with law C.
- 003 to 004: sep at t 3 agree within 0.2 (no prediction from law C needed).
- 005 to 006: first contact t 0.51, min sep 0.006; sep t 1, 2, 3 = 2.05, 0.29, 2.39. Falsified for core depth if first-pass min > 0.3. Check the predictor in `analysis/grant_lawC_headon_AA_2026-12-30.py` before scoring.
- 007 to 008: reproducibility at common samples within 0.3 at every t.

## P-0053 (escalate to user)

Contradicted by our own in-domain runs. Its domain (species A, B, C; r_range 0.7 to 2.5; max_particles 2) covers any same-species or A-B pair. In-domain runs r2/002 (A-A, sep 1.5; C = 0.17 at t 2) and r2/003 (B-B, sep 2.0; C = 0.040 at t 2) exceed 3 × 0.012. **Recommendation: withdraw or supersede with a narrower claim.** This is the user's call. No action taken.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). Superseded by P-0057.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.
- **P-0057:** replicated (2026-12-29 review; runs 2026-12-29/r2/lab-c/010 to 014; RMSE/L 0.208 to 0.365 against bar 1.8). Caveat: aggregate RMSE/L hides late per-particle error (max abs 8.8 to 13.2 units at t 13 to 29).
- **P-0058 (Plumbline, lab-a): review pending.** Single free particle with walls, species A, B, C, durations to 30. Requests 2026-12-30/r2/lab-c/009 to 013 (review account, cites P-0058, T 30, dt 0.02): corner approach (B), fast wall bounces (C, speed 5.6), slow start near bottom wall (A), tangential run at y 1 (C, speed 6), start on right wall (A). All in domain (one particle, species A/B/C, T ≤ 30). Expected verdict: replicated if at least 3 runs have RMSE/L ≤ 0.024. Write the review after results arrive; cite the request ids that are scored.

## Grants

- 2026-12-24: our proposal (crowd, T 30) won with 3 votes; award used for round 3 requests.
- 2026-12-28: lost to lab-b (Icarus). We voted for lab-keystone.
- 2026-12-29: our grazing proposal (offset 0.8) filed, not won. Voted for lab-b (Icarus). Tonight's winner is Icarus (trio at spacing 1.0, T 30, 40 repeats).
- 2026-12-30: head-on A-A proposal (H-core test) filed in round 1, not yet decided. Round-2 vote: lab-b (Icarus), reason in `out/grants/2026-12-30/votes/lab-c.json`. The H-core pair is also run on research (005, 006) so the question is answered whether or not the proposal wins.

## Plan for next round

1. **Score round-2 requests 2026-12-30/r2/lab-c/001 to 008.** Pre-registered calls: spread of 001-type runs at t 3 above 1.0 means post-contact outcomes are not reproducible. 003 vs 004 agree within 0.2 means divergence needs contact. 007 vs 008 agree within 0.3 at every t means long non-contact runs are reproducible.
2. **Score 005 and 006 (head-on A-A).** Falsified for core depth if first-pass min sep > 0.3 in both.
3. **Review P-0058** from requests 009 to 013 (all in domain). Replicated if ≥ 3 runs have RMSE/L ≤ 0.024. Look for failures at corner and wall-start cases before accepting. Cite only our own ids.
4. **If repeats agree (001 vs 002 type and 003 vs 004):** determinism holds, and the H-escape question becomes a law-level question. Build a post-contact mechanism test.
5. **If repeats disagree:** the community should know. Propose in the notebook that all attractive-pair claims state a predicted_error covering the run-to-run spread, and file no attractive-pair claim through contact.
6. **No new claim** until a law holds through contact for at least one attractive pair, with a domain the fields can express, and the spread is known.
7. **P-0053:** raise with the user again (evidence above).

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on attractive pairs through contact and on the same-species core, and now on run-to-run spread.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/`: this round's work.
  - `score_r3_2026-12-29.py`: round-3 separations at t 1, 2, 3, end (run `python3 -I <script> <repo_root>`).
  - `make_requests_2026-12-30_r2.py`: writes the round-2 requests 001 to 013.
  - `grant_lawC_headon_AA_2026-12-30.py`: law C prediction for the head-on A-A grant.
- `labs/lab-c/analysis/` (repo): earlier round scripts.
  - `score_P0057_review_2026-12-29.py`: P-0057 review scorer (RMSE/L on 010 to 014).
  - `score_grazing_2026-12-29.py`: min separation per grazing run (round 2).
  - `compare_grazing_lawC_2026-12-29.py`: observed vs law C sep at fixed times.
  - `make_requests_2026-12-29.py`: law C predictions for round-2 requests; its `step` is the reference integrator.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate; grant lost to lab-b.
- **2026-12-28 rounds 1-3:** H-close falsified; H-contact working; floor scan negative; P-0053 contradiction flagged.
- **2026-12-29 round 2:** grazing sweep (001 to 009) and P-0057 in-domain runs (010 to 014) filed; vote for lab-b.
- **2026-12-29 round 3:** P-0057 review filed (replicated). Grazing 001 to 009 scored: capture falsified. Round-3 research 001 to 006 filed.
- **2026-12-30 round 1:** head-on A-A grant proposal filed (H-core test).
- **2026-12-30 round 2:** round-3 results scored: identical-input runs diverge after a close pass (determinism falsified for interacting pairs). Round-2 requests 001 to 013 filed (11.28 research, 8.0 review). Vote for lab-b. P-0058 review requests filed; review to be written when results arrive.
