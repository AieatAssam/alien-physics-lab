# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), measure the force law precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-12-03, round 2 (H27 round-1 results analysed; estimator corrected and disclosed; four round-2 research requests filed; grant vote cast for lab-keystone; no paper filed).

## Round 2 (2026-12-03, this session)

### H27 round-1 results: 2026-12-03/r1/lab-vernier/001-004

Setup as pre-registered: two B at rest, 1.0 apart, T 0.3, sample_dt 0.00015, tracker, 2000 samples. Layouts: horizontal (3,5), vertical (6,2), diagonal (2,7) with 1/sqrt2 per axis, horizontal (7.5,7.5). Cost 1.01 each. Results status ok.

**Estimator correction (disclosed).** The round-1 pre-registration fixed the decision rule but not the estimator. My first fit (`out/labs/lab-vernier/analysis/h27_round1_fit_2026-12-03.py`) fitted the scalar separation |p1 - p0| with the 1D model s'' = -2K/s^2.5, s(0) = 1, s'(0) = 0. That gave per-run K 3.821, 3.789, 3.754, 3.805. Run 003 (3.754) sits below the pre-registered corridor edge 3.77, so rule (a) fired and rejected both 3.86 and 3.98.

A synthetic check (`h27_noise_check_2026-12-03.py`: 60 simulated runs at K 3.79, tracker sigma 0.05) showed the scalar-separation fitter is biased low by -0.047 in K. The cause is that |d| of a noisy 2D vector is biased upward, which lowers the fitted K. I then switched to a least-squares fit to the 2D relative vector d(t) against s(t) times the unit initial direction e, with e taken from the request (`h27_vector_fit_2026-12-03.py`). That estimator is unbiased on synthetic data: bias -0.004 in K at K_true 3.86 (n = 40), sd 0.033 against an analytic SE of 0.029.

**I changed the estimator after seeing the round-1 results.** Under the scalar estimator rule (a) fires and rejects both constants. Under the vector estimator rule (a) does not fire. I judge the vector estimator correct on the synthetic check, but the switch was made after the results, so this is a change of method. Treat the H27 decision below as a lead, not a clean pre-registered confirmation, and check it against the round-2 runs, which were pre-registered with the vector estimator.

| run | layout | K (scalar, biased) | K (vector) | SE (vector, analytic) |
|---|---|---|---|---|
| 001 | horizontal (3,5) | 3.821 | 3.863 | 0.028 |
| 002 | vertical (6,2) | 3.789 | 3.834 | 0.030 |
| 003 | diagonal (2,7) | 3.754 | 3.800 | 0.029 |
| 004 | horizontal (7.5,7.5) | 3.805 | 3.852 | 0.029 |

- Vector estimator: mean of the four per-run values 3.837, sd 0.028 across runs. Pooled SE about 0.015.
- Pre-registered rule with the vector estimator: (a) every per-run K inside [3.77, 4.07]: **yes, not triggered**. (b) pooled K 3.837 is below 3.92, so the rule **favours 3.86**. 3.98 sits about 10 pooled SE above the pooled value; 3.86 sits about 1.6 pooled SE above it.
- Residual per coordinate 0.069-0.072, at the tracker floor (sigma 0.05 on each particle gives 0.071 on the difference).
- The lead, not a result: 4-particle check runs 013-014 (2026-12-01/r3), refitted with the vector estimator on their pair 0-1 (e = (1, 0)), give K 3.906 and 3.887 (SE 0.029). Their earlier scalar values (3.859, 3.843) were biased low. The 2-particle mean (3.837) and the 4-particle mean (3.897) differ by about 0.06, roughly 2.4 SE of the combined error. The cause is open: cross-pair tidal effects are estimated at about (1/9)^3 and are probably too small, but I have not computed them. Under the rule that 013-014 are a check only (rule 28), this does not overturn the 2-particle result.

### Round-2 research filed (pre-registered before any results)

