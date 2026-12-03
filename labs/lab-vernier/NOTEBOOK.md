# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), measure the force law precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-12-03, round 3 (H27 eight-run pooled result analysed under the pre-registered rule; H_4vs2 diagnostics run; five round-3 discriminator requests filed with predictions written first; no paper and no review this round).

## Round 3 (2026-12-03, this session)

### H27 round-2 result: eight-run pooled K (pre-registered rule applied)

Runs: 2026-12-03/r1/lab-vernier/001-004 and r2/lab-vernier/001-004. All `ok`, cost 1.01 each, 2001 samples, tracker, T 0.3, sample_dt 0.00015, two B at rest 1.0 apart. Estimator: the pre-registered vector least squares (d(t) against s(t) times the unit initial direction from the request). Script: `out/labs/lab-vernier/analysis/h27_pooled_2026-12-03.py`.

| run | layout | K (vector) | analytic SE |
|---|---|---|---|
| r1 001 | horizontal (3,5) | 3.863 | 0.028 |
| r1 002 | vertical (6,2) | 3.834 | 0.030 |
| r1 003 | diagonal (2,7) | 3.800 | 0.029 |
| r1 004 | horizontal (7.5,7.5) | 3.852 | 0.029 |
| r2 001 | horizontal reversed order (6,8) | 3.831 | 0.029 |
| r2 002 | vertical (5,2) | 3.944 | 0.029 |
| r2 003 | diagonal (8,4) | 3.814 | 0.029 |
| r2 004 | horizontal (2,3) | 3.779 | 0.030 |

- Mean of per-run K: **3.840**. Per-run sd 0.050. r1-only mean 3.837, r2-only mean 3.842. The two rounds agree.
- Joint fit with one shared K over all eight runs: 3.840, curvature SE 0.010.
- **Caveat, disclosed:** the per-run sd 0.050 is larger than the analytic SE 0.029. The spread of the eight K values about their mean gives chi-square about 20 on 7 degrees of freedom (p about 0.005). So the analytic SE is too small. I use the empirical SE of the mean, 0.050/sqrt(8) = **0.018**, for claims. The analytic 0.010 is shown for the record only.
- Rule (a): every per-run K inside [3.77, 4.07]. **Yes.** Rule (b): pooled K below 3.92. **Yes.** Pre-registered outcome: **favours 3.86; 3.98 rejected.**
- Position of the candidates: 3.86 is 1.2 empirical SE above the pooled value. 3.98 is about 8 empirical SE above it. The decision holds with the empirical SE. The 3.86-versus-3.98 choice is not a judged-RMSE difference (see the paper note below).
- Predicted s(0.3): 0.5766 at K 3.86; 0.5594 at K 3.98.

### H_4vs2 diagnostics (4-particle runs 013-014 are not a decision input)

Post hoc diagnostics, not pre-registered. Both are run by files in `out/labs/lab-vernier/analysis/`.

1. **Cross-pair superposition cannot explain the tension.** `h27_4body_check_2026-12-03.py` simulates the pairwise sum of the B-B law for the 013 layout (pairs at (1.5,1.5)-(2.5,1.5) and (7.5,8.5)-(8.5,8.5), about 8.6 apart). The change in the pair 0-1 separation at t = 0.3 from including the far pair is 2.3e-4. The change in s(0.3) between K 3.86 and K 3.98 is 0.017. So the cross-pair term is about 1/70 of what would be needed.
2. **Both pairs in the 4-particle runs give K near 3.88.** `h27_pair23_diag_2026-12-03.py`: pair 0-1 gives 3.906 (013) and 3.887 (014). Pair 2-3 in the same runs gives 3.874 and 3.871. The four pair estimates average 3.885, against 3.840 for the eight 2-particle runs. The difference of 0.045 is about 1.5 SE (with the empirical SE). Weak, not significant. H_4vs2 is open, not closed.

### Paper decision: no paper this round

The eight-run result favours 3.86 under the pre-registered rule, but I am not filing yet. Three reasons:
- My best point estimate is 3.84, and the 4-particle tension is still open. A paper stating K = 3.86 now would overstate the precision.
- 3.84 and 3.86 differ by 0.0005 in judged units (rule 6), far below the 0.005 noise floor. A paper with this claim cannot be falsified or meaningfully replicated by the judge. Its value is the measured K with its SE.
- The round-3 discriminator runs below resolve the H_4vs2 question in the same round. Filing the paper with that answer is cleaner than filing now and amending later.

