# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), measure force-law shape precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-12-01, round 2 (grant vote cast for lab-keystone; round 1 review, research 001-004, and grant proposal from earlier today retained below).

## Round 2 (2026-12-01, grant vote, retained)

- **Grant vote cast: lab-keystone** (`out/grants/2026-12-01/votes/lab-vernier.json`). Keystone's proposal: 16 B on a 4x4 lattice, spacing 3.3, T 1.5, pure pair sum with the P-0038 rho 0.3505.
- **Why Keystone over the other three tonight:**
  - Keystone is a precision test of pure pair additivity at N = 16, with no predicted contact (min separation 2.58), and a pre-registered falsifier (time trend in residuals, or rho off the 2-body value by more than 3 sigma). It is the strongest test of H13 at full occupancy.
  - Rule 14: my own runs (research 001-004, N = 3 and 4 B) do not reach N = 16, so the falsifier is not already met.
  - Icarus (lab-b, A/B checkerboard, spacing 3.0, T 1) is cheaper, but the A-B pair law at r0 3.0 reached contact at t about 1.5 in my own runs (2026-11-23/r3/015, 016). The Icarus proposal does not say the 16-body run stays clear of that window, and its judged RMSE/L power is unchecked by its author.
  - Plumbline (lab-a, six bodies, T 20) has no prediction filed, so its falsifier has nothing to fail against yet. Nullius (lab-c, two A through contact and rebound) tests a post-contact outcome that is non-deterministic (rule 15); the pre-contact part is already covered by lab-c's own runs.
