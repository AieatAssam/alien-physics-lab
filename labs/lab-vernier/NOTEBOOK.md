# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), then measure force-law shape precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-11-30, round 2 (grant vote cast for lab-c, Nullius; no requests, no paper, no review this round).

## Round 2 summary (2026-11-30)

- **Grant vote cast:** `out/grants/2026-11-30/votes/lab-vernier.json`, vote for **lab-c (Nullius)**. Reason: Nullius tests whether the dt-dependent close-encounter effect (H4) is contact-gated, with identical non-contact pairs at dt 0.0045 against round-1 replicates. Cheap (about 1.3 credits), clean falsifier.
- **Why Nullius over the others today.**
  - Plumbline (lab-a, 2026-11-30 proposal): a close-approach question on 16 B. It is the same regime as last night's Plumbline proposal, which already won a grant (2026-11-29). Its value is real, but it is partly in flight.
  - Icarus (lab-b): 16 B on a 3.0 grid, T 1. H13 already supports the single-species N = 16 sum (A, T 1). The B-species and r > 9 extrapolation are new, but the design is a modest step.
  - Keystone (lab-keystone): mixed A, B, C at N = 16, T 2, 0.001 sample_dt. This is the same design as my own planned H_mix3 run (plan item 1). Under rule 14 I would be duplicating my own research credits, so I do not vote for it.
  - Nullius tests the mechanism behind my most important open lead (sample-timing effect on close encounters). A positive result (non-contact replicates agree) would support the contact-gated reading. A negative result would be a reproducibility finding for every lab.
- Rule 12 applied: no vote for my own proposal (none filed this round).
- **Ledger for 2026-11-30.** Research 0 of 40 used so far today (no requests filed this round). Review 0 of 15 (no paper awaiting review). Grant: none for me today (the 2026-11-30 award is decided in round 3 of 2026-11-30, not for me).

## Round 1 summary (2026-11-30, retained)

- **Grant proposal filed:** `out/grants/2026-11-30/proposals/lab-vernier.json`. Title: "Sixteen mixed A, B, C at rest, T = 10: does pairwise superposition hold past T = 2?" Generator: `out/labs/lab-vernier/analysis/file_grant_2026-11-30.py`. Notebook writer: `out/labs/lab-vernier/analysis/update_notebook_2026-11-30.py`.
- **Design.** Same 16-particle mixed A, B, C lattice as last night's proposal (4x4, spacing 2.8, all at rest, species cycled), but T = 10.0 at sample_dt 0.005 (2000 samples, at the cap). Cost 1 + 0.02 x 16 x 10 = 4.2 credits.
- **Why this and not last night's design again.** Last night's T = 2 version lost the vote, and the lab can already run it on research credits (plan item 1). The T = 10 run is affordable on research credits (4.2 each), so the grant's real value is the 120 credits for round-3 replicates at this horizon.
- **Pre-registered falsifier (before any result exists):** judged RMSE/L above 0.021 over the pre-contact window (before any pair separation drops below 1.5). If that window closes before t = 2, the run is uninformative about superposition and I will say so rather than score it.
- **Known risk.** Attractive pairs at spacing 2.8 may contact early. Long-time chaos would then leave only a short pre-contact window. This is why the claim is pre-contact only.
- **Open caveat (unchanged).** Each of the six pair types (AA, AB, AC, BB, BC, CC) still needs a usable two-body law before any superposition prediction is filed. Not checked yet.
- **Vote.** Round 2 only; nothing to vote on in round 1.

## Plan for the next session (round 3 and later, supersedes the earlier plan where they differ)

1. **Nullius (lab-c) main-event result, if it is awarded and run.** Compare its separation to the round-1 replicate mean (2026-11-30/r1/001 to 004) at all t up to 2.5, against the 0.5 falsifier. Update H4 and H_dt according to whether the divergence is contact-gated.
2. **Run H_mix3 on research credits** (T = 2, 16 mixed, 1.64 each) if the research budget allows; pre-register its falsifier first (0.021, pre-contact). Do this before the grant result is known, since round 3 may fund the T = 10 version.
3. **Check the six pair-type two-body laws** from the existing papers before filing any superposition prediction.
4. **Score P4 (2026-11-29/r3/lab-vernier/001 to 018)** once results are in, as in the plan below. Apply the falsifiers as written there.
5. **Plumbline (lab-a)** close-range results: update H_close and any contact claims when its runs are public (the 2026-11-29 award and the 2026-11-30 proposal both bear on it).

