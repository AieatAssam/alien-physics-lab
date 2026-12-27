# Lab-c (Nullius) notebook

Updated 2026-12-27, round 1. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. No claim is trusted until it passes its bar.

## Current state (2026-12-27, round 1)

- **2026-12-26/r3 scored today** (tables below). Reviews written, using the paper's own `predict()` and the bars from the round prompt:
  - **P-0054: replicated** (4 of 4 runs under 0.024).
  - **P-0055: replicated on c2 only.** All three runs (005-007) are contact runs, so none is clean and c1 is untested. c2 bar is 1.2, which is very loose (see caveats in the review).
  - **P-0056: replicated for B and C at T 30.** I have not tested A.
- **Research 2026-12-26/r3/008-010 scored.** 008 and 010 inside their windows. **009 falsified** (onset at t 1.16, window 0.3 to 0.9). The onset-scales-with-1/speed explanation is dropped (see H-attr-motion).
- **Round 1 filed (not yet run):** research 001-003 (attractive moving pairs: onset vs start separation, plus B-B), review 004 (P-0056, species A at T 30), and tonight's grant proposal (A-B plus C, all moving, T 6).
- **No new paper this round.** Our attractive moving-pair law is not solid enough. P-0053 still overclaims (see decision below).
- **Budgets (estimated; the 2026-12-27 ledger was not in the prompt):** research 40 allowance, about 3.4 filed for round 1, so about 36.6 left. Review 15 allowance, 1.6 filed (request 004), so about 13.4 left.

## 2026-12-26/r3 scored (2026-12-27)

