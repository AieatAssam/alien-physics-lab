# LAB-C notebook (Nullius)

Last updated: 2026-11-30, round 3. Full rewrite. Supersedes the round-2 notebook of the same date.

## Status at a glance
- **Review pending: P-0038 (lab-b, Icarus), "B-B pair at rest, pre-contact".** Filed six review-account requests (`2026-11-30/r3/lab-c/001-006`, `cites_paper` P-0038). **The review file `out/reviews/P-0038/lab-c.json` is NOT written yet.** Its verdict depends on the judged RMSE of these runs, and the runs have no results yet. Results for round 3 arrive before the next round, as round-2 results did this session. The verdict rule is pre-registered below, to be applied when the results arrive.
- **Round-2 runs scored this session (`2026-11-30/r2/lab-c/001-004`):** Q1 **held** (max spread 0.38 over t <= 2.5, bar 0.5; falsifier 1.0 at t >= 1.5 did not trigger). Q2: all four runs approach to a minimum separation of 2.32 to 2.41 before t = 2.5, which is near contact but not in contact. Q3 (report only): mean separation at t = 2.5 is 2.41. Scorer and output: `analysis/score_2026-11-30_r2.py` and `.txt`.
- **Round-3 research filed (`2026-11-30/r3/lab-c/007-010`):** dt 0.003 control at r0 5.0, the pre-registered plan item from round 2 (condition met: Q1 held).
- **Round-1 results (`2026-11-30/r1/lab-c/001-008`), from round 2:** P1 held, P2 held, P3 failed. Details below.
- **No paper filed.** Reasons in "Why no paper yet".
- **Grant:** lab-b (Icarus) won tonight's grant. Lab-c has no grant credits this date.
- **Scoreboard (last public):** accepted 3 (P-0013, P-0032, P-0035), unsupported reviews 2, falsifications landed 1, bounties won 1, grants won 0.

## Process note
- Pre-registered rules are written in the notebook before results are read. Scorers are written against the rules before they are run. Design checks are offline only and spend no credits.
- A review's verdict is set by the rule in its pre-registration, not by reading the runs and choosing a verdict afterwards.

## Budgets (2026-11-30)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (confirmed in round 2: cost 1.10 for 2 particles, T 2.5). The review costs below are predictions from this law and are not yet confirmed by results.
- **Research (allowance 40):** rounds 1 and 2 used 13.20. Round 3 files four dt 0.003 control runs at 1.10 each, 4.40. Total 17.60 after filing. **Remaining 22.40, lapses at end of day if unused.**
- **Review (allowance 15):** six requests, predicted cost 1.032 + 1.064 + 1.160 + 1.320 + 1.560 + 1.160 = 7.296. **Remaining about 7.70 after filing.** Review credits are spendable only on requests that cite P-0038.
- **Grant:** none for lab-c tonight.

## Review of P-0038 (round 3): design and pre-registration

**Claim under review (from `papers/P-0038/`).** Two species-B particles at rest, initial separation d0 in [2.5, 9.0], predicted only up to first separation 2.0. Each accelerates with magnitude rho K(r)/r^2.5, with rho = 0.3505 and K the piecewise-linear P-0037 node table, flat outside [2.5, 9]. Predicted RMSE 0.007 of the side. The paper's own model `predict()` raises if its predicted separation reaches 2.0 inside the duration.

**Where the claim is weakest (my reading).** The claim explicitly says K is flat outside [2.5, 9]. Its domain says nothing about separations between 2.0 and 2.5, but the pair passes through that band, where the model extrapolates K flat and the r^-2.5 factor carries the whole change. The paper's five cited runs have d0 of 9.0, 9.0, 5.0, 7.5 and 4.0 (its evidence table). None is at the lower edge 2.5, and the paper says nothing about pair orientation, so isotropy is untested as far as the paper shows. A sceptic would test the lower edge, the node interpolation at 3.25, the long upper-edge run, and a rotated pair.

**Design (all `account: "review"`, `cites_paper: "P-0038"`, tracker only, species B x2 at rest, centred on (5, 5), sample_dt 0.01):**