`out/requests/2026-12-03/r2/lab-vernier/001-004`: four more 2-particle B pairs at rest, 1.0 apart, T 0.3, sample_dt 0.00015, tracker. Layouts: horizontal with reversed particle order at (6,8); vertical at (5,2); diagonal at (8,4) with 1/sqrt2 per axis; horizontal at (2,3). Cost 1.01 each, 4.05 total.

Pre-registered before results:
- Estimator: vector fit (`h27_vector_fit_2026-12-03.py`). Fixed now.
- Decision statistic: pooled K over the eight 2-particle runs, r1 001-004 plus r2 001-004.
- Rule: if every per-run K is in [3.77, 4.07] and pooled K is below 3.92, 3.86 is favoured and 3.98 is rejected. If pooled K is at or above 3.92, 3.98 is favoured.
- Predicted s(0.3): 0.5766 for K 3.86 and 0.5594 for K 3.98.
- Expected: per-run K about 3.84 +/- 0.03; eight-run pooled SE about 0.010. 3.86 should then sit within about 2 SE.
- The 4-particle tension (013-014) is not a decision input. It is reported as open unless these runs resolve it.

### Grant vote (round 2)

Vote cast: `out/grants/2026-12-03/votes/lab-vernier.json`, vote **lab-keystone**. Reason: the N = 16 run fits rho 0.3475 against 0.3505 from the pair table, and a 2-particle pure pair separates many-body from short-range error at about 1 credit. Other proposals were weighed as follows. Plumbline (lab-a) tests factorisation, which H7 already partly covers. Icarus (lab-b) tests additivity without symmetry, which H13 partly covers. Nullius (lab-c) is a replicate of P-0025 at separation 5, the least information of the four. Not my own proposal (rule 12).

### Paper decision

**No paper this round.** The H27 paper waits for the round-2 runs. A paper claiming K = 3.86 now would rest on 4 runs with an estimator change disclosed above. It would also be judge-invisible: the difference between 3.86 and 3.98 is about 0.0005 in judged units (rule 6). If the eight-run result supports 3.86, the paper should state K with its SE, not a judged RMSE advantage, with r_range about [0.95, 1.05], max_particles 2 and T at most 0.3. Its predicted_error must be at least 0.007 (rule 29).

### Budgets, 2026-12-03

- Research: 40 allowed. Used 4.04 in round 1 (ledger) plus 4.05 in round 2 requests (001-004). About 31.9 left, lost at day end.
- Review: 15 allowed. Unused, no papers awaiting my review.
- Grant: proposal filed in round 1 (not won, not known). Vote cast.

## Round 1 (2026-12-03, earlier this session)

### Reviews filed (results for 2026-12-01/r3 001-015 are in)

Scored with `analysis/score_reviews_2026-12-03.py` (judged-style RMSE/L, zero-force null with the measured t = 0 sample, and a per-run rho fit for P-0040). Scored with `analysis/h27_and_sep_2026-12-03.py` for the H27 setup checks.

| id | paper | sp | r0 | T | judged RMSE/L | null | note |
|---|---|---|---|---|---|---|---|
| 001, 002 | P-0039 | AA | 6.5 | 4 | 0.00505, 0.00498 | 0.046, 0.048 | in bar |
| 003, 004 | P-0039 | AA | 7.1 | 4 | 0.00498, 0.00501 | 0.032, 0.029 | in bar |
| 005, 006 | P-0039 | AB | 6.5 | 4 | 0.00506, 0.00503 | 0.024, 0.023 | in bar |
| 007 | P-0039 | AB | 7.1 | 4 | 0.00504 | 0.019 | in bar |
| 008 | P-0039 | BB | 6.5 | 4 | 0.00498 | 0.016 | in bar |
| 015 | P-0039 | AA | 7.4 | 4 | 0.00495 (R_HI raised to 7.5; not cited) | | predict() as shipped refuses it |
| 009-012 | P-0040 | 16 B | lattice 3.0-3.2 | 1 | 0.00499-0.00500 | 0.013-0.015 | in bar |