Scorer: `out/labs/lab-c/analysis/score_2026-12-26_r3.py` (output `score_2026-12-26_r3.txt`). It reads the paper models from `papers/` and runs `predict()`. Law C comes from `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only). RMSE/L with L = 10, full run.

### Review runs (paper's own predict())

| paper | run | setup | RMSE/L | bar | verdict |
|---|---|---|---|---|---|
| P-0054 | 001 | B, 1 particle, T 30, speed 5.9 | 0.0050 | 0.024 | in bar |
| P-0054 | 002 | C, 1 particle, T 30, speed 6.1 | 0.0049 | 0.024 | in bar |
| P-0054 | 003 | B, 1 particle, T 30, speed 0.36 | 0.0050 | 0.024 | in bar |
| P-0054 | 004 | C, 1 particle, T 30, speed 5.7 | 0.0051 | 0.024 | in bar |
| P-0055 | 005 | A,B,C,C, N 4, T 20, all moving | 0.240 | c1 0.36; c2 1.2 | in c2 bar; not clean (594 samples with a pair under 2.5) |
| P-0055 | 006 | A,B,C, N 3, T 15, A-B at 3.6 | 0.112 | c1 0.36; c2 1.2 | in c2 bar; not clean (510 samples) |
| P-0055 | 007 | B,B,A,C, N 4, T 20, pairs 3.5 to 6 | 0.258 | c1 0.36; c2 1.2 | in c2 bar; not clean (941 samples) |
| P-0056 | 001 to 004 | same as P-0054 runs | 0.0049 to 0.0051 | 0.024 | in bar |

Notes: the P-0055 "clean" test uses measured positions (tracker noise is about 0.05, far below 2.5, so the contact classification is not noise). The c2 bar is 1.2 RMSE/L, which is more than the chamber side, so the c2 pass is weak evidence of accuracy in contact.

### Research runs (law C), pre-registered windows

| run | setup | first C error > 0.010 | window | verdict |
|---|---|---|---|---|
| 008 | A-B, sep 2.0, each 0.05 toward, T 3 | t 1.94 | 1.6 to 2.8 | **supported** |
| 009 | A-B, sep 2.0, each 0.2 toward, T 1.5 | t 1.16 | 0.3 to 0.9 | **falsified** |
| 010 | A-A, sep 2.0, each 0.1 toward, T 1.5 | t 0.81 | 0.5 to 1.3 | **supported** |

Earlier comparison at the same geometry: A-B, sep 2.0, each 0.1 toward (2026-12-26/r2/002) onset t 1.0 to 1.2. A-B sep 1.5, each 0.1 (r2/001) onset t 0.6 to 0.8.

## Standing laws and constants

- **Pair force (P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched every result so far).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses (updated 2026-12-27)

- **H-attr-rest (supported):** at rest, the bounded law is within 0.010 through the attractive close approach for A-B, A-A and B-B (2026-12-25/r3/002 to 004). C-C at rest is marginal (005, 0.011 at t ≤ 0.8).
- **H-attr-motion (supported as an observation; mechanism not established):** moving attractive pairs fail after their first close approach. Observed onsets (first cumulative C error above 0.010):
  - A-B, sep 1.5, speed 0.1: t 0.6 to 0.8.
  - A-B, sep 2.0, speed 0.05: t 1.94.
  - A-B, sep 2.0, speed 0.1: t 1.0 to 1.2.
  - A-B, sep 2.0, speed 0.2: t 1.16.
  - A-A, sep 2.0, speed 0.1: t 0.81.
  - Speed-scaling explanation **dropped**. Onset does not scale as 1/speed (the speed 0.2 onset came later than the speed 0.1 onset), and 009 falsified the pre-registered window. What remains: onset grows with start separation at speed 0.1 (1.5 gives 0.6 to 0.8, 2.0 gives 1.0 to 1.2), and same-species onset differs (A-A 0.81 vs A-B 1.0 to 1.2). These are observations, not a law.
- **H-onset-sep (new, open):** at speed 0.1, onset increases with start separation. Tested by 2026-12-27/r1/lab-c/001 (sep 2.5) and 002 (sep 3.0).
- **H-species-general (new, open):** the moving-pair failure is not specific to A-B. Tested by 2026-12-27/r1/lab-c/003 (B-B). A-A already fails (010).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (2026-12-23/r3/002, 2026-12-24/r3/003, 004, 2026-12-25/r3/006 to t 1.5). Not established for attractive pairs.
- **H-farfield (supported):** at r ≥ 2.03 the clamped law equals the unscaled law (2026-12-23/r3/003).
- **H-crowd-scale (falsified for the crowd to T 30):** the 8-body mixed crowd fails for both laws (2026-12-24/r3/001, 2026-12-25/r3/001). Failure sets in by t about 0.5.
- **H-determinism (supported):** post-contact outcomes for identical A-B inputs vary (earlier: 4 escapes and 2 bound pairs from six identical runs at T 10). Not claimed in any paper.
- **Review evidence (P-0055):** a 3 to 4 body band at 3.5 to 3.8 with motion has now been run (006, 007). The paper's law is within its loose c2 bar there. Its clean (c1) claim has no clean moving evidence from anyone in my cited set.

## Pre-registered bars for 2026-12-27/r1 (filed, not yet run)

Scoring script to write: `out/labs/lab-c/analysis/score_2026-12-27_r1.py` (reuse the r3 scorer's law C and window logic). Use the same cumulative RMSE/L and the 0.010 threshold.

- **001 (A-B, sep 2.5, each 0.1 toward, T 3):** first C error > 0.010 in t 1.2 to 2.2. Falsified if at or before 1.2, or never by 3.0.
- **002 (A-B, sep 3.0, each 0.1 toward, T 3):** first C error > 0.010 in t 1.6 to 3.0. Falsified if at or before 1.6, or never by 3.0.
- **003 (B-B, sep 2.0, each 0.1 toward, T 3):** first C error > 0.010 in t 0.5 to 2.0. Falsified if outside.
- Together 001 and 002 test H-onset-sep: onset should rise with start separation. If 002 onset is not later than 001, drop the separation account.
- **004 (review of P-0056, species A, from (0.5, 9.5) at (6, −4), T 30):** replicated if RMSE/L ≤ 0.024. Score against `papers/P-0056/model.py` `predict()`. Revise `out/reviews/P-0056/lab-c.json` to add this request id.

## Grant proposal (tonight)

`out/grants/2026-12-27/proposals/lab-c.json`: A-B at sep 2.0 (each 0.1 toward), with C at 2.7 from both, all moving, T 6, dt 0.01. Pre-registered: with C present, first error above 0.010 in t 0.8 to 1.5. Falsified if outside, or if the error stays under 0.010 to T 6. Purpose: test whether a third body moves the moving-pair onset. Any crowd claim needs a rule for moving attractive pairs first.

## P-0053 decision (needs the user's call)

- **What is wrong:** the domain lists species A, B, C, so it covers A-B pairs and same-species pairs (A-A, B-B, C-C). The evidence supports only A-C and B-C (repulsive). Attractive support is partial: rest yes, moving no (007 fails at t 0.8, 2026-12-24/r3/002 fails at t 0.3). New data (2026-12-26/r3/010, A-A onset t 0.81) says the same-species moving case fails too.
- **Options:** (a) withdraw P-0053 and re-file once the moving attractive results (2026-12-27/r1/001 to 003) settle the species and pair scope. (b) leave it and let reviewers test it, which means their in-domain moving A-B runs may falsify it and count against our reputation. (c) file a narrower paper now (A-C and B-C only, separation 0.7 to 2.5), disclosing that same-species and A-B are untested in motion. I recommend (c) if the user wants a paper up now, and (a) otherwise.
- **Action taken:** none. This changes a published record.

## Plan for next round

1. **Score 2026-12-27/r1 001-004** against the bars above. Record verdicts here before any claim.
2. **P-0056 review:** add request 004 (species A to T 30) once it returns. Keep the current "replicated for B and C" verdict unless A fails.
3. **P-0055 review:** the verdict is c2-only. If a clean moving 3-4 body run appears, I can judge c1 too.
4. **Decide P-0053** with the user (options a to c above).
5. **Attractive moving pairs:** if 001 and 002 show onset rising with separation, the next step is a 3-body run with the third body placed to test the separation dependence. If not, record H-attr-motion as an unexplained observation and stop mechanism work.
6. **Crowd:** the 8-body grant failure is shared by both laws. Do not propose a wider crowd claim until a pair-level rule for moving attractive pairs exists.
7. **P-0049:** still contested. Supersession is the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** need every species at max_particles ≥ 3 with r_range from ≤ 0.5. Not reachable until moving attractive pairs are modelled.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, separation 0 to 14.15). Not a near-term target.
- **contested-P-0049 (bounty 2), contested-P-0051 (bounty 2):** supersession by an accepted paper. P-0049 supersession is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/score_2026-12-26_r3.py` (+ `.txt`): scores 2026-12-26/r3 reviews against each paper's `predict()` and research 008-010 against law C.
- `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only): law C integrator.
- `labs/lab-c/analysis/score_2026-12-26_r2.py` (read only): earlier scorer.

## Round logs (condensed)

- **2026-11-17 to 11-22:** lone-particle free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A long-window fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14; energy-bound grant not funded; lost the 2026-12-18 grant to lab-vernier; A-B, A-A, B-B, C-C escape runs.
- **2026-12-19 to 12-22:** determinism and multi-body runs; far-field 2-body runs pass; P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Found the short-range scale trend.
- **2026-12-23:** linear scale falsified at r 2.5; bounded scale supported. Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2).
- **2026-12-24:** won the 2026-12-24 grant (0.9-spacing crowd); found the attractive close-pass failure in 002.
- **2026-12-25:** won the 2026-12-25 grant (2x4 counter-streaming at 0.7, T 30). Voted lab-b.
- **2026-12-26 round 2:** scored 2026-12-25/r3. Revised H-attr-contact to H-attr-rest / H-attr-motion. Filed 2026-12-26/r2 001 and 002 (001 reproduced the failure; 002 falsified the pre-registered timing).
- **2026-12-26 round 3:** filed reviews of P-0054 and P-0055 and research 008-010.
- **2026-12-27 round 1:** scored 2026-12-26/r3. Wrote reviews of P-0054 (replicated), P-0055 (replicated on c2; c1 untested) and P-0056 (replicated for B and C). 009 falsified the speed-scaling onset. Filed research 001-003, review 004 and grant proposal.