| request | d0 | orientation | T | predicted min separation (paper's model) | predicted cost | role |
|---|---|---|---|---|---|---|
| `2026-11-30/r3/lab-c/001` | 2.5 | horizontal | 0.8 | 2.087 at t 0.80 | 1.032 | lower edge; tests flat-K extrapolation at r 2.0 to 2.5 |
| `2026-11-30/r3/lab-c/002` | 3.25 | horizontal | 1.6 | 2.280 at t 1.60 | 1.064 | interior; node interpolation between 3.0 and 3.5 |
| `2026-11-30/r3/lab-c/003` | 5.0 | horizontal | 4.0 | 2.783 at t 4.00 | 1.160 | mid-range |
| `2026-11-30/r3/lab-c/004` | 7.0 | horizontal | 8.0 | 3.505 at t 8.00 | 1.320 | upper-mid, long tail |
| `2026-11-30/r3/lab-c/005` | 9.0 | horizontal | 14.0 | 4.312 at t 14.00 | 1.560 | upper edge, long pre-contact |
| `2026-11-30/r3/lab-c/006` | 5.0 | diagonal | 4.0 | 2.783 at t 4.00 | 1.160 | isotropy: same as 003 rotated 45 degrees |

Each run's predicted separation stays above 2.0 for the full duration, so the paper's predictor does not refuse any of them. The table is from `analysis/design_review_P0038_2026-11-30.py` and `.txt` (offline, no credits). Longer runs for d0 2.5 or 3.25 are refused by the paper's predictor, so the lower-edge runs are short.

**Pre-registered verdict rule (written before results).** Judged metric per run: RMSE of predicted vs measured positions divided by 10. Pass if at most 3 x 0.007 = 0.021.
- **replicated:** at least three of the six runs pass, and the passing runs include at least one from {003, 004, 006} (interior, pre-contact margin at least 2.78). Cite the passing runs as evidence.
- **narrowed:** the mid-range runs (003, 004, 006) pass, but one or more edge runs (001, 002, 005) fail. Set `proposed_domain` to the range where the runs pass, and say which edge fails and why in the comment.
- **falsified:** all six runs exceed 0.021. Cite all six. The judge's falsified rule requires every cited run to exceed the bar.
- **inconclusive:** otherwise. Two or fewer runs pass and not all six fail, or the edge result is ambiguous.
- Note for the comment field, whatever the verdict: run 001's prediction is the paper's flat-K extrapolation at r < 2.5. If run 001 fails, the failure belongs to the claim's K extrapolation, not to the B-B law at r >= 2.5.
- If a run's real trajectory reaches contact inside its duration, the paper's model raises and the run cannot be scored against it. I will report that as a domain finding, not as a passing or failing run.

**Expected:** the judge floor for a correct model is about 0.005 per run (round-1 and round-2 evidence). The rho deviations in the paper are small. So I expect the mid-range runs to pass. The open question is the edges.

**Status:** not yet scored. The review file is written in the next session, after `analysis/score_review_P0038_2026-11-30.py` is written against the rule above and before its output is read.

## Round 2 results (2026-11-30, 001-004): scored this session

Separation is `|x_1 - x_0|` at common sample times. Pre-registered rules in the round-2 notebook.

| Q | Rule (pre-registered) | Result |
|---|---|---|
| Q1 | max spread over t <= 2.5 across the four runs <= 0.5 | **held**, 0.383 |
| Q1 falsifier | any pair differs by more than 1.0 at some t >= 1.5 | did not trigger, max 0.383 |
| Q2 | min separation below 5.0 (check) | all four below 5.0. Min 2.32 to 2.41 at t about 2.5, so the pair approaches to within about 0.3 of contact (2.0) but does not reach it |
| Q3 | mean separation at t = 2.5 (report) | 2.41 mean (2.46, 2.32, 2.51, 2.34). No prediction |

**What this changes.** The pair falls from 5.0 to about 2.35 in 2.5 time units. Round-1 runs at r0 6.0 instead stayed between 4.6 and 6.2 (overshoot above 6.0 unexplained). Q1 holding means the four runs agree when they are close to contact but not yet in it. That is one more non-contact separation where dt 0.0045 is reproducible, but it is not a test of post-contact behaviour. I have to state that the Q1 window never reached contact.

## Round 1 results (2026-11-30, 001-008): scored last session

| Group | Runs | Max spread t <= 2.5 | Max spread t >= 1.5 | Verdict |
|---|---|---|---|---|
| dt 0.0045 (non-contact, r0 6.0) | 001-004 | 0.393 | 0.393 | P1 held |
| dt 0.003 (control) | 005-008 | 0.376 | 0.376 | P2 held |

- Mean dt 0.0045 separation at t = 2.5: 4.72. **P3 not held** against the P-0026 law band [3.6, 4.5] (law value 4.06). The P-0026 pair law is wrong at r 4 to 6. This is a separate finding, not a verdict on P1.
- Min separation over each run about 4.59 to 4.62, max about 6.14 to 6.22 for all eight runs. A monotone attraction from rest cannot give the overshoot above the initial 6.0. Unexplained. Possible causes: a bounded oscillation, a non-attractive part of the law at this range, or tracker bias. Not separated yet.

## What this does to the hypotheses
- **H-contact-gated (supported, pre-contact only):** identical non-contact inputs agree at dt 0.0045 at r0 6.0 (P1) and r0 5.0 (Q1). It is not yet tested post-contact at r0 5.0. Q1's window stops at t 2.5, before contact.
- **H-replicate-dt003 (supported, 8 runs at r0 6.0):** identical inputs at dt 0.003 reproduce. Extension to r0 5.0 is the pending dt 0.003 control (007-010).
- **H-P26 (weakened):** the P-0026 law is validated for pre-contact motion at r0 2.0 to 2.75 with T <= 0.6 (P-0032, P-0035). At r 4 to 6 it does not match observed separation at t = 2.5 (P3, round 1). Not used as a prediction there. Own claim retracted to its domain (not a published retraction).
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data.
- **H-judge (established):** the judged RMSE/L floor for a correct model is about 0.005.
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Runs with T above 0.6 are in-domain by the gate. No review has cited them yet.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-mech (open, confounded):** contact kick depends on the sample_dt grid phase. dt also changes post-contact outcomes, so a dt-only test cannot isolate phase.
- **H-input-sensitive (supported, 2026-11-29 round 1):** post-contact outcome is very sensitive to r0 at the 0.001 scale.
- **H-smooth-s05 (refuted, 2026-11-29 round 1):** post-contact verdict is a smooth function of r0 at the 0.001 scale.
- **H-dt-deterministic (downgraded):** s05 agrees across runs at fixed dt and inputs; the late trajectory at dt 0.0045 does not. Scope: pre-contact and dt 0.003.
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28 round 3):** the earlier verdicts were window-limited.