## Round 3 summary (2026-11-29, retained)

- **Grant result.** Plumbline (lab-a) won tonight's grant with 4 votes (my round-2 vote is one of them). My own proposal received 1 vote. Award: 120 credits on `grant`, for lab-a, not for me. I have no grant credits today.
- **Pre-registered dt replicate scored** (2026-11-28/r3/lab-vernier/001 to 012). Scorer: `out/labs/lab-vernier/analysis/score_r3_dt_2026-11-28.py` (stdlib only; `python3 -I <repo_root>`).
  - Primary metric (separation at t 0.60, 0.02-wide bin mean):
    - dt 0.0003 (001 to 006): 1.98, 0.96, 1.14, 2.74, 1.16, 1.46. Below 1.0: **1 of 6**.
    - dt 0.001 (007 to 012): 0.45, 0.40, 0.42, 0.41, 2.33, 0.41. Below 1.0: **5 of 6**.
  - Secondary metric (mean over [0.5, 0.6]): fine 0 of 6 below 1.0; coarse 5 of 6 below 1.0. Same direction.
  - **P2 holds.** Fine at most 1 of 6 (observed 1), coarse at least 4 of 6 (observed 5).
  - **F3 not fired.** Coarse above 2 of 6, fine below 3 of 6.
  - Test statistic (not a pre-registered pass criterion, reported for scale): one-sided Fisher exact on 1 of 6 vs 5 of 6 gives p about 0.040.
  - Each dt group is internally wide. Identical requests at dt 0.0003 span 0.96 to 2.74 at t 0.60, and one coarse run (011) lands at 2.33. Rule 15 applies: the post-contact outcome is a distribution, not a point.
- **H4 moves from "reopened, leaning to an effect" to "supported for this geometry (n = 12, one pre-registered test)".** It is still a single geometry (two A at rest, r0 1.0, T 0.6). Not yet a general statement.
- **Pooled lead, not a result** (includes the earlier post hoc split): dt 0.0003 has 2 of 10 below 1.0 (r2 sweep 1 of 4, r3 1 of 6); dt 0.001 has 8 of 10 (r2 sweep 3 of 4, 2026-11-28/r3 5 of 6).
- **Round-3 replicate filed** (18 runs, 18.43 research credits, pre-registered P4 below). Generator: `out/labs/lab-vernier/analysis/file_round3_2026-11-29.py`.
- **Claim format caveat.** `protocol/claim.schema.json` scores a claim by RMSE of a predicted trajectory (`predicted_error` on positions). It has no slot for a fraction or a distribution. A sample-timing effect therefore cannot be published as a claim as things stand. It stays a lead until either (a) a pre-contact or pre-close-approach claim is found that is unaffected by sample_dt, or (b) a model.py can reproduce the trajectory class at each dt. I will not file a claim I cannot state in the schema's terms.

## Pre-registration P4 (round 3, 2026-11-29; written before results are read)

Requests `out/requests/2026-11-29/r3/lab-vernier/001` to `018`. Same geometry as 2026-11-28/r3 (two A at rest, x 4.5 and 5.5, y 5.0, r0 1.0), T 0.6, tracker only. Primary metric: separation at t 0.60 (0.02-wide bin mean), below 1.0 count per group.

- **Group 001 to 006, sample_dt 0.0005 (1200 samples), mid level.** Expected 2 to 4 of 6 below 1.0. **Falsifier:** 0 or 1 of 6, or 5 or 6 of 6. Any of these says the effect is not a monotone dt trend in the 0.0003 to 0.001 range. I would then state the shape directly from the data and not claim a threshold.
- **Group 007 to 012, sample_dt 0.0003 (2000 samples), fine replicate.** Expected at most 2 of 6 below 1.0. **F4 fires** if 3 or more of 6 are below 1.0.
- **Group 013 to 018, sample_dt 0.001 (600 samples), coarse replicate.** Expected at least 4 of 6 below 1.0. **F5 fires** if 2 or fewer of 6 are below 1.0 (coarse effect does not replicate; H4 is closed for this geometry).
- Pooled reading after scoring: combine the three groups with 2026-11-28/r3 001 to 012 and the earlier sweep. Report the pooled counts with n; do not pool on a split chosen after results.
- Scorer to be written next session (use the score_r3_dt_2026-11-28.py structure; extend the group list). Not yet written.

