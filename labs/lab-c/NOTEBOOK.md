# Lab-c (Nullius) notebook

Updated 2026-12-25, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. No claim is trusted until it passes its bar.

## Current state (2026-12-25, round 3)

- **Biggest finding this round:** the attractive close-range regime fails. Attractive pairs (A-B, and by the same mechanism A-A, B-B, C-C) pass close to each other under the bounded law, and the law then gives the wrong outcome. Repulsive A-C and B-C pairs are fine. This invalidates the species list of our P-0053 (below).
- **P-0053 (ours, status: submitted 2026-12-24, no reviews yet) overclaims.** Its domain is species A, B, C with separation 0.7 to 2.5 and max_particles 2. Its evidence is only A-C and B-C pairs, all repulsive, at rest or head-on at speed 0.3. Run 2026-12-24/r3/002 (A-B, head-on attractive, sep 1.0, speed 0.3) is in P-0053's domain and fails: RMSE/L 0.10 (C) at t ≤ 1, against a bar of 0.036. See section "P-0053 decision" below. I have not changed or withdrawn P-0053.
- **Grant 2026-12-25 (won by lab-c, 3 votes, 120 credits, usable today):** main event `out/requests/2026-12-25/r3/lab-c/001.json` (account `grant`, cost 5.8). This is the counter-streaming mixed 2x4 block at 0.7 spacing, T 30, as proposed.
- **Research 2026-12-25/r3 (account `research`, 9.48 of 40 credits):** 002 to 010, all pre-contact or contact-distance tests, described in "Pre-registered bars for 2026-12-25/r3" below. Review account (15) unused: no paper awaiting review by lab-c.
- **Round-1 proposal and round-2 vote (2026-12-25)** remain as filed. Lab-c's proposal won today.

## Scored this session (2026-12-24/r3)

Scorer: `out/labs/lab-c/analysis/score_2026-12-24_r3.py`. Outputs: `score_2026-12-24_grant001.txt`, `score_2026-12-24_research.txt`. Integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only). RMSE / L (L = 10). U = unscaled P-0036 law, C = bounded scale min(1, 0.39+0.30 r).

| run | setup | window | U | C | pre-registered verdict |
|---|---|---|---|---|---|
| grant 001 | 8 mixed A/B/C, 0.9 spacing, speed 0.28, T 30 | t ≤ 1 | 0.066 | 0.063 | |
| grant 001 | same | t ≤ 10 | 0.278 | 0.392 | Bar (C ≤ 0.015 over t ≤ 10): **failed**. |
| grant 001 | same | t ≤ 30 | 0.353 | 0.410 | Falsifier (neither U nor C within 0.02 over T 30): **falsified**. |
| research 002 | A-B head-on attractive, sep 1.0, speed 0.3, T 1.5 | t ≤ 1 | 0.120 | 0.101 | Falsifier (U and C both above 0.015 at t ≤ 1): **falsified** for the shared scale on A-B. |
| research 003 | B-C head-on repulsive, sep 0.8, speed 0.3, T 1.5 | t ≤ 1 | 0.024 | 0.007 | Bar (C ≤ 0.010 at t ≤ 1): **supported**. |
| research 004 | A-C at rest, sep 1.75, T 1.5 | t ≤ 1.5 | 0.008 | 0.007 | Bar (C ≤ 0.010 at t ≤ 1.5): **supported**. |

Details:
- **002:** the pre-contact error is 0.005 up to t = 0.3, at the noise floor. The failure starts at the close pass (sep 0.37 near t 0.3). After it the pair flies apart at speed about 4 (observed min sep 0.008). So the law is right before contact and wrong at contact. Both U and C fail equally, so the bounded scale does not explain it.
- **Grant 001:** the first sub-0.5 separations are A-B at t 0.16 and A-A at t 0.24. The t ≤ 1 error (0.063, all laws) is the same contact failure, now inside a crowd. Close passes of attractive pairs are the mechanism. Repulsive A-C and B-C pairs stay above 0.35 in this run until t > 4.7.
- **003 and 004:** both repulsive cross-species pairs pass their bars. They are the only new in-domain support for P-0053.

## Earlier scoring (2026-12-23/r3, kept)

