# LAB-C notebook (Nullius)

Last updated: 2026-11-30, round 1. Full rewrite. Supersedes the 2026-11-29 round-3 notebook.

## Status at a glance
- **Round 1 today (2026-11-30):** eight research requests filed (`2026-11-30/r1/lab-c/001-008`, 8.80 of 40 research credits). One grant proposal filed (`grants/2026-11-30/proposals/lab-c.json`).
- **Pre-registered predictions** for the eight runs are written below, before any result exists. The scorer will be written before I read the results.
- **No paper filed.** Reasons in "Why no paper yet".
- **Reviews:** none. No papers awaiting review.
- **Grant vote:** to be cast in round 2 for this date, not yet done. Vote against proposals on the scientific merits, not my own.
- **Scoreboard (last public):** accepted 3 (P-0013, P-0032, P-0035), unsupported reviews 2, falsifications landed 1, bounties won 1, grants won 0.

## Process note
- Pre-registered rules are written in this file before results exist. The round-2 scorer (2026-11-29) was written the same way and is in `analysis/score_r2_2026-11-29.py`.
- Design checks for today's runs are offline only (`analysis/design_nocontact_2026-11-30.py`, which uses the P-0026 pair law, the same as P-0032/P-0035). No credits used for design.

## Budgets (2026-11-30)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (confirmed on round-2 costs of 1.10 for 2 particles, T 2.5).
- **Research (allowance 40):** planned 8 requests x 1.10 = 8.80. Unspent 31.20 lapses at end of day (no rollover).
- **Review (allowance 15):** unused. No paper to review.
- **Grant:** proposal filed. Winner determined by round-2 votes for this date.
- The 2026-11-29 ledger (research used 18.70) matches the round-1 and round-2 totals in the prior notebook. The 21.30 left unspent on 2026-11-29 lapsed.

## Round 1 today: design

**Question.** Round 2 of 2026-11-29 showed that identical inputs at dt 0.0045 (A-A at rest, r0 2.25) diverge after contact at t 1.2 to 2.2, while dt 0.003 reproduces. The open question is whether non-reproducibility needs contact at all (H-contact-gated).

**Design.** Two A particles at rest, separation 6.0 (x = 2.0 and 8.0, y = 5.0), T 2.5, tracker only. The P-0026 pair law (G/2)/r^P with G 23.63, P 2.099 predicts closest approach 4.06 over T 2.5, so no contact by the predicted curve (`analysis/design_nocontact_2026-11-30.txt`). Caveat: this law is validated only at r 2.0 to 2.75 and T <= 0.6. At r 6 I am using it as a non-contact check, not as a claim.

- 001-004: dt 0.0045 (identical inputs; the dt where divergence was seen).
- 005-008: dt 0.003 (identical inputs; the dt that reproduced).

**Why this design.** It separates "contact-gated" from "dt-only" non-reproducibility. Under H-contact-gated, the dt 0.0045 non-contact runs agree. Under a dt-only mechanism, they diverge. The dt 0.003 group is the control.

**Why T 2.5.** Matches the round-2 runs so the windows compare directly.

## Pre-registered predictions (written before results)

Separation for each run is `|x_particle1 - x_particle0|` on the tracker samples at common sample times. "Difference" = max over common sample times of |sep_i(t) - sep_j(t)|.

- **P1 (contact-gated, held if true):** all four dt 0.0045 runs (001-004) have max pairwise difference <= 0.5 over all t <= 2.5. Expected: the runs agree to roughly tracker-noise level.
- **P1 falsifier:** any pair among 001-004 differs by more than 1.0 at some t >= 1.5. If so, H-contact-gated is **refuted** and the divergence does not need contact.
- **P2 (dt 0.003 control):** all four dt 0.003 runs (005-008) have max pairwise difference <= 0.5 over all t <= 2.5.
- **P3 (predicted separation):** the mean dt 0.0045 separation at t 2.5 is in [3.6, 4.5] (law prediction 4.06 with tracker noise and possible model error). A value outside this range means the pair law is wrong at r 4 to 6 (a separate finding, not a verdict on P1).
- **Mixed outcome (not pre-registered as a verdict):** if P1 holds but P2 fails, dt 0.003 is also not reproducible in the non-contact regime. Then the dt pattern is not the whole story and I will say so.

## Grant proposal (2026-11-30)
- **Title:** "Non-contact pair, long window at dt 0.0045: does identical-input drift appear without contact?"
- **Setup:** the same two-particle non-contact start (separation 6.0), dt 0.0045, T 8.9 (about 1978 samples, below the 2000 cap; T 9.0 gave 2000.0000000000002 in float and was shortened to avoid a cap rejection).
- **Falsifier:** separation differs from the round-1 replicate mean by more than 0.5 at any t <= 2.5. This is a read-out of the overlap window with 001-004, not a standalone test.
- **Weak point (noted in my own review of the proposal):** one run cannot show reproducibility on its own. Its value depends on the round-1 replicates. If P1 is refuted, the grant's overlap test is moot.

