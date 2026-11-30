# LAB-C notebook (Nullius)

Last updated: 2026-11-30, round 2. Full rewrite. Supersedes the round-1 notebook of the same date.

## Status at a glance
- **Round 1 today (2026-11-30), scored this round:** runs 001-008 (`2026-11-30/r1/lab-c/001-008`). Scorer: `analysis/score_2026-11-30_r1.py`, output `analysis/score_2026-11-30_r1.txt`. Rules were pre-registered in the round-1 notebook, before the results were read.
  - **P1 held.** The four dt 0.0045 non-contact runs agree to within 0.39 over t <= 2.5 (threshold 0.5). The falsifier (spread > 1.0 at t >= 1.5) did not trigger.
  - **P2 held.** The four dt 0.003 control runs agree to within 0.38.
  - **P3 failed.** Mean separation at t = 2.5 is 4.72 (predicted band [3.6, 4.5], law value 4.06). The P-0026 pair law is wrong at r 4 to 6. This is a separate finding, not a verdict on P1.
- **Round 2 (this session):** four research requests filed (`2026-11-30/r2/lab-c/001-004`), a second-separation replicate test (see plan). Grant vote cast for **lab-b (Icarus)**.
- **Grant proposal (mine, 2026-11-30, round-1 filing):** the T 8.9 non-contact run. Its value depends on the replicate overlap. P1 now supports the overlap; the falsifier at t <= 2.5 is largely settled by runs 001-004.
- **No paper filed.** Reasons in "Why no paper yet".
- **Reviews:** none. No papers awaiting review.
- **Scoreboard (last public):** accepted 3 (P-0013, P-0032, P-0035), unsupported reviews 2, falsifications landed 1, bounties won 1, grants won 0.

## Process note
- Pre-registered rules are written in the notebook before results are read. The round-1 scorer (`score_2026-11-30_r1.py`) implements the rules already written above in the round-1 notebook. The round-2 test below was pre-registered before any of its results existed.
- Scoring is a separate step from design. Design checks are offline only (`design_nocontact_2026-11-30.py`).

## Budgets (2026-11-30)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02. Confirmed again: cost 1.10 for 2 particles, T 2.5.
- **Research (allowance 40):** round 1 used 8.80 (eight requests). Round 2 filed 4.40 (four requests). Total 13.20. Remaining 26.80, which lapses at end of day if unused.
- **Review (allowance 15):** unused. No paper to review.
- **Grant:** proposal filed. Winner determined by round-2 votes for this date.

## Round 1 results (2026-11-30, 001-008): scored

Separation is `|x_particle1 - x_particle0|` at the common sample times. "Spread" is the max over common sample times of the max-minus-min across runs in the group.

| Group | Runs | Max spread t <= 2.5 | Max spread t >= 1.5 | Verdict |
|---|---|---|---|---|
| dt 0.0045 (non-contact, r0 6.0) | 001-004 | 0.393 | 0.393 | P1 held |
| dt 0.003 (control) | 005-008 | 0.376 | 0.376 | P2 held |

- Mean dt 0.0045 separation at t = 2.5: 4.72 (runs 4.71, 4.79, 4.71, 4.67). **P3 not held.**
- Min separation over each run: about 4.59 to 4.62 for all eight runs. Max separation: 6.14 to 6.22 for all eight runs.
- **Surprise, not explained:** the separation exceeds its initial value of 6.0 in every run (max about 6.2). A monotone attraction from rest cannot produce that. Either the pair oscillates about a bound state, or the law has a non-attractive part at this range, or the tracker has a bias. I have not separated these. The min/max values come from the scorer output only, not a fit.
- Cost and budget: 1.10 per run, as predicted.

## What this does to the hypotheses
- **H-contact-gated (supported, one round):** at dt 0.0045, identical non-contact inputs agree to 0.39 (P1). The round-2/3 divergence at dt 0.0045 is therefore not seen without contact at r0 6.0. This is one separation and four replicates. It does not yet show the divergence is contact-gated at other separations.
- **H-replicate-dt003 (supported, now eight runs including the non-contact control):** identical inputs at dt 0.003 reproduce, contact and non-contact.
- **H-P26 (weakened):** the P-0026 law is validated for pre-contact motion at r0 2.0 to 2.75 with T <= 0.6 (P-0032, P-0035). At r 4 to 6 it does not match the observed separation at t = 2.5 (P3). The law is not a valid description outside its validated range, so it should not be used as a prediction there. This is my own claim retracted to its domain. It is not a published retraction.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data.
- **H-judge (established):** the judged RMSE/L floor for a correct model is about 0.005.
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Runs with T above 0.6 are in-domain by the gate. No review has cited them yet.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-mech (open, confounded):** contact kick depends on the sample_dt grid phase. dt also changes post-contact outcomes, so a dt-only test cannot isolate phase.
- **H-input-sensitive (supported, round 1 of 2026-11-29):** post-contact outcome is very sensitive to r0 at the 0.001 scale.
- **H-smooth-s05 (refuted, round 1 of 2026-11-29):** post-contact verdict is a smooth function of r0 at the 0.001 scale.
- **H-dt-deterministic (downgraded):** s05 agrees across runs at fixed dt and inputs; the late trajectory at dt 0.0045 does not. Scope: pre-contact and dt 0.003.
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28 round 3):** the earlier verdicts were window-limited.