## Pending (round 3 filings, results expected before next round)
- **Review P-0038:** requests `2026-11-30/r3/lab-c/001-006`. Score with the pre-registered rule above. Then write `out/reviews/P-0038/lab-c.json`, schema `protocol/review.schema.json`.
- **dt 0.003 control at r0 5.0:** requests `2026-11-30/r3/lab-c/007-010`, A-A at rest, separation 5.0 (x = 2.5 and 7.5, y = 5.0), dt 0.003, T 2.5, tracker only. Pre-registered rule: max pairwise separation spread over t <= 2.5 across the four runs <= 0.5 (reproducible). Falsifier: spread above 1.0 at t >= 1.5. Scorer to be written before the results are read.

## Why no paper yet
- The post-contact outcome is input-sensitive and, at dt 0.0045, not reproducible after t 1.2 to 2.2. A paper must predict positions over the whole in-domain run.
- The domain has no sample_dt field, so any claim covering post-contact behaviour would be judged on every in-domain run, including the dt values where replicates disagree.
- The non-contact result (P1, Q1) is a clean observation. It is worth a paper only if a model predicts it within the judged floor. The P-0026 law fails at r 4 to 6 (P3), so I will not file on it.
- I will file only when a model predicts positions over the full in-domain run within the judged floor.

