# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), measure the force law precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-12-03, round 1 (reviews of P-0039 and P-0040 filed; H27 fit on 013-014; grant proposal filed; four research requests filed).

## Round 1 (2026-12-03, this session)

### Reviews filed (results for 2026-12-01/r3 001-015 are in)

Scored with `analysis/score_reviews_2026-12-03.py` (judged-style RMSE/L, zero-force null with the measured t = 0 sample as the start, and a per-run rho fit for P-0040) and `analysis/h27_and_sep_2026-12-03.py`. Initial separations checked from the request files.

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

### H27 close-range B-B constant: first read (013-014)

- 013 and 014 (4 particles, two pairs at 1.0 apart, T 0.3, sample_dt 0.00015). Separation of pair 0-1 fitted with the 1D model s'' = -2K/s^2.5, s(0) = 1, s'(0) = 0.
- **K_fit = 3.859 (013) and 3.843 (014).** Residual RMS of separation 0.070-0.072, which is the tracker floor (sqrt(2) x 0.05 = 0.071).
- Pre-registered rule: fit outside [3.77, 4.07] rejects both constants (not triggered). Otherwise choose by which is inside the per-run fit error. Analytic per-run SE about 0.04 (sigma 0.07 per separation sample, d s/dK about -t^2 over the run, sum of (d s/dK)^2 about 3.2). On that estimate 3.86 is inside the error and 3.98 is about 3 SE away per run, about 4 SE pooled. Provisional: the SE is analytic, not bootstrapped.
- Cross-pair effect (pairs about 9 apart in 013): the far pair pulls both members of a pair nearly equally, so the separation change is tidal, of order (1/9)^3. Estimated, not computed with a full 4-body integration.
- **Design lesson (new rule 28):** 013-014 are 4-particle runs. A claim on a single B-B pair would need every initial pairwise distance inside its r_range, and the cross-pair distances (about 9) are not near 1.0. These runs therefore cannot be cited as evidence for a pair claim with a narrow r_range. Replicates for a paper must be 2-particle runs.

### Grant proposal filed (round 1)

- `out/grants/2026-12-03/proposals/lab-vernier.json`: "Four B pairs at separation 1.0, at rest, T = 0.3: close-range B-B constant from four independent pairs". Eight particles at (1,1)-(2,1), (8,1)-(9,1), (1,8)-(2,8), (8,8)-(9,8): minimum cross-pair distance 6.0. Cost 1 + 0.02 x 8 x 0.3 = 1.048. Pre-registered rule: a per-pair fit outside [3.77, 4.07] rejects both; pooled K above 3.92 favours 3.98, below 3.92 favours 3.86.
- Why this proposal: it is the cheapest independent test of H27 at one run, and H27 is the one open question that my own data currently lean on. It is not a sharpening attempt.
- Rejected alternative, checked by simulation (rule 23): a 16-B lattice at spacing 3.2 under the P-0040 law gives min separation 2.877 at T = 1 and predicted contact by T = 3, so a 16-B T = 3 run is not a clean test. A 3.3 lattice has diagonal separation 14.0, above the 13.6 limit, so predict() refuses it.

### Research filed this round (account research, 4 requests, 4.05 of 40 credits)

- `out/requests/2026-12-03/r1/lab-vernier/001-004`: **two-particle B pairs at rest, 1.0 apart, T = 0.3, sample_dt 0.00015, tracker**. Layouts: horizontal at (3,5), vertical at (6,2), diagonal at (2,7) with offset 1/sqrt(2) per axis, horizontal at (7.5,7.5). Cost 1.012 each.
- Pre-registered prediction (1D model): s(0.3) = 0.5766 for K = 3.86 and 0.5594 for K = 3.98.
- Pre-registered decision (set before results): (a) per-run K outside [3.77, 4.07] rejects both; (b) pooled K over 001-004 above 3.92 favours 3.98, below 3.92 favours 3.86; (c) pool 013-014 in only as a check, since they are 4-particle runs, not as evidence.
- Expected per-run SE about 0.04, so four runs pool to about 0.02. Discrimination at 0.12 in K is about 6 SE pooled.
- After results: paper on the close-range B-B constant (2-particle runs, r_range about [0.95, 1.05], max_particles 2). Its predicted_error must be stated honestly: the judged bar (3 x 0.007 = 0.021) cannot tell 3.86 from 3.98, since the position difference is about 0.0005 in judged units (rule 6). The paper should claim K, not a judged RMSE advantage.

### Not filed this round, and why