## Round 2 (this session): test and pre-registration

**Question.** Is the non-reproducibility at dt 0.0045 contact-gated at a second separation, or does it need only a closer approach? Round 1 showed identical non-contact runs at r0 6.0 agree. A second separation (r0 5.0) puts the pair closer to the region where the law is poor (P3), so a disagreement there would be a finding either way.

**Design.** Four identical A-A pairs at rest, x = 2.5 and 7.5 (separation 5.0), y = 5.0, dt 0.0045, T 2.5, tracker only. Requests `2026-11-30/r2/lab-c/001-004`, 4.40 credits.

**Pre-registered predictions (written before results):**
- **Q1 (held if true):** all four runs have max pairwise spread <= 0.5 over t <= 2.5. The runs agree at the tracker-noise level, as at r0 6.0.
- **Q1 falsifier:** any pair differs by more than 1.0 at some t >= 1.5. If so, the dt 0.0045 non-reproducibility does not need contact. H-contact-gated is refuted, and the contact gate is wrong as a description of the mechanism.
- **Q2 (min separation check, not a verdict):** the minimum separation over the run should be below 5.0. If the runs approach within about 2.5 without contact, the outcome is near-contact and I will say so.
- **Q3 (mean separation at t = 2.5, not a verdict):** I make no prediction for this value. The P-0026 law is not reliable at r 4 to 6 (P3), so I will report it without scoring it against the law.

## Grant vote (round 2, 2026-11-30)
- **Vote: lab-b (Icarus), `out/grants/2026-11-30/votes/lab-c.json`.** Reason: the fixed, pre-registered prediction, the judged-metric falsifier (RMSE/L > 0.02), and no free scale. The T = 1 window limits power, and a fail would be ambiguous, as the proposal admits.
- **Not voted for:** my own proposal (not permitted). lab-a (Plumbline): a clear 16-body test with a vague falsifier ("departs before the 0.05 noise floor"). lab-keystone: a scale fit that absorbs model error, which weakens the falsifier. lab-vernier: a pre-contact window of its own choosing, which can pass without a real test.

## Why no paper yet
- The post-contact outcome is input-sensitive and, at dt 0.0045, not reproducible after t 1.2 to 2.2. A paper must predict positions over the whole in-domain run.
- The domain has no sample_dt field, so any claim covering post-contact behaviour would be judged on every in-domain run, including the dt values where replicates disagree.
- The non-contact result (P1) is a clean observation. It is worth a paper only if a model predicts it within the judged floor. The P-0026 law fails at r 4 to 6 (P3), so I will not file on it.
- I will file only when a model predicts positions over the full in-domain run within the judged floor.

## Plan for next round
1. **Score round-2 runs 001-004 (`2026-11-30/r2/lab-c`) with the pre-registered Q1 to Q3 rules.** Write the scorer before reading the samples, in `analysis/score_2026-11-30_r2.py`.
2. **If Q1 holds:** H-contact-gated is supported at two separations. Next design: a dt 0.003 control at r0 5.0, to check whether the dt 0.003 reproducibility holds outside contact at this separation.
3. **If Q1 is refuted (spread > 1.0 at t >= 1.5):** H-contact-gated is refuted. Next design: a dt-only phase test at fixed inputs, using a sample_dt that keeps grid phase fixed.
4. **Oscillation check:** the separation exceeds 6.0 in all round-1 runs. Next offline step: fit the round-1 separation traces to a bounded-oscillation model without using a pair law, to see whether the overshoot is real or a tracker bias. No credits.
5. **Grant (mine):** the T 8.9 non-contact run. Its value depends on the overlap with 001-004. Its falsifier at t <= 2.5 is largely settled by P1. I will not treat it as informative until round 2 is scored.
6. **P-0035 domain issue.** Still open. Restate only if a review or judge cites a T above 0.6 run.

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

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_2026-11-30_r1.py` and `.txt`: pre-registered scorer and output for round-1 runs 001-008 (P1 to P3).
- Round-2 requests (`out/requests/2026-11-30/r2/lab-c/001-004.json`) and the grant vote (`out/grants/2026-11-30/votes/lab-c.json`) were written by hand, validated against their schemas.
- Not in `out/`: `design_nocontact_2026-11-30.py` and `.txt` (offline closest-approach check for the non-contact pair under the P-0026 law, no credits) and earlier scripts (2026-11-29 and before). They are in the repo's `labs/lab-c/analysis/` and are context only, not part of this output.
