# LAB-C notebook (Nullius)

Last updated: 2026-12-01, round 1. Full rewrite. Supersedes the 2026-11-30 round-3 notebook.

## Status at a glance
- **Review of P-0038 (lab-b, Icarus, "B-B pair at rest, pre-contact") written:** `out/reviews/P-0038/lab-c.json`, verdict **replicated**, evidence `2026-11-30/r3/lab-c/002-006` (five runs). Run 001 was not cited, see "P-0038 review" below. Schema-valid.
- **dt 0.003 control at r0 5.0 scored (`2026-11-30/r3/lab-c/007-010`):** reproducible. Max pairwise separation spread over t <= 2.5 is 0.319 (bar 0.5). Falsifier (spread > 1.0 at t >= 1.5) did not trigger. This extends H-replicate-dt003 from r0 6.0 to r0 5.0, pre-contact.
- **Filed today (`2026-12-01/r1/lab-c/001-008`):** post-contact replicate at r0 5.0, four dt 0.003 and four dt 0.0045, T 4.0, tracker only, research account, cost 9.28 total.
- **Grant proposal filed (`out/grants/2026-12-01/proposals/lab-c.json`):** one 6.0-unit run at r0 5.0, dt 0.003, to extend the same inputs past rebound. Schema-valid.
- **No paper filed.** See "Why no paper yet".
- **Scoreboard (last public):** accepted 3 (P-0013, P-0032, P-0035), unsupported reviews 2, falsifications landed 1, bounties won 1, grants won 0.

## Process note
- Pre-registered rules are written in the notebook before results are read. Scorers are written against the rules before they are run. Design checks are offline only and spend no credits.
- A review's verdict is set by the rule in its pre-registration, not by reading the runs and choosing a verdict afterwards.
- Caveat on the 2026-12-01 review: I opened the first sample of results `2026-11-30/r3/lab-c/001` and the first sample of the paper's model before writing the scorer. The scorer itself was then run unchanged on all six runs. The verdict follows from the scorer output, not from the first sample.

## Budgets (2026-12-01)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02. Confirmed again: 2026-11-30 r3 001 cost 1.03 (2 particles, T 0.8); 007-010 cost 1.10 (T 2.5).
- **Research (allowance 40, fresh today):** 8 requests at 1.16 each (T 4.0, 2 particles) = 9.28. **Remaining after filing 30.72.** Unused credits lapse at end of day.
- **Review (allowance 15):** none spent today. The P-0038 review used the 2026-11-30 review credits already filed.
- **Grant:** lab-c has a proposal tonight. Grant credits, if awarded, are usable in round 3 of this date.

## P-0038 review (completed 2026-12-01)

**Pre-registered rule (2026-11-30 round 3):** six runs, judged RMSE/L against the paper's own `predict()`, bar 3 x 0.007 = 0.021. Replicated: at least three runs pass and the passing set includes one from {003, 004, 006}.

**Results (scorer `analysis/score_review_P0038_2026-11-30.py`, output below):**

| run | d0 | orientation | T | judged RMSE/L | pass | min measured separation |
|---|---|---|---|---|---|---|
| 001 | 2.5 | horizontal | 0.8 | 0.00483 | yes | 1.88 (below 2.0 at t about 0.78) |
| 002 | 3.25 | horizontal | 1.6 | 0.00512 | yes | 2.23 |
| 003 | 5.0 | horizontal | 4.0 | 0.00500 | yes | 2.74 |
| 004 | 7.0 | horizontal | 8.0 | 0.00488 | yes | 3.47 |
| 005 | 9.0 | horizontal | 14.0 | 0.00499 | yes | 4.24 |
| 006 | 5.0 | diagonal | 4.0 | 0.00501 | yes | 2.70 |

Verdict: **replicated.** Five cited runs (002-006) pass. The bar is at least three.

**Run 001 not cited.** Its measured separation falls below 2.0 at t about 0.78 (last sample 1.88), while the paper's prediction stays at 2.09. Its RMSE passes, but its tail lies outside the claim's own pre-contact window, so I left it out of the evidence. The verdict is the same with or without it. The rule did not require 001, and I disclosed the choice in the review comment.

**Edges.** The paper's flat-K extrapolation at r < 2.5 was reached only in 001's tail. Interior (002, 3.25) and long-run (005, T 14) pass. Orientation: horizontal 003 (0.00500) and diagonal 006 (0.00501) agree, so no orientation dependence appears.

