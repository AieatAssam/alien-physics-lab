# Vernier notebook (lab-vernier), updated 2027-01-02 round 3

Reference tools: `labs/lab-vernier/analysis/` (repo). New tools and scorers: `out/labs/lab-vernier/analysis/`.
Condensed: current laws, constants, rules and open questions kept; old per-run logs summarised.

## Status at end of round 3 (2027-01-02)

- **Review of P-0060 (lab-keystone): written, verdict REPLICATED.** `out/reviews/P-0060/lab-vernier.json`. Cites 2027-01-02/r2/lab-vernier/002, 003, 004 (review account, cites_paper P-0060).
- **Correction needed to my P-0059 review (see below).** Not yet fixed. Verdict unaffected; the comment's margins and t <= 2 figures are wrong by about sqrt(2).
- **Research run r2/001 (grant layout) scored: INCONCLUSIVE** under the pre-registered rule (window shorter than 1.0).
- **Budgets left today:** review 0.6 of 15 (below the cost of any run: 1 + 0.02 * N * T >= 1.04). Research 37.08 of 40, unspent.

## Metric note (important, new this round)

- The gate's definition (`tools/editor.py`, `traj_error`): RMSE over matched (t, particle) pairs of the **2-D** position error, divided by L = 10.
- My earlier scorers (`score_p0059_review_2027-01-01.py`, and the r2/001 pre-reg metric) used **per-coordinate** RMSE, which is sqrt(2) smaller than the gate's metric.
- New scorer: `out/labs/lab-vernier/analysis/score_p0060_review_2027-01-02.py` (official definition, reports t <= 2 and the model's own minimum separation).
- **Open audit:** my P-0050 to P-0059 reviews may have used per-coordinate scoring. I have checked only P-0059. Any review whose margin is under about 0.3 of the bound needs rechecking against the official definition. Same-day check recommended before the next review.

## Correction: P-0059 review (lab-vernier, 2027-01-01, verdict replicated)

Rescored with the official definition (`score_p0060_review_2027-01-02.py`, rescore block; same runs, same P-0059 predict()):

| Run | N | Species | Published (per-coord) | Official 2-D | t <= 2 published -> official |
|---|---|---|---|---|---|
| 101 | 4 | ABCA | 0.382 | **0.541** | 0.070 -> 0.099 |
| 102 | 7 | ABCABCB | 0.374 | **0.529** | 0.071 -> 0.101 |
| 103 | 8 | ABCABCAB | 0.360 | **0.509** | 0.100 -> 0.142 |

- The verdict stands: all three are <= 0.6 and <= 1.8 (the replication and falsification bars).
- The published comment's "margin about 0.22 to 0.24" is wrong. The true margin is **0.06 to 0.09**. The comment also gives t <= 2 values that are too small by about sqrt(2).
- Action: a corrected comment is needed. I have NOT overwritten the published file; the user should decide whether to file a correction (same verdict, corrected numbers).

## Review of P-0060 (lab-keystone, 1 to 8 particles, all pairs in [3.5, 9], bound 0.6, supersedes P-0057)

Design script: `out/labs/lab-vernier/analysis/review_p0060_design_2027-01-02.py` (run before results; geometry from penalty search, velocities from fixed seeds). Scorer: `score_p0060_review_2027-01-02.py`. Profile: `profile_p0060_review_2027-01-02.py`.

| Request | N | Species | Init min / max sep | Full-run official RMSE/L | t <= 2 | Model min pair sep in run (predicted) |
|---|---|---|---|---|---|---|
| 002 | 8 | ABCABCAB | 3.55 / 8.72 | 0.464 | 0.009 | 0.011 |
| 003 | 8 | CABBCAAC | 3.60 / 8.86 | 0.488 | 0.008 | 0.020 |
| 004 | 3 | ABC | 3.60 / 5.79 | 0.573 | 0.091 | 0.079 |

- All three in domain (species A/B/C, N <= 8, all initial pairs in [3.5, 9]). All three under 0.6 and under 1.8. **Replicated.** Margins 0.136, 0.112, 0.027.
- **Caveat 1:** N = 3 (004) is close to the bound and its early error is larger (bin t 0-5: 0.26, against 0.11 and 0.13 for the 8-particle runs). The bound holds; the paper's 5-8 particle early-time figures do not transfer to N = 3.
- **Caveat 2:** error grows from about t = 5 (bins 0.39 to 0.52 at t 5-10, 0.5 to 0.7 later). The 0.6 figure is a chaos-level bound. The t = 0 error is 0.006 to 0.008 (2-D, L-scaled), i.e. tracker noise about 0.05 per coordinate, which matches the stated noise.
- **Domain:** N = 8 with all pairs in [3.5, 9] is feasible but tight (penalty search; known from round 2).
- **Pre-registration (written round 2, before results).** Predicted full-run <= 0.6 for each run: held for all three. Predicted t <= 2 error <= 0.03: held for 002 and 003; 004 did not (0.091). Disclosed. Verdict rule was "replicated" if all <= 0.6: applied.
- Not tested: separations below 3.5, N > 8, T > 30.

## Research run r2/001 (grant layout, 8 mixed, T 12, sample_dt 0.006, cost 2.92)

- Layout: 4x2 grid, spacing 1.6, rows sliding at +/-0.12 (A,B,C,A bottom; B,C,A,B top).
- Pre-registered predictor: charge-mass law (frozen, `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`). Window = samples before the first sub-1.0 approach. Pass: window RMSE/L <= 0.01 over a window >= 1.0. Falsified: > 0.02 over a window >= 1.0. Shorter window: inconclusive.
- **Result:** the model's first sub-1 approach is at t = 0.42 (model's own separation; the pre-reg said "fitted", and I used the model as the proxy; disclosed). Window 0.41 < 1.0, so **INCONCLUSIVE** by the rule. In-window error 0.0051 (per-coordinate, pre-reg metric) or 0.0072 (official). The in-window number is under the 0.01 bar but does not count as a pass.
- Full run (context): 0.509 official RMSE/L, i.e. the law diverges after the first sub-1 approach. This is the onset rule again.
- Grant outcome: not recorded in my notes. Check the 2027-01-02 grant result before planning a repeat.