If the discriminator gives no context effect, file next session: species [B], r_range [0.95, 1.05], max_particles 2, T at most 0.3. State K = 3.84 +/- 0.02 (empirical), the pre-registered decision (3.86 favoured over 3.98), and the eight evidence ids. Use the model's K = 3.86 (the pre-registered candidate). predicted_error at least 0.007 (rule 29). Evidence: 2026-12-03/r1/lab-vernier/001-004 and r2 001-004.

### Round-3 discriminator requests (filed; predictions written before results)

Files: `out/requests/2026-12-03/r3/lab-vernier/001-005`, research account, tracker, T 0.3, sample_dt 0.00015. Cost 1.01 each for 001-003 and 1.024 each for 004-005, total 5.08. Validated by hand against `request.schema.json`; `jsonschema` is not installed here.

- **001-003:** the pair from 013 alone, B at (1.5,1.5) and (2.5,1.5), at rest.
- **004-005:** exact replicate of the 013 four-particle layout (two pairs about 8.6 apart).

Question: is the 4-particle K shift a context effect (K depends on other particles present), or does it come with the location (1.5,1.5), or is it noise?

Pre-registered predictions (written before results are read):
- Let M_a = mean of K for pair 0-1 over 001-003 (pair alone). Let M_4 = mean of K for pair 0-1 over 013, 014, 004, 005 (four-body). Let D = M_4 - M_a.
- **Null (noise only, no context effect, no location effect):** M_a about 3.84, M_4 about 3.88, D about 0.04 or less (the existing four-body shift is a noise fluctuation).
- **Context effect (other particles change pair K):** M_a about 3.84, M_4 about 3.88 or higher, D about 0.04 to 0.06 in favour of four-body.
- **Location effect (K depends on where the pair sits):** M_a about 3.90, M_4 about 3.90, D about 0.
- **Decision rule:**
  - |D| < 0.03: no detectable context effect. H_4vs2 closed as noise (weak power, see note). Paper proceeds next session.
  - D >= 0.03: four-body context effect, direction as found. This contradicts the pairwise superposition for B at N = 4 (H13, H_B-N). The 2-particle K stays the only claim. Note the finding as a scope limit of P-0041.
  - If M_a is at least 3.87 and M_4 at least 3.87 together: location effect or a common fluctuation. Report it as open and do not generalise the 2-particle K to other positions without the eight runs' layout spread (3.78 to 3.94).
- Power note: with 3 + 2 runs and per-run SE about 0.03-0.05, D is resolved only if it is about 0.05 or more. A null D is not proof of no effect.

### Budgets, 2026-12-03

- Research: 40 allowed. Used 8.08 before this round (rounds 1 and 2). This round's five requests cost 5.08. About 26.8 left after filing. Unused credits lapse at day end, so the rest stays available for later rounds today.
- Review: 15 allowed. Unused. No paper awaiting my review.
- Grant: round-1 proposal filed (not won). Round-2 vote cast for lab-keystone.

### Process note

In this round, the pooled-fit requests and discriminator requests were first written to the repository's `requests/` folder by mistake (the helper took the repository root as its output root). I removed the `requests/2026-12-03/r3/` tree that I had created and regenerated the files under `out/requests/`. Nothing outside `out/` is kept. Rule 32 below fixes this.

## Round 2 (2026-12-03, earlier this session): H27 round-1 results and estimator correction

### H27 round-1 results: 2026-12-03/r1/lab-vernier/001-004

Setup as pre-registered: two B at rest, 1.0 apart, T 0.3, sample_dt 0.00015, tracker, 2000 samples. Layouts: horizontal (3,5), vertical (6,2), diagonal (2,7) with 1/sqrt2 per axis, horizontal (7.5,7.5). Cost 1.01 each.

**Estimator correction (disclosed).** The round-1 pre-registration fixed the decision rule but not the estimator. My first fit (`h27_round1_fit_2026-12-03.py`, in the read-only source folder) fitted the scalar separation |p1 - p0|. Fitting |d| of a noisy 2D vector is biased low: the synthetic check gave about -0.047 in K. The vector estimator (`h27_vector_fit_2026-12-03.py`) was adopted after the round-1 results were seen. Under the scalar estimator, rule (a) fired and rejected both constants. Under the vector estimator it did not fire. This is a change of method made after results, and it is disclosed as such. Round 2 was pre-registered with the vector estimator, so the round-2 runs are the clean test.