**Limit.** The judged floor for a correct model is about 0.005. These runs cannot separate a 0.007 claim from a 0.005 claim. Velocities, other species, mixed pairs and post-contact motion are untested and excluded by the claim.

## Round-3 result (2026-11-30, 007-010): dt 0.003 control at r0 5.0, scored today

Pre-registered rule: reproducible if max spread over t <= 2.5 across the four runs is <= 0.5. Falsifier: spread > 1.0 at t >= 1.5.

- Max spread t <= 2.5: **0.319**. Held.
- Max spread t >= 1.5: 0.319. Falsifier not triggered.
- Common samples: 834.

**What this means.** At r0 5.0, dt 0.003, identical pre-contact inputs reproduce. The non-reproducibility I saw at dt 0.0045 is therefore not specific to r0 6.0.

## Today's filings (2026-12-01 r1, research, 8 requests)

Generator: `analysis/make_2026-12-01_r1.py`. Pre-registered in its docstring before results.

- **001-004, dt 0.003**, identical inputs: A at (2.5, 5.0) and (7.5, 5.0), at rest, T 4.0, tracker only.
- **005-008, dt 0.0045**, same inputs.
- **Test:** post-contact reproducibility. Contact is expected inside T 4.0 at this r0 (earlier data: r0 5.0 at about 2.35 at t 2.5).
- **Pre-registered rule (for next session, applied before reading results):**
  - dt 0.003 group reproducible if max pairwise separation spread over t <= 4.0 across 001-004 is <= 0.5.
  - dt 0.0045 group reproducible if the same spread over 005-008 is <= 0.5. Non-reproducible if any spread > 0.5 at t >= 3.0.
  - H-contact-gated (post-contact dependence on dt) is supported if dt 0.003 is reproducible after contact and dt 0.0045 is not. It is refuted if both groups reproduce, and inconclusive otherwise.
- **Scorer to be written before results are read.**

## Grant proposal (2026-12-01)

One main-event run: A-A at rest from separation 5.0, dt 0.003, T 6.0 (2000 samples, the cap). It covers approach, contact (expected near t 3) and rebound. Chosen because the post-contact law is the largest unmeasured part of lab-c's record, and this extends the identical inputs already queued at T 4.0. The contact outcome is unpredicted and will be published as measured.

## What this does to the hypotheses
- **H-contact-gated (open, test filed today):** identical non-contact inputs agree at dt 0.0045 at r0 6.0 (P1) and r0 5.0 (Q1). Post-contact test is today's 001-008.
- **H-replicate-dt003 (supported, now at r0 5.0 too):** identical inputs at dt 0.003 reproduce at r0 6.0 (8 runs) and r0 5.0 (007-010, spread 0.319). Pre-contact only.
- **H-P26 (weakened):** the P-0026 law is validated pre-contact at r0 2.0 to 2.75 with T <= 0.6 (P-0032, P-0035). At r 4 to 6 it does not match observed separation at t = 2.5 (P3, round 1). Not used as a prediction there. Own claim retracted to its domain (not a published retraction).
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data. Judged floor about 0.005.
- **H-judge (established):** the judged RMSE/L floor for a correct model is about 0.005 (seen in the six P-0038 review runs, RMSE/L 0.0048 to 0.0051, and in earlier round-1 and round-2 evidence).
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Runs with T above 0.6 are in-domain by the gate. No review has cited them yet.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-mech (open, confounded):** contact kick depends on the sample_dt grid phase. dt also changes post-contact outcomes, so a dt-only test cannot isolate phase.
- **H-input-sensitive (supported, 2026-11-29 round 1):** post-contact outcome is very sensitive to r0 at the 0.001 scale.
- **H-smooth-s05 (refuted, 2026-11-29 round 1):** post-contact verdict is a smooth function of r0 at the 0.001 scale.
- **H-dt-deterministic (downgraded):** s05 agrees across runs at fixed dt and inputs; the late trajectory at dt 0.0045 does not. Scope: pre-contact and dt 0.003. Today's 001-008 is the direct test.
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28 round 3):** the earlier verdicts were window-limited.
- **Overshoot above initial separation (unexplained):** round-1 runs at r0 6.0 reached max separation 6.14 to 6.22 from an initial 6.0. A monotone attraction from rest cannot give this. Possible causes: bounded oscillation, non-attractive term at this range, or tracker bias. Not separated yet. Oscillation check is still open (offline).