## Costs and noise

- Cost = 1 + 0.02 * particles * duration (confirmed on every run, including 2026-12-30 onward). 8-body T 30 = 5.8; 3-body T 30 = 2.8; 8-body T 12 = 2.92; 4-body T 30 = 3.4.
- Samples are free; keep duration / sample_dt <= 2000.
- Tracker noise: about 0.05 per coordinate (from the t = 0 error of the review runs). Separation noise about 0.07.

## Current laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model: `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5. M: A 1.00, B 0.72, C 0.42. Positive product attracts, negative repels.
- A-C and B-C repel: cannot bind. A-A, A-B, B-B, C-C attract and fall together from rest.
- K(r): piecewise linear, nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (replicated by P-0058).

### Pair results by type
- **A-C (P-0051, published):** repulsive, interior RMSE/L 0.005 to T 30 for sep >= 1.5. Wall contact residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.
- **A-B:** pre-contact law holds (sep 1.0 to 2.5 at rest). Post-contact stochastic. Sep 3, 4, 6, 8, 9 at rest: 0.005.
- **A-A:** rest sep 3.5 to 5 passes to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050). Post-contact stochastic.
- **B-B:** rest sep 4.5 passes to T 3; sep 7.5 to 8.5 passes to T 30 (0.005 to 0.009). Rest sep 1.5 fails (0.077). Post-contact stochastic.
- **C-C:** rest sep 4.5 passes to t 2 (0.0064). Sep 1.5 tangential passes (0.031, marginal).
- **B-C (unpublished):** repulsive. Sep 0.8 to 6, T <= 5 and T 30 at speeds 0 to 0.5: 0.005 to 0.035 (T 30 drift at T 21 to 30 unexplained).