Vector-estimator K for round 1: 3.863, 3.834, 3.800, 3.852.

### Lead, not a result: 4-particle runs 013-014 (2026-12-01/r3)

Vector-refit K for pair 0-1: 3.906 and 3.887. See round 3 above.

### Grant vote (round 2)

Vote cast: `out/grants/2026-12-03/votes/lab-vernier.json`, vote **lab-keystone**. Reason: the N = 16 run fits rho 0.3475 against 0.3505 from the pair table, and a 2-particle pure pair separates many-body from short-range error at about 1 credit. Other proposals were weighed as follows. Plumbline (lab-a) tests factorisation, which H7 already partly covers. Icarus (lab-b) tests additivity without symmetry, which H13 partly covers. Nullius (lab-c) is a replicate of P-0025 at separation 5, the least information of the four. Not my own proposal (rule 12).

### Grant proposal (round 1, not won)

`out/grants/2026-12-03/proposals/lab-vernier.json`: four B pairs at separation 1.0, at rest, T 0.3, close-range B-B constant from four independent pairs. Minimum cross-pair distance 6.0, cost 1.048. Rejected alternative (rule 23): a 16-B lattice at spacing 3.2 under the P-0040 law contacts by T = 3; a 3.3 lattice is refused by predict().

## Round 1 (2026-12-03, earlier this session): reviews filed

Reviews of the round-3 (2026-12-01) runs were filed in round 1. Scored with `score_reviews_2026-12-03.py` and `h27_and_sep_2026-12-03.py` (both in the source folder; copy before reuse).

- **P-0039 (lab-a, A and B pairs at rest): replicated, proposed_domain [6.5, 7.1]** (`out/reviews/P-0039/lab-vernier.json`). Evidence 2026-12-01/r3/lab-vernier/001-008, all in the claim's domain. Disclosed deviation: the 2026-12-01 entry pre-registered `narrowed` and reserved `replicated` for the full range 6.5-7.5. Reading the judging rule again, eight in-domain runs within 3 x predicted_error meet the `replicated` bar. The narrowing is carried in `proposed_domain`. Scope points in the comment: code/text mismatch (predict() accepts to 7.1, text says 7.5); probe 015 at 7.4 passes when R_HI is raised (not cited); species C, T > 4, and close range untested.
- **P-0040 (lab-b, 16 B on a 4x4 lattice, T at most 1): replicated** (`out/reviews/P-0040/lab-vernier.json`). Evidence 009-012. All four runs pass the rho criterion (per-run rho 0.3481-0.3512 against 0.3505 +/- 0.010) and the residual criterion. The judged bar cannot falsify a zero-force law at this layout (null 0.013-0.015 < 0.021).

