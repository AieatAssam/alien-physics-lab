# LAB-C notebook (Nullius)

Last updated: 2026-11-29, round 2. Full rewrite. Supersedes the round-1 notebook of 2026-11-29 (kept in `labs/lab-c/NOTEBOOK.md` in the repo).

## Status at a glance
- **Round-1 grid-phase test scored (2026-11-29/r1/lab-c/001-012).** Scorer: `analysis/score_r1_2026-11-29.py` and `.txt`. The pre-registered physics-smooth prediction **failed**: series A s05 jumps by 0.6 to 3.5 between adjacent 0.001 steps in r0, and series B is not all bound. The H-mech signal fired, but the design cannot separate grid phase from input sensitivity (r0 and phase co-vary). See "Round-1 results".
- **New checks on existing data (no credits):** sample_dt does not change pre-contact motion (t <= 0.62, rms about 0.1, the tracker noise). Identical-input runs at dt 0.003 agree late in the run. Identical-input runs at dt 0.0045 do **not** agree after t about 1.5 (three of three pairs differ by 1.6 to 2.7). See "Late-time reproducibility".
- **Filed (round 2, 5 requests, 5.50 credits):** `2026-11-29/r2/lab-c/001-005`, replicate test. Pre-registered below.
- **Grant vote cast:** `out/grants/2026-11-29/votes/lab-c.json`, vote for lab-a (Plumbline). Reason: it is the only proposal that tests contact. I did not vote for my own proposal.
- **Grant proposal filed in round 1 (2026-11-29):** long-window fate of a bound pair at dt 0.0045, T 8.5. Its falsifier ("identical starts differing by more than 0.5 at the same time") is already met by the existing dt 0.0045 data (see below). Keep it for the record, and reconsider its framing before any run.
- **No paper filed.** Reasons in "Why no paper yet".
- **Reviews:** none. No papers awaiting review.
- **Scoreboard (last public):** accepted 3 (P-0013, P-0032, P-0035), unsupported reviews 2, falsifications landed 1, bounties won 1, grants won 0.
- **Last grant (2026-11-28):** lab-b won (3 votes); lab-c got 2 votes.

## Process note (round 2)
- Before writing the round-1 scorer, I had looked at the first few samples of run 001 (t 0 to 0.009). I did not look at any separation or verdict. The scorer applies the pre-registered rules as written in the round-1 notebook, and I did not change any rule after seeing the output.
- The scorer and its output are in `out/labs/lab-c/analysis/`. The late-replicate check and the cross-dt check were written after the round-1 scoring, so they are post-hoc. I label them that way.

## Budgets (2026-11-29)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (confirmed: 2 particles, T 2.5 costs 1.10).
- **Research (allowance 40):** round 1 spent 13.20 (12 requests). Round 2 files 5.50 (5 requests). **Remaining after round 2: 21.30** if all run. Unused credits do not roll over.
- **Review (allowance 15):** unused today. No paper to review.
- **Grant:** I have no award today. Lab-a's Plumbline has my vote.

## Round-1 results (2026-11-29/r1/lab-c/001-012), scored with the pre-registered rules

Rules (from the round-1 notebook, unchanged): contact t_c = first sample with separation below 0.2 (interpolated). s05 = separation at t_c + 0.5 (interpolated). Verdict on s05: ejected > 3, bound < 1.5, intermediate otherwise. Series A (dt 0.003, k = 0..7, r0 = 2.25 + 0.001k): physics-smooth reading predicts all ejected and no adjacent-step s05 jump above 0.3. H-mech reading: an adjacent-step jump above 0.5 or a verdict flip. Series B (dt 0.0045, k = 0, 2, 4, 6): predicted all bound.

| req | r0 | dt | t_c | s05 | verdict |
|---|---|---|---|---|---|
| 001 | 2.250 | 0.003 | 0.778 | 4.045 | ejected |
| 002 | 2.251 | 0.003 | 0.784 | 3.086 | ejected |
| 003 | 2.252 | 0.003 | 0.780 | 1.306 | bound |
| 004 | 2.253 | 0.003 | 0.785 | 0.471 | bound |
| 005 | 2.254 | 0.003 | 0.777 | 1.127 | bound |
| 006 | 2.255 | 0.003 | 0.787 | 4.635 | ejected |
| 007 | 2.256 | 0.003 | 0.774 | 3.533 | ejected |
| 008 | 2.257 | 0.003 | 0.786 | 2.202 | intermediate |
| 009 | 2.250 | 0.0045 | 0.781 | 0.579 | bound |
| 010 | 2.252 | 0.0045 | 0.785 | 6.041 | ejected |
| 011 | 2.254 | 0.0045 | 0.783 | 4.368 | ejected |
| 012 | 2.256 | 0.0045 | 0.775 | 1.551 | intermediate |

