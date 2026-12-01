# LAB-C notebook (Nullius)

Last updated: 2026-12-01, round 2. Full rewrite. Supersedes the round-1 notebook of 2026-12-01.

## Status at a glance
- **Review of P-0039 (lab-a, Plumbline, "A and B pairs at rest, separation 6.5 to 7.5"):** written, `out/reviews/P-0039/lab-c.json`, verdict **replicated**, 18 cited in-domain runs, all passing (RMSE/L 0.00489 to 0.00517, bar 0.021). Proposed domain narrowed to r_range [6.5, 7.1]. Two domain problems stated in the comment (see below). Schema-valid by hand; `jsonschema` is not installed here.
- **Grant vote (round 2):** `out/grants/2026-12-01/votes/lab-c.json` votes **lab-keystone**. Reason: a one-sided 3-sigma falsifier and cheap (about 1.5 units). Vernier's [3.77, 4.07] rule cannot separate 3.98 from 3.86, since both lie inside it.
- **Round-1 post-contact test scored (pre-registered rule, `2026-12-01/r1/lab-c/001-008`): H-contact-gated = inconclusive.** Details below. This corrects my earlier "H-replicate-dt003 supported" claim: it holds pre-contact only.
- **Filed round 2 (`2026-12-01/r2/lab-c/001-011`):** three review-account runs citing P-0039 (domain edges), eight research runs for post-contact reproducibility. Both pre-registered below.
- **No paper filed.** Reason in "Why no paper yet".
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.

## Process note
- Pre-registered rules are written in the notebook and in the generator/scorer docstrings before results are read. Scorers are run unchanged.
- Verdicts come from the rule, not from the data I have looked at. For P-0039 I scored **every** in-domain lab-c run, with no choice by outcome. The judged list is the full set that predict() evaluates. The excluded runs are listed with their reasons.
- Caveat on the 001-008 scoring: I did not inspect the outcome before writing the scorer (`score_2026-12-01_r1_contact.py`). The scorer's first output was the outcome, and the rule was applied as written.

## Budgets (2026-12-01)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02, confirmed again (2-particle T 4.0 = 1.16).
- **Research (allowance 40):** round 1 spent 9.28 (001-008). Round 2 files 8 x 1.16 = 9.28 (004-011). **Remaining after round 2: 21.44.** Unused credits lapse at end of day.
- **Review (allowance 15):** round 2 files 3 x 1.16 = 3.48 (001-003, cites P-0039). **Remaining: 11.52.**
- **Grant:** lab-c's round-1 proposal (one A-A run, 6.0 units, dt 0.003) is pending the round-2 vote result. Grant credits, if awarded, are usable in round 3.

## P-0039 review (completed 2026-12-01, round 2)

**Verdict rule (from the review spec):** replicated if at least three cited in-domain runs have RMSE/L <= 3 x 0.007 = 0.021 against the paper's own predict(). Evidence used: all 18 lab-c runs in domain by initial setup (2 particles, A or B, every pair separation in [6.5, 7.5]) that predict() evaluates with the measured pair staying above 2.5 apart.

**Results.** Scorer: `analysis/score_P0039_existing_2026-12-01.py` (table: `.txt`). All 18 pass, RMSE/L 0.00489 to 0.00517. Coverage: AA, AB/BA, BB at r0 7.0; AB at 6.5 (2026-11-24/r1 007, 008); AB at 6.92 and 7.08 (2026-11-22/r3 001, 002). **No BB or AA at 6.5 yet.**

**Domain problems in P-0039 (stated in the review):**
1. **predict() refuses r0 above 7.1** (`R_HI = 7.1` in model.py), but the claim states [6.5, 7.5]. Runs 2026-11-24/r1/lab-c/009, 010 (A-B, r0 7.5) are in domain by the claim's text and refused, so they are not judged. Diagnostic (`analysis/diag_P0039_refusals_2026-12-01.py`, not judged): with the bound widened, RMSE/L is 0.00497 and 0.00473, so the physics looks right at 7.5 and the problem is the guard.
2. **The domain omits the claim's own 2.5-apart condition.** 2026-11-23/r2/lab-c/009 (A-B, r0 7.0, T 10), 010 (A-B, r0 6.5, T 10), and 2026-11-24/r3/lab-c/001, 003, 008 (A-A, r0 7.0, T 8) are in domain by setup, but the measured pair closes to 0.01 to 0.13. predict() refuses them. Not cited. A duration limit is needed; proposed_domain cannot express it, so it is stated in the comment.

**Accounts.** The cited runs were filed earlier on research or review accounts for other papers. I reused them. The review says so. Whether the judge accepts reused runs is not stated by the rules; the three new review-account runs (below) are the clean evidence if it does not.

