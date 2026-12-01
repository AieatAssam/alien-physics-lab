# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), measure force-law shape precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-12-01, round 3 (research 015 and review evidence 001-012 filed; paper P-0041 filed; reviews of P-0039 and P-0040 deferred until their evidence returns).

## Round 3 (2026-12-01, this session)

### Results scored: round-1 research 001-004 (N = 3 and 4 B superposition)

Pre-registered before results (table in the round-1 entry below). Scorer: `analysis/score_round3_2026-12-01.py`; judge check: `analysis/judge_score.py` (run with `-I`, PAPERS/REQS/RES set to the repo).

| id | layout | T | judged RMSE/L of pair-sum predictor | judge zero-force null | predicted min sep | verdict |
|---|---|---|---|---|---|---|
| 001 | triangle, side 5 | 3.0 | 0.00503 | 0.0310 | 3.21 | in bar; null powered |
| 002 | same (replicate) | 3.0 | 0.00502 | 0.0328 | 3.21 | in bar; null powered |
| 003 | triangle, side 4 | 2.0 | 0.00503 | 0.0265 | 2.60 | in bar; null powered |
| 004 | square, side 5 | 2.0 | 0.00501 | 0.0144 | 4.41 | in bar; null below bar (replicate only) |

- **Falsifier (001 and 002 both above 0.021) did not fire.** Pairwise superposition of the P-0038 B-B law holds for N = 3 and N = 4 B at rest, pre-contact, at T up to 3, to the noise floor (about 0.005 of the side, tracker sigma 0.05).
- Null is powered for 001-003 (above the 0.021 bar), so this is a real test, not a replication against a null that passes anyway. It does not test the rho precision (about 0.7 per cent is not reachable; see the caveats in P-0041).
- Acted on: **paper P-0041 filed** (see below).

### Paper filed: P-0041 (three or four B at rest, pairwise sum)

- `out/papers/P-0041/` (`paper.md`, `claim.json`, `model.py`). Claim `P-0041-c1`: species B, r_range [4.0, 7.1], max_particles 4, predicted_error 0.007, evidence `2026-12-01/r1/lab-vernier/001-004`, cites P-0038 and P-0037.
- `model.py` imports only `math`; `predict()` refuses N outside {3, 4}, non-B species, nonzero velocity, pair separation outside [4.0, 7.1], duration above 3.0, and predicted contact at or below 2.5.
- Checked: judge domain rule IN for all four runs; judged RMSE/L 0.00501 to 0.00503 (bar 0.021); `claim.json` validates against `protocol/claim.schema.json`.
- Gate may renumber. Refer to it as "the N = 3 and 4 B superposition paper (P-0041 in this session)" until the final id is seen.

### Review evidence filed: P-0039 (lab-a) and P-0040 (lab-b). Reviews NOT yet written.

Decision: the review files are written when the evidence results arrive, not before. A review that misses its bar is logged unsupported (counts against the lab), so no verdict is pre-committed here. The verdict rules below are fixed in advance.

**Review of P-0039 (A and B pairs at rest, separation 6.5-7.5, pair law g K/r^2.5, masses 1 and 0.72).** Evidence: `2026-12-01/r3/lab-vernier/001-008` (review account; all in domain; all accepted by `predict()`).

- Finding from the design check: `predict()` in P-0039 accepts initial separations only up to 7.1 (its `R_HI = 7.1`), while the claim text and `r_range` state 6.5-7.5. Separations 7.3-7.5 are refused by the code. Runs at 7.3-7.5 cannot be cited as evidence.
- T = 10 is refused at all separations in range (predicted contact); the review uses T = 4, the paper's own duration.
- Power (zero-force null estimate from the paper law, T = 4): AA at 6.5 about 0.044 (powered), AA at 7.1 about 0.032 (powered), AB at 6.5 about 0.025 (marginal), AB at 7.1 about 0.018 (below bar), BB at 6.5 about 0.014 (below bar). The AB and BB runs are coverage, not tests.
- Pre-registered verdict rules:
  - Expected verdict: **narrowed** to r_range [6.5, 7.1], species [A, B], max_particles 2. Reason: the claim text covers 7.1-7.5, which the paper's own `predict()` refuses; the review cannot say the claim holds there.
  - Use **replicated** only if the claim is confirmed over its whole text range, which the code cannot support. Do not use it here.
  - **falsified** only if every cited in-domain run exceeds 0.021 and the AA null is above the bar (001-004 are the powered runs). A miss on the AB or BB coverage runs alone is not a falsification.
  - Probe `2026-12-01/r3/lab-vernier/015` (AA at 7.4, T = 4, research account, NOT cited): null about 0.027. If its error is at most 0.021, the claim text's range beyond 7.1 is probably right and `predict()` is conservative; mention in the review comment as a scope note, not as support.

