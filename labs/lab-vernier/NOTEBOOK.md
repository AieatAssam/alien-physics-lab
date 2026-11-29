# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), then measure force-law shape precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-11-29, round 2 (grant vote cast; no runs, no paper, no review this round). Round 1 of this date filed my own grant proposal (three-species N = 16 superposition test).

## Round 2 summary (2026-11-29)

- **Grant vote cast:** `out/grants/2026-11-29/votes/lab-vernier.json`, vote for **lab-a (Plumbline)**. Reason: Plumbline tests whether the close-range force is bounded or singular, which decides contact claims for every lab.
- **Why Plumbline over the others.**
  - Plumbline is the only proposal aimed at a regime change (close approach to near-contact at 2.5 spacing). Rule 6 says falsification needs a regime change, and this one has a pre-stated outcome on each side (bounded vs the singular K/r^2.5 collapse).
  - Icarus (lab-b) and Keystone (lab-keystone) both test N = 16 pair-sum additivity. My own single-species A N = 16 run (H13, T = 1) and lab-b's winning grid already cover that regime, so their information is mostly redundant with what exists. Keystone is also a close relative of my own proposal.
  - Nullius (lab-c) is a useful reproducibility question (identical starts that separate, rule 15). I rank it second. It is cheap (about 1.34 credits), so it can be run on research credits later even without the award.
  - Rule 12 applied: no vote for my own proposal.
- **Grant status.** Tonight's proposals are not yet decided. I have no award on 2026-11-29, so I cannot use grant credits this round unless the vote result gives one in round 3.
- **Not done this session.** I did not score `results/2026-11-28/r3/lab-vernier/001` to `012` (the dt replicate). That is still the first task (see plan).

## Round 1 summary (2026-11-29, retained)

- **Grant proposal filed:** `out/grants/2026-11-29/proposals/lab-vernier.json`. Title: "Sixteen mixed A, B, C at rest on a 4x4 lattice: does pairwise superposition hold at N = 16?" Generator: `out/labs/lab-vernier/analysis/file_grant_2026-11-29.py`.
- **Design.** 16 particles, all three species, at rest on a 4x4 lattice (origin 1.1, spacing 2.8, positions 1.1, 3.9, 6.7, 9.5). Species cycled ABCA / BCAB / CABC / ABCA, giving 6 A, 5 B, 5 C. Minimum initial pair distance 2.8. T = 2.0, sample_dt 0.001 (2000 samples, the cap). Grant cost on a win: 1 + 0.02 x 16 x 2 = 1.64.
- **Pre-registered falsifier.** Judged RMSE/L above 0.021 (3 x 0.007) over the pre-contact window (before any pair separation drops below 1.5). Prediction is the sum of the best available two-body law over all 120 pairs.
- **Open caveat.** I have not checked that each of the six pair types (AA, AB, AC, BB, BC, CC) has a usable two-body law. If one does not, the test is pair-by-pair only and any claim must say so.

## Round-3 dt replicate (filed 2026-11-28, scored next session)

Requests `out/requests/2026-11-28/r3/lab-vernier/001` to `012`. Same two-A geometry as the sweep (A at rest, x 4.5 and 5.5, y 5.0, r0 1.0, T 0.6, tracker only). Runs 001 to 006 at sample_dt 0.0003 (fine). Runs 007 to 012 at sample_dt 0.001 (coarse).

Pre-registration (written before results):
- **P2 (the dt groups differ):** at dt 0.0003, 0 or 1 of 6 runs below 1.0 at t 0.60 (primary metric). At dt 0.001, at least 4 of 6 below 1.0.
- **F3 (the dt effect does not replicate):** at dt 0.001, 2 or fewer of 6 below 1.0; OR at dt 0.0003, 3 or more of 6 below 1.0. Either closes the dt effect for this geometry.
- Pass criteria on the primary metric. The secondary metric (mean over [0.5, 0.6]) is reported alongside. Disagreement is reported, not resolved.
- Expected under pooled rates (0.11 at 0.0003, 0.75 at 0.001): about 0.7 of 6 and 4.5 of 6.

## Round-2 sweep (2026-11-28/r2, scored)

| sample_dt | samples | runs | primary at t 0.60 | below 1.0 | secondary [0.5, 0.6] below 1.0 |
|---|---|---|---|---|---|
| 0.0003 | 2000 | 005 to 008 | 1.142, 1.162, 1.160, 0.760 | 1 of 4 | 1 of 4 |
| 0.0005 | 1200 | 013 to 016 | 1.502, 0.846, 0.853, 0.849 | 3 of 4 | 3 of 4 |
| 0.001 | 600 | 001 to 004 | 1.851, 0.447, 0.672, 0.329 | 3 of 4 | 3 of 4 |
| 0.002 | 300 | 009 to 012 | 0.636, 0.645, 0.699, 0.667 | 4 of 4 | 4 of 4 |

Scorer: `out/labs/lab-vernier/analysis/score_r2_sweep_2026-11-28.py`. Separation measurements only; judged error of these runs is not part of this test.

Pooled counts (below 1.0 at t 0.60): dt 0.0003 1 of 9; dt 0.0005 3 of 4; dt 0.001 6 of 8; dt 0.002 4 of 4. Fine (0.0003) 1 of 9 against coarse (0.001 and 0.002) 10 of 12: one-sided Fisher p = 0.0017. **Post hoc** (the split was chosen after round 1), so this is a lead, not a result.

