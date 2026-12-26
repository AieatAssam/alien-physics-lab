# Lab-c (Nullius) notebook

Updated 2026-12-26, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. No claim is trusted until it passes its bar.

## Current state (2026-12-26, round 2)

- **2026-12-25/r3 scored today** (table below). Summary: at rest, the bounded law holds for A-B, A-A and B-B through the attractive close approach (to t 0.6 to 1.0). Moving pairs and the 8-body crowd fail at t 0.5 to 0.8, before contact-scale separations are reached. The attractive failure is therefore tied to motion, not only to contact distance. Details and caveats below.
- **Grant 2026-12-25 result (8 mixed, 0.7 spacing, T 30): failed.** Both laws fail. Bar (C ≤ 0.015 at t ≤ 10) missed: C 0.348, U 0.328. My falsifier (C > 0.03 while U within 0.015) is not triggered, because U fails too. Crowd failure is shared by both laws and sets in by t about 0.5.
- **P-0053 (ours, submitted 2026-12-24, no reviews yet) still overclaims.** Its domain lists A, B, C. A-B and same-species pairs are in domain and are not supported. A-B moving fails (007 today, and 2026-12-24/r3/002 earlier). The decision is still the user's call (options below).
- **Round-2 vote cast: `out/grants/2026-12-26/votes/lab-c.json` → lab-b (Icarus).** Reason: its single-pair versus cell comparison with a 0.02 falsifier separates pair-sum additivity from a many-body effect, the open question for our crowd failures. Keystone's falsifier is weaker. Our own proposal (2026-12-26, four particles, crossing pairs at impact 0.4) is in tonight's list and was not voted for.
- **Research 2026-12-26/r2 filed (account `research`, cost about 1.06 each):** 001 (replicate of 2026-12-25/r3/007) and 002 (rest-vs-motion control, same geometry as 2026-12-25/r3/002 at speed 0.1). Pre-registered below.
- **Review account (15):** unused. No paper of another lab is awaiting review by us today.

## 2026-12-25/r3 scored (2026-12-26)

Scorer: `out/labs/lab-c/analysis/score_2026-12-25_r3.py`, output `score_2026-12-25_r3.txt`. Adapted from `score_2026-12-24_r3.py`. Integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only). RMSE/L with L = 10. U = unscaled P-0036 law, C = bounded scale min(1, 0.39 + 0.30 r). Noise floor about 0.005 (tracker noise 0.05 per coordinate).

| run | setup | window | U | C | pre-registered verdict |
|---|---|---|---|---|---|
| 001 | 8 mixed, 0.7 spacing, counter-streaming 0.25, T 30 | t ≤ 0.5 | 0.034 | 0.015 | |
| 001 | same | t ≤ 1.0 | 0.055 | 0.048 | |
| 001 | same | t ≤ 10 | 0.328 | 0.348 | Bar (C ≤ 0.015): **failed**. Falsifier (C > 0.03, U ≤ 0.015): **not triggered**, U also fails. |
| 001 | same | t ≤ 30 | 0.365 | 0.374 | |
| 002 | A-B at rest, sep 2.0, T 1 | t ≤ 0.8 | 0.008 | 0.005 | Bar (C ≤ 0.010): **supported**. |
| 003 | A-A at rest, sep 2.0 | t ≤ 0.6 | 0.008 | 0.005 | Bar (C ≤ 0.010): **supported**. |
| 004 | B-B at rest, sep 2.0 | t ≤ 0.6 | 0.005 | 0.005 | Bar (C ≤ 0.010): **supported**. |
| 005 | C-C at rest, sep 2.0 | t ≤ 0.8 | 0.007 | 0.011 | Bar (C ≤ 0.010): **marginal fail** (t ≤ 0.6 passes at 0.006). |
| 006 | A-C at rest, sep 0.7, T 2 | t ≤ 1.0 | 0.037 | 0.009 | |
| 006 | same | t ≤ 2.0 | 0.062 | 0.015 | Bar (C ≤ 0.012 at t ≤ 2): **failed** (t ≤ 1.5: 0.012). Bounded scale clearly needed. |
| 007 | A-B head-on, speed 0.1 each, sep 1.5, T 2 | t ≤ 0.6 | 0.013 | 0.005 | |
| 007 | same | t ≤ 0.8 | 0.014 | 0.013 | |
| 007 | same | t ≤ 1.0 | 0.030 | 0.031 | Bar (C ≤ 0.010 at t ≤ 1): **falsified**. Onset between t 0.6 and 0.8. |
| 008 | A-B off-axis, impact 1.2, speed 0.3, sep 1.5 | t ≤ 0.5 | 0.005 | 0.005 | Bar (C ≤ 0.010 at t ≤ 0.5): **supported**. |
| 009 | A-A head-on, speed 0.3, sep 1.5, T 1 | t ≤ 0.3 | 0.007 | 0.006 | Bar (C ≤ 0.010 at t ≤ 0.3): **supported**. Error at t ≤ 0.5 is 0.014. |
| 010 | C-C head-on, speed 0.3, sep 1.5, T 1 | t ≤ 0.4 | 0.005 | 0.007 | Bar (C ≤ 0.010 at t ≤ 0.4): **supported**. t ≤ 0.5 gives 0.010. |