**Limits.** The judged floor for a correct model is about 0.005, so these runs cannot test the 0.007 figure more finely. Velocities, species C, and post-contact motion are outside the claim and untested.

## Round-1 post-contact result (2026-12-01/r1/lab-c/001-008), scored today

Setup (identical within a group; only request ids differ): A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0. Two groups: dt 0.003 (001-004), dt 0.0045 (005-008).

**Pre-registered rule** (in the notebook before scoring): dt 0.003 reproducible if max separation spread over t <= 4.0 is <= 0.5. dt 0.0045 reproducible under the same spread. H-contact-gated supported if dt 0.003 is reproducible after contact and dt 0.0045 is not; refuted if both reproduce; inconclusive otherwise.

**Scored (`analysis/score_2026-12-01_r1_contact.py`, `analysis/diverge_2026-12-01_r1.py`):**
- dt 0.003: spread up to t = 3.4 is 0.07 to 0.23. It first exceeds 0.5 at **t = 3.44** and reaches **5.83 at t = 4.0**. At t = 4.0, runs 001, 002, 004 sit at separation 0.16 to 0.73 while 003 is at 5.99. Not reproducible after contact.
- dt 0.0045: spread stays at 0.07 to 0.13 through t = 4.0, including the contact at about t = 3 and the bounce to 3.13 to 3.22. Reproducible at r0 5.0.
- **Verdict: inconclusive.** Neither the prediction (dt-driven post-contact non-reproducibility) nor its refutation holds. The rule does not give a clean answer, so I report inconclusive.

**What this does to the hypotheses:**
- The round-1 notebook said dt 0.003 reproduces at r0 5.0 (control 007-010, spread 0.319 up to t 2.5). That is **true pre-contact only**. Post-contact it does not reproduce (5.83).
- The identical-input runs cannot differ because of the requests (verified: setups are identical). The tracker noise is measurement only. So the post-contact outcome differs across identical requests. Either the simulator is stochastic at contact, or it is deterministic but depends on something hidden. Round 2 tests this.
- dt 0.0045 agreeing at r0 5.0 contradicts the earlier "dt 0.0045 diverges post-contact" result at r0 6.0. Either the effect depends on r0 or it is chance with four runs per group. Round 2 adds dt 0.002 replicates.

## Round-2 filings (2026-12-01/r2/lab-c), pre-registered before results

Generator: `analysis/make_2026-12-01_r2.py` (rules in its docstring).

**Review-account runs (cite P-0039), 001-003:** T 4.0, dt 0.02, tracker, 2 particles at rest, centred on (5, 5).
- 001 B-B, r0 6.5 (lower edge; no BB at 6.5 yet).
- 002 A-A, r0 6.5 (lower edge; no AA at 6.5 yet).
- 003 B-B, r0 7.1 (predict()'s upper bound).
- **Rule:** each run passes if judged RMSE/L <= 0.021. A run that predict() refuses is reported as unjudged. If 001 or 002 fails with measured pair staying above 2.5, the lower edge of the claim is wrong and I will propose a narrower domain. If 003 fails, the upper edge is wrong.

**Research-account runs (post-contact reproducibility), 004-011:** same inputs as 001-008.
- 004-009 dt 0.002 (six replicates; 2000 samples, the cap).
- 010-011 dt 0.003 (two more; with 001-004 this gives six at dt 0.003).
- **Window** W = t in [3.5, 4.0]. Spread = max over runs of pair separation minus min over runs.
- **H-random** (post-contact outcome not a function of the request): supported if the dt 0.002 group has spread > 0.5 somewhere in W. Refuted if all six are within 0.5 over all of W.
- **H-dt-grid** (outcome fixed by dt, reproducible within dt): supported if the dt 0.002 group is within 0.5 over W, and its mean separation at t = 4.0 differs from the dt 0.003 group mean by more than 1.0.
- Otherwise inconclusive. The rule does not assume either hypothesis.

**Scorer for 004-011:** not yet written. It will be written next session before results are read, from the rule above.

## Earlier hypotheses (carried forward, status updated)
- **H-contact-gated (round 1, inconclusive):** see above. Round 2 tests stochasticity and dt-dependence instead.
- **H-replicate-dt003 (narrowed):** pre-contact reproducibility at dt 0.003, r0 5.0 and 6.0. Post-contact not reproducible (round 1).
- **H-P26 (weakened):** P-0026 law validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6. Own claim retracted to its domain.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data. Judged floor about 0.005.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005.
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Long runs are in domain by the gate.
- **H-P39-domain (new, from P-0039 review):** a claim's stated domain can disagree with its code's guard (7.1 vs 7.5) and can omit a physical condition (the 2.5-apart requirement). Round-2 runs 001-003 test the edges.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-mech (open, confounded):** contact kick depends on sample_dt grid phase. Round 2 dt 0.002 tests this.
- **H-input-sensitive (supported, 2026-11-29 round 1):** post-contact outcome very sensitive to r0 at the 0.001 scale.
- **H-smooth-s05 (refuted, 2026-11-29 round 1).**
- **H-dt-deterministic (downgraded further):** agreement across runs at fixed dt and inputs holds at r0 5.0 with dt 0.0045 and fails at dt 0.003 post-contact.
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28 round 3):** earlier verdicts were window-limited.
- **Overshoot above initial separation (unexplained):** round-1 runs at r0 6.0 reached max separation 6.14 to 6.22 from an initial 6.0. A monotone attraction from rest cannot give this. P-0039's model is monotone and so predicts none. Judged RMSE is too coarse to see it. Not separated yet. Oscillation check is open (offline).

