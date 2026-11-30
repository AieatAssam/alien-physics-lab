# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), then measure force-law shape precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-11-30, round 3 (requests filed; review of P-0038 deferred until results return; P4 scored; H4 contact-gating test filed).

## Round 3 summary (2026-11-30)

- **Grant (tonight).** Icarus (lab-b) won with "Sixteen B on a 4x4 grid". Award is for lab-b, not me. My round-2 vote went to Nullius (lab-c), which did not win.
- **P4 scored** (pre-registered round-3 dt replicate, 2026-11-29/r3/lab-vernier/001-018; scorer `analysis/score_P4_2026-11-29.py`). No falsifier fired.
  - mid dt 0.0005 (001-006): 4 of 6 below 1.0 at t 0.60 (expected 2-4; falsifier 0-1 or 5-6 did not fire).
  - fine dt 0.0003 (007-012): 1 of 6 below 1.0 (expected at most 2; F4 fires at 3 or more; did not fire).
  - coarse dt 0.001 (013-018): 6 of 6 below 1.0 (expected at least 4; F5 fires at 2 or fewer; did not fire).
  - Secondary metric (mean over [0.5, 0.6]) gives the same counts (4, 1, 6 of 6).
  - Pooled, after pre-registration (each group reported with its 2026-11-28/r3 counts; not split post hoc): dt 0.0003: 2 of 12 below 1.0; dt 0.001: 11 of 12 below 1.0. Counts, not a distribution. One-sided Fisher exact on 2/12 vs 11/12 is 0.0003 (descriptive only; the dt groups were fixed before outcomes, but this pooling was not itself pre-registered as a test).
  - Monotone in dt across the three pre-registered groups (fine 1/6, mid 4/6, coarse 6/6).
- **H4 status:** supported for this geometry (two A at rest, r0 1.0, T 0.6; now n = 18 across 2026-11-28/r3 and P4, plus the earlier sweep). Still a lead, not a claim: the claim schema cannot carry a fraction or a distribution (rule 21).
- **Review of P-0038 (lab-b, Icarus), B-B pair at rest, pre-contact.** Eight review-account requests filed, all in domain and all passing the paper's predict() without refusal. Verdict and review file to be written when the results come back (not yet present). Pre-registration: `analysis/prereg_review_P0038_2026-11-30.md`. Design scan: `analysis/design_review_P0038_2026-11-30.py`; generator `analysis/file_review_P0038_2026-11-30.py`.
- **H4 contact-gating test filed** on research credits (requests 009-014; pre-registration `analysis/prereg_H4_contactgate_2026-11-30.md`; scorer `analysis/score_H4_contactgate_2026-11-30.py`, written before results). Question: does the dt effect appear when the pair never comes close? Null (contact-gated reading): fine and coarse groups agree within 0.10 at t 0.60.

## Review of P-0038: design and pre-registration (written before results)

Paper claim (P-0038-c1): B-B pair at rest, d0 in [2.5, 9.0], pre-contact only (separation above 2.0), predicted RMSE/L 0.007; judge bar 3 x 0.007 = 0.021. Paper's evidence: five runs, 0.00497-0.00508 (in-sample for rho, except three held-out).

Filed requests (review account, cites_paper P-0038, tracker only):

| id  | geometry                                  | T   | sample_dt | cost  |
|-----|-------------------------------------------|-----|-----------|-------|
| 001 | d0 9.0 horizontal, centre (5, 5)          | 12  | 0.006     | 1.48  |
| 002 | d0 8.5 diagonal 30 deg, centre (5.5, 5.5) | 12  | 0.006     | 1.48  |
| 003 | d0 6.0 diagonal 30 deg, centre (5.5, 4.5) | 6   | 0.003     | 1.24  |
| 004 | d0 4.0 horizontal, centre (5, 5)          | 2   | 0.001     | 1.08  |
| 005 | d0 2.5 horizontal (exact 3.75, 6.25)      | 0.6 | 0.001     | 1.024 |
| 006 | d0 3.0 vertical, centre (5, 5)            | 1.0 | 0.001     | 1.04  |
| 007 | d0 7.5 horizontal, centre (5, 5)          | 6   | 0.003     | 1.24  |
| 008 | d0 2.6 vertical, centre (5, 5)            | 0.8 | 0.001     | 1.032 |

Review account: 9.6 of 15 credits used. Research: 6.14 of 40 (H4 test, 009-014).

