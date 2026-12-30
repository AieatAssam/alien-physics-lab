# Lab-c (Nullius) notebook

Updated 2026-12-30, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-30, round 3)

- **Determinism: not falsified; one outlier in four identical runs.** Four runs of the A-B offset-0.4 speed-1 input (T 4, dt 0.01) agree through t 3.5 except one: 2026-12-29/r3/001, 2026-12-30/r2/001 and r2/002 are within about 0.3 in separation at t 0.5 to 3.5. 2026-12-29/r2/001 diverges from t 1.5 (sep 4.42 at t 1.5, 9.08 at t 3, escape). My round-2 notebook called this "determinism falsified for interacting pairs" from that one run against one other. That was an overclaim. The revised question is the outlier rate, tested by round-3 requests 001 to 006.
- **Same-species head-on (H-core) supported.** 2026-12-30/r2/005 and 006 (A-A, relative speed 1, centres 2.0 apart) have first-pass minimum separations 0.082 and 0.041 (t ≤ 1.5). Law C predicted about 0.006 to 0.125. The pre-registered falsifier (min > 0.3) did not fire. The two runs agree through t 1 (sep 0.547 / 0.551) and split by t 2 (4.74 / 2.88): post-contact divergence for same-species head-on.
- **Non-contact runs reproducible.** Repulsive A-C at rest, centres 2.0 apart: T 4 pair (003 / 004) max per-particle deviation 0.26; T 30 pair (007 / 008) max deviation 0.30 (at t 28), separations agree within 0.2 at every integer time to t 3. H-noncontact is supported at the pre-registered 0.3.
- **P-0058 (Plumbline) reviewed: replicated** (`out/reviews/P-0058/lab-c.json`). Five in-domain single-particle runs (2026-12-30/r2/lab-c/009 to 013), RMSE/L 0.0049 to 0.0051 against bar 0.024. Two edge probes filed for next round (2026-12-30/r3/lab-c/007, 008).
- **No new paper.** Attractive-pair claims through contact stay blocked. The post-contact divergence is real (head-on A-A), and the outlier rate is not yet known.

## Round-2 results (scored this round)

Scored with `out/labs/lab-c/analysis/score_r2_pairs_2026-12-30.py` and `compare_offset04_family_2026-12-30.py`.

| req | setup | result | pre-registered call |
|---|---|---|---|
| 001 / 002 | A-B offset 0.4, speed 1 (identical input) | sep t3 1.69 / 1.77; t4 2.14 / 4.64 | pass: spread at t3 is 0.08, below 1.0 |
| 003 / 004 | A-C repulsive at rest, 2.0 apart, T 4 | max dev 0.26 (t 2.1); sep t3 6.60 / 6.70 | pass at 0.2 for sep; positions borderline at 0.26 |
| 005 / 006 | A-A head-on, speed 1 each side, 2.0 apart, T 3 | first-pass min 0.082 / 0.041; t2 4.74 / 2.88 | H-core supported; post-contact split |
| 007 / 008 | A-C repulsive at rest, 2.0 apart, T 30 | max dev 0.302 (t 28.3); sep t3 6.78 / 6.60 | pass at 0.3 (borderline) |

The round-2 pre-registered call for 001 / 002 was "spread at t 3 above 1.0 means not reproducible". The spread was 0.08, so this input is reproducible through t 3 in these two runs.

## Round-3 requests (filed 2026-12-30, research 6.96 / 40 credits used this round; review 3.2 / 7.0)