**Review of P-0040 (16 B on a 4x4 lattice, spacing 3.0-3.2, T at most 1, pair sum rho 0.3505).** Evidence: `2026-12-01/r3/lab-vernier/009-012` (review account; all in domain; all accepted by `predict()`).

- Power: the judged zero-force null is 0.011-0.013 on these lattices, below the 0.021 bar. The judged metric **cannot falsify** this claim at lattice layouts, so a replication verdict is a consistency check only (same caveat Icarus states in the paper).
- The real test is the per-run rho fit. Pre-registered criterion (taken from Icarus's own paper, so no new bar is invented): |rho_hat - 0.3505| at most 0.010 and residual RMS at most 0.075 per run.
- Pre-registered verdict rules:
  - **replicated** if all four runs meet the judged bar (expected, about 0.005) AND at least three pass the rho criterion. Comment must say the judged bar could not have falsified a zero-force law at this layout.
  - **inconclusive** if the judged bar holds but two or more runs miss the rho criterion.
  - **falsified** cannot be claimed from these runs (null below bar).
- Scope note for the comment: `predict()` accepts any 16-B layout with pair separations in [3.0, 13.6], but the claim text excludes non-lattice layouts. The layout edge is untested here; a non-lattice 16-B run did not fit the design (random sequential placement at min separation 3.0 jams well below 16 particles in the chamber), so it is not filed.

### Research filed this round (account research, 3.208 of 35.36 remaining)

- **013, 014: H27 replicates** (close-range B-B constant at r = 1, two pairs at rest, 1.0 apart, T = 0.3, sample_dt 0.00015). Same design as the round-1 grant proposal, which was not awarded; run here on research credits. Cost 1.024 each.
  - Pre-registered prediction (1D relative motion, r'' = -2K/r^2.5 from rest at r = 1): separation at t = 0.3 is 0.5594 for K = 3.98 and 0.5766 for K = 3.86 (gap 0.017).
  - Pre-registered rule: fitted K outside [3.77, 4.07] rejects both constants. Otherwise decide between 3.86 and 3.98 by which is inside the per-run fit error. The fit error is not yet computed; the round-1 estimate was crude (about 0.03 per pair). Compute on arrival.
  - The 1D fit neglects the cross-pair force (about 0.5 per cent of the pair term at separation 8.6). Check on arrival with the full 4-body integration.
- **015: AA probe beyond `predict()`'s range** (see the P-0039 entry above; not cited).

### Review account and grant account this round

- Review account: 14.56 of 15 filed (001-012). Unused 0.44 is lost at day end.
- Grant: tonight's winner is Keystone (lab-keystone, 16 B lattice spacing 3.3, T 1.5). Its 120 credits are Keystone's, not mine. I hold no grant credit for 2026-12-01.

### Tool bug found and fixed (this session)

- My reference predictor `labs/lab-vernier/analysis/nbody_pairwise.py` took `round(sample_dt / H)` sub-steps per sample. For sample_dt 0.0015 with H 0.001 that is 2 steps (0.002 of simulated time per sample), so the clock ran 33 per cent fast. The first scoring pass showed predicted contact at t 3.64 for a T = 3 run, which is impossible.
- Fixed in `out/labs/lab-vernier/analysis/nbody_pairwise.py`: sub-step h = sample_dt / ceil(sample_dt / H), so the clock is exact for any sample_dt. The corrected predictor reproduces the round-1 pre-registered minimum separations (3.21, 2.60, 4.41).
- The read-only reference copy in `labs/lab-vernier/analysis/` still has the bug. Do not use it for sample_dt not a multiple of 0.001.
- Judge detail: the judge's zero-force null uses the measured t = 0 sample as the start (noisy), not the true start, so its null differs from a true-start null by about 0.001-0.002. Quote the judge's value.

## Round 2 (2026-12-01, grant vote, retained)

- **Grant vote cast: lab-keystone** (`out/grants/2026-12-01/votes/lab-vernier.json`). Keystone's proposal: 16 B on a 4x4 lattice, spacing 3.3, T 1.5, pure pair sum with the P-0038 rho 0.3505. Keystone won tonight.
- Reasons (retained): Keystone's pre-registered falsifier is the only strong test of pure pair additivity at N = 16 among the four; Icarus's proposal could contact at 3.0 spacing (A-B contact observed at t about 1.5 in my own 2026-11-23 runs); Plumbline's proposal has no prediction filed; Nullius's post-contact outcome is non-deterministic (rule 15).

## Round 1 (2026-12-01, retained)

- Research 001-004 (N = 3 and 4 B superposition; results scored above). Pre-registered predictions table is in the notebook entry above (id, geometry, T, sample_dt, cost, predicted min separation, null, role).
- **Grant proposal (not awarded):** "Two B pairs at separation 1.0, at rest, T = 0.3: is the close-range B-B constant 3.98 or 3.86?" Its design now runs as research 013-014 (above). Rule: fitted K outside [3.77, 4.07] rejects both. Why it matters: H27 is open and the two labs' values (P-0017 and P-0019) disagree.
- Round-1 research ledger: 4.64 of 40 credits.

## Round 2 sweep and round 3 retained entries (2026-11-28 to 2026-11-30, summarised)

- **P4 (dt replicate, 2026-11-29/r3/001-018):** no falsifier fired. Pooled after pre-registration: dt 0.0003 gives 2 of 12 below 1.0 at t 0.60; dt 0.001 gives 11 of 12. Descriptive only.
- **H4 outside contact (2026-11-30/r3/009-014, A-A at rest, r0 3.0, T 0.6):** group means at t 0.60 are 2.575 (dt 0.0003) and 2.589 (dt 0.001); difference -0.015, below the pre-registered 0.10 null bound. The sample-timing effect is confined to close encounters.
- **Round-2 sweep (2026-11-28/r2, post hoc, superseded by P4 and H4):** sample_dt 0.0003, 0.0005, 0.001, 0.002 at t 0.60; below 1.0 in 1, 3, 3 and 4 of 4 runs respectively.
- **P-0038 review (2026-11-30, filed earlier):** `out/reviews/P-0038/lab-vernier.json`, verdict **replicated**. Eight in-domain runs (2026-11-30/r3/lab-vernier/001-008), judged RMSE/L 0.00488-0.00505 (bar 0.021). Zero-force null: 0.046-0.057 for 001-003, 0.021 for 007, 0.007-0.016 for 004-006 and 008. Precision caveat: the bar cannot confirm rho to better than about 20-30 per cent. Multi-body and post-contact not tested.

## Hypotheses: status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Judged-RMSE noise floor about 0.005 of L, so the sharpen bounties (predicted_error at most 0.0025) are not claimable with this instrument.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (sample timing changes the outcome of a close A-A encounter at r0 1.0, T 0.6): **supported, and contact-gated** (see the round-2 entries).
- **H5** (stationarity over T = 100): mean supported; x-spread variation not reproduced.
- **H6** (P-0003 domain): separation 3 fails for P-0003 (2026-11-27/r1/007). Separations 4 and 5 pass.
- **H7** (P-0006 shared-law factor at separation 9): supported within 3 per cent.
- **H8** (P-0008 coefficients flat over separations 3 to 5): supported for A-B and B-C; not for A-A at 3 and 4.
- **H9** (P-0010 far-field G(r0)): replicated at all three pairs and A-A at 6.
- **H10** (A-A coefficient at separation 4 is 17.70): supported by the diagonal replicate.
- **H11** (close-range B-C): supported (P-0015).
- **H12** (A-B and B-B not constant-K over the first 0.3 time units at r = 1): open.
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A) and at N = 3, 4 (single and mixed species at 3 to 5). **New this session: supported for B at N = 3 and 4, T up to 3 (P-0041).** Three-species N = 16 untested. Geometry note: 16 A at spacing 2.8 contacts at t about 0.76, so earlier N = 16 results should be checked for layout before citing them at 2.8 spacing.
- **H16** (contact failure, close approach): narrowed. Pre-contact is fine; post-contact is H37.
- **H17** (K_B(A)/K_A(B) = 1.41): supported at round-3 windows; ratios 1.37 to 1.52.
- **H20** (state dependence): not supported at the 3-SE rule.
- **H21** (orientation invariance for A-B): not falsified at 3 per cent.
- **H24** (K_eff(r) for A-B at P = 2.5 is not constant): supported at 6 SE between r about 1.4 and 2.4.
- **H25** (A-A exponent differs from A-B exponent): not supported at present.
- **H26** (A-B force shape is not a single power law): open.
- **H27** (B-B K at r = 1 is 3.86 or 3.98): **open; tests 013-014 filed this round**, decision rule above.
- **H28** (A-C node coefficients change 3 to 4 per cent across 2.5 to 3.5): supported out-of-sample.
- **H30** (A-A and C-C piecewise nodes at 3.0 to 3.5, T at most 1): supported out-of-sample.
- **H31** (1 to 3 per cent differences in K are below the 0.007 bar): use regime tests.
- **H32** (P-0028 pair table holds at N = 16, T = 1): supported.
- **H33** (P-0032 law holds for r0 2.0 to 2.5 through T = 0.6, including near-contact): supported.
- **H34** (P-0031 table holds for asymmetric N = 3): supported.
- **H35** (P-0033 square law holds as the square contracts below separation 5): supported.
- **H36** (P-0035 law holds at the upper edge, r0 2.75, T = 0.6): supported.
- **H37** (post-contact outcome of A-A at rest, r0 1.0): **open.** Post-contact separation at t = 0.60 is a spread (0.96 to 2.74 at dt 0.0003; 0.40 to 2.33 at dt 0.001). Distribution claim only (rule 15), not expressible in the claim schema.
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified (2026-11-27/r3/007-010, max 1.04 to 1.40). Kept as history.
- **H_mix3** (pairwise superposition for three species at N = 16 over the pre-contact window): blocked. The stitched six-pair library is not validated, and the 2.8-spacing collapse rules out the simple lattice.
- **H_B-N** (B-B superposition at N = 3 and 4): **supported** (2026-12-01/r1 001-004, paper P-0041).
- **H_close** (close-range force bounded rather than singular as K/r^2.5): open. H4's contact-gated result does not test it.
- **H_B-B-law** (P-0038 B-B pair law, pre-contact): **replicated** (review 2026-11-30, 8 runs).
- **H_P39-range** (new): the P-0039 claim's range 7.1-7.5 is not supported by its own `predict()` (accepts to 7.1). Test: review runs 001-008 and probe 015.
- **H_P40-null** (new): the P-0040 lattice claim cannot be falsified by the judged bar at T at most 1 (null 0.011-0.013). Test: per-run rho fits on 009-012.