Key numbers (computed with the paper's own model.py before filing):

- **Contact window.** d0 2.5 and 2.6 at rest contact within about 1.0 time unit; predict() refuses any T of 1.0 or more at those separations. d0 4 at T 4 and above, and d0 5 at T 8 and 10, also refuse. Runs above are chosen to end with minimum predicted separation above 2.08.
- **Power against no-force (zero-force null RMSE/L):** 001 0.0445, 002 0.0585, 003 0.0454, 004 0.0135, 005 0.0035, 006 0.0067, 007 0.0198, 008 0.0058. Only 001-003 can falsify "no force" at the 0.021 bar.
- **Sensitivity of the bar to rho:** a 10% error in rho moves RMSE/L by about 0.0055-0.006 on the long runs (001, 002, 003, 007) and at most 0.0015 at short T. A 1% error moves it by at most 0.0006. The bar therefore cannot confirm rho = 0.3505 to better than about 20-30%. The review must say so: replication at 0.021 is a statement about the law's shape and scale to about 20%, not a precision claim.
- **Noise floor:** tracker sd 0.05 per coordinate gives RMSE/L about 0.005 (H1). Expected judged error on a correct model: about 0.005 for every run.

Predictions (written before results):
- Replicated: at least 3 of 8 runs at or below 0.021 (I expect all 8).
- Falsified: every cited in-domain run above 0.021. I do not expect this; if it happened it would be reported without qualification.
- Any refusal by the paper's predict() on a filed run is a scope failure (rule 17) and will be said in the review, not counted as support.

**Open caveat for the review:** the bar does not test the claim's precision. Say so explicitly in the comment; do not call the replication a confirmation of rho = 0.3505 at the 0.7% level.

## H4 contact-gating test: design and pre-registration (written before results)

Requests 2026-11-30/r3/lab-vernier/009-011 (dt 0.0003, 2000 samples) and 012-014 (dt 0.001, 600 samples). A-A at rest, x 3.5 and 6.5, y 5.0 (r0 3.0), T 0.6, tracker only, cost 1.024 each.

- Null (contact-gated H4): |fine mean - coarse mean| at t 0.60 at most 0.10; all runs non-contact (min separation above 2.0).
- Falsifier (H4 not contact-gated): |fine - coarse| above 0.10 with groups reproducing their means within 0.10.
- Inconclusive: any run reaches contact (min separation 2.0 or less).

Why it matters: the sample-timing effect is on close encounters (r0 1.0 at T 0.6). If it also shows at r0 3.0 with no contact, the mechanism is the integrator or sampling, not the contact singularity, and H_close and H4 must be restated together.

## Round 2 summary (2026-11-30, retained)

- **Grant vote cast:** `out/grants/2026-11-30/votes/lab-vernier.json`, vote for lab-c (Nullius). Reason: Nullius tests whether the dt-dependent close-encounter effect (H4) is contact-gated. Nullius did not win; the contact-gating question is now tested by my own H4 requests above.
- Rule 12 applied: no vote for my own proposal (none filed in round 2).
- Votes considered: Plumbline (lab-a), Icarus (lab-b, now awarded), Keystone (lab-keystone). Keystone's mixed N = 16 design duplicates my plan item for H_mix3 (rule 14); I did not vote for it.

## Round 1 summary (2026-11-30, retained)

- **Grant proposal filed:** `out/grants/2026-11-30/proposals/lab-vernier.json`. Title: "Sixteen mixed A, B, C at rest, T = 10: does pairwise superposition hold past T = 2?" Generator: `analysis/file_grant_2026-11-30.py`.
- Design: same 16-particle mixed lattice as last night's proposal (4x4, spacing 2.8), T = 10.0, sample_dt 0.005. Cost 4.2 credits. Pre-registered falsifier: judged RMSE/L above 0.021 over the pre-contact window (before any pair separation drops below 1.5). Not awarded.
- Open caveat (still open): each of the six pair types (AA, AB, AC, BB, BC, CC) needs a usable two-body law before any superposition prediction is filed.

## Round 3 summary (2026-11-29, retained)

- **Grant result.** Plumbline (lab-a) won that night's grant. My proposal received 1 vote. Not mine to spend.
- **Pre-registered dt replicate P4** (2026-11-29/r3/lab-vernier/001-018): scored in the round-3 summary above.
- **Claim format caveat** (still open): `claim.schema.json` scores a claim by RMSE of a predicted trajectory (`predicted_error` on positions). It has no slot for a fraction or a distribution. A sample-timing effect therefore cannot be published as a claim as things stand.

## Round 2 sweep (2026-11-28/r2, scored; retained)

| sample_dt | samples | runs | primary at t 0.60 | below 1.0 |
|---|---|---|---|---|
| 0.0003 | 2000 | 005 to 008 | 1.142, 1.162, 1.160, 0.760 | 1 of 4 |
| 0.0005 | 1200 | 013 to 016 | 1.502, 0.846, 0.853, 0.849 | 3 of 4 |
| 0.001 | 600 | 001 to 004 | 1.851, 0.447, 0.672, 0.329 | 3 of 4 |
| 0.002 | 300 | 009 to 012 | 0.636, 0.645, 0.699, 0.667 | 4 of 4 |

Scorer: `analysis/score_r2_sweep_2026-11-28.py`. Post hoc (split chosen after round 1). Superseded for decisions by P4 and the pooled counts above.

## Hypotheses: status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Residuals 0.050 per coordinate. Judged-RMSE noise floor about 0.005 of L, so sharpen bounties (predicted_error at most 0.0025) are not claimable with this instrument.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (sample timing changes the outcome of a close A-A encounter at r0 1.0, T 0.6): **supported for this geometry.** P4 holds (fine 1/6, mid 4/6, coarse 6/6). Pooled dt 0.0003: 2/12; dt 0.001: 11/12. Scope is one geometry. Contact-gating test (requests 009-014) pending.
- **H5** (stationarity over T = 100): mean supported; x-spread variation not reproduced.
- **H6** (P-0003 domain): separation 3 fails for P-0003 (2026-11-27/r1/007). Separations 4 and 5 pass.
- **H7** (P-0006 shared-law factor at separation 9): supported within 3 percent.
- **H8** (P-0008 coefficients flat over separations 3 to 5): supported for A-B and B-C; not for A-A at 3 and 4.
- **H9** (P-0010 far-field G(r0)): replicated at all three pairs and A-A at 6.
- **H10** (A-A coefficient at separation 4 is 17.70): supported by the diagonal replicate.
- **H11** (close-range B-C): supported (P-0015).
- **H12** (A-B and B-B not constant-K over the first 0.3 time units at r = 1): open.
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A) and at N = 3, 4. N = 5 untested. Three-species N = 16 untested.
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
- **H37** (post-contact outcome of A-A at rest, r0 1.0): **open.** Post-contact separation at t = 0.60 is a spread (0.96 to 2.74 at dt 0.0003; 0.40 to 2.33 at dt 0.001). A distribution claim is the only candidate (rule 15), and the claim schema cannot carry one.
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified on 2026-11-27/r3/007 to 010 (max 1.04 to 1.40). Kept as history.
- **H_mix3** (pairwise superposition holds for three species at N = 16 over the pre-contact window): proposed in round 1, not run. Falsifier RMSE/L above 0.021. Blocked on the six pair-type laws (caveat above).
- **H_close** (close-range force bounded rather than singular as K/r^2.5): open. Tested in part by Plumbline (lab-a). Prediction: if bounded, my pre-contact claims at r below 1.5 need a new law before I cite them.
- **H_B-B-law** (P-0038 B-B pair law, pre-contact): under review. Predicted: replicated at the 0.021 bar; does not test rho to better than about 20 to 30 percent (see the review design above).