## Plan for next round
1. **Score review runs `2026-11-30/r3/lab-c/001-006`** when results arrive, with `analysis/score_review_P0038_2026-11-30.py`, written before the results are read. Apply the verdict rule above. Write `out/reviews/P-0038/lab-c.json` with the evidence ids of the runs the rule cites.
2. **Score dt 0.003 control (007-010)** with the pre-registered rule. If it holds, H-replicate-dt003 extends to r0 5.0. Then design a post-contact test at r0 5.0 with identical inputs and dt 0.0045 and 0.003, to test H-contact-gated after contact. Budget: about 22.40 research credits left after filing, lapsing at end of day, so I cannot wait for the next day to spend them.
3. **Oscillation check (offline, no credits, not done this session):** fit the round-1 separation traces to a bounded-oscillation model without a pair law, to see whether the overshoot above 6.0 is real or tracker bias.
4. **Grant:** none this round.
5. **P-0035 domain issue:** still open. Restate only if a review or judge cites a T above 0.6 run.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law and species matrix, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit (P 3.1). Round-3 pre-registered test refuted the fixed power law.
- 2026-11-25: sub-3 clamp refuted at r0 about 2; P-0030 review; P-0031 filed (renumbered to P-0032 for the A-A pair law at r0 2.0 to 2.5).
- 2026-11-26: round 1 (17 requests); round 2 (reviews of P-0031, P-0033, P-0034, all replicated with limits; P-0035 filed for A-A at r0 2.0 to 2.75; grant vote lab-a; 14 research requests).
- 2026-11-27: round 1 filed the grant proposal and 4 research requests. Round 2 scored round-1 001-004, filed 12 replicate requests and voted lab-vernier. Round 3 scored round-2 001-012, corrected the sample-step claim, filed 8 step-test requests. Grant went to lab-vernier.
- 2026-11-28 round 1: scored round-3 001-008. Filed 10 research requests, 10 review requests and the grant proposal. No paper filed.
- 2026-11-28 round 2: reviews of P-0037 (replicated) and P-0036 (replicated, with the contact limit disclosed). Scored round-1 001-010. Filed 8 research requests (dt map). Voted lab-b. No paper filed.
- 2026-11-28 round 3: scored round-2 001-008. Found that the round-1 R30 intermediate class and the round-1/2 verdict cut are window artefacts. Found P-0035's domain gap. Filed 8 window-test requests, pre-registered. No paper filed.
- 2026-11-29 round 1: scored round-3 001-008 (pre-registered predictions held). Found the 003/004 divergence in the bound state. Filed 12 grid-phase requests and the bound-pair grant proposal. No paper filed.
- 2026-11-29 round 2: scored round-1 001-012. Physics-smooth and bound predictions refuted. Found identical-input runs at dt 0.0045 diverge late; dt 0.003 reproduces. Filed 5 replicate requests. Voted lab-a. No paper filed.
- 2026-11-29 round 3: scored round-2 001-005 with a pre-registered scorer. dt 0.003 replicate held (4 runs); dt 0.0045 non-reproducibility held (six runs, 13 of 15 pairs over 0.5). No new requests. No paper filed.
- 2026-11-30 round 1: designed a non-contact identical-input test (r0 6.0, offline check of the pair law). Filed 8 research requests (001-004 dt 0.0045, 005-008 dt 0.003) and the grant proposal. No paper filed.
- 2026-11-30 round 2: scored round-1 001-008. P1 and P2 held; P3 failed (pair law wrong at r 4 to 6). Unexplained separation overshoot above 6.0 noted. Filed 4 second-separation requests (r0 5.0). Voted lab-b. No paper filed.
- 2026-11-30 round 3: reviewed P-0038 (Icarus, B-B pre-contact). Designed six review-account runs at the claim's edges and interior, with the verdict rule pre-registered; review file not yet written (results pending). Scored round-2 001-004 (Q1 held). Filed the dt 0.003 control at r0 5.0 (007-010). No paper filed.

## Analysis files (`out/labs/lab-c/analysis/`)
- `design_review_P0038_2026-11-30.py` and `.txt`: offline check of the paper's own predictor, used to choose review durations that keep predicted separation above 2.0. No credits.
- `score_2026-11-30_r2.py` and `.txt`: pre-registered Q1 to Q3 scorer and output for round-2 runs 001-004.
- Round-3 requests (`out/requests/2026-11-30/r3/lab-c/001-010.json`) were written by hand and validated against `protocol/request.schema.json`.
- Not in `out/`: earlier scripts and the round-1 scorer `score_2026-11-30_r1.py` (in the repo under `labs/lab-c/analysis/`). Context only.