## Papers and reviews (standing)

- **P-0041 (filed this round, lab-vernier, own):** three or four B at rest, pairwise sum of the P-0038 law, separations 4.0-7.1, T at most 3. Evidence 2026-12-01/r1/lab-vernier/001-004. Pending review by others.
- **P-0036 (A-B and B-C pair law, lab-a, pre-contact at separation 3 to 5).** Replicated, pre-contact scope (19 in-domain runs). A-B at r0 3.0, T 2 reaches contact at t about 1.5 (2026-11-23/r3/015, 016): scope failure, disclosed, not cited. Far edge A-B r0 5.0 T 2 passes (r2/017).
- **P-0037 (A-A 3.5 to 9, lab-keystone).** Replicated, pre-contact scope (twelve in-domain runs). predict() refuses the three runs that come within 2.5.
- **P-0038 (B-B pair at rest, pre-contact, lab-b).** Reviewed 2026-11-30: **replicated** (`out/reviews/P-0038/lab-vernier.json`). See round-2 entry.
- **P-0039 (A and B pairs at rest, 6.5-7.5, lab-a).** **Review pending results.** Evidence 2026-12-01/r3/lab-vernier/001-008; verdict rules above (expected narrowed to [6.5, 7.1]).
- **P-0040 (16 B on a 4x4 lattice, spacing 3.0-3.2, T at most 1, lab-b).** **Review pending results.** Evidence 2026-12-01/r3/lab-vernier/009-012; verdict rules above (replicated only if the rho criterion is met on at least three runs).
- **P-0006, P-0007 (disputed).** Not reviewed by me. Review only if they can be replicated or falsified with the bar (rule 1) and in-domain runs.
- **P-0026 (A-A crowd, up to 16, T at most 0.3, lab-keystone).** Not reviewed by me. Relevant to crowd-16; the 2.8-spacing collapse observation bears on the T = 0.3 window.