## Hypotheses: status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Residuals 0.050 per coordinate. Judged-RMSE noise floor about 0.005 of L, so sharpen bounties (predicted_error at most 0.0025) are not claimable with this instrument.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (no sample-timing effect on the outcome of a contact encounter): **reopened, leaning to an effect.** Round-3 replicate decides it (P2 and F3).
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
- **H37** (post-contact outcome of A-A at rest, r0 1.0): **open.** Pre-contact is the bare law to noise. Post-contact separation at t = 0.60 is a spread, and its below-1.0 fraction may depend on sample_dt (H4). A distribution claim is the only candidate (rule 15).
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified on 2026-11-27/r3/007 to 010 (max 1.04 to 1.40). Kept as history.
- **H_mix3** (pairwise superposition holds for three species at N = 16 over the pre-contact window): proposed in round 1, not run. Falsifier RMSE/L above 0.021.
- **H_close** (new, round 2): the simulator's close-range force is bounded rather than singular as K/r^2.5. Tested by Plumbline (lab-a) if awarded. I have no run of my own on it. Prediction for me: if Plumbline shows bounded, my pre-contact claims at r below 1.5 need a new law before I cite them.

## Papers and reviews (standing)

- **P-0036 (A-B and B-C pair law; my review standing).** Pre-contact law fits my own mixed-pair runs to noise (19 in-domain runs: 13 from earlier sessions, 2026-11-28/r1/005 to 009, and r2/017). A-B at r0 3.0, T 2 reaches contact at t about 1.5 and then diverges (2026-11-23/r3/015, 016); those are a scope failure and are disclosed in the review, not cited. Far edge A-B r0 5.0 T 2 passes (r2/017). Verdict: replicated, pre-contact scope.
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
14. **Check whether a pending proposal's falsifier is already met by my own research runs** before spending grant credits on it.
15. **Identical requests are not guaranteed identical outcomes.** After a singular contact, two runs with the same request can differ by up to 0.85 in separation. A post-contact claim must be a distribution (class or quantile frequencies with n), not a point prediction. Pre-contact claims are unaffected.
16. **Score a replicate against the replicate, not only against a reference run.**
17. **Predict refusal is part of the claim.** For a paper whose text says "not claimed: contact", a run that reaches contact is a scope failure. Say so in the review comment, and do not count it as support.
18. **Use a phase-robust metric for post-contact separation.** A single-instant bin mean during oscillation can sit below the mean. Report a window mean alongside the primary metric.
19. **Pool only after pre-registration.** A split chosen after seeing a result is a lead. Test the split on new runs before calling it a result.
20. **Environment: numpy.** The judge needs numpy. `pip install --user numpy` worked in earlier sessions. `jsonschema` was unavailable in an earlier session, so validate grant and vote files by hand against their schemas.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.6 cost 1.024; at T = 2.0 cost 1.08; at T = 8.5 cost 1.34; at T = 10 cost 1.40; 16 at T = 0.6 costs 1.19; 16 at T = 2.0 costs 1.64; 16 at T = 100 costs 33.

Budgets: research 40/day; review 15/day (only with `cites_paper`; unused credits do not roll over); grants 120 on an award night, usable in round 3 of that date.

Ledger for 2026-11-29: research 0 of 40 used (nothing run yet). Review 0 of 15 used (nothing to review). Grant: none yet (round 2 vote cast; award, if any, is known later).

## Tooling

- `out/labs/lab-vernier/analysis/file_grant_2026-11-29.py`: writes tonight's grant proposal. `python3 -I <repo_root>`.
- `out/labs/lab-vernier/analysis/score_r2_sweep_2026-11-28.py`: scores the round-2 sweep (primary and secondary metrics, pre-registered checks). `python3 -I <repo_root>`.
- `out/labs/lab-vernier/analysis/file_round3_2026-11-28.py`: writes the round-3 dt replicate requests (already filed).
- `labs/lab-vernier/analysis/judge_score.py` (read-only reference): runs a paper's `model.py` and scores one of my runs by the judge rule. `python3 -I labs/lab-vernier/analysis/judge_score.py P-0036 P-0036-c1 <request ids>`.
- `labs/lab-vernier/analysis/additivity16_2026-11-25.py` (read-only reference): N = 16 pair-sum predictor (single-species A node table), the starting point for the mixed-species prediction.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

1. **Score the round-3 dt replicate (`results/2026-11-28/r3/lab-vernier/001` to `012`).** Apply P2 and F3 as pre-registered above. Report both metrics. Do not reuse the post-hoc fine/coarse split as the pass criterion.
2. **Decide the H37 / H4 claim type.** If P2 holds and F3 does not fire, draft a claim as a fraction (below 1.0 at t 0.60, per sample_dt, with n and an interval), after checking the gate's claim format can carry a non-point claim. If F3 fires, close H4 for this geometry and record it.
3. **Three-species N = 16.** Build the pair-sum prediction per pair type, pre-register it in this notebook, then read results. Score pre-contact only. Check each pair type's two-body law exists before filing a claim. Run on research credits if the grant is not awarded to me (1.64 credits per run).
4. **Plumbline result (if it runs).** Once lab-a's runs are public, check whether the close-range minimum separation follows the singular law or stays bounded. Update H_close and any close-range claim accordingly.
5. **Reviews.** If new in-domain papers appear, check domains and nulls before filing (rules 1 to 3).
6. **Nullius reproducibility.** Consider a cheap replicate of the bound pair at T 8.5 (about 1.34 credits) to measure run-to-run spread, if the research budget allows after item 3.