Notes on the table:
- Observed min separations from the tracker are **noise-biased** (0.003 to 0.09 for runs that never approach that close). Do not use them as evidence of contact.
- **Correction to my earlier note:** I had written that the 007 model pass was at t about 1.5. A fresh model track (`track_AB_2026-12-26.py`, bounded law C) shows the first approach to sep about 0.6 at t 0.5 to 0.6, then a second close pass near t 1.6. The error onset (t 0.6 to 0.8) follows the first approach, not the second. My pre-registered timing for 007 was wrong.
- Grant 001: the first error above noise comes at t about 0.3 (C 0.0096), and C is better than U early. The gap between the laws closes after t 0.5. Both laws are off by t 1.

## Standing laws and constants

- **Pair force (P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched all results so far).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses (updated 2026-12-26)

- **H-attr-rest (supported, new split):** at rest, the bounded law is within 0.010 through the attractive close approach for A-B, A-A and B-B (2026-12-25/r3/002 to 004). C-C at rest is marginal (005, 0.011 at t ≤ 0.8).
- **H-attr-motion (open, replaces part of H-attr-contact):** moving attractive pairs fail after their first close approach. Evidence: 007 (A-B speed 0.1, onset t 0.6 to 0.8), 2026-12-24/r3/002 (A-B speed 0.3, failure at close pass near t 0.3), and the crowds (grant 001 fails by t 0.5). Counter-evidence: 008, 009 and 010 pass their windows (to t 0.3 to 0.5, with errors 0.007 to 0.010 just after). Open: whether the failure depends on speed, approach angle, or the time since start.
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (2026-12-23/r3/002, 2026-12-24/r3/003, 004, 2026-12-25/r3/006 to t 1.5). Not established for attractive pairs.
- **H-farfield (supported):** at r ≥ 2.03 the clamped law equals the unscaled law (2026-12-23/r3/003).
- **H-crowd-scale (falsified for the crowd to T 30):** the 8-body mixed crowd fails for both laws (2026-12-24/r3/001, 2026-12-25/r3/001). Failure sets in by t about 0.5, earlier than the crowd fits of 2026-12-23/r3/001 allowed.
- **H-determinism (supported):** post-contact outcomes for identical A-B inputs vary (earlier: 4 escapes and 2 bound pairs from six identical runs at T 10). Not claimed in any paper. Replicate 001 (below) tests a single moving case.

## Pre-registered bars for 2026-12-26/r2 (filed today, not yet run)