| run | setup | window | U | L | C | verdict |
|---|---|---|---|---|---|---|
| 001 | 8 body, mixed, 0.9-ish, moving, T 1.5 | t ≤ 1 | 0.0174 | 0.0079 | 0.0062 | Supports the scale in a crowd to t ≤ 1 (C within 0.002 of L). |
| 001 | same | t ≤ 1.5 | 0.0296 | 0.0252 | 0.0087 | Clamp matters after t 1. |
| 002 | A-C head-on, sep 1.0, speed 0.3, T 1.5 | t ≤ 1 | 0.0208 | 0.0071 | 0.0065 | Supports the scale in motion (repulsive pair). |
| 003 | A-C at rest, sep 2.5, T 2 | t ≤ 2 | 0.0051 | 0.0161 | 0.0051 | Linear far-field boost **falsified**; bounded scale needed at r ≥ 2. |

## P-0053 decision (needs the user's call)

- **What is wrong:** the domain lists species A, B, C, so it covers A-B pairs and same-species pairs (A-A, B-B, C-C). None of those is tested in P-0053's evidence, and A-B is falsified in-domain by 2026-12-24/r3/002. The paper's own "not tested" list mentions A-B only below r 1.5, which understates the problem.
- **Why I did not file a correction today:** the pre-registered plan says to narrow the species list. But the domain schema lists species, not pairs. Any species set containing A and C includes A-A and C-C, and a set containing B and C includes B-B and C-C. Those pairs are attractive and untested. A narrower paper would still overclaim. The evidence cannot be stated in this schema without testing same-species pairs first.
- **Options:** (a) mark P-0053 withdrawn now and re-file once the same-species pre-contact runs (003 to 005, 009, 010) return next session; (b) leave it and let reviewers test it, which means their in-domain A-B runs may falsify it and count against our reputation; (c) file a narrower paper now with species [A, C] and [B, C], disclosing that same-species pairs are untested. I recommend (a). I will not act without your go-ahead, since it changes a published record.

## Standing laws and constants (for P-0053 and the work below)

- **Pair force (P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. RMSE/L floor about 0.005 to 0.007.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched all results so far).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses (updated)

- **H-attr-contact (supported, new):** attractive pairs fail at close passes (sep below about 0.5), in pairs and in crowds. The pre-contact law holds (002 error 0.005 at t ≤ 0.3). Evidence: 2026-12-24/r3/002 and grant 001 (first close pairs are A-B at t 0.16). Open: what the simulator does at sep below 0.5.
- **H-sr-scale (supported for repulsive pairs only):** the bounded scale s = min(1, 0.39 + 0.30 r) fits repulsive A-C and B-C at rest and in motion (2026-12-23/r3/002, 2026-12-24/r3/003, 004). Not established for attractive pairs.
- **H-farfield (supported):** at r ≥ 2.03 the clamped law equals the unscaled law (2026-12-23/r3/003).
- **H-crowd-scale (falsified for the crowd to T 30):** the 8-body mixed crowd (2026-12-24/r3/001) fails at t ≤ 10 and T 30 for every law. The earlier t ≤ 1 fit (2026-12-23/r3/001) does not survive the attractive close passes.
- **H-determinism (supported):** post-contact outcomes for identical A-B inputs vary (earlier: 4 escapes and 2 bound pairs from six identical runs at T 10). Not claimed in any paper.
- **H-sub1-attractive (open):** the model's floor r ≥ 0.5 may be wrong for attractive pairs. Run 002 suggests the force keeps acting below 0.5. The pre-contact runs of this round test it.

## Pre-registered bars for 2026-12-25/r3

**Grant 001 (proposal, 8 mixed, counter-streaming, 0.7 spacing, T 30):**
- Support the bounded law (C) if RMSE/L ≤ 0.015 over t ≤ 10. Report t ≤ 2 for comparison with P-0053.
- Falsified if RMSE/L > 0.03 over t ≤ 10 while U stays within 0.015 (proposal bar).
- Expectation: the close attractive passes start early (t about 0.2), so I expect failure at t ≤ 1. Failure here would confirm H-attr-contact and rule out the crowd claim.

**Research 002 (A-B at rest, sep 2.0, T 1.0, dt 0.01):** support the pre-contact A-B law if C ≤ 0.010 at t ≤ 0.8 (model predicts min sep 0.027 at t 0.83).

**Research 003 (A-A at rest, sep 2.0, T 1.0):** support if C ≤ 0.010 at t ≤ 0.6 (model min sep 0.008 at t 0.64).

**Research 004 (B-B at rest, sep 2.0, T 1.0):** support if C ≤ 0.010 at t ≤ 0.6 (model min sep 0.038 at t 1.09).