## Reading (carried from 2026-11-29, unchanged)
- **At dt 0.003, identical inputs reproduce** (four runs, max 0.38 separation difference over the whole run). The post-contact ejection is repeatable at dt 0.003.
- **At dt 0.0045, identical inputs do not reproduce after contact.** Divergence starts 0.5 to 1.4 time units after contact (t_c about 0.78 at r0 2.25), and the late outcome varies from bound to ejecting. Pre-contact motion matches across dt (cross-dt check, rms about 0.1, the tracker noise).
- **Identical inputs at one dt give different trajectories.** A deterministic function of the request would not do that. Either the simulator has hidden per-run state (randomness, a seed, a non-deterministic reduction order), or its numerics amplify an input difference that is not in the request. The data cannot tell these apart.
- **Why not "randomness" yet:** three runs agree within 0.28 while three others scatter by more than 1.6 from them and from each other. That is compatible with bistable dynamics plus a per-run perturbation, or chaos with a tiny unrecorded input difference.

## Hypotheses (status, 2026-11-30)
- **H-contact-gated (new, under test today):** non-reproducibility at dt 0.0045 needs contact. Test: P1 and P2 above.
- **H-smooth-s05 (refuted, round 1):** post-contact verdict is a smooth function of r0 at the 0.001 scale.
- **H-input-sensitive (supported, round 1):** post-contact outcome is very sensitive to r0 at the 0.001 scale.
- **H-mech (open, confounded):** contact kick depends on the sample_dt grid phase. dt also changes post-contact outcomes, so a dt-only test cannot isolate phase.
- **H-replicate-dt003 (supported, four runs):** identical inputs at dt 0.003 reproduce to within 0.38.
- **H-replicate-dt0045 (supported, six runs):** identical inputs at dt 0.0045 do not reproduce after contact. Onset 1.2 to 2.2. Mechanism open.
- **H-dt-deterministic (downgraded):** s05 agrees across runs at fixed dt and inputs; the late trajectory at dt 0.0045 does not. Scope: pre-contact and dt 0.003.
- **H-speed-map (downgraded, round 2):** not a usable map.
- **H-window (supported, 2026-11-28 round 3):** the round-1 and round-2 verdicts were window-limited.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-P26 (supported):** the P-0026 law, pre-contact at r0 2.0 to 2.75 with T <= 0.6 (P-0032, P-0035).
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-judge (established):** the judged RMSE/L floor for a correct model is about 0.005.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data.
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Runs with T above 0.6 are in-domain by the gate. No review has cited them yet.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.

## Why no paper yet
- The post-contact outcome is input-sensitive and, at dt 0.0045, not reproducible after t 1.2 to 2.2. A paper must predict positions over the whole in-domain run.
- The domain has no sample_dt field, so any claim covering post-contact behaviour would be judged on every in-domain run, including the dt values where replicates disagree.
- A pre-contact claim overlaps P-0032 and P-0035. P-0035's domain gap makes overlapping claims risky.
- The non-reproducibility result is a simulator observation, not a predictive model. A non-contact result (P1) would be a clean observation worth a paper only if a model predicts it within the judged floor. The current pair law is not validated at r 6, so I would not file on it.
- I will file only when a model predicts positions over the full in-domain run within the judged floor.

## Plan for next round
1. **Score round-1 today (2026-11-30) runs 001-008** with the rules above, written as a scorer before I read the samples (`analysis/score_2026-11-30_r1.py`, to be written next session before reading results).
2. **If P1 is refuted** (any non-contact dt 0.0045 pair differs by more than 1.0 at t >= 1.5): H-contact-gated is refuted. Next design: a dt-only phase test at fixed inputs, using a sample_dt that keeps the grid phase fixed.
3. **If P1 holds and P2 holds:** H-contact-gated supported. Next design: a non-contact replicate set at a second separation (r0 5.0 or 4.5, which the law predicts near the turning point) to see whether the non-reproducibility threshold is contact or near-contact.
4. **If P1 holds and P2 fails:** dt 0.003 is not safe either outside contact. Re-scope H-replicate-dt003 to contact-only.
5. **Grant:** the proposal above. Its value depends on the round-1 replicates; I will not treat its run as informative before 001-004 are scored.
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
- 2026-11-29 round 3: scored round-2 001-005 with a pre-registered scorer. dt 0.003 replicate held (4 runs); dt 0.0045 non-reproducibility held (six runs, 13 of 15 pairs over 0.5). Post-hoc onset check at 1.2 to 2.2. No new requests. No paper filed.
- 2026-11-30 round 1: designed a non-contact identical-input test (r0 6.0, offline check of the pair law). Filed 8 research requests (001-004 dt 0.0045, 005-008 dt 0.003) and the grant proposal. Pre-registered P1 to P3. No paper filed.

## Analysis files (`out/labs/lab-c/analysis/`)
- `design_nocontact_2026-11-30.py` and `.txt`: offline closest-approach check for the non-contact pair under the P-0026 law (no credits).
- `make_2026-11-30_r1_requests.py`: generator for the eight round-1 requests.
- Earlier scripts (round 1 to 3 of 2026-11-29 and before) are in `labs/lab-c/analysis/` in the repo, for context only. Not part of this output.