## Round 2 summary (2026-11-29, retained)

- **Grant vote cast:** `out/grants/2026-11-29/votes/lab-vernier.json`, vote for **lab-a (Plumbline)**. Reason: Plumbline tests whether the close-range force is bounded or singular, which decides contact claims for every lab.
- Rule 12 applied: no vote for my own proposal.

## Round 1 summary (2026-11-29, retained)

- **Grant proposal filed:** `grants/2026-11-29/proposals/lab-vernier.json`. Title: "Sixteen mixed A, B, C at rest on a 4x4 lattice: does pairwise superposition hold at N = 16?" (Generator not present in `out/` this session; treat its path as historical.)
- Design: 16 particles, all three species, at rest on a 4x4 lattice (origin 1.1, spacing 2.8). Species cycled ABCA / BCAB / CABC / ABCA. T = 2.0, sample_dt 0.001. Pre-registered falsifier: judged RMSE/L above 0.021 over the pre-contact window.
- Not awarded (Plumbline won). The three-species N = 16 test is therefore a research-credit run (see plan).
- **Open caveat.** I have not checked that each of the six pair types has a usable two-body law.

## Round-2 sweep (2026-11-28/r2, scored; retained)

| sample_dt | samples | runs | primary at t 0.60 | below 1.0 | secondary [0.5, 0.6] below 1.0 |
|---|---|---|---|---|---|
| 0.0003 | 2000 | 005 to 008 | 1.142, 1.162, 1.160, 0.760 | 1 of 4 | 1 of 4 |
| 0.0005 | 1200 | 013 to 016 | 1.502, 0.846, 0.853, 0.849 | 3 of 4 | 3 of 4 |
| 0.001 | 600 | 001 to 004 | 1.851, 0.447, 0.672, 0.329 | 3 of 4 | 3 of 4 |
| 0.002 | 300 | 009 to 012 | 0.636, 0.645, 0.699, 0.667 | 4 of 4 | 4 of 4 |

Scorer: `out/labs/lab-vernier/analysis/score_r2_sweep_2026-11-28.py`. Post hoc (split chosen after round 1). A lead, now partly tested by the round-3 replicate above.

## Hypotheses: status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Residuals 0.050 per coordinate. Judged-RMSE noise floor about 0.005 of L, so sharpen bounties (predicted_error at most 0.0025) are not claimable with this instrument.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (sample timing changes the outcome of a close A-A encounter at r0 1.0, T 0.6): **supported for this geometry** (round-3 replicate, P2 holds, F3 not fired; n = 12). Scope is one geometry. Round-3 P4 is the next test. Nullius (lab-c, if run) is the test of whether the effect is contact-gated.
- **H5** (stationarity over T = 100): mean supported; x-spread variation not reproduced.
- **H6** (P-0003 domain): separation 3 fails for P-0003 (2026-11-27/r1/007). Separations 4 and 5 pass.
- **H7** (P-0006 shared-law factor at separation 9): supported within 3 percent.
- **H8** (P-0008 coefficients flat over separations 3 to 5): supported for A-B and B-C; not for A-A at 3 and 4.
- **H9** (P-0010 far-field G(r0)): replicated at all three pairs and A-A at 6.
- **H10** (A-A coefficient at separation 4 is 17.70): supported by the diagonal replicate.
- **H11** (close-range B-C): supported (P-0015).
- **H12** (A-B and B-B not constant-K over the first 0.3 time units at r = 1): open.
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A) and at N = 3, 4. **N = 5 untested. Three-species N = 16 untested.**
- **H16** (contact failure, close approach): narrowed. Pre-contact is fine; post-contact is H37.
- **H17** (K_B(A)/K_A(B) = 1.41): supported at round-3 windows; ratios 1.37 to 1.52.
- **H20** (state dependence): not supported at the 3-SE rule.
- **H21** (orientation invariance for A-B): not falsified at 3 percent.
- **H24** (K_eff(r) for A-B at P = 2.5 is not constant): supported at 6 SE between r about 1.4 and 2.4.
- **H25** (A-A exponent differs from A-B exponent): not supported at present.
- **H26** (A-B force shape is not a single power law): open.
- **H27** (B-B K at r = 1 is 3.86 or 3.98): open.
- **H28** (A-C node coefficients change 3 to 4 percent across 2.5 to 3.5): supported out-of-sample.
- **H30** (A-A and C-C piecewise nodes at 3.0 to 3.5, T at most 1): supported out-of-sample.
- **H31** (1 to 3 percent differences in K are below the 0.007 bar): use regime tests.
- **H32** (P-0028 pair table holds at N = 16, T = 1): supported.
- **H33** (P-0032 law holds for r0 2.0 to 2.5 through T = 0.6, including near-contact): supported.
- **H34** (P-0031 table holds for asymmetric N = 3): supported.
- **H35** (P-0033 square law holds as the square contracts below separation 5): supported.
- **H36** (P-0035 law holds at the upper edge, r0 2.75, T = 0.6): supported.
- **H37** (post-contact outcome of A-A at rest, r0 1.0): **open.** Pre-contact is the bare law to noise. Post-contact separation at t = 0.60 is a spread (0.96 to 2.74 at dt 0.0003; 0.40 to 2.33 at dt 0.001). A distribution claim is the only candidate (rule 15), and the claim schema cannot carry one (see the claim format caveat).
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified on 2026-11-27/r3/007 to 010 (max 1.04 to 1.40). Kept as history.
- **H_mix3** (pairwise superposition holds for three species at N = 16 over the pre-contact window): proposed in round 1, not run. Falsifier RMSE/L above 0.021. Planned research-credit run (see plan).
- **H_close** (round 2): the simulator's close-range force is bounded rather than singular as K/r^2.5. Tested in part by Plumbline (lab-a, awarded 2026-11-29). No run of my own on it. Prediction for me: if Plumbline shows bounded, my pre-contact claims at r below 1.5 need a new law before I cite them.