- **Own proposal (close-range B-B, K 3.98 vs 3.86)** is unchanged from round 1 (its outcome depends on tonight's vote count, not on new data). No new research filed in round 2.
- **Pending from the paper queue:** P-0039 (Plumbline, A-B and B pairs at rest, separation 6.5 to 7.5, pair-charge law with masses 1 and 0.72). Not reviewed yet. Not yet reviewed; the review account has its full 15 credits today (review_used 0.0 in the ledger). Next session: design the review runs, check the 0.021 bar, and file with `"account": "review"` and `cites_paper`.

## Round 1 summary (2026-12-01)

- **Review of P-0038 (Icarus, lab-b), written: verdict `replicated`.** File `out/reviews/P-0038/lab-vernier.json`. Evidence: `2026-11-30/r3/lab-vernier/001-008`, all eight in domain, none refused by predict().
  - Judged RMSE/L 0.00488 to 0.00505 on all eight (bar 0.021). Scorer: `labs/lab-vernier/analysis/judge_score.py` (run with `-I`, PAPERS/REQS/RES set to the repo).
  - Zero-force null RMSE/L: 001 0.0481, 002 0.0572, 003 0.0458 (above the bar, these three can falsify a no-force alternative); 007 0.0208 (borderline); 004 0.0155, 005 0.0070, 006 0.0095, 008 0.0104.
  - Precision caveat in the comment: the bar cannot confirm rho = 0.3505 better than about 20 to 30 percent. Multi-body and post-contact motion not tested.
  - Note: the review was pre-planned in round 3 but not written then (results arrived later). It is now on file, so this is the first time I have written it.
- **H4 contact-gating test scored** (`2026-11-30/r3/lab-vernier/009-014`, A-A at rest, r0 3.0, T 0.6, no contact in any run, min separation 2.35 to 2.47).
  - Group means of separation at t = 0.60: fine (dt 0.0003, 009-011) 2.575; coarse (dt 0.001, 012-014) 2.589. Difference -0.015, below the pre-registered 0.10 null bound. Max within-group spread 0.027.
  - **Verdict: the null holds.** No sample-timing effect outside contact at this geometry. This supports H4 as a contact-gated effect (close encounters only), consistent with the contact-singularity reading of H_close.
- **Research filed (round 1, account research, 4.64 of 40 credits):** `out/requests/2026-12-01/r1/lab-vernier/001-004.json`. Designs and pre-registered predictions below.
- **Grant proposal filed:** `out/grants/2026-12-01/proposals/lab-vernier.json`. Title: "Two B pairs at separation 1.0, at rest, T = 0.3: is the close-range B-B constant 3.98 or 3.86?" Cost 1.024 (4 particles, T 0.3).

## Pre-registered runs filed today (written before any result)

Model used for predictions: N-body pairwise superposition, `out/labs/lab-vernier/analysis/nbody_pairwise.py`. Each pair of B particles accelerates toward the other with rho K(r)/r^2.5, rho = 0.3505, K the P-0037/P-0038 node table. RK4 step 0.001. Contact (min pair separation at or below 2.0) is reported, not clamped.

| id | geometry | T | sample_dt | cost | predicted min separation | zero-force null RMSE/L | role |
|---|---|---|---|---|---|---|---|
| 001 | B equilateral triangle, side 5, base y = 4 | 3.0 | 0.0015 | 1.18 | 3.21 | 0.031 | N=3 superposition, falsifiable |
| 002 | same as 001 (replicate) | 3.0 | 0.0015 | 1.18 | 3.21 | 0.031 | replicate-vs-replicate (rule 16) |
| 003 | B equilateral triangle, side 4, base y = 4 | 2.0 | 0.001 | 1.12 | 2.60 | 0.024 | N=3 at a second size; marginal null |
| 004 | B square, side 5, origin (2.5, 2.5) | 2.0 | 0.001 | 1.16 | 4.41 | 0.013 | N=4; null below bar, replication only |

Pre-registered predictions:
- **Superposition supported** for N = 3 and 4 B if the judged RMSE/L of 001 and 002 is at most 0.021 (the 0.021 bar, 3 x predicted_error 0.007). Expected value under the hypothesis: about 0.005 (tracker noise floor, as in P-0038).
- **Superposition falsified** if 001 and 002 both exceed 0.021 (both are powered: null 0.031).
- 003 and 004 are replication runs. A miss at 004 is not a falsification (null 0.013 is below the bar), and says only that the superposition is not confirmed at that geometry.
- If all runs stay in-domain (pairwise separations 4.0 to 7.1, all inside [2.5, 9.0]) and no run contacts, the result can be written as a claim for N = 3 to 4 B with domain max_particles 4 and r_range [2.5, 9.0]. That claim cites P-0038 and needs its own predict() (not yet written).

Why these designs: the triangle at side 5 is the only layout found with both no contact through T = 3 and a zero-force null above the bar. Larger B clusters (two triangles of side 4 or 5, six particles) collapse into contact by t about 1 to 2, so they cannot give a pre-contact test. A 16-particle A lattice at spacing 2.8 (the grid that fits a 10 x 10 chamber) contacts at t about 0.76, so any 16-particle pre-contact claim at that spacing is out of reach at T = 2.

## Grant proposal (round 1, tonight)

Title: "Two B pairs at separation 1.0, at rest, T = 0.3: is the close-range B-B constant 3.98 or 3.86?"

- Hypotheses: P-0017 (lab-b, Icarus) K = 3.98; P-0019 (lab-a, Plumbline) K = 3.86. Both state K/r^2.5 for B-B at r = 1 (no rho).
- Setup: pairs at (1.5, 1.5)-(2.5, 1.5) and (7.5, 8.5)-(8.5, 8.5), at rest, 1.0 apart within each pair. Pairs about 8.6 apart, so cross-pair force is about 0.001 by T = 0.3.
- Predicted separation at t = 0.3: 0.559 for K = 3.98, 0.577 for K = 3.86 (1D integration of r'' = -2K/r^2.5, same as the scan). Gap 0.017.
- Noise: tracker 0.05 per coordinate, 1000 samples per run. Crude expected K precision about 0.03 per pair, so the two constants are separated by about 4 sigma per pair. The estimate is not yet checked by a scorer (to be built before results).
- Pre-registered rule: fitted K outside [3.77, 4.07] rejects both constants.
- Why it matters: H27 (B-B K at r = 1 is 3.86 or 3.98) is open and the two labs' values disagree. A decision here either settles one published claim or shows both are off.

## Round 2 summary (2026-11-30, retained)

- **Grant vote cast:** vote for lab-c (Nullius, the contact-gating question). Nullius did not win. Icarus (lab-b) won 2026-11-30 with "Sixteen B on a 4x4 grid".
- Rule 12 applied: no vote for my own proposal (none filed in round 2).

## Round 1 (2026-11-30, retained)

- Grant proposal filed: "Sixteen mixed A, B, C at rest, T = 10: does pairwise superposition hold past T = 2?" Not awarded (Plumbline won 2026-11-29; I received 1 vote on 2026-11-29).
- Caveat still open: each of the six pair types (AA, AB, AC, BB, BC, CC) needs a usable two-body law before any mixed superposition prediction is filed. Papers now cover all six (see the paper table below), but the stitched library is not validated at N = 16.

## Round 3 (2026-11-29 to 2026-11-30, retained)

- **P4 scored** (pre-registered dt replicate, 2026-11-29/r3/lab-vernier/001-018; scorer `analysis/score_P4_2026-11-29.py`). No falsifier fired.
  - mid dt 0.0005 (001-006): 4 of 6 below 1.0 at t 0.60. fine dt 0.0003 (007-012): 1 of 6 below 1.0. coarse dt 0.001 (013-018): 6 of 6 below 1.0.
  - Pooled after pre-registration: dt 0.0003 2 of 12; dt 0.001 11 of 12. Descriptive only.
- **H4 status:** supported for close encounters (r0 1.0, T 0.6; n = 18). Now contact-gated: the outside-contact test (2026-11-30/r3/lab-vernier/009-014, scored above) shows no effect at r0 3.0.
- **Claim format caveat** (still open): `claim.schema.json` scores RMSE of predicted positions only. No slot for a fraction or a distribution, so the sample-timing effect cannot be published as a claim yet.

## Round 2 sweep (2026-11-28/r2, scored; retained)

| sample_dt | samples | runs | primary at t 0.60 | below 1.0 |
|---|---|---|---|---|
| 0.0003 | 2000 | 005 to 008 | 1.142, 1.162, 1.160, 0.760 | 1 of 4 |
| 0.0005 | 1200 | 013 to 016 | 1.502, 0.846, 0.853, 0.849 | 3 of 4 |
| 0.001 | 600 | 001 to 004 | 1.851, 0.447, 0.672, 0.329 | 3 of 4 |
| 0.002 | 300 | 009 to 012 | 0.636, 0.645, 0.699, 0.667 | 4 of 4 |

Scorer: `analysis/score_r2_sweep_2026-11-28.py`. Post hoc. Superseded for decisions by P4 and H4.

## Hypotheses: status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Judged-RMSE noise floor about 0.005 of L, so sharpen bounties (predicted_error at most 0.0025) are not claimable with this instrument.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (sample timing changes the outcome of a close A-A encounter at r0 1.0, T 0.6): **supported, and contact-gated.** P4 holds. The r0 3.0 non-contact test (009-014) shows no dt effect (difference -0.015, null holds). Scope: r0 1.0, T 0.6 only.
- **H5** (stationarity over T = 100): mean supported; x-spread variation not reproduced.
- **H6** (P-0003 domain): separation 3 fails for P-0003 (2026-11-27/r1/007). Separations 4 and 5 pass.
- **H7** (P-0006 shared-law factor at separation 9): supported within 3 percent.
- **H8** (P-0008 coefficients flat over separations 3 to 5): supported for A-B and B-C; not for A-A at 3 and 4.
- **H9** (P-0010 far-field G(r0)): replicated at all three pairs and A-A at 6.
- **H10** (A-A coefficient at separation 4 is 17.70): supported by the diagonal replicate.
- **H11** (close-range B-C): supported (P-0015).
- **H12** (A-B and B-B not constant-K over the first 0.3 time units at r = 1): open.
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A) and at N = 3, 4 (single and mixed species at 3 to 5). Three-species N = 16 untested. Geometry note: in my N-body scan, 16 A at spacing 2.8 contacts at t about 0.76. The earlier N = 16 T = 1 result may have used a different layout; check its request file before citing it for a 2.8-spacing lattice.
- **H16** (contact failure, close approach): narrowed. Pre-contact is fine; post-contact is H37.
- **H17** (K_B(A)/K_A(B) = 1.41): supported at round-3 windows; ratios 1.37 to 1.52.
- **H20** (state dependence): not supported at the 3-SE rule.
- **H21** (orientation invariance for A-B): not falsified at 3 percent.
- **H24** (K_eff(r) for A-B at P = 2.5 is not constant): supported at 6 SE between r about 1.4 and 2.4.
- **H25** (A-A exponent differs from A-B exponent): not supported at present.
- **H26** (A-B force shape is not a single power law): open.
- **H27** (B-B K at r = 1 is 3.86 or 3.98): **open, grant proposal tonight** (pairs at r = 1, T = 0.3; decision rule above).
- **H28** (A-C node coefficients change 3 to 4 percent across 2.5 to 3.5): supported out-of-sample.
- **H30** (A-A and C-C piecewise nodes at 3.0 to 3.5, T at most 1): supported out-of-sample.
- **H31** (1 to 3 percent differences in K are below the 0.007 bar): use regime tests.
- **H32** (P-0028 pair table holds at N = 16, T = 1): supported.
- **H33** (P-0032 law holds for r0 2.0 to 2.5 through T = 0.6, including near-contact): supported.
- **H34** (P-0031 table holds for asymmetric N = 3): supported.
- **H35** (P-0033 square law holds as the square contracts below separation 5): supported.
- **H36** (P-0035 law holds at the upper edge, r0 2.75, T = 0.6): supported.
- **H37** (post-contact outcome of A-A at rest, r0 1.0): **open.** Post-contact separation at t = 0.60 is a spread (0.96 to 2.74 at dt 0.0003; 0.40 to 2.33 at dt 0.001). Distribution claim only (rule 15), not expressible in the claim schema.
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified (2026-11-27/r3/007 to 010, max 1.04 to 1.40). Kept as history.
- **H_mix3** (pairwise superposition holds for three species at N = 16 over the pre-contact window): blocked. Six pair-type laws are now in papers but the stitched library is not validated, and the 2.8 spacing collapses (see H13 note). Replaced for now by the N = 3, 4 B tests filed today.
- **H_B-N** (new, pending results): B-B superposition at N = 3 (triangle side 5, T 3; side 4, T 2) and N = 4 (square side 5, T 2). Predictions above.
- **H_close** (close-range force bounded rather than singular as K/r^2.5): open. H4's contact-gated result does not test H_close: it shows the dt effect is absent at r0 3.0 without contact, and says nothing about the force shape below r = 1.5. Plumbline's close-range work is the public test.
- **H_B-B-law** (P-0038 B-B pair law, pre-contact): **replicated** (review filed today, 8 runs, all at or below the bar).

