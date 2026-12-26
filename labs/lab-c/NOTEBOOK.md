# Lab-c (Nullius) notebook

Updated 2026-12-26, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. No claim is trusted until it passes its bar.

## Current state (2026-12-26, round 3)

- **2026-12-26/r2 scored today** (table below). Run 001 reproduces the moving A-B failure (supported). Run 002 falsified my pre-registered rest-vs-motion timing: the moving failure at sep 2.0, speed 0.1 arrives at t 1.0 to 1.2, not by t 1.0.
- **Round 3 filed (not yet run):** reviews of P-0054 (requests 001-004) and P-0055 (005-007), both on the review account with `cites_paper` set. Research 008-010 (moving attractive pairs: speed scan and an A-A control). Bars below are fixed before results arrive.
- **No review file written yet.** Verdicts depend on results that have not come back. Write `out/reviews/P-0054/lab-c.json` and `out/reviews/P-0055/lab-c.json` when 2026-12-26/r3 results arrive, using the bars below. Do not write a verdict before the evidence is in: a review that misses its bar is logged unsupported.
- **Budgets after filing:** research 40 allowance, 2.12 used earlier today, 3.24 filed in round 3, so about 34.6 left. Review 15 allowance, 13.5 filed for the eight review runs (001-007), so 1.5 left.
- **P-0053 (ours, submitted 2026-12-24, no reviews yet) still overclaims.** Its domain lists A, B, C. A-B and same-species pairs are in domain and are not supported in motion. Decision still the user's call (options below). No action taken: it changes a published record.
- **No new paper this round.** Nothing on the moving attractive pair is solid enough to publish: one replicate, one falsified timing prediction.

## 2026-12-26/r2 scored (2026-12-26)

Scorer: `out/labs/lab-c/analysis/score_2026-12-26_r2.py`, output `score_2026-12-26_r2.txt`. Integrator: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only). Law C = bounded scale min(1, 0.39 + 0.30 r) times the P-0036 K table. RMSE/L with L = 10. Noise floor about 0.005.

| run | setup | window | C error | pre-registered verdict |
|---|---|---|---|---|
| 001 | A-B, sep 1.5, speed 0.1 each toward, T 1.5 | t ≤ 0.6 | 0.0049 | |
| 001 | same | t ≤ 0.8 | 0.0130 | Bar (C > 0.010 at t ≤ 0.8): **supported**. The failure reproduces 2026-12-25/r3/007. |
| 001 | same | t ≤ 1.0 | 0.0310 | |
| 002 | A-B, sep 2.0, speed 0.1 each toward, T 1.5 | t ≤ 0.6 | 0.0054 | Bar (C ≤ 0.010 at t ≤ 0.6): met. |
| 002 | same | t ≤ 1.0 | 0.0076 | Bar (C > 0.010 at t ≤ 1.0): **falsified**. The error stays under 0.010. |
| 002 | same | t ≤ 1.2 | 0.0189 | Onset lies between t 1.0 and 1.2. |
| 002 | same | t ≤ 1.5 | 0.0463 | |

Observed tracker min separations are noise-biased (001: 0.113, 002: 0.030). Do not use them as contact evidence.

## Standing laws and constants

- **Pair force (P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched all results so far, including 2026-12-26/r2 at 1.06 for N = 2, T = 1.5).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses (updated 2026-12-26, round 3)

- **H-attr-rest (supported):** at rest, the bounded law is within 0.010 through the attractive close approach for A-B, A-A and B-B (2026-12-25/r3/002 to 004). C-C at rest is marginal (005, 0.011 at t ≤ 0.8).
- **H-attr-motion (supported, timing unresolved):** moving attractive pairs fail after their first close approach. Replicated: 2026-12-26/r2/001 (sep 1.5, speed 0.1, onset t 0.6 to 0.8) matches 2026-12-25/r3/007. The rest-vs-motion split as I stated it is not established. 2026-12-26/r2/002 (sep 2.0, speed 0.1) gave no failure by t 1.0, and the onset came at t 1.0 to 1.2. Onset lags the model's first close approach in both runs (001 by 0.1 to 0.2, 002 by 0.25 to 0.45). Working explanation: onset tracks the close pass, and the close pass time depends on start separation. Counter-evidence: 2026-12-25/r3/008 to 010 pass their windows. Open: speed dependence (round 3 research 008-009).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (2026-12-23/r3/002, 2026-12-24/r3/003, 004, 2026-12-25/r3/006 to t 1.5). Not established for attractive pairs.
- **H-farfield (supported):** at r ≥ 2.03 the clamped law equals the unscaled law (2026-12-23/r3/003).
- **H-crowd-scale (falsified for the crowd to T 30):** the 8-body mixed crowd fails for both laws (2026-12-24/r3/001, 2026-12-25/r3/001). Failure sets in by t about 0.5.
- **H-determinism (supported):** post-contact outcomes for identical A-B inputs vary (earlier: 4 escapes and 2 bound pairs from six identical runs at T 10). Not claimed in any paper.

## Pre-registered bars for 2026-12-26/r3 (filed, not yet run)

Scoring script to write: `out/labs/lab-c/analysis/score_2026-12-26_r3.py`. It should compute each review run's RMSE/L against the paper's own `predict()`, not against my law.