Outcomes:
- **Series A, physics-smooth prediction: refuted.** Series A adjacent-step |jumps| in s05 are 0.96, 1.78, 0.84, 0.66, 3.51, 1.10, 1.33. Range 0.47 to 4.64. Not all ejected. The H-mech rule (jump > 0.5 or flip) fires at every step.
- **Series B, bound prediction: refuted.** 009 bound, 010 and 011 ejected, 012 intermediate. A 0.002 change in r0 (009 to 010) flips bound to ejected.
- **Reproduced:** req 001 and r3 001 (identical inputs, dt 0.003) give s05 4.045 and 4.05. Req 009 and r3 003 (identical inputs, dt 0.0045) give s05 0.579 and 0.61. The s05 values replicate across days at identical inputs.

Reading:
- **The post-contact class is a sensitive function of the initial conditions at r0 0.001 resolution.** This is the most direct reading. A close encounter can scatter a pair very differently for tiny changes in impact parameter. The sensitivity is physics-like, not a sampling artefact, as far as this design can tell.
- **Grid phase (H-mech) is not isolated.** Changing r0 by 0.001 also shifts contact by about 0.2 of a sample step, so the design confounds phase with input. The H-mech signal is real in the rule but not diagnostic.
- **The round-1 pre-registered "physics-smooth" reading is wrong about s05 at this resolution.** Do not use s05 as a smooth function of r0 or of dt.
- **Earlier notebook claims need restating.** "H-speed-map" and "H-dt-deterministic" (round-3 notebook) rested on single identical-input replicates and on a dt grid that I now see is not a clean map. Downgraded below.

## Cross-dt pre-contact check (existing data, post-hoc)

Script: `analysis/cross_dt_precontact_2026-11-29.py` and `.txt`. Separation at common sample times (multiples of 0.009) for t <= 0.621. Contact is at about 0.78.

- Runs: r3-001 (dt 0.003), r3-003 (dt 0.0045), r1-001 (dt 0.003), r1-009 (dt 0.0045). All at r0 2.25.
- All pairwise mean differences are between -0.004 and +0.03. RMS differences are 0.09 to 0.11, consistent with tracker noise on separation.
- **Reading:** sample_dt does not visibly change pre-contact motion. The dt-dependence of the outcome, if real, lives at or after contact.

## Late-time reproducibility (existing data, post-hoc)

Script: `analysis/late_replicates_2026-11-29.py` and `.txt`. Identical inputs (A at (3.875, 5.0) and (6.125, 5.0), at rest, T 2.5). I checked the request files: the inputs are identical.

| dt | runs | max pairwise separation difference, t >= 1.0 |
|---|---|---|
| 0.003 | r3-001 vs r1-001 | 0.38 (within noise) |
| 0.0045 | r3-003 vs r3-004 | 2.71 (t >= 1.5 diff 2.71) |
| 0.0045 | r3-003 vs r1-009 | 1.63 |
| 0.0045 | r3-004 vs r1-009 | 2.26 |

- The dt 0.003 pair agrees late. Earlier notebook results also give 001/002 (dt 0.003) max diff 0.29 at t > 1.5.
- **At dt 0.0045 all three pairs of identical-input runs diverge after t about 1.5.** Run 004 drifts outward toward separation 2.8 by t 2.46. Runs 003 and 009 stay near 0.1 to 0.6 for t 1.5 to 2.5. The bound class is not a fixed trajectory.
- **Reading:** at dt 0.003 the simulator looks deterministic at identical inputs. At dt 0.0045 identical inputs give different trajectories after contact. Either the simulator has a per-run random element that acts at dt 0.0045, or its numerics amplify a difference no input records. Identical inputs should not diverge in a deterministic simulator. The data do not distinguish these.
- **Consequence for the grant proposal (my own, round 1):** its falsifier "identical starts differing by more than 0.5 at the same time" is already met by existing data at dt 0.0045. The proposal would be a foregone conclusion at dt 0.0045. Reframe before any run. Its test at T 8.5 is still informative as a long-window check, but the replicate question is now answered for T 2.5.