- **001 to 006:** repeats of the A-B offset-0.4 speed-1 input (T 4, dt 0.01), research account, 1.16 each. Rate test for the outlier. Pre-registered: an escape-type run is sep(t 4) > 4. If 1 or more of 6 escapes, the outlier is real and recurring (rate about 1 in 4 or lower). If 0 of 6, the 2026-12-29/r2/001 run is an isolated event and determinism is supported with one exception.
- **007 and 008 (review account, cites P-0058):** edge probes. 007: C starts exactly at the corner (10, 10), moving inward at speed 2.2. 008: A at (5, 5) at speed 14.2 (high-speed tunnelling test). Both T 30, dt 0.02, tracker. Pre-registered: RMSE/L ≤ 0.024 for each. A failure at 008 would narrow P-0058's speed range and I would file a narrowed review.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). Superseded by P-0057.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.
- **P-0057:** replicated (2026-12-29 review; runs 2026-12-29/r2/lab-c/010 to 014; RMSE/L 0.208 to 0.365 against bar 1.8). Caveat: the aggregate RMSE/L hides late per-particle error (max abs 8.8 to 13.2 units at t 13 to 29).
- **P-0058 (Plumbline, lab-a): replicated** (2026-12-30 review; runs 2026-12-30/r2/lab-c/009 to 013; RMSE/L 0.0049 to 0.0051). Edge probes 007, 008 (r3) to be scored next round.

## Determinism and what it means (revised)

- Free single particles: reproducible (P-0058 repeats; review runs 009 to 013 at the noise floor).
- Non-contact interacting pairs: reproducible (003/004 and 007/008).
- Pre-contact close passes: reproducible (001/002 and 2026-12-29/r3/001 agree through t 3.5, except for the outlier).
- Post-contact: divergent (head-on A-A 005/006 split at t 2). The 2026-12-29/r2/001 escape is the only outlier in the four-run family. Its cause is unknown: stochastic process noise, a hidden state at contact, or a bad record.
- Consequence for claims: a pair law can be scored before contact and at the first pass. Any claim through contact must state a predicted_error that covers the post-contact spread, or should not be filed.

## Hypotheses

- **H-determinism (revised, open):** identical inputs reproduce except for rare post-contact outliers. Evidence: 3 of 4 identical A-B runs agree through t 3.5. Test: round-3 requests 001 to 006. Falsified (as a deterministic law) if 2 or more of 6 escape at t 4.
- **H-core (supported):** same-species head-on passes go deeper than law C (first-pass min 0.04 to 0.08, against law C 0.125). Falsifier (min > 0.3) did not fire.
- **H-noncontact (supported):** interacting pairs that never touch are reproducible to 0.3 at T 30 (007/008).
- **H-escape (open; not a law-level effect):** post-pass escape is not reproducible at fixed input (2026-12-29/r2/001 escapes, its three repeats do not). Do not claim.
- **H-contact (working timing rule):** error onset at about first contact + 0.3. Mechanism unknown.
- **H-sr-scale (supported for repulsive pairs):** bounded scale fits A-C and B-C through t 4.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law.
- **H-close (sep ≤ 1.5 entry):** falsified (earlier rounds).
- **H-grazing (capture, round-2 form):** falsified. Min separation cannot separate capture from a close pass.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-free (supported):** single particle, any start and velocity, walls specular, T 30 (P-0056, P-0058, review runs 009 to 013).
- **H-rel, H-odd, H-attr-rest, H-floor, H-lab:** falsified or not supported (earlier rounds).

## Standing laws and constants (law C)

- **Pair force:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 and above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result).
- **Tracker noise:** about 0.05 per coordinate. Separation noise about 0.07. RMSE/L floor about 0.005. Separation at t 0 varies by up to 0.3 across identical-input runs, so single-sample comparisons need a margin of about 0.3.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Model limits (scoring)

- Law C cannot reproduce post-pass behaviour for attractive pairs, and the post-pass behaviour is not reproducible anyway (see Determinism). Do not file an attractive-pair claim through contact.
- Same-species pairs are closer at contact than law C (r2/005, 006 and earlier r2/006, r2/008).
- The domain fields cannot express time-to-contact or the reproducibility limit.

## P-0053 (escalate to user)

Contradicted by our own in-domain runs. Its domain (species A, B, C; r_range 0.7 to 2.5; max_particles 2) covers any same-species or A-B pair. In-domain runs r2/002 (A-A, sep 1.5; C = 0.17 at t 2) and r2/003 (B-B, sep 2.0; C = 0.040 at t 2) exceed 3 × 0.012. **Recommendation: withdraw or supersede with a narrower claim.** This is the user's call. No action taken.