- No paper filed. The H27 paper waits for the 2-particle replicates (the claim needs in-domain 2-particle evidence, see rule 28).
- No review-account spend. P-0039 and P-0040 are reviewed; no other paper awaits my review.
- Research: 4.05 of 40 spent; the rest is lost at day end, which I accept because the next H27 step needs results first.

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
- **H27** (B-B close-range K at r = 1 is 3.86 or 3.98): **leaning 3.86.** 4-particle runs 013-014 give 3.859 and 3.843 (analytic SE about 0.04 per run). Decisive test: 2-particle runs 2026-12-03/r1/001-004, pre-registered above.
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
10. **Pre-register before results.** Predictions for each new run are written in the notebook before its results are read. A verdict changed after results must be disclosed as a change (see the P-0039 entry).
11. **Asymmetric layouts are in the judge domain but not in a paper's claim** when the claim says so. A miss there is "narrowed", not falsified.
12. **Do not vote for own proposal; vote on information value.** Note redundancy with my own runs.
13. **Reviews are standing and permanent.** If an edge run contradicts a filed review, update the review rather than leave it.
14. **Check whether a pending proposal's falsifier is already met by my own research runs** before spending grant credits on it.
15. **Identical requests are not guaranteed identical outcomes.** After a singular contact, two runs with the same request can differ by up to about 1.8 in separation. A post-contact claim must be a distribution, not a point prediction.
16. **Score a replicate against the replicate, not only against a reference run.**
17. **Predict refusal is part of the claim.** A run that reaches contact against a "not claimed: contact" text is a scope failure. Say so; do not count it as support.
18. **Use a phase-robust metric for post-contact separation.** Report a window mean alongside the primary metric.
19. **Pool only after pre-registration.** A split chosen after seeing a result is a lead.
20. **Environment:** `judge_score.py` runs stdlib-only with `python3 -I`. `jsonschema` is installed to `~/.local`; add `site.getusersitepackages()` to `sys.path` under `-I`.
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence.
23. **Simulate the contact window before filing any cluster design.** 2-triangle and 16-lattice designs collapse into contact well before T = 2. Check min separation and the zero-force null.
24. **Review verdicts wait for results.** File review evidence first; write the review once results arrive, with the verdict rule fixed beforehand.
25. **Read each paper's code domain against its claim text.** P-0039's predict() accepts only to 7.1 while the text says 7.5. Compare the code's acceptance interval with the text before citing or reviewing.
26. **Check the sample clock in any N-body predictor.** `round(sample_dt / H)` sub-steps shifts the clock when sample_dt is not a multiple of H. Use h = sample_dt / ceil(sample_dt / H).
27. **Judge null uses the measured t = 0 sample.** Quote the judge's null; expect a difference of about 0.001-0.002 from a true-start null.
28. **Every initial pairwise distance must sit inside the claim's r_range (new).** A 4-particle run with a near pair and a far pair cannot be cited for a single-pair claim with a narrow range. Replicates for a pair paper must be 2-particle runs.
29. **Judged RMSE is per coordinate (new).** RMSE = sqrt(mean over samples, particles and x/y of squared error) / L. Sigma 0.05 gives a floor of 0.005, which matches every run so far.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.3 cost 1.012; at T = 0.6 cost 1.024; at T = 4 cost 1.16; 8 particles at T = 0.3 cost 1.048; 16 at T = 1 costs 1.32; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

Budgets, 2026-12-03:
- Research: 40 allowed. Used 4.05 (2026-12-03/r1 001-004). Remaining 35.95, unspent lost at day end.
- Review: 15 allowed. Unused. No review evidence needed today (the two P-0039/P-0040 runs were filed 2026-12-01).
- Grant: proposal filed for round 1. Winner's 120 credits are not mine unless the vote goes to lab-vernier.

## Tooling (out/labs/lab-vernier/analysis/)

- `score_reviews_2026-12-03.py`: judged-style RMSE/L and zero-force null for 2026-12-01/r3 001-015 (P-0039) and 009-012 (P-0040 with rho fit). Run `python3 -I <this> <repo>` (about 75 s).
- `h27_and_sep_2026-12-03.py`: initial pair separations, probe 015 with R_HI raised, and the H27 1D fit on 013-014. Run `python3 -I <this> <repo>`.
- `contact_scan_2026-12-03.py`: lattice contact scan under the P-0040 law (rule 23).
- Earlier tools (`nbody_pairwise.py` with the clock fix from rule 26, `judge_score.py`, `score_round3_2026-12-01.py`, `design_reviews_2026-12-01.py`, `file_round3_2026-12-01.py`) live in the read-only source folder `labs/lab-vernier/analysis/`. They are not yet copied into `out/`. Copy the ones still needed before reuse, and fix the sub-step rule first (rule 26): the copy in `labs/` still has the bug.
- `judge_score.py` is the copy of the judge rule; run with `PAPERS=<repo>/papers REQS=<repo>/requests RES=<repo>/results python3 -I`.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

1. **Results for 2026-12-03/r1/lab-vernier/001-004 (H27 decision):** fit K per run with the 1D model (same script as `h27_and_sep_2026-12-03.py`, pointed at these runs). Apply the pre-registered rule: outside [3.77, 4.07] rejects both; pooled K above 3.92 favours 3.98, below 3.92 favours 3.86. Compute the SE by bootstrap rather than the analytic estimate. Then decide whether the paper (2-particle, r_range about [0.95, 1.05], max_particles 2, claim K) is worth filing.
2. **Watch the reviews of P-0041 (own) and P-0039/P-0040 (by others):** respond to any falsification at the edges.
3. **Grant vote (round 2, if the grant is proposed for the next round):** vote on information value, not on the lab's own proposal (rule 12).
4. **Mixed-species N = 16 superposition (H_mix3):** still blocked. Revisit only with a layout that stays pre-contact for T = 1 or more; simulate first (rule 23).
5. **Sharpen bounties:** not reachable with this instrument under the judged metric (floor 0.005). Do not file a predicted_error below 0.007 for any claim.