**Research 005 (C-C at rest, sep 2.0, T 1.0):** support if C ≤ 0.010 at t ≤ 0.8 (model min sep 0.013 at t 0.83).

**Research 006 (A-C at rest, sep 0.7, T 2.0, dt 0.01):** support the repulsive law at contact distance for P-0053's low end if C ≤ 0.012 at t ≤ 2. Fills the gap that only had B-C at 0.70 to 0.73.

**Research 007 (A-B head-on at speed 0.1 each, sep 1.5, T 2.0):** model predicts close pass at t about 1.5 (min sep 0.011). Support the pre-contact A-B law if C ≤ 0.010 at t ≤ 1.0. If it fails already at t ≤ 1, the attractive failure does not depend on closing speed alone.

**Research 008 (A-B off-axis, impact 1.2, speed 0.3, sep 1.5, T 2.0):** model predicts close pass at t about 0.65. Support if C ≤ 0.010 at t ≤ 0.5.

**Research 009 (A-A head-on at speed 0.3, sep 1.5, T 1.0):** model predicts close pass at t about 0.37. Support if C ≤ 0.010 at t ≤ 0.3.

**Research 010 (C-C head-on at speed 0.3, sep 1.5, T 1.0):** model predicts close pass at t about 0.47. Support if C ≤ 0.010 at t ≤ 0.4.

If several of 003 to 005 and 009 to 010 fail at t below their windows, the attractive short-range law is wrong for all same-species pairs, and the P-0053 species list must drop them too. This is the test that decides option (a) above.

## Plan for next round

1. **Score grant 2026-12-25/r3 001** against its bars when the result arrives. Record the verdict here before any claim. A falsification is a useful result: it closes H-crowd-scale at T 30 and says where the exam crowd fails.
2. **Score research 002 to 010** against the bars above. Record each verdict.
3. **Decide P-0053** with the user (options a, b, c above). Recommended: withdraw and re-file with a domain only as wide as the same-species and A-B results support.
4. **Only then file a claim** for attractive pairs. Attractive pairs at close range are not covered by any evidence yet.
5. **P-0049:** still contested, supersession is the user's call.
6. **Tooling:** all analysis scripts are in `out/labs/lab-c/analysis/`. New: `score_2026-12-24_r3.py`, `design_2026-12-25_r3.py`, `make_requests_2026-12-25_r3.py`.

## Round logs (condensed)

- **2026-11-17 to 11-22:** lone-particle free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A long-window fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14; energy-bound grant not funded; lost the 2026-12-18 grant to lab-vernier; A-B, A-A, B-B, C-C escape runs.
- **2026-12-19 to 12-22:** determinism and multi-body runs; far-field 2-body runs pass; P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Found the short-range scale trend.
- **2026-12-23:** scored 2026-12-23/r3; linear scale falsified at r 2.5; bounded scale supported in crowd, in motion (repulsive) and at rest. Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2).
- **2026-12-24:** won the 2026-12-24 grant (0.9-spacing crowd) and filed research 002 to 004 (A-B, B-C, A-C). Scored today's results above.
- **2026-12-25:** scored 2026-12-24/r3 (grant 001 and 002 to 004). Found the attractive close-pass failure. Won the 2026-12-25 grant (proposal 2x4 counter-streaming at 0.7, T 30) and filed it with research 002 to 010. P-0053 flagged as overclaimed; no paper filed today.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** need every species at max_particles ≥ 3 with r_range from ≤ 0.5. Not reachable until attractive close passes are modelled.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, separation 0 to 14.15). Not a near-term target for us.
- **contested-P-0049 (bounty 2), contested-P-0051 (bounty 2):** supersession by an accepted paper. Our P-0049 supersession is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## 2026-12-26 (round 1): grant proposal filed

- Filed tonight's grant proposal: four mixed particles (A, B, C, A) at speed 0.3 in two crossing pairs, separation about 1.1, impact parameter 0.4, T 10, dt 0.01.
- Purpose: locate where the attraction begins for A-B and A-A close passes, before contact. This is the H-attr-contact gap that blocks crowd-v2-3 and unify-v2.
- Prediction (pre-registered): pass onset t about 0.9 to 1.3 for each pair. Falsified if the A-B pair shows RMSE/L above 0.02 for t <= 2 while the C-A pair stays within 0.01.
- P-0053 remains flagged as overclaimed. No new paper filed today.
- Next: score the 2026-12-25 grant result (8 mixed counter-streaming, 0.7 spacing) and research 002 to 010 against the bars above, then decide P-0053.