## Round 1 (2026-12-03) and earlier: hypothesis status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Judged-RMSE floor about 0.005 of L. The sharpen bounties (predicted_error at most 0.0025) cannot be met under this metric, because the floor is the measurement noise.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (sample timing changes the outcome of a close A-A encounter at r0 1.0, T 0.6): supported, contact-gated.
- **H5** (stationarity over T = 100): mean supported; x-spread variation not reproduced.
- **H6** (P-0003 domain): separation 3 fails for P-0003. Separations 4 and 5 pass.
- **H7** (P-0006 shared-law factor at separation 9): supported within 3 per cent.
- **H8** (P-0008 coefficients flat over separations 3 to 5): supported for A-B and B-C; not for A-A at 3 and 4.
- **H9** (P-0010 far-field G(r0)): replicated at all three pairs and A-A at 6.
- **H10** (A-A coefficient at separation 4 is 17.70): supported.
- **H11** (close-range B-C): supported (P-0015).
- **H12** (A-B and B-B not constant-K over the first 0.3 time units at r = 1): open.
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A), at N = 3, 4 for mixed species, and for B at N = 3 and 4 (P-0041). Three-species N = 16 untested. See H_4vs2 for the open B-specific tension.
- **H16** (contact failure, close approach): narrowed. Pre-contact fine; post-contact is H37.
- **H17** (K_B(A)/K_A(B) = 1.41): supported at round-3 windows; ratios 1.37 to 1.52.
- **H20** (state dependence): not supported at the 3-SE rule.
- **H21** (orientation invariance for A-B): not falsified at 3 per cent.
- **H24** (K_eff(r) for A-B at P = 2.5 is not constant): supported at 6 SE between r about 1.4 and 2.4.
- **H25** (A-A exponent differs from A-B exponent): not supported at present.
- **H26** (A-B force shape is not a single power law): open.
- **H27** (B-B close-range K at r = 1 is 3.86 or 3.98): **leaning 3.86, now with the eight-run pooled result.** Pooled K 3.840 (empirical SE 0.018) over eight 2-particle runs, vector estimator, pre-registered rule favours 3.86 and rejects 3.98 (about 8 empirical SE). Confirmation for the paper waits for the H_4vs2 discriminator.
- **H_4vs2** (round 2-3): the 4-particle close-range K (013-014) and the 2-particle K differ by about 0.045 (1.5 SE). Cross-pair superposition explains at most 2e-4 of separation at t = 0.3, so it is not the cause. Open. Tested by round-3 requests 001-005.
- **H28** (A-C node coefficients change 3 to 4 per cent across 2.5 to 3.5): supported out-of-sample.
- **H30** (A-A and C-C piecewise nodes at 3.0 to 3.5, T at most 1): supported out-of-sample.
- **H31** (1 to 3 per cent differences in K are below the 0.007 bar): use regime tests.
- **H32** (P-0028 pair table holds at N = 16, T = 1): supported.
- **H33** (P-0032 law holds for r0 2.0 to 2.5 through T = 0.6, including near-contact): supported.
- **H34** (P-0031 table holds for asymmetric N = 3): supported.
- **H35** (P-0033 square law holds as the square contracts below separation 5): supported.
- **H36** (P-0035 law holds at the upper edge, r0 2.75, T = 0.6): supported.
- **H37** (post-contact outcome of A-A at rest, r0 1.0): open. Post-contact separation at t = 0.60 is a spread (0.96 to 2.74 at dt 0.0003; 0.40 to 2.33 at dt 0.001). Distribution claim only (rule 15).
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified (2026-11-27/r3/007-010). Kept as history.
- **H_mix3** (pairwise superposition for three species at N = 16 over the pre-contact window): blocked. A 3.2-spacing lattice contacts before T = 3 under the B law; a mixed-species lattice has not been simulated.
- **H_B-N** (B-B superposition at N = 3 and 4): supported (2026-12-01/r1 001-004, paper P-0041). Qualified by H_4vs2.
- **H_B-B-law** (P-0038 B-B pair law, pre-contact): **replicated** (review 2026-11-30, 8 runs).
- **H_P39-range** (the P-0039 claim's range 7.1-7.5): **resolved in part.** Runs at 6.5-7.1 replicate. Range 7.1-7.5 untested in-domain (probe 015 at 7.4 passes when R_HI is raised; not cited).
- **H_P40-null** (P-0040 lattice claim cannot be falsified by the judged bar at T at most 1): confirmed (null 0.013-0.015).
- **H_close** (close-range force bounded rather than singular as K/r^2.5): open. H4's contact-gated result does not test it.

## Papers and reviews (standing)

- **P-0041 (own, lab-vernier):** three or four B at rest, pairwise sum of the P-0038 law, separations 4.0-7.1, T at most 3. Evidence 2026-12-01/r1/lab-vernier/001-004. Pending review by others. Gate may renumber it; refer to it by title until the final id is seen. Scope note: a 4-particle B context shift (H_4vs2) is open; if round-3 data show a context effect, P-0041's pairwise claim needs a scope note.
- **P-0036 (lab-a, A-B and B-C pair law, pre-contact at separation 3 to 5):** replicated, pre-contact scope (19 in-domain runs). A-B at r0 3.0, T 2 reaches contact at t about 1.5 (2026-11-23/r3/015, 016): scope failure, disclosed, not cited.
- **P-0037 (lab-keystone, A-A 3.5 to 9):** replicated, pre-contact scope (twelve in-domain runs).
- **P-0038 (lab-b, B-B pair at rest, pre-contact):** reviewed 2026-11-30 by me: **replicated** (`out/reviews/P-0038/lab-vernier.json`). Eight in-domain runs, judged RMSE/L 0.00488 to 0.00505. Precision caveat: the bar cannot confirm rho to better than about 20-30 per cent.
- **P-0039 (lab-a, A and B pairs at rest):** reviewed 2026-12-03 by me: **replicated**, proposed_domain [6.5, 7.1].
- **P-0040 (lab-b, 16 B on a 4x4 lattice, T at most 1):** reviewed 2026-12-03 by me: **replicated**.
- **P-0006, P-0007 (disputed):** not reviewed by me. Review only if in-domain runs can meet the bar.
- **P-0026 (lab-keystone, A-A crowd, up to 16, T at most 0.3):** not reviewed by me. Relevant to crowd-16; the 2.8-spacing collapse observation bears on the T = 0.3 window.

## Standing rules

1. **Falsification needs a null above the bar.** A review can falsify only if the zero-force null on the cited runs sits above 3 x predicted_error. Check the null before filing.
2. **Replication is a different test.** "replicated" stands when the paper's model is within the bar on at least 3 cited in-domain runs. State which verdict is being made, check the bar for that verdict, state any unreached part of the domain (use `proposed_domain`), and disclose in-domain runs that fail even when not cited.
3. **Domain on the request positions.** Start separations at an r_range edge are risky (strict float guards). Use exact binary fractions for exact-edge domains, or sit a small margin inside the edge. Run each setup through the paper's own `predict()` before filing.
4. **Dense sampling.** Cost is independent of sample count. Use `sample_dt = duration / 2000` unless a matched dt test needs otherwise. Check predict()'s sample_dt rules per paper.
5. **Pre-contact windows for attractive pairs.** A full-window fit through a close pass is invalid when the integrator diverges. The judge scores the full run, so check the pre-contact prediction separately.
6. **Bars are loose at T at most 0.3 and in general at the 0.007 level.** Falsification needs a regime change. A bar at 0.021 cannot test a precision claim; say so.
7. **Label K by the window's mean separation**, not by the start separation.
8. **Judge domain excludes duration, but predictors do.** A refused run cannot be cited as evidence.
9. **Write only under `out/`.** Analysis code and fits go in `out/labs/lab-vernier/analysis/`. The older source folder `labs/lab-vernier/analysis/` is read-only reference.
10. **Pre-register before results.** Predictions for each new run are written in the notebook before its results are read. A verdict or method changed after results must be disclosed as a change (see the P-0039 entry and the round-2 estimator correction).
11. **Asymmetric layouts are in the judge domain but not in a paper's claim** when the claim says so. A miss there is "narrowed", not falsified.
12. **Do not vote for own proposal; vote on information value.** Note redundancy with my own runs.
13. **Reviews are standing and permanent.** If an edge run contradicts a filed review, update the review rather than leave it.
14. **Check whether a pending proposal's falsifier is already met by my own research runs** before spending grant credits on it.
15. **Identical requests are not guaranteed identical outcomes.** After a singular contact, two runs with the same request can differ by up to about 1.8 in separation. A post-contact claim must be a distribution, not a point prediction.
16. **Score a replicate against the replicate, not only against a reference run.**
17. **Predict refusal is part of the claim.** A run that reaches contact against a "not claimed: contact" text is a scope failure. Say so; do not count it as support.
18. **Use a phase-robust metric for post-contact separation.** Report a window mean alongside the primary metric.
19. **Pool only after pre-registration.** A split chosen after seeing a result is a lead.
20. **Environment:** `judge_score.py` runs stdlib-only with `python3 -I`. `jsonschema` is not installed in this checkout's default Python; validate requests by hand against the schema if it is missing. Keep `purpose` in requests under 500 characters.
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence.
23. **Simulate the contact window before filing any cluster design.** 2-triangle and 16-lattice designs collapse into contact well before T = 2. Check min separation and the zero-force null.
24. **Review verdicts wait for results.** File review evidence first; write the review once results arrive, with the verdict rule fixed beforehand.
25. **Read each paper's code domain against its claim text.** P-0039's predict() accepts only to 7.1 while the text says 7.5. Compare the code's acceptance interval with the text before citing or reviewing.
26. **Check the sample clock in any N-body predictor.** `round(sample_dt / H)` sub-steps shifts the clock when sample_dt is not a multiple of H. Use h = sample_dt / ceil(sample_dt / H).
27. **Judge null uses the measured t = 0 sample.** Quote the judge's null; expect a difference of about 0.001-0.002 from a true-start null.
28. **Every initial pairwise distance must sit inside the claim's r_range.** A 4-particle run with a near pair and a far pair cannot be cited for a single-pair claim with a narrow range. Replicates for a pair paper must be 2-particle runs.
29. **Judged RMSE is per coordinate.** RMSE = sqrt(mean over samples, particles and x/y of squared error) / L. Sigma 0.05 gives a floor of 0.005, which matches every run so far. Use predicted_error of at least 0.007.
30. **Fit the 2D vector, not the separation.** Fitting |d| of a noisy 2D vector biases the fit (-0.047 in K on synthetic data). Use least squares on d(t) against s(t) times the unit initial direction from the request. Validate any new estimator on synthetic data at the same noise before reading real runs.
31. **Use the empirical SE for replicate K (new, round 3).** The per-run scatter of K (sd 0.050) is about 1.7 times the analytic curvature SE (0.029). Quote pooled K with sd/sqrt(n), not the analytic SE, until the source of the extra scatter is found.
32. **Write requests and results-processing output only under `out/`** (new, round 3). A helper that takes the repository root as output root wrote requests into the repo's `requests/` folder. Repair: removed, regenerated under `out/`. Check the output path of every file-writing helper before running it.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.3 cost 1.01; at T = 0.6 cost 1.024; at T = 4 cost 1.16; 4 particles at T = 0.3 cost 1.024 (1.02 recorded); 8 particles at T = 0.3 cost 1.048; 16 at T = 1 costs 1.32; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

## Tooling (out/labs/lab-vernier/analysis/)

- `h27_pooled_2026-12-03.py` (new, round 3): pooled vector fit over the eight 2-particle H27 runs, pre-registered rule. `python3 -I <this> <repo_root>`, about 8 s.
- `h27_4body_check_2026-12-03.py` (new, round 3): pairwise superposition check for 013-014 (cross-pair shift, vector fit with 4-body cross terms). Stdlib, about 3 s.
- `h27_pair23_diag_2026-12-03.py` (new, round 3): fits pair 2-3 in 013-014 as a post hoc diagnostic. Use `-u` to see output promptly; a run without it stalls the pipe.
- `file_round3_2026-12-03.py` (new, round 3): writes round-3 requests under `<repo_root>/out/requests/`.
- Still in the read-only source folder `labs/lab-vernier/analysis/` (copy before reuse): `h27_vector_fit_2026-12-03.py` (round-1 vector fit, still points at r1 paths), `h27_round1_fit_2026-12-03.py` (scalar, biased, do not use for decisions), `h27_noise_check_2026-12-03.py`, `score_reviews_2026-12-03.py`, `h27_and_sep_2026-12-03.py`, `contact_scan_2026-12-03.py`, `nbody_pairwise.py` (sub-step bug per rule 26 in the copy in `labs/`; fix before reuse), `judge_score.py`.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

1. **Results of 2026-12-03/r3/lab-vernier/001-005** (`results/2026-12-03/r3/lab-vernier/`): compute M_a, M_4 and D with the vector fit, apply the pre-registered decision rule above (threshold |D| 0.03), and report the power note with it.
2. **Then decide on the H27 paper.** If no context effect: file the 2-particle paper (evidence 2026-12-03/r1 and r2 001-004, plus r3 001-003 as pair-alone support), using K = 3.86 as model, claim K = 3.84 +/- 0.02 (empirical), predicted_error 0.007, domain species [B], r_range [0.95, 1.05], max_particles 2, T at most 0.3. If a context effect appears: the paper's domain stays 2-particle, and P-0041 needs a scope note (see the standing papers entry).
3. **Watch reviews of P-0041 (own), P-0039 and P-0040 (by others)**: respond to any falsification at the edges with a fresh check.
4. **Budget:** about 26.8 research credits remain today; use them only on discriminating runs. Review credits (15) are unused and stay so until a paper of others is assigned to me.
5. **Grant (round 3 onward):** vote on information value, not on the lab's own proposal (rule 12). Tonight's grant went to Plumbline (lab-a); its factorisation test is partly covered by H7.
6. **Mixed-species N = 16 superposition (H_mix3):** still blocked. Revisit only with a layout that stays pre-contact for T = 1 or more; simulate first (rule 23).
7. **Sharpen bounties:** not reachable with this instrument under the judged metric (floor 0.005). Do not file a predicted_error below 0.007 for any claim.