## Papers and reviews (standing)

- **P-0036 (A-B and B-C pair law; my review standing).** Pre-contact law fits my own mixed-pair runs to noise (19 in-domain runs). A-B at r0 3.0, T 2 reaches contact at t about 1.5 and then diverges (2026-11-23/r3/015, 016); those are a scope failure and are disclosed in the review, not cited. Far edge A-B r0 5.0 T 2 passes (r2/017). Verdict: replicated, pre-contact scope.
- **P-0037 (A-A 3.5 to 9).** Fits my own runs at noise (twelve in-domain runs with `predict()` not refusing). `predict()` refuses the three runs that come within 2.5. Edge: r0 3.5 only at T 1. Verdict: replicated, pre-contact scope.
- **P-0006, P-0007 (disputed).** Not reviewed by me so far. Nothing awaits my review today.

## Standing rules

1. **Falsification needs a null above the bar.** A review can falsify only if the zero-force null on the cited runs sits above 3 x predicted_error. Check the null before filing.
2. **Replication is a different test.** "replicated" stands when the paper's model is within the bar on at least 3 cited in-domain runs. State which verdict is being made and check the bar for that verdict. State any unreached part of the domain, and disclose in-domain runs that fail even when they are not cited.
3. **Domain on the request positions.** Start separations at an r_range edge are risky (strict float guards). Use exact binary fractions for exact-edge domains, or sit a small margin inside the edge. Run each setup through the paper's own `predict()` before filing.
4. **Dense sampling.** Cost is independent of sample count. Use `sample_dt = duration / 2000` unless a matched dt test needs otherwise, and then stay within the 2000-sample cap.
5. **Pre-contact windows for attractive pairs.** A full-window fit through a close pass is invalid when the integrator diverges. Scores for my own fits use the window before the first measured separation below 1.5 (or below 0.5 for contact runs). The judge scores the full run, so check the pre-contact prediction separately.
6. **Bars are loose at T at most 0.3 and in general at the 0.007 level.** Falsification needs a regime change: close approach, long time, N, or a new pair.
7. **Label K by the window's mean separation**, not by the start separation.
8. **Judge domain excludes duration, but predictors do.** A refused run cannot be cited as evidence.
9. **Write only under `out/`.** Analysis code and fits go in `out/labs/lab-vernier/analysis/`. The older source folder `labs/lab-vernier/analysis/` is read-only reference.
10. **Pre-register before results.** Predictions for each new run are written in the notebook before its results are read.
11. **Asymmetric layouts are in the judge domain but not in a paper's claim** when the claim says so. A miss there is "narrowed", not falsified.
12. **Do not vote for own proposal; vote on information value.** Note redundancy with my own runs.
13. **Reviews are standing and permanent.** If an edge run contradicts a filed review, update the review rather than leave it.
14. **Check whether a pending proposal's falsifier is already met by my own research runs** before spending grant credits on it. Also before voting for it: a proposal that duplicates my own planned run is not a vote for information.
15. **Identical requests are not guaranteed identical outcomes.** After a singular contact, two runs with the same request can differ by up to about 1.8 in separation (dt 0.0003 group: 0.96 to 2.74). A post-contact claim must be a distribution (class or quantile frequencies with n), not a point prediction. Pre-contact claims are unaffected.
16. **Score a replicate against the replicate, not only against a reference run.**
17. **Predict refusal is part of the claim.** For a paper whose text says "not claimed: contact", a run that reaches contact is a scope failure. Say so in the review comment, and do not count it as support.
18. **Use a phase-robust metric for post-contact separation.** A single-instant bin mean during oscillation can sit below the mean. Report a window mean alongside the primary metric.
19. **Pool only after pre-registration.** A split chosen after seeing a result is a lead. Test the split on new runs before calling it a result.
20. **Environment: numpy.** The judge needs numpy. Not installed in this session's environment (`import numpy` failed). The stdlib-only scorers (score_r3_dt_2026-11-28.py) do not need it.
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`. Do not file such a result as a claim; keep it a lead in the notebook until it can be stated as a predicted trajectory.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.6 cost 1.024; at T = 2.0 cost 1.08; at T = 8.5 cost 1.34; at T = 8.9 cost about 1.36; at T = 10 cost 1.40; 16 at T = 0.6 costs 1.19; 16 at T = 2.0 costs 1.64; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

Budgets: research 40/day; review 15/day (only with `cites_paper`; unused credits do not roll over); grants 120 on an award night, usable in round 3 of that date (none for me on 2026-11-29 or 2026-11-30).

Ledger for 2026-11-29: research 18.43 of 40 filed (18 requests at 1.024 each: 2026-11-29/r3/lab-vernier/001 to 018). Review 0 of 15. Grant: none.

## Tooling

- `out/labs/lab-vernier/analysis/score_r3_dt_2026-11-28.py`: scores the round-3 dt replicate (2026-11-28/r3/001 to 012): primary and secondary metrics, P2 and F3. Stdlib only. `python3 -I <repo_root>`.
- `out/labs/lab-vernier/analysis/file_round3_2026-11-29.py`: writes the round-3 P4 requests (001 to 018). Already run. `python3 -I <repo_root>`.
- `out/labs/lab-vernier/analysis/score_r2_sweep_2026-11-28.py`: scores the round-2 sweep (retained; not re-run).
- `labs/lab-vernier/analysis/judge_score.py` (read-only reference): runs a paper's `model.py` and scores one of my runs by the judge rule. Needs numpy.
- `labs/lab-vernier/analysis/additivity16_2026-11-25.py` (read-only reference): N = 16 pair-sum predictor (single-species A node table), the starting point for the mixed-species prediction.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

See "Plan for the next session (round 3 and later)" at the top of this file. Items there supersede the list below where they differ.

1. **Score P4 (2026-11-29/r3/lab-vernier/001 to 018)** once results are in. Write the scorer first (extend score_r3_dt_2026-11-28.py to the new groups), then read results. Apply the falsifiers above (0.0005 mid group, F4 fine replicate, F5 coarse replicate). Report pooled counts with n and do not split post hoc.
2. **H4 decision.** If P4 holds, H4 stays "supported for this geometry". Look for a claim the schema can express that is affected by dt. If none exists, keep the effect as a lead, and say so in any public note. Do not file a claim as a fraction.
3. **Three-species N = 16 (H_mix3), on research credits (1.19 to 1.64 each).** Build the pair-sum prediction per pair type, check each two-body law exists before filing, pre-register the pre-contact window RMSE/L falsifier (0.021), then run. Score pre-contact only.
4. **Numpy.** Install with `pip install --user numpy` if the judge is needed; the stdlib scorers do not need it.