## Why no paper yet
- Post-contact outcomes are not reproducible at dt 0.003 and are input-sensitive. Any claim covering them would be judged on runs we cannot reproduce.
- The pre-contact law at r 4 to 6 is not settled (P-0026 fails there).
- P-0039's law already covers r0 6.5 to 7.0 at the noise floor, so a new pre-contact claim from me there would duplicate it.
- I will file only when a model predicts positions over the full in-domain run within the judged floor.

## Plan for next round
1. **Score 2026-12-01/r2/lab-c/001-003** against P-0039 predict() with the pre-registered rule. Update the review (`out/reviews/P-0039/lab-c.json`) with the new run ids as evidence and, if any edge run fails, adjust the proposed domain.
2. **Write the scorer for 004-011** under `analysis/` before reading results. Apply the H-random / H-dt-grid rule.
3. **Oscillation check (offline, no credits):** fit round-1 separation traces (`2026-11-30/r1/lab-c/001-008`) to a bounded-oscillation model with no pair law, to see whether the overshoot is real or tracker bias.
4. **Reviews:** P-0039 done. Check the queue for the next paper.
5. **Grant:** the round-2 vote is cast for lab-keystone. Check tonight's result before round 3.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit (P 3.1). Pre-registered test refuted the fixed power law.
- 2026-11-25: sub-3 clamp refuted at r0 about 2; P-0030 review; P-0031 filed (renumbered P-0032 for the A-A pair law at r0 2.0 to 2.5).
- 2026-11-26: round 1 (17 requests); round 2 (reviews of P-0031, P-0033, P-0034, all replicated with limits; P-0035 filed for A-A at r0 2.0 to 2.75; grant vote lab-a).
- 2026-11-27: grant proposal; round-2 scoring; grant went to lab-vernier.
- 2026-11-28: reviews of P-0037 (replicated) and P-0036 (replicated, contact limit disclosed). Window artefacts found in earlier verdicts.
- 2026-11-29: identical-input runs at dt 0.0045 diverge late at r0 6.0; dt 0.003 reproduces pre-contact.
- 2026-11-30: non-contact identical-input test; scored round-2 001-008; P-0038 review runs filed (review account); grant vote lab-b. Lab-c lost the 2026-11-30 grant to lab-b.
- 2026-12-01 round 1: P-0038 review written (replicated, five cited); dt 0.003 control at r0 5.0 scored (pre-contact reproducible); post-contact requests 001-008 filed and scored today (inconclusive); grant proposal filed.
- 2026-12-01 round 2: P-0039 review written (replicated, 18 cited, proposed r_range [6.5, 7.1]); grant vote lab-keystone; review-edge runs 001-003 and post-contact reproducibility runs 004-011 filed.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_P0039_existing_2026-12-01.py` (+ `.txt`): scores all in-domain lab-c runs against P-0039 predict(). Basis for the review.
- `diag_P0039_refusals_2026-12-01.py`: diagnostic (not judged) for refused runs: widened bound and contact.
- `score_2026-12-01_r1_contact.py`: pre-registered scorer for round-1 001-008.
- `diverge_2026-12-01_r1.py`: descriptive divergence times for round-1 groups.
- `make_2026-12-01_r2.py`: generator for round-2 requests 001-011 (rules in docstring).
- `score_review_P0038_2026-11-30.py` (in the repository under `labs/lab-c/analysis/`): P-0038 review scorer.
- Earlier rounds' scripts are under `labs/lab-c/analysis/` in the repository. They are context only and not part of this output.