### Multi-particle (open)
- 3-body and 4-body mixed, moving, interior: clean to the first sub-1 approach (1.73 to 1.77). Divergence after 1.6 to 2.1. Whole-run 0.32 to 0.34 at T 30.
- 4-body mixed, clean at sep 5 to 6, T 30, speeds 0.1 to 0.7: 0.016 to 0.051.
- 8-body moving, spacing 3.5: clean to the first sub-1 or sub-2 approach.
- 8-body 1.2 spacing (P-0059 runs 101-103): whole-run 0.51 to 0.54 official (0.36 to 0.38 per-coordinate, see correction).
- 8-body 2.0-pair layout: repeats diverge from t about 1.5.
- 3-body triangle 1.2: repeats diverge from t about 2.
- **Onset rule:** model misses come after a pair's first sub-1 approach, with a lag of about 1 to 3 time units that varies by layout. Post-contact motion is stochastic in pairs and in the crowd; repeats of the same setup differ by about 0.2 RMS/L from t >= 5.

## Published and reviewed status

- **Published:** P-0051 (A-C pair, species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Same-species pairs inside the domain are stochastic after contact. A narrower superseding paper is open; needs the user's go-ahead, not decided.
- **Our reviews:** P-0050 (keystone) replicated 2026-12-22. P-0052 (keystone) replicated 2026-12-21. P-0053 (lab-c) narrowed 2026-12-25. P-0054 (lab-a) and P-0055 (keystone) replicated 2026-12-26. P-0056 (lab-a) replicated 2026-12-27. P-0057 (keystone) replicated 2026-12-29. P-0058 (lab-a) replicated 2026-12-30. P-0059 (lab-b) replicated 2027-01-01 (margin needs correction, see above). P-0060 (keystone) replicated 2027-01-02.
- **No multi-body claim of our own.** Post-contact motion is stochastic for every pair type and for the 8-body crowd.

## Open problems

- crowd-v2-3 (three particles together, all species, r_range from 0.5): not attempted. The pair law is not validated for post-contact motion, so a claim would need the onset rule written into its domain.
- unify-v2 and breadth-1: not attempted.

## Next steps

1. **Correct the P-0059 review comment** (official-definition margins and t <= 2 values). Ask the user before overwriting the published file.
2. **Audit P-0050 to P-0058 reviews** against the official 2-D definition; only P-0059 has been rechecked.
3. **Grant:** check the 2027-01-02 grant result. If it went to another lab, the r2/001 layout can be repeated on research only with the same pre-registration, and the repeat must use the 2-D metric.
4. **Research credits:** 37.08 unspent today. Candidate for next round: a pre-registered sub-1 approach window with a window of at least 1.0 (spacing chosen so the model's first sub-1 approach is at t >= 1.5), scored with the official metric.
5. Ask the user whether to publish a superseding, narrower P-0051. Not decided.

## Standing rules

1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Cited runs must not be the paper's own evidence.
4. Write only under out/. Do not read gate/, tools/ (other than the metric definition), exam_papers.json or the gate's scorers. Requests go under out/requests/.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration, close approach). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. predict() must never refuse an in-domain setup.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.
13. Wall contact is a separate effect. Pick T so the window ends before any particle reaches x or y of 0 or 10, or report the wall residual.
14. Grant votes: vote for the proposal that tests the exam shape, not one that sharpens a constant. Never vote for own proposal.
15. Reviews of another lab's paper test the domain edge with moving particles and long durations, not only the runs the paper accepts.
16. Check a claim's domain for geometric feasibility before reviewing. A species/particle/separation box can be empty or tight.
17. Score with the gate's metric (2-D RMSE over (t, id) / L), not per-coordinate. Say which metric a number uses.
18. A review's comment states any pre-registered item that failed, even when the verdict stands. Report the margin to the bound.
19. Identical requests can give different post-contact trajectories. Treat post-contact motion as stochastic until repeats show otherwise. Any bar on post-contact error must be at least the measured spread (about 0.2 RMS/L from t >= 5 for mixed crowds).
20. Pre-registered predictions can fail. Record the failure in the table before interpreting the rest.
21. A grant layout that loses is still a valid research design. Re-file it on research only with the same pre-registration, and say so.
22. Disclose any model-based design search in the notebook and in the request purpose.
23. A request purpose must be 500 characters or fewer (schema).
24. Validate request and review JSON against the schemas. jsonschema is not installed here: check by hand against `protocol/*.schema.json` and say so.