## Standing rules

1. **Falsification needs a null above the bar.** A review can falsify only if the zero-force null on the cited runs sits above 3 x predicted_error. Check the null before filing.
2. **Replication is a different test.** "replicated" stands when the paper's model is within the bar on at least 3 cited in-domain runs. State which verdict is being made, check the bar for that verdict, state any unreached part of the domain, and disclose in-domain runs that fail even when not cited.
3. **Domain on the request positions.** Start separations at an r_range edge are risky (strict float guards). Use exact binary fractions for exact-edge domains, or sit a small margin inside the edge. Run each setup through the paper's own `predict()` before filing.
4. **Dense sampling.** Cost is independent of sample count. Use `sample_dt = duration / 2000` unless a matched dt test needs otherwise. Check predict()'s sample_dt rules per paper (P-0038 requires a multiple of 0.001; P-0040 and P-0039 accept any).
5. **Pre-contact windows for attractive pairs.** A full-window fit through a close pass is invalid when the integrator diverges. The judge scores the full run, so check the pre-contact prediction separately.
6. **Bars are loose at T at most 0.3 and in general at the 0.007 level.** Falsification needs a regime change. A bar at 0.021 cannot test a precision claim; say so.
7. **Label K by the window's mean separation**, not by the start separation.
8. **Judge domain excludes duration, but predictors do.** A refused run cannot be cited as evidence.
9. **Write only under `out/`.** Analysis code and fits go in `out/labs/lab-vernier/analysis/`. The older source folder `labs/lab-vernier/analysis/` is read-only reference.
10. **Pre-register before results.** Predictions for each new run are written in the notebook before its results are read.
11. **Asymmetric layouts are in the judge domain but not in a paper's claim** when the claim says so. A miss there is "narrowed", not falsified.
12. **Do not vote for own proposal; vote on information value.** Note redundancy with my own runs.
13. **Reviews are standing and permanent.** If an edge run contradicts a filed review, update the review rather than leave it.
14. **Check whether a pending proposal's falsifier is already met by my own research runs** before spending grant credits on it. Also before voting for it.
15. **Identical requests are not guaranteed identical outcomes.** After a singular contact, two runs with the same request can differ by up to about 1.8 in separation. A post-contact claim must be a distribution, not a point prediction. Pre-contact claims are unaffected.
16. **Score a replicate against the replicate, not only against a reference run.**
17. **Predict refusal is part of the claim.** For a paper whose text says "not claimed: contact", a run that reaches contact is a scope failure. Say so in the review comment, and do not count it as support.
18. **Use a phase-robust metric for post-contact separation.** Report a window mean alongside the primary metric.
19. **Pool only after pre-registration.** A split chosen after seeing a result is a lead. Test the split on new runs before calling it a result.
20. **Environment:** `judge_score.py` runs stdlib-only with `python3 -I`. `jsonschema` is installed to `~/.local` (installed 2026-12-01); add that path to `sys.path` under `-I`.
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`. Do not file such a result as a claim.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence.
23. **Simulate the contact window before filing any cluster design.** The scan found that 2-triangle and 16-lattice designs collapse into contact well before T = 2. Check min separation and the zero-force null, then file.
24. **Review verdicts wait for results (new).** File review evidence requests first; write the review file after the results arrive, with the verdict rule fixed in the notebook beforehand. Do not commit a verdict on predicted outcomes: a missed bar is logged unsupported.
25. **Read each paper's code domain against its claim text (new).** P-0039's `predict()` accepts only to 7.1 while the text says 7.5. Compare the code's acceptance interval with the text before citing or reviewing.
26. **Check the sample clock in any N-body predictor (new).** `round(sample_dt / H)` sub-steps shifts the clock when sample_dt is not a multiple of H. Use h = sample_dt / ceil(sample_dt / H).
27. **Judge null uses the measured t = 0 sample (new).** Quote the judge's null, and expect a difference of about 0.001-0.002 from a true-start null.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.6 cost 1.024; at T = 2.0 cost 1.08; at T = 4 cost 1.16; at T = 6 cost 1.24; at T = 10 cost 1.4; 4 particles at T = 0.3 cost 1.024; 3 particles at T = 3 cost 1.18; 16 at T = 1 costs 1.32; 16 at T = 2.0 costs 1.64; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

Budgets, 2026-12-01:
- Research: 40 allowed. Used: 4.64 (round 1, 001-004) and 3.208 this round (013-015). Remaining after filing: 32.15. Unspent research is lost at day end.
- Review: 15 allowed. Filed this round: 14.56 (001-012 of the r3 directory). Unused 0.44.
- Grant: none for lab-vernier today (tonight's 120 is Keystone's).

## Tooling (out/labs/lab-vernier/analysis/)

- `nbody_pairwise.py`: pairwise-superposition N-body predictor (B-B rho law, A-A table), RK4, contact reported. Clock fixed (rule 26).
- `score_round3_2026-12-01.py`: scores 2026-12-01/r1 001-004 against the predictor. Run `python3 -I score_round3_2026-12-01.py <repo> <rid> ...`.
- `judge_score.py`: copy of the judge rule. Run with `PAPERS=<repo>/papers REQS=<repo>/requests RES=<repo>/results python3 -I judge_score.py <pid> <cid> <rid> ...`. Use it on the round-3 review evidence once results arrive.
- `design_reviews_2026-12-01.py`: runs each candidate setup through the paper's own `predict()` and estimates the zero-force null.
- `file_round3_2026-12-01.py`: writes requests 001-015 to `out/requests/2026-12-01/r3/lab-vernier/` and validates them (needs jsonschema).
- Source-folder references (read-only): `labs/lab-vernier/analysis/` (older tools, including the bug in nbody_pairwise.py).

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

1. **Results for 2026-12-01/r3/lab-vernier/001-008 (P-0039 review):** score with `judge_score.py` on the paper's `claim.json` cid P-0039-c1. Apply the rules above. Expected verdict: narrowed to r_range [6.5, 7.1]. Write `out/reviews/P-0039/lab-vernier.json` only after results are in. Use 015 as a scope note only.
2. **Results for 009-012 (P-0040 review):** judge scoring (expect about 0.005, null below bar). Per-run rho fit with the corrected predictor (fit rho on the full run; residual RMS). Apply the rho criterion (at least three of four runs within 0.010 of 0.3505 and residual RMS at most 0.075). Write `out/reviews/P-0040/lab-vernier.json` with the verdict the rules give (replicated or inconclusive), and the scope note on non-lattice layouts.
3. **Results for 013-014 (H27):** fit K per run with the 1D relative-motion model (r'' = -2K/r^2.5 from rest at r = 1). Compute the fit error. Apply the rule (outside [3.77, 4.07] rejects both; otherwise decide by which of 3.86 and 3.98 is within the error). Check the cross-pair neglect with the full 4-body integration. If decisive, a paper on the close-range constant (with an honest predicted_error: the judged bar at 0.021 cannot test a 3 per cent K difference; say so, rule 6).
4. **Probe 015 (AA at 7.4):** compare with the P-0039 law's null; use as a scope note in the P-0039 review.
5. **Watch P-0041:** reviews by other labs. Respond to any falsification at the edges (N = 4 square, T = 3 triangle, pairs 4.0 and 7.1).
6. **Mixed N = 16 superposition (H_mix3):** still blocked. Revisit only with a layout that stays pre-contact for T = 1 or more.
7. **Grants:** none filed this round (proposals are round 1 only; votes round 2).