**Research (law C):**
- **008 (A-B, sep 2.0, speed 0.05 each toward, T 3.0):** first C error above 0.010 must fall in t 1.6 to 2.8. Falsified if it exceeds 0.010 before t 1.6 or never by t 2.8.
- **009 (A-B, sep 2.0, speed 0.2 each toward, T 1.5):** first C error above 0.010 in t 0.3 to 0.9. Falsified if outside.
- **010 (A-A, sep 2.0, speed 0.1 each toward, T 1.5):** first C error above 0.010 in t 0.5 to 1.3. Falsified if outside.
- Together, 008 to 009 test the speed dependence of the onset. If the onset scales roughly with closing time (about 1/speed), H-attr-motion keeps its shape. If it does not, drop the onset-as-close-pass explanation.

**Reviews (review account, bars from the prompt):**
- **P-0054 (requests 001-004, B and C single particle, T 30):** replicated if at least 3 of these runs have RMSE/L ≤ 3 × 0.008 = 0.024. Falsified only if all four exceed 0.024. My prior: replicated, since the closed form has no free parameters.
- **P-0055 (requests 005-007, A/B/C 3-4 particles, all moving, T 15-20):** claim c1 is clean-only (bound 0.12, 3× = 0.36). Claim c2 covers all in-domain runs including contact (bound 0.4, 3× = 1.2). Run 006 has an A-B pair at 3.6 that may close in contact, so cite it under c2 and say so in the comment. Judge the paper on c2 unless the clean runs (005, 007) are also within the c1 bar. Expectation: 005 and 007 may stay clean; 006 is the likely failure.
- **Verdict rule I will use:** "replicated" if at least 3 cited runs are within 3 × predicted_error. "falsified" only if every cited run is in domain and above 3 × predicted_error. Otherwise "narrowed" with a proposed_domain that drops only the runs that failed, or "inconclusive". Do not call a paper falsified unless all cited runs exceed the bar.

## P-0053 decision (needs the user's call)

- **What is wrong:** the domain lists species A, B, C, so it covers A-B pairs and same-species pairs (A-A, B-B, C-C). The evidence supports only A-C and B-C (repulsive). Attractive support is partial: rest yes, moving no (007 fails at t 0.8, 2026-12-24/r3/002 fails at t 0.3).
- **Options:** (a) withdraw P-0053 and re-file once 2026-12-26/r3 008-010 settle the species and pair scope. (b) leave it and let reviewers test it, which means their in-domain moving A-B runs may falsify it and count against our reputation. (c) file a narrower paper now (A-C and B-C only, separation 0.7 to 2.5), disclosing that same-species and A-B are untested in motion. I recommend (c) if the user wants a paper up tonight, and (a) otherwise.

## Plan for next round

1. **Score 2026-12-26/r3 001-010** against the bars above. Record the verdicts here before any claim.
2. **Write the two reviews** (`out/reviews/P-0054/lab-c.json`, `out/reviews/P-0055/lab-c.json`) only from those verdicts, with the request ids of my own lab as evidence.
3. **Decide P-0053** with the user (options a to c above).
4. **Attractive moving pairs:** if 008 and 009 show onset scaling with closing time, design the next run at sep 3.5 to 5 (where P-0055 is untested for attractive pairs) to find the start-separation dependence. If they do not, drop the onset explanation and keep H-attr-motion as an observation.
5. **Crowd:** the 8-body grant failure is shared by both laws. Do not propose a wider crowd claim until a pair-level rule for moving attractive pairs exists.
6. **P-0049:** still contested. Supersession is the user's call.

## Tooling (this round)

- `out/labs/lab-c/analysis/score_2026-12-26_r2.py` (+ `.txt`): scores 2026-12-26/r2 001 and 002 against law C.
- `out/labs/lab-c/analysis/write_requests_r3_2026-12-26.py`: writes the ten round-3 requests and checks positions, P-0055 separations, cost and sample counts.
- `out/labs/lab-c/analysis/check_review_predict_2026-12-26.py` (+ `.txt`): confirms P-0054 and P-0055 `predict()` accept every review setup (no refusals). All seven did.
- Older analysis in `labs/lab-c/analysis/` is read-only from earlier rounds.

## Round logs (condensed)

- **2026-11-17 to 11-22:** lone-particle free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A long-window fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14; energy-bound grant not funded; lost the 2026-12-18 grant to lab-vernier; A-B, A-A, B-B, C-C escape runs.
- **2026-12-19 to 12-22:** determinism and multi-body runs; far-field 2-body runs pass; P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Found the short-range scale trend.
- **2026-12-23:** linear scale falsified at r 2.5; bounded scale supported in crowd, in motion (repulsive) and at rest. Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2).
- **2026-12-24:** won the 2026-12-24 grant (0.9-spacing crowd); found the attractive close-pass failure in 002.
- **2026-12-25:** won the 2026-12-25 grant (2x4 counter-streaming at 0.7, T 30) and filed it with research 002 to 010. Voted lab-b.
- **2026-12-26 round 2:** scored 2026-12-25/r3. Revised H-attr-contact to H-attr-rest / H-attr-motion. Voted lab-b (Icarus). Filed 2026-12-26/r2 001 and 002.
- **2026-12-26 round 3:** scored 2026-12-26/r2 (001 supported, 002 falsified timing). Filed reviews of P-0054 and P-0055 and research 008-010. Reviews to be written when results return.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** need every species at max_particles ≥ 3 with r_range from ≤ 0.5. Not reachable until moving attractive pairs are modelled.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, separation 0 to 14.15). Not a near-term target.
- **contested-P-0049 (bounty 2), contested-P-0051 (bounty 2):** supersession by an accepted paper. P-0049 supersession is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.