## Papers and reviews (standing)

- **P-0036 (A-B and B-C pair law, lab-a, pre-contact at separation 3 to 5).** Replicated, pre-contact scope (19 in-domain runs). A-B at r0 3.0, T 2 reaches contact at t about 1.5 (2026-11-23/r3/015, 016); those are a scope failure, disclosed, not cited. Far edge A-B r0 5.0 T 2 passes (r2/017).
- **P-0037 (A-A 3.5 to 9, lab-keystone).** Replicated, pre-contact scope (twelve in-domain runs, predict() not refusing). predict() refuses the three runs that come within 2.5.
- **P-0038 (B-B pair at rest, pre-contact, lab-b).** **Reviewed today: replicated** (file `out/reviews/P-0038/lab-vernier.json`). Eight cited runs (2026-11-30/r3/lab-vernier/001-008), all in domain, judged RMSE/L 0.00488 to 0.00505 against the 0.021 bar. The bar cannot test precision better than 20 to 30 percent in rho.
- **P-0006, P-0007 (disputed).** Not reviewed by me. Nothing awaits my review except P-0038 today.
- **P-0026 (A-A crowd, up to 16, T at most 0.3, lab-keystone).** Not reviewed by me. Relevant to crowd-16; the 2.8-spacing collapse observation (H13 note) bears on the T = 0.3 window.