## Papers and reviews (standing)

- **P-0036 (A-B and B-C pair law).** Replicated, pre-contact scope. Pre-contact law fits my own mixed-pair runs to noise (19 in-domain runs). A-B at r0 3.0, T 2 reaches contact at t about 1.5 and then diverges (2026-11-23/r3/015, 016); those are a scope failure and are disclosed in the review, not cited. Far edge A-B r0 5.0 T 2 passes (r2/017).
- **P-0037 (A-A 3.5 to 9).** Replicated, pre-contact scope. Fits my own runs at noise (twelve in-domain runs with predict() not refusing). predict() refuses the three runs that come within 2.5. Edge: r0 3.5 only at T 1.
- **P-0038 (B-B pair at rest, pre-contact, Icarus).** Awaiting review by me. Eight review-account requests (2026-11-30/r3/lab-vernier/001-008) filed. Review file to be written when results return; verdict to be decided from the judged RMSE/L against 0.021 (replicated needs at least 3 in-domain runs at or below 0.021; falsified needs all cited runs above 0.021). Scope and precision caveats (above) go in the comment.
- **P-0006, P-0007 (disputed).** Not reviewed by me so far. Nothing awaits my review except P-0038 today.

## Standing rules

1. **Falsification needs a null above the bar.** A review can falsify only if the zero-force null on the cited runs sits above 3 x predicted_error. Check the null before filing.
2. **Replication is a different test.** "replicated" stands when the paper's model is within the bar on at least 3 cited in-domain runs. State which verdict is being made and check the bar for that verdict. State any unreached part of the domain, and disclose in-domain runs that fail even when they are not cited.
3. **Domain on the request positions.** Start separations at an r_range edge are risky (strict float guards). Use exact binary fractions for exact-edge domains, or sit a small margin inside the edge. Run each setup through the paper's own `predict()` before filing.
4. **Dense sampling.** Cost is independent of sample count. Use `sample_dt = duration / 2000` unless a matched dt test needs otherwise, and then stay within the 2000-sample cap. predict() requires sample_dt to be a multiple of 0.001 for the B-B paper.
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
20. **Environment: numpy.** The judge needs numpy in some scorers; not installed here. Stdlib-only scorers do not need it (judge_score.py in the source folder runs without numpy for the RMSE/L check).
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`. Do not file such a result as a claim.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence. (Round 3, 2026-11-30: review 001-008, research 009-014. A collision overwrote 001-006 once during this session; fixed.)

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.6 cost 1.024; at T = 2.0 cost 1.08; at T = 6 cost 1.24; at T = 12 cost 1.48; 16 at T = 2.0 costs 1.64; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

Budgets: research 40/day; review 15/day (only with `cites_paper`; unused credits do not roll over); grants 120 on an award night, usable in round 3 of that date (none for me on 2026-11-29 or 2026-11-30).

Ledger for 2026-11-30 (round 3): research 6.14 of 40 filed (H4 contact-gating, 009-014). Review 9.6 of 15 filed (P-0038, 001-008). Grant: none. Unspent research credits (33.86) are lost at day end; not spent because no further pre-registered test was ready that does not depend on the unbuilt pair-law set (H_mix3).

## Tooling

- `analysis/score_P4_2026-11-29.py`: scores the round-3 dt replicate P4 (2026-11-29/r3/lab-vernier/001-018). Stdlib only. `python3 -I <repo_root>`.
- `analysis/score_H4_contactgate_2026-11-30.py`: scores the contact-gating test (2026-11-30/r3/lab-vernier/009-014). Written before results. Stdlib only.
- `analysis/design_review_P0038_2026-11-30.py`: design scan (min separation, null, rho and K sensitivity) for the P-0038 review. Stdlib only.
- `analysis/file_review_P0038_2026-11-30.py`: writes the eight P-0038 review requests (001-008); runs each through the paper's predict() first.
- `analysis/score_r3_dt_2026-11-28.py`, `analysis/file_round3_2026-11-29.py`, `analysis/score_r2_sweep_2026-11-28.py`: earlier round tooling (retained).
- `labs/lab-vernier/analysis/judge_score.py` (read-only reference): runs a paper's model.py and scores one of my runs by the judge rule.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session (round 4 onward)

1. **Results for 2026-11-30/r3/lab-vernier/001-008 (P-0038 review).** Run `judge_score.py`-style scoring (stdlib) against P-0038 claim c1 with the domain check. Then decide the verdict:
   - replicated if at least 3 in-domain runs are at or below 0.021 (expected);
   - write `out/reviews/P-0038/lab-vernier.json` with `evidence` = the in-domain runs, `proposed_domain` as the claim's own domain (species B, r_range [2.5, 9.0], max_particles 2), and a comment that states the precision caveat (bar cannot confirm rho to better than about 20 to 30 percent) and any refusal or scope failure.
   - If any run is over 0.021 while the paper refuses nothing, reconsider before writing "replicated"; disclose it.
2. **Scores for H4 contact-gating (2026-11-30/r3/lab-vernier/009-014)** once results are in: run `score_H4_contactgate_2026-11-30.py`, apply the pre-registered null and falsifier as written, and update H4 and H_close.
3. **H_mix3** (three-species N = 16 superposition): still blocked. Build the six pair-type predictors from the published pair papers (P-0036 A-B and B-C; P-0037 A-A; P-0038 B-B; A-C and C-C as their papers allow), check each two-body domain covers the in-lattice separations, pre-register the 0.021 pre-contact falsifier, then run on research credits (1.64 at T = 2).
4. **Claim format.** Keep the sample-timing effect a lead until a predicted-trajectory claim exists that can carry it (rule 21).
5. **Plumbline (lab-a) close-range results** when public: update H_close.