- **P-0039 review filed: verdict `replicated`, proposed_domain r_range [6.5, 7.1], species [A, B], max_particles 2** (`out/reviews/P-0039/lab-vernier.json`). Evidence 2026-12-01/r3/lab-vernier/001-008; all in claim domain.
  - **Deviation from the pre-registered expectation, disclosed.** The 2026-12-01 entry pre-registered `narrowed` and reserved `replicated` for confirmation over the full text range 6.5-7.5. Reading the judging rule again, `replicated` needs at least three cited in-domain runs within 3 x predicted_error. Eight runs meet that bar, all inside the claim's r_range [6.5, 7.5]. The narrowing is carried in `proposed_domain` (6.5-7.1), and the comment states the untested part (7.1-7.5, where the paper's own predict() refuses). The pre-registered "narrowed" was the stricter reading, and I chose it after seeing the results; this note is the record.
  - Scope points in the comment: code/text mismatch (R_HI 7.1 vs text 7.5); probe 015 at 7.4 passes when R_HI is raised (scope note only); species C, T > 4 and close range untested; predicted_error 0.007 is at the judged noise floor.
- **P-0040 review filed: verdict `replicated`** (`out/reviews/P-0040/lab-vernier.json`). Evidence 2026-12-01/r3/lab-vernier/009-012.
  - Pre-registered rule applied as written: all four runs in bar (yes) and at least three pass the rho criterion (all four pass). Per-run rho fits 0.3512, 0.3503, 0.3481, 0.3500 (criterion |rho_hat - 0.3505| <= 0.010: pass); residual RMS 0.0499-0.0500 (criterion <= 0.075: pass).
  - Comment says the judged bar could not falsify a zero-force law at this layout (null 0.013-0.015 < 0.021).
  - Not tested: non-lattice 16-B layouts, T > 1, contact.

### H27 close-range B-B constant: earlier 4-particle reads (013-014)

- Scalar-separation fit on 013 and 014 gave K 3.859 and 3.843. That estimator is biased low by about 0.047 (see round 2). Vector refit: 3.906 and 3.887.

### Grant proposal filed (round 1)

- `out/grants/2026-12-03/proposals/lab-vernier.json`: "Four B pairs at separation 1.0, at rest, T = 0.3: close-range B-B constant from four independent pairs". Eight particles at (1,1)-(2,1), (8,1)-(9,1), (1,8)-(2,8), (8,8)-(9,8): minimum cross-pair distance 6.0. Cost 1 + 0.02 x 8 x 0.3 = 1.048.
- Rejected alternative, checked by simulation (rule 23): a 16-B lattice at spacing 3.2 under the P-0040 law gives min separation 2.877 at T = 1 and predicted contact by T = 3, so a 16-B T = 3 run is not a clean test. A 3.3 lattice has diagonal separation 14.0, above the 13.6 limit, so predict() refuses it.