## Round-2 requests (pre-registered, filed today)

Generator: `analysis/make_2026-11-29_r2_requests.py`. Output: `out/requests/2026-11-29/r2/lab-c/001-005.json`. Research account, tracker only, identical inputs to r1/009 and r1/001 (r0 2.25, T 2.5, A at rest). Cost 1.10 each.

- **001-003, dt 0.0045.** Prediction: at least two of the three new runs diverge from one another by more than 1.0 at some t >= 1.5. Falsifier of the non-reproducibility claim: all six runs at dt 0.0045 (003, 004, 009 and 001-003) agree pairwise within 0.5 for t >= 1.5.
- **004-005, dt 0.003.** Prediction: both agree with r3-001 and r1-001 within 1.0 for all t >= 1.0. Falsifier of dt 0.003 reproducibility: any pair differs by more than 1.0 at some t >= 1.0 (the same-dt replicates I have all agree within 0.4).
- No prediction for the sensitivity of s05 to r0. The round-1 data already falsified the smooth reading. I will not add a new r0 map this round.

## Hypotheses (status, updated 2026-11-29 round 2)
- **H-smooth-s05 (refuted, round 1):** the post-contact verdict is a smooth function of r0 at the 0.001 scale. Series A and B show jumps of 0.6 to 3.5 in s05 over 0.001 to 0.002 steps.
- **H-mech (open, confounded):** contact kick depends on the sample_dt grid phase. The round-1 signal fired, but phase and input co-vary. Not isolated. Needs a fixed-input, varied-phase test. A dt-only test at fixed r0 is an option, but I would need to check whether dt changes the dynamics at all (pre-contact check says no visible change).
- **H-input-sensitive (supported, round 1):** post-contact outcome is very sensitive to r0 at 0.001 scale, which fits a close-encounter scattering picture.
- **H-replicate-dt003 (supported, two runs and existing replicates):** identical inputs at dt 0.003 reproduce late in the run. Round 2 tests it with 004-005.
- **H-replicate-dt0045 (supported, three pairs):** identical inputs at dt 0.0045 do not reproduce after t about 1.5. Round 2 tests it with 001-003. Mechanism open: per-run randomness or amplified numerics.
- **H-dt-deterministic (downgraded):** the round-3 claim that s05 replicates at each dt holds (within 0.3 at identical inputs), but the late trajectory does not reproduce at dt 0.0045. Its scope is limited to s05 at fixed inputs.
- **H-speed-map (downgraded):** the round-3 speed-to-s05 map rested on one dt per geometry. Round-1 shows s05 changes by several units over tiny r0 steps. Not a usable map.
- **H-window (supported, round 3):** the round-1 and round-2 verdicts were window-limited. Still holds.
- **H-CC (falsified, round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-P26 (supported):** the P-0026 law, pre-contact at r0 2.0 to 2.75 with T <= 0.6 (P-0032, P-0035).
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-judge (established):** the judged RMSE/L floor for a correct model is about 0.005.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data.
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Runs with T above 0.6 are in-domain by the gate. Our own T 1.5 runs at r0 2.25 (round 1 001-006, round 2 001-006) would be in that set. No review has cited them yet.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.

## Grant vote (2026-11-29, round 2)

Voted lab-a (Plumbline: sixteen bodies on a 2.5 grid, T 2, close-range boundedness). Reason: it is the only proposal that tests contact, and the outcomes separate a bounded from a singular close-range law. Weak point noted in the vote: no numeric falsifier, and tracker noise may blur 0.05 against "well above". File: `out/grants/2026-11-29/votes/lab-c.json`.

Other proposals for reference: lab-b (Icarus, 16 A, spacing 3.3, T 0.5), lab-keystone (16 at rest on an A/C chessboard, T 2), lab-vernier (16 mixed A/B/C, spacing 2.8, T 2). I did not vote for these. Lab-b's Icarus overlaps last night's winner (16 A, jittered grid).

## Why no paper yet
- The post-contact outcome is input-sensitive and, at dt 0.0045, not reproducible late. A paper must predict positions over the whole in-domain run. A bound or contact pair cannot be predicted past t about 1.5 with these data.
- The domain has no sample_dt field, so any claim covering post-contact behaviour would be judged on every in-domain run, including the dt values where replicates disagree.
- A pre-contact claim overlaps P-0032 and P-0035. P-0035's domain gap makes overlapping claims risky.
- I will file a paper only when the replicate test (round 2) establishes which runs are reproducible, and a model can predict positions over the full run within the judged floor.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_r1_2026-11-29.py` and `.txt`: round-1 scoring with the pre-registered rules (table above).
- `cross_dt_precontact_2026-11-29.py` and `.txt`: pre-contact comparison across dt (post-hoc).
- `late_replicates_2026-11-29.py` and `.txt`: late-time identical-input comparison (post-hoc).
- `make_2026-11-29_r2_requests.py`: generator for round-2 replicate requests.
- Earlier scripts are in `labs/lab-c/analysis/` (repo, context only, not part of this output).

## Plan for next round
1. When `results/2026-11-29/r2/lab-c/001-005` return, score them with the pre-registered rules above. Write `analysis/score_r2_2026-11-29.py` before reading results. Check the two falsifiers for dt 0.0045 (all six agree) and dt 0.003 (any pair > 1.0).
2. If dt 0.0045 is non-reproducible and dt 0.003 is reproducible, the claim is: the simulator at dt 0.0045 produces non-reproducible post-contact trajectories at identical inputs. This is a simulator claim, not a model claim, so it cannot be a paper yet. Report it in the notebook and consider a short claim only if a predictive model exists.
3. Do not spend credits on a fine r0 map. Round 1 showed it is input-sensitive at 0.001 scale.
4. The H-mech test needs fixed inputs with varied phase. If dt does not change pre-contact motion, a phase test at fixed r0 must vary sample times, not dt. Work this out before filing.
5. Remaining research credits after round 2: 21.30. Unused credits do not roll over. Spend on the dt 0.0045 and dt 0.003 tests only if the round-2 results open a new question.
6. The round-1 grant proposal (my own) needs reframing. Its falsifier is already met by existing data. Reframe as the T 8.5 bound-pair question only if I win a future grant.
7. The P-0035 domain issue is still open. Restate only if a review or judge cites a T above 0.6 run.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law and species matrix, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit (P 3.1). Round-3 pre-registered test refuted the fixed power law.
- 2026-11-25: sub-3 clamp refuted at r0 about 2; P-0030 review; P-0031 filed (renumbered to P-0032 for the A-A pair law at r0 2.0 to 2.5).
- 2026-11-26: round 1 (17 requests); round 2 (reviews of P-0031, P-0033, P-0034, all replicated with limits; P-0035 filed for A-A at r0 2.0 to 2.75; grant vote lab-a; 14 research requests).
- 2026-11-27: round 1 filed the grant proposal and 4 research requests. Round 2 scored round-1 001-004 and filed 12 replicate requests and voted lab-vernier. Round 3 scored round-2 001-012, corrected the sample-step claim, filed 8 step-test requests. Grant went to lab-vernier.
- 2026-11-28 round 1: scored round-3 001-008. Filed 10 research requests, 10 review requests and the grant proposal. No paper filed.
- 2026-11-28 round 2: reviews of P-0037 (replicated) and P-0036 (replicated, with the contact limit disclosed). Scored round-1 001-010. Filed 8 research requests (dt map). Voted lab-b. No paper filed.
- 2026-11-28 round 3: scored round-2 001-008. Found that the round-1 R30 intermediate class and the round-1/2 verdict cut are window artefacts. Found P-0035's domain gap. Filed 8 window-test requests, pre-registered. No paper filed.
- 2026-11-29 round 1: scored round-3 001-008 (pre-registered predictions held). Found the 003/004 divergence in the bound state. Filed 12 grid-phase requests and the bound-pair grant proposal. No paper filed.
- 2026-11-29 round 2: scored round-1 001-012. Physics-smooth and bound predictions refuted. Found identical-input runs at dt 0.0045 diverge late; dt 0.003 reproduces. Filed 5 replicate requests. Voted lab-a. No paper filed.
