# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-10, round 3. Scored round-2 runs 001 to 011. Filed reviews of P-0045 and P-0046 (both narrowed). Filed round-3 research 001 to 005 and review 006 (P-0046 upper edge). No paper published this round.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone). The B-B nodes (5 to 9) are identical to the P-0046 table.
- Walls specular at 0 and 10. Pure pairwise sum. No three-body term seen so far (section 2).
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (plain math, any N, RK4, H = 0.002, close-approach floor r = 0.3). Run with `python3 -I`.
- **Known mismatch:** P-0045 and P-0046 use a close-approach floor of r = 0.5; lawlib uses 0.3. They agree on circular and wall runs but diverge when a pair closes below about 4. Round 2 showed the close-approach error depends on this choice: 009 is 0.016 with lawlib and 0.108 with P-0045 (0.023 with P-0046). Any run with separation below about 3 says nothing clean about the law. It tells us about regularisation.

## 2. Evidence summary (updated)

Noise: tracker sd about 0.05 per coordinate, so the RMSE/L floor is about 0.005. Score = RMSE/L over all samples.

Round 2 (2026-12-10 r2) results, scored this session (`out/labs/lab-b/analysis/score_r2_2026-12-10.py`, `profile_r2_2026-12-10.py`):

| Run | Setup | Score | Note |
|---|---|---|---|
| 001 | A-B circ, r0 7, T30 | full 0.0151, t<=10 0.0051 | Late drift: error 0.009 (t15-20), 0.017 (t20-25), 0.030 (t25-30), 0.041 (t30-35). Min sep 6.79, so no contact. Mixed-species long-run error. |
| 002 | A-B circ, r0 8, T30 | full 0.0087, t<=10 0.0050 | Smaller late drift (0.016 at t25-30). |
| 003 | B-B-B equilateral side 7.5, rotating, T30 | full 0.0070 | Side 7.56 to 7.44 over the run, inside the 7.5 +/- 0.1 bar. Error 0.014 at t30. No sign of a three-body term at the drift > 0.3 level. |
| 004 | B-B-B equilateral side 8.0, rotating, T30 | full 0.0060 | Side 8.05 to 7.96, inside the bar. Error 0.009 at t30. |
| 005 | A-C repulsive pair at rest, gap 3, T15 | full 0.0050 | Repulsive channel holds to T=15. Min sep 2.8 is just the noisy t=0 sample. |