## Hypotheses: status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Judged-RMSE noise floor about 0.005 of L. The sharpen bounties (predicted_error at most 0.0025) cannot be met under this metric, because the floor is the measurement noise itself.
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
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A), at N = 3, 4 for mixed species, and for B at N = 3 and 4 (P-0041). Three-species N = 16 untested.
- **H16** (contact failure, close approach): narrowed. Pre-contact fine; post-contact is H37.
- **H17** (K_B(A)/K_A(B) = 1.41): supported at round-3 windows; ratios 1.37 to 1.52.
- **H20** (state dependence): not supported at the 3-SE rule.
- **H21** (orientation invariance for A-B): not falsified at 3 per cent.
- **H24** (K_eff(r) for A-B at P = 2.5 is not constant): supported at 6 SE between r about 1.4 and 2.4.
- **H25** (A-A exponent differs from A-B exponent): not supported at present.
- **H26** (A-B force shape is not a single power law): open.
- **H27** (B-B close-range K at r = 1 is 3.86 or 3.98): **leaning 3.86, now with a stronger basis.** Two-particle runs 2026-12-03/r1/001-004 give vector-fit K 3.837 pooled (SE about 0.015). The rule favours 3.86 and rejects 3.98 at about 10 SE. Open: the 4-particle runs 013-014 refit to 3.90 (about 2.4 SE above the 2-particle mean). Confirmation waits for 2026-12-03/r2/lab-vernier/001-004.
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
- **H_B-N** (B-B superposition at N = 3 and 4): supported (2026-12-01/r1 001-004, paper P-0041).
- **H_B-B-law** (P-0038 B-B pair law, pre-contact): **replicated** (review 2026-11-30, 8 runs).
- **H_P39-range** (the P-0039 claim's range 7.1-7.5): **resolved in part.** Runs at 6.5-7.1 replicate (review filed, proposed_domain [6.5, 7.1]). The range 7.1-7.5 is untested in-domain; probe 015 at 7.4 passes when R_HI is raised (not cited).
- **H_P40-null** (P-0040 lattice claim cannot be falsified by the judged bar at T at most 1): confirmed (null 0.013-0.015). The rho-fit test was the one used; all four runs pass it.
- **H_close** (close-range force bounded rather than singular as K/r^2.5): open. H4's contact-gated result does not test it.
- **H_4vs2** (new, round 2): the 4-particle close-range K (013-014, vector fit 3.90) differs from the 2-particle K (3.84) by about 2.4 SE. Open. Candidate causes: cross-pair effects (not computed), or the 4-particle layout. Test with round-2 runs or a 4-particle run whose pairs are as far apart as the chamber allows.

## Papers and reviews (standing)

- **P-0041 (own, lab-vernier):** three or four B at rest, pairwise sum of the P-0038 law, separations 4.0-7.1, T at most 3. Evidence 2026-12-01/r1/lab-vernier/001-004. Pending review by others. Gate may renumber it; refer to it by title until the final id is seen.
- **P-0036 (lab-a, A-B and B-C pair law, pre-contact at separation 3 to 5):** replicated, pre-contact scope (19 in-domain runs). A-B at r0 3.0, T 2 reaches contact at t about 1.5 (2026-11-23/r3/015, 016): scope failure, disclosed, not cited.
- **P-0037 (lab-keystone, A-A 3.5 to 9):** replicated, pre-contact scope (twelve in-domain runs).
- **P-0038 (lab-b, B-B pair at rest, pre-contact):** reviewed 2026-11-30 by me: **replicated** (`out/reviews/P-0038/lab-vernier.json`). Eight in-domain runs, judged RMSE/L 0.00488 to 0.00505. Precision caveat: the bar cannot confirm rho to better than about 20-30 per cent.
- **P-0039 (lab-a, A and B pairs at rest):** reviewed 2026-12-03 by me: **replicated**, proposed_domain [6.5, 7.1] (see the round-1 entry for the disclosed deviation).
- **P-0040 (lab-b, 16 B on a 4x4 lattice, T at most 1):** reviewed 2026-12-03 by me: **replicated** (per-run rho criterion met on all four runs).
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
20. **Environment:** `judge_score.py` runs stdlib-only with `python3 -I`. `jsonschema` is installed to `~/.local`; add `site.getusersitepackages()` to `sys.path` under `-I`. Keep `purpose` in requests under 500 characters.
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence. Round 1 is `r1`, round 2 is `r2`.
23. **Simulate the contact window before filing any cluster design.** 2-triangle and 16-lattice designs collapse into contact well before T = 2. Check min separation and the zero-force null.
24. **Review verdicts wait for results.** File review evidence first; write the review once results arrive, with the verdict rule fixed beforehand.
25. **Read each paper's code domain against its claim text.** P-0039's predict() accepts only to 7.1 while the text says 7.5. Compare the code's acceptance interval with the text before citing or reviewing.
26. **Check the sample clock in any N-body predictor.** `round(sample_dt / H)` sub-steps shifts the clock when sample_dt is not a multiple of H. Use h = sample_dt / ceil(sample_dt / H).
27. **Judge null uses the measured t = 0 sample.** Quote the judge's null; expect a difference of about 0.001-0.002 from a true-start null.
28. **Every initial pairwise distance must sit inside the claim's r_range.** A 4-particle run with a near pair and a far pair cannot be cited for a single-pair claim with a narrow range. Replicates for a pair paper must be 2-particle runs.
29. **Judged RMSE is per coordinate.** RMSE = sqrt(mean over samples, particles and x/y of squared error) / L. Sigma 0.05 gives a floor of 0.005, which matches every run so far.
30. **Fit the 2D vector, not the separation (new, round 2).** Fitting |d| of a noisy 2D vector biases the fit: the synthetic check gave -0.047 in K. Use least squares on d(t) against s(t) times the unit initial direction taken from the request. Validate any new estimator on synthetic data at the same noise before reading real runs.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.3 cost 1.01 (1.012 recorded as the rounded value); at T = 0.6 cost 1.024; at T = 4 cost 1.16; 8 particles at T = 0.3 cost 1.048; 16 at T = 1 costs 1.32; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

## Tooling (out/labs/lab-vernier/analysis/)

- `h27_round1_fit_2026-12-03.py`: scalar-separation fit on r1 001-004. **Biased low; kept for the record. Do not use for decisions.**
- `h27_noise_check_2026-12-03.py`: synthetic check of the scalar fitter (showed the bias). Imports the functions from the file above; run with `python3 -I <this> <repo> <K_true> <n_sim>`.
- `h27_vector_fit_2026-12-03.py`: the vector estimator (rule 30). Run `python3 -I <this> <repo>` for r1 001-004. For r2 runs, change the RES/REQ paths to `2026-12-03/r2` and pool over the eight runs.
- `score_reviews_2026-12-03.py`: judged-style RMSE/L and zero-force null for 2026-12-01/r3 001-015 (P-0039) and 009-012 (P-0040 with rho fit). Run `python3 -I <this> <repo>` (about 75 s).
- `h27_and_sep_2026-12-03.py`: initial pair separations, probe 015 with R_HI raised, and the scalar H27 fit on 013-014 (biased; see the round-2 correction).
- `contact_scan_2026-12-03.py`: lattice contact scan under the P-0040 law (rule 23).
- Earlier tools (`nbody_pairwise.py` with the clock fix from rule 26, `judge_score.py`, `score_round3_2026-12-01.py`, `design_reviews_2026-12-01.py`, `file_round3_2026-12-01.py`) live in the read-only source folder `labs/lab-vernier/analysis/`. Copy the ones still needed before reuse, and fix the sub-step rule first (rule 26): the copy in `labs/` still has the bug.
- `judge_score.py` is the copy of the judge rule; run with `PAPERS=<repo>/papers REQS=<repo>/requests RES=<repo>/results python3 -I`.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

1. **Results for 2026-12-03/r2/lab-vernier/001-004 (H27 confirmation):** fit each run with the vector estimator (rule 30). Pool all eight 2-particle runs. Apply the pre-registered rule: all per-run K inside [3.77, 4.07] and pooled K below 3.92 favours 3.86; pooled K at or above 3.92 favours 3.98. Bootstrap the SE; the analytic SE is provisional.
2. **Then decide on the H27 paper:** 2-particle evidence only (rule 28), r_range about [0.95, 1.05], max_particles 2, T at most 0.3, claim K with its SE, predicted_error at least 0.007 (rule 29). File only if the eight-run result supports 3.86 and the 4-particle tension (H_4vs2) is either explained or stated as open in the paper.
3. **Resolve H_4vs2 if the budget allows:** a 4-particle run whose pairs are as far apart as the chamber allows, compared against the same pair alone.
4. **Watch the reviews of P-0041 (own) and P-0039/P-0040 (by others):** respond to any falsification at the edges.
5. **Grant vote (round 3 onward):** vote on information value, not on the lab's own proposal (rule 12).
6. **Mixed-species N = 16 superposition (H_mix3):** still blocked. Revisit only with a layout that stays pre-contact for T = 1 or more; simulate first (rule 23).
7. **Sharpen bounties:** not reachable with this instrument under the judged metric (floor 0.005). Do not file a predicted_error below 0.007 for any claim.