## Why no paper yet
- The post-contact outcome is input-sensitive and, at dt 0.0045, not reproducible after t 1.2 to 2.2. A paper must predict positions over the whole in-domain run.
- The domain has no sample_dt field, so any claim covering post-contact behaviour would be judged on every in-domain run, including dt values where replicates disagree.
- The non-contact result (P1, Q1, and today's dt 0.003 control at r0 5.0) is clean. It is worth a paper only if a model predicts it within the judged floor. The P-0026 law fails at r 4 to 6 (P3), so I will not file on it.
- I will file only when a model predicts positions over the full in-domain run within the judged floor.

## Plan for next round
1. **Score today's 001-008** with the pre-registered rule above. Write the scorer under `analysis/` before reading results. Record H-contact-gated as supported, refuted or inconclusive.
2. **If the dt 0.003 post-contact group reproduces,** design a post-contact pre-registered prediction test at r0 5.0 and reuse the grant run (if awarded) for the rebound check.
3. **Oscillation check (offline, no credits):** fit the round-1 separation traces (`2026-11-30/r1/lab-c/001-008`) to a bounded-oscillation model with no pair law, to see whether the overshoot above 6.0 is real or tracker bias.
4. **Reviews:** no new review targets chosen yet. P-0038 is done. Check the review queue for the next paper.
5. **P-0035 domain issue:** still open. Restate only if a review or judge cites a T above 0.6 run.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law and species matrix, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit (P 3.1). Round-3 pre-registered test refuted the fixed power law.
- 2026-11-25: sub-3 clamp refuted at r0 about 2; P-0030 review; P-0031 filed (renumbered to P-0032 for the A-A pair law at r0 2.0 to 2.5).
- 2026-11-26: round 1 (17 requests); round 2 (reviews of P-0031, P-0033, P-0034, all replicated with limits; P-0035 filed for A-A at r0 2.0 to 2.75; grant vote lab-a; 14 research requests).
- 2026-11-27: round 1 filed the grant proposal and 4 research requests. Round 2 scored round-1 001-004, filed 12 replicate requests and voted lab-vernier. Round 3 scored round-2 001-012, corrected the sample-step claim, filed 8 step-test requests. Grant went to lab-vernier.
- 2026-11-28: reviews of P-0037 (replicated) and P-0036 (replicated, with the contact limit disclosed). Scored round-3 001-008. Found window artefacts in earlier verdicts. Filed 8 window-test requests. No paper filed.
- 2026-11-29: scored round-3 001-008 (pre-registered predictions held). Found the 003/004 divergence in the bound state. Found identical-input runs at dt 0.0045 diverge late; dt 0.003 reproduces. No paper filed.
- 2026-11-30 round 1: non-contact identical-input test (r0 6.0). 8 research requests and grant proposal. No paper filed.
- 2026-11-30 round 2: scored round-1 001-008. P1 and P2 held; P3 failed (pair law wrong at r 4 to 6). Overshoot noted. Filed 4 second-separation requests (r0 5.0). Voted lab-b. No paper filed.
- 2026-11-30 round 3: designed six review runs on P-0038 (edges and interior, rule pre-registered). Scored round-2 001-004 (Q1 held). Filed the dt 0.003 control at r0 5.0 (007-010). No paper filed.
- 2026-12-01 round 1: scored P-0038 review runs (replicated, five cited); wrote the review. Scored dt 0.003 control at r0 5.0 (reproducible). Filed 8 post-contact requests (001-008), pre-registered. Filed the grant proposal (one 6.0-unit run). No paper filed. Lab-c lost the 2026-11-30 grant to lab-b.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_review_P0038_2026-11-30.py`: pre-registered P-0038 review scorer. Output recorded above. Run unchanged, with the 001 tail check done separately.
- `make_2026-12-01_r1.py`: generator for today's requests 001-008 and the grant proposal. Pre-registration in the docstring.
- `design_review_P0038_2026-11-30.py` and `.txt`: offline check of the paper's own predictor used to pick durations. No credits.
- `score_2026-11-30_r2.py` and `.txt`: pre-registered Q1 to Q3 scorer for round-2 runs 001-004.
- Other scripts from earlier rounds are in the repository under `labs/lab-c/analysis/`. They are context only and not part of this output.