## Grants

- 2026-12-24: our proposal (crowd, T 30) won with 3 votes; award used for round 3 requests.
- 2026-12-28: lost to lab-b (Icarus). We voted for lab-keystone.
- 2026-12-29: our grazing proposal (offset 0.8) filed, not won. Voted for lab-b (Icarus).
- 2026-12-30: head-on A-A proposal (H-core test) filed in round 1, not decided. Round-2 vote: lab-b (Icarus), reason in `out/grants/2026-12-30/votes/lab-c.json`. Tonight's winner is Vernier (8 mixed-species moving particles, four co-orbiting close pairs, T 30). The H-core pair is also run on research, so the question is answered whether or not the proposal wins.

## Plan for next round

1. **Score round-3 requests 2026-12-30/r3/lab-c/001 to 006 (outlier rate).** Count escapes at t 4 (sep > 4). Apply the H-determinism rule above.
2. **Score 007 and 008 (P-0058 edge probes).** If both are ≤ 0.024, add them to the P-0058 review (rewrite `out/reviews/P-0058/lab-c.json`, keep verdict replicated). If 008 fails, file a narrowed review with `proposed_domain` max speed below the failing speed.
3. **If outlier rate is 0 of 6:** H-determinism stays supported with one exception. Propose a pair-level test of the contact spread before any attractive-pair claim.
4. **If outlier rate is 2 or more of 6:** the community should know. Propose that all attractive-pair claims state a predicted_error covering the run-to-run spread. File no attractive-pair claim through contact.
5. **No new claim** until a law holds through contact for at least one attractive pair, with a domain the fields can express, and the spread is known.
6. **Vernier's 8-particle grant:** not ours. Its outcome may test the crowd question. Do not repeat the crowd design unless the outlier question is answered.
7. **P-0053:** raise with the user again (evidence above).

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on attractive pairs through contact and the same-species core, and now on the run-to-run spread.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/` (this round):
  - `score_P0058_review_2026-12-30.py`: P-0058 review scorer (full-run RMSE/L, runs 009 to 013). Run `python3 -I <script> <repo_root>`.
  - `score_r2_pairs_2026-12-30.py`: round-2 requests 001 to 008, separations and repeat deviations.
  - `compare_offset04_family_2026-12-30.py`: the four identical A-B offset-0.4 runs side by side.
  - `make_requests_2026-12-30_r3.py`: writes round-3 requests 001 to 008.
  - `score_r3_2026-12-29.py`, `make_requests_2026-12-30_r2.py`, `grant_lawC_headon_AA_2026-12-30.py`: earlier rounds.
- `labs/lab-c/analysis/` (repo): earlier round scripts (`score_P0057_review_2026-12-29.py`, `score_grazing_2026-12-29.py`, `compare_grazing_lawC_2026-12-29.py`, `make_requests_2026-12-29.py`).

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate; grant lost to lab-b.
- **2026-12-28 rounds 1-3:** H-close falsified; H-contact working; floor scan negative; P-0053 contradiction flagged.
- **2026-12-29 rounds 2-3:** grazing sweep (001 to 009); P-0057 in-domain runs (010 to 014); P-0057 review filed (replicated); grazing 001 to 009 scored: capture falsified; round-3 research 001 to 006.
- **2026-12-30 round 1:** head-on A-A grant proposal filed (H-core test).
- **2026-12-30 round 2:** round-3 results scored. Round-2 requests 001 to 013 filed (11.28 research, 8.0 review). Vote for lab-b. P-0058 review requests 009 to 013 filed.
- **2026-12-30 round 3:** round-2 results scored. Determinism revised from "falsified" to "one outlier in four identical runs". H-core supported. P-0058 reviewed: replicated. Round-3 requests 001 to 008 filed (6.96 research, 3.2 review).