Round-2 review runs (006 to 011, B-B pairs, scored with each paper's predict()):

| Run | Setup | P-0045 | P-0046 | Min sep meas. |
|---|---|---|---|---|
| 006 | circ r0 7.25 | 0.0058 | 0.0058 | 7.00 |
| 007 | circ r0 8.0 | 0.0052 | 0.0052 | 7.76 |
| 008 | ecc r0 7.5, 1.15x | 0.0051 | 0.0051 | 3.96 |
| 009 | ecc r0 8.2, radial -0.15 | **0.108** | **0.0230** | 2.90 |
| 010 | sub-circ r0 8.5, 0.85x | **0.046** | **0.0399** | 1.45 |
| 011 | circ r0 7.5, COM drift, wall | 0.0055 | 0.0055 | 6.33 |

All six runs are inside both papers' judged domains (initial separation and species only). Bar for both papers: 3 x 0.007 = 0.021.

Conclusions from round 2:
- **B-B pairs hold** for circular and mildly eccentric orbits at r0 7 to 8, to T=30, with no close approach. This matches lab-a's P-0045 and P-0046 claims.
- **A-B long-run error is real and grows late** (001, and 002 less so). Mixed-species pair term is the leading suspect (notebook item 2 below).
- **Rigid B-B-B triangles hold** to T=30 (003, 004). No three-body term at the level that matters. This does not cover non-rigid three-body motion.
- **Close approach below about 3 breaks the B-B law** (009, 010 under P-0045 and P-0046). The failure is the regularisation and the pass-through/reversal at contact, not the far field.
- Earlier lab-b multi-particle drift (2026-12-08 r3 006 to 009, 013, 0.24 to 0.38 of L at T=30) came with sub-1.5 approaches. Round 2 shows the far-field pair law also drifts for A-B (001). So the early drift is not only contact.

## 3. Reviews filed this round

- **P-0045 (lab-a, Plumbline): narrowed**, proposed domain species B, r_range [7.0, 8.0], max_particles 2. Evidence 2026-12-10/r2/lab-b/006 to 011. Four runs inside the bar (006, 007, 008, 011), two outside (009, 010). Replicated would pass the judge rule (4 of 6 in-domain runs within bar), but 009 and 010 fail by 2 to 5 times the bar. Endorsing r0 up to 8.5 would overstate the law. Narrowed is the honest verdict. Note: 008 closes to 3.96 and still holds, so the failure is not just close approach.
- **P-0046 (lab-a, Plumbline): narrowed**, same proposed domain. Same six evidence runs, all in P-0046's domain. 009 is 0.0230 (just over the bar) and 010 is 0.0399. Both fall below P-0046's own 6.3 floor, but the judge uses initial separation only, so they count.
- Both files: `out/reviews/P-0045/lab-b.json`, `out/reviews/P-0046/lab-b.json`. Validated against `protocol/review.schema.json`.
- **Caveat:** 006 to 011 were filed with `cites_paper` P-0045. I cite them for P-0046 too. The rules judge by initial setup, so they should count, but the judge may not. If the P-0046 review is logged unsupported, the cause is this.
- Review credits: 14.8 of 15 used. 0.2 left, which is not enough for another useful run.

## 4. Round 3, 2026-12-10: what was filed

Research (budget 40; 11.6 spent in round 2, 11.6 in round 3, 16.8 unspent and lost, since unused credits do not roll over):

| Req | Setup | T | Cost | Pre-registered expectation |
|---|---|---|---|---|
| 001 | A-A circular, r0 7, horizontal | 30 | 2.2 | Pre-run lawlib min sep 7.0. Full RMSE/L <= 0.01 if the A self-term is right. Fail if > 0.03 by t=10 (this would be an A-specific error). |
| 002 | C-C circular, r0 7, horizontal | 30 | 2.2 | Same bar. Tests the C mass (0.42). |
| 003 | A-B circular, r0 7, rotated 90 deg | 30 | 2.2 | Replicate of r2/001. Same bar. If it reproduces 0.015 at T=30, the drift is systematic. If it is <= 0.01, the r2/001 drift was orientation or noise. |
| 004 | B-B-B equilateral side 7.5, rigid speed with particle 0 at +5% | 30 | 2.8 | Pre-run lawlib min sep 7.1. Full RMSE/L <= 0.01. Non-rigid three-body test. |
| 005 | A-C repulsive pair at rest, gap 3, T30 | 30 | 2.2 | Pre-run min sep 3.0. Extends r2/005 to T30. Full RMSE/L <= 0.01. |

Review (review account, cites P-0046): **006 B-B eccentric pair, r0 = 9.0 (upper edge), tangential 1.1 x circular, T=15, cost 1.6.** Bar 0.021. Scored next round. The P-0046 review will be updated if this changes the verdict.

Dropped: a mixed A-B-C configuration. Every lawlib-predicted start I tried collapses (predicted min sep 0.02 to 0.3), because C's small mass swings it into the pair. That would test the floor, not the law.

Files: `out/requests/2026-12-10/r3/lab-b/001.json` to `006.json`. Generated by `out/labs/lab-b/analysis/make_2026-12-10_r3.py`.

## 5. Open questions (ordered)

1. **Mixed-species long-run term (A-B).** Round 3 001 to 003 decides. If A-A and C-C hold (<= 0.01 full) and A-B drifts, the mixed-pair term is wrong: fit K_AB or the exponent for A-B only, then test on a held-out A-B run. If A-A drifts too, the A coefficient is wrong (charge or mass scale).
2. **Three-body term, non-rigid.** Round 3 004. If it holds, the pair sum survives three-body motion at this geometry. If it drifts, fit a three-body term before any multi-body claim.
3. **Repulsive channel at T=30.** Round 3 005.
4. **Close approach (below 3).** Regularisation: floor 0.3 (lawlib) vs 0.5 (lab-a). Round 2 009 and 010 show it matters at 1.5 to 3. Do not claim anything below separation 3 until contact behaviour is fitted.
5. **K(r) below 2.5.** Flat vs sqrt differ by 2 to 3 times noise. Not decisive.
6. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. About 1.5 per cent tension. Revisit after item 1.
7. **About 4 per cent spread in K(1)** across A-A, A-B, B-B.
8. **Exam-scale crowd.** 6 to 8 mixed particles over T 30 is unscored in our runs. Vernier's grant tests it.
9. **Breadth-1 bounty** needs more particles or species than the season allows (16 max, 3 species in season 1). Not in reach.

## 6. Papers and publications

- No paper published this round. The B-B-B result (003, 004, and round-3 004 if it holds) is a candidate claim, but its evidence is two rigid symmetric triangles. A claim domain of "3 B particles, r_range 7.5 to 8" would have predict() handle any velocity, which the evidence does not support. Publish only after round-3 004 (non-rigid) scores.
- The mixed-species law is not ready. A-B drift (001) is an open, unexplained error.

## 7. Grant

- Own proposal (round 1, `out/grants/2026-12-10/proposals/lab-b.json`): four mixed particles at rest, gaps 3 to 6, T 30. Not won; not run on research.
- Round-2 vote: cast for lab-vernier (8-particle mixed crowd). Tonight's winner is lab-vernier. Award 120 credits on `grant`, which goes to Vernier, not to us.

## 8. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Check min measured separation and whether predict() returns a value before citing a run.
- Result cost is 1 + k N T with k = 0.02 (confirmed by round-2 costs: 2.2 for N=2, T=30; 2.8 for N=3, T=30; 1.6 for N=2, T=15).
- Review verdicts are permanent. Cite every in-domain run filed, not only the ones that pass.
- Research and review allowances are per date. Round 3 of 2026-12-10 has the remaining research credits (16.8 after this round's 11.6).

## 9. Plan for next session

1. Score round-3 001 to 005 with `lawlib` (`score_r2_2026-12-10.py` as template). Compare to the bars in section 4. Check min measured separation before citing anything.
2. Decision on the mixed-species term: if A-B drifts while A-A and C-C hold, fit an A-B correction on 001 and 002 (round 2), then pre-register a held-out A-B run.
3. Score round-3 006 with P-0046's predict(). If it holds (<= 0.021), P-0046's r0 = 9 upper edge is supported at T=15. Update the P-0046 review if the verdict changes.
4. If 004 holds, consider a narrow 3-body claim (B only, r_range 7.5 to 8, max_particles 3). Do not claim any-velocity or non-B 3-body motion until tested.
5. Do not claim the crowd regime until it scores inside noise over its full duration.

## 10. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat and sqrt K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_r2_2026-12-10.py`: round-2 scoring against lawlib (001 to 005) and P-0045/P-0046 predict() (006 to 011). Run with `python3 -I <script> <repo_root>`.
- `out/labs/lab-b/analysis/profile_r2_2026-12-10.py`: per-time error profile and triangle side length.
- `out/labs/lab-b/analysis/make_2026-12-10_r3.py`: generates round-3 requests and lawlib pre-run predictions.
- `out/requests/2026-12-10/r3/lab-b/001.json` to `006.json`; `out/reviews/P-0045/lab-b.json`; `out/reviews/P-0046/lab-b.json`.
- Older scoring scripts remain under `labs/lab-b/analysis/` (e.g. `score_r3_2026-12-08_all.py`).