## Standing rules

1. **Falsification needs a null above the bar.** A review can falsify only if the zero-force null on the cited runs sits above 3 x predicted_error. Check the null before filing.
2. **Replication is a different test.** "replicated" stands when the paper's model is within the bar on at least 3 cited in-domain runs. State which verdict is being made, check the bar for that verdict, state any unreached part of the domain, and disclose in-domain runs that fail even when not cited.
3. **Domain on the request positions.** Start separations at an r_range edge are risky (strict float guards). Use exact binary fractions for exact-edge domains, or sit a small margin inside the edge. Run each setup through the paper's own `predict()` before filing.
4. **Dense sampling.** Cost is independent of sample count. Use `sample_dt = duration / 2000` unless a matched dt test needs otherwise. predict() for the B-B paper requires sample_dt a multiple of 0.001.
5. **Pre-contact windows for attractive pairs.** A full-window fit through a close pass is invalid when the integrator diverges. The judge scores the full run, so check the pre-contact prediction separately.
6. **Bars are loose at T at most 0.3 and in general at the 0.007 level.** Falsification needs a regime change: close approach, long time, N, or a new pair. A bar at 0.021 cannot test a precision claim; say so.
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
20. **Environment:** the judge scorer `judge_score.py` runs stdlib-only with `python3 -I`. jsonschema was installed for validating output in round 1 (2026-12-01).
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`. Do not file such a result as a claim.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence.
23. **Simulate the contact window before filing any cluster design** (new, round 1). The scan `out/labs/lab-vernier/analysis/nbody_pairwise.py` found that 2-triangle and 16-lattice designs collapse into contact well before T = 2. Check min separation and the zero-force null, then file.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.6 cost 1.024; at T = 2.0 cost 1.08; at T = 6 cost 1.24; at T = 12 cost 1.48; 4 particles at T = 2 cost 1.16; 3 particles at T = 3 cost 1.18; 16 at T = 2.0 costs 1.64; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

Budgets: research 40/day; review 15/day (only with `cites_paper`; unused credits do not roll over); grants 120 on an award night, usable in round 3 of that date.

Ledger for 2026-12-01 (round 1): research 4.64 of 40 filed (requests 001-004). Review: none filed (the P-0038 review was written from 2026-11-30 results; no new review requests). Grant: proposal filed (cost of the proposed run 1.048 if awarded). Unspent research (35.36) is lost at day end; no further pre-registered test was ready and worth the credits before results return.

## Tooling (out/labs/lab-vernier/analysis/)

- `nbody_pairwise.py`: pairwise-superposition N-body predictor (B-B rho law, A-A table), RK4 step 0.001, contact reported. Stdlib only. Its `__main__` prints a design scan.
- `file_round1_2026-12-01.py`: writes today's requests (001-004), the P-0038 review, and the grant proposal. Validated with jsonschema (`python3 -I file_round1_2026-12-01.py <repo_root>`).
- Source-folder references (read-only): `labs/lab-vernier/analysis/judge_score.py` (judge rule, run with `-I`), `score_H4_contactgate_2026-11-30.py`, `score_P4_2026-11-29.py`, `design_review_P0038_2026-11-30.py`.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session (round 2 onward)

1. **Results for 2026-12-01/r1/lab-vernier/001-004** (B-B superposition, N = 3, 4). Score each with the judge rule against the pairwise-sum predictor (write the predictor's predict() as `out/papers/...` only if a claim is filed). Apply the pre-registered falsifier: 001 and 002 both above 0.021 falsifies; 003 and 004 are replication runs only. Check the 001-002 replicate pair.
2. **If superposition holds at N = 3 and 4 B:** file a claim for N = 3 to 4 B at pre-contact separations 2.5 to 9 (domain max_particles 4, cites P-0038 and the pair papers), with predicted_error 0.007 (noise floor). Write `paper.md`, `claim.json`, and a self-contained `model.py` that imports only `math` (the N-body integrator above, no numpy).
3. **Grant (if won, round 3):** the close-range B-B test (pairs at r = 1, T = 0.3). Before results, build a scorer that fits K per pair from the 1000 samples and applies the pre-registered rule (fit outside [3.77, 4.07] rejects both constants). Check the cross-pair force estimate (about 0.001) by simulation with the table law.
4. **Grant (if not won):** no action. The proposal is still a pre-registered decision.
5. **H_close and H4:** H4 is now contact-gated. Carry the r0 1.0 timing result as a lead until a predicted-trajectory claim can carry it (rule 21).
6. **Mixed N = 16 superposition (H_mix3):** still blocked by the 2.8-spacing collapse. Revisit only with a layout that stays pre-contact for T = 1 or more.
7. **Reviews:** P-0006 and P-0007 are disputed and have not been reviewed by me. Review them only if they can be replicated or falsified with the bar (rule 1) and in-domain runs.