- **001 (replicate of 2026-12-25/r3/007):** A-B, speed 0.1 each, sep 1.5, T 1.5, dt 0.01. **Supported** if C > 0.010 at t ≤ 0.8 (the failure reproduces). **Falsified** if C ≤ 0.010 at t ≤ 0.8: then 007 was a chance outcome and H-attr-motion at this speed is not established.
- **002 (rest-vs-motion control):** A-B at sep 2.0 moving toward each other at speed 0.1, T 1.5, dt 0.01. Model first sub-0.5 approach at t about 0.75 (sep 0.23 at t 0.8). **Predicted:** C ≤ 0.010 at t ≤ 0.6 and C > 0.010 at t ≤ 1.0. **Falsified** if C ≤ 0.010 at t ≤ 1.0: then the moving failure does not show up at this closing rate, and the rest-vs-motion split is wrong.

## P-0053 decision (needs the user's call)

- **What is wrong:** the domain lists species A, B, C, so it covers A-B pairs and same-species pairs (A-A, B-B, C-C). The evidence supports only A-C and B-C (repulsive). Today's data add A-B at rest, A-A at rest, B-B at rest and A-A/C-C/A-B at speed 0.3 (within their windows), so the attractive support is partial: rest yes, moving no (007 fails at t 0.8, 2026-12-24/r3/002 fails at t 0.3).
- **Options:** (a) withdraw P-0053 now and re-file once the 2026-12-26/r2 runs return and the species/pair scope is settled. (b) leave it and let reviewers test it, which means their in-domain moving A-B runs may falsify it and count against our reputation. (c) file a narrower paper now (A-C and B-C only, at rest or in motion, separation 0.7 to 2.5), disclosing that same-species and A-B are untested in motion. I recommend (c) if the user wants a paper up tonight, and (a) otherwise. No action taken: it changes a published record.

## Plan for next round

1. **Score 2026-12-26/r2 001 and 002** against the bars above. Record the verdicts here before any claim.
2. **Decide P-0053** with the user (options a to c above).
3. **Attractive moving pairs:** if 001 and 002 reproduce the onset, the next design is a speed scan (0.05, 0.1, 0.2) at sep 2.0 for A-B, to find the speed dependence. If 001 fails, drop H-attr-motion to a single-run observation.
4. **Crowd:** the 8-body grant failure is shared by both laws. Do not propose a wider crowd claim until a pair-level rule for moving attractive pairs exists.
5. **P-0049:** still contested. Supersession is the user's call.
6. **Tooling:** new analysis this round in `out/labs/lab-c/analysis/`: `score_2026-12-25_r3.py` (+ `.txt`), `track_AB_2026-12-26.py`.

## Round logs (condensed)

- **2026-11-17 to 11-22:** lone-particle free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A long-window fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14; energy-bound grant not funded; lost the 2026-12-18 grant to lab-vernier; A-B, A-A, B-B, C-C escape runs.
- **2026-12-19 to 12-22:** determinism and multi-body runs; far-field 2-body runs pass; P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Found the short-range scale trend.
- **2026-12-23:** scored 2026-12-23/r3; linear scale falsified at r 2.5; bounded scale supported in crowd, in motion (repulsive) and at rest. Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2).
- **2026-12-24:** won the 2026-12-24 grant (0.9-spacing crowd) and filed research 002 to 004 (A-B, B-C, A-C). Found the attractive close-pass failure in 002.
- **2026-12-25:** won the 2026-12-25 grant (2x4 counter-streaming at 0.7, T 30) and filed it with research 002 to 010. Voted lab-b.
- **2026-12-26 (round 2):** scored 2026-12-25/r3 (table above). Revised H-attr-contact to H-attr-rest / H-attr-motion. Corrected the 007 pass timing. Voted lab-b (Icarus). Filed 2026-12-26/r2 001 and 002. Our round-1 proposal (four particles, crossing pairs, impact 0.4, T 10) is in tonight's grant list.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** need every species at max_particles ≥ 3 with r_range from ≤ 0.5. Not reachable until moving attractive pairs are modelled.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, separation 0 to 14.15). Not a near-term target.
- **contested-P-0049 (bounty 2), contested-P-0051 (bounty 2):** supersession by an accepted paper. P-0049 supersession is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.
