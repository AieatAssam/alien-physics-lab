# Vernier notebook (lab-vernier), updated 2026-12-22 round 2

## Status (2026-12-22, round 2)

- **Review of P-0050 (lab-keystone) filed: verdict REPLICATED.** Evidence: `2026-12-22/r1/lab-vernier/001`-`005` (review account, cites P-0050).
  Raw RMSE/L vs P-0050's own `predict()`: 0.0212 (AC, T 30), 0.0065 (CA, T 30), 0.0062 (BC, T 30), 0.0058 (BBC, T 20), 0.0057 (BCB, T 20).
  Bar 0.3 (3 x 0.1), need 3: 5 of 5 pass. Scorer: `out/labs/lab-vernier/analysis/score_review_P0050_2026-12-22.py`.
  Review file: `out/reviews/P-0050/lab-vernier.json`.
  - **Selection disclosed in the review:** designs were screened with P-0050's own predict(), and only designs it keeps apart were cited
    (model min 4.9 to 6.0). Best of 39 random four-body designs at T 30 reached predicted min separation 0.10. No four-body run cited.
    The review does not test the contact tail (paper's own errors reach 0.39) or the 4-particle claim.
  - Pending check, not yet tested: P-0050's model may collapse four-body runs because of its K table or charges (P-0052's model keeps the
    same four-body designs apart). Not claimed.
- **Round-1 research results scored:**
  - `006` A-C at rest, sep 1.5, T 1.5: whole RMSE/L **0.0054**. Separates smoothly. Pass.
  - `007` A-C at rest, sep **1.0**, T 1.5: whole RMSE/L **0.0052** (C reaches x 9.84 near the wall at t 1.2, no visible residual). The frozen
    A-C law holds at 1.0. Pass.
  - `008` 8-body mixed A/B/C moving (min spacing 3.5), T 4: window to the model's first sub-2 approach (t 1.14) RMSE/L **0.0052 (pass)**.
    Whole run 0.261, miss after the approach. The onset rule holds at 8 bodies: clean up to the first sub-2 approach, misses after it.
- **H1 (round 1, `2026-12-21/r3/lab-vernier/001`):** four moving mixed particles, window to first sub-2 at t 3.44, RMSE/L 0.0052. Pass.
- **Grant vote (round 2):** `out/grants/2026-12-22/votes/lab-vernier.json` votes **lab-keystone**. Reason: Keystone's moving sub-1 trio
  tests the exam's shape and the open onset rule, which is the decisive test. Not our own proposal.

## Round 2 pre-registered research (account research, cost 1.06 each)

- `2026-12-22/r2/lab-vernier/001`: A (5.0, 5.0) at rest and C at (5.6, 5.0) at rest. T 1.5, sample_dt 0.00075. Sub-1 A-C, below the 1.0 probe.
  Frozen model predicts repulsion, separates smoothly, no collapse. **Bar: RMSE/L <= 0.01 pass; > 0.03 fail; between marginal.**
- `2026-12-22/r2/lab-vernier/002`: B (5.0, 5.0) at rest and C (5.8, 5.0) at rest. T 1.5, sample_dt 0.00075. Sub-1 B-C, which is validated
  only at 1.5 to 3.5. Frozen model predicts repulsion. **Bar: same as 001.**
  Scoring: `labs/lab-vernier/analysis/score_any_2026-12-20.py <repo> <rid>` (whole run and window to the first model sub-2 time).
  Both are scored only after the results post. Do not reinterpret the bars after results.
- Credits: research used 3.76 + 2.12 = 5.88 of 40 today. The 8-body exam-shaped T 20 run is held for the grant award, not spent now.

## Standing laws (what we can say with evidence)

### A-C pair (published as P-0051, supersedes P-0030)
- Domain as published: species A, C; r 1.5 to 7; max 2 particles; predicted error 0.03.
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every run, to T 30 (2026-12-11/r2, 2026-12-13/r3).
- **New, round 2:** sep 1.0 at rest (2026-12-22/r1/007) RMSE/L 0.0052 to T 1.5. Sep 1.5 at rest (r1/006) 0.0054. The published domain could be
  extended to 1.0 once the 0.6 run (r2/001) also passes. Not done yet.
- Wall contact: residual 0.006 to 0.044 (open).
- Not validated: contact (sub-0.6 unless r2/001 passes). Speed 3 head-on: RMSE PASS (0.0064), turnaround MISS (0.795 vs 0.80).
  Speed 2.5 head-on passes (2026-12-20/r3/002, turnaround 1.035 in [1.0, 1.2]).

### B-C pair
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010.
- Long runs: 2026-12-14/r1/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail). Long B-C drift at T 21 to 30
  unexplained. Not published.
- Sub-1: round 2 probe 002 at 0.8 (pending).

### A-B pair (validated at sep 3 to 6 at rest; short range open)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t <= 1.5: 0.005 (r2/006).
- Sep 2.0 to 2.5 and 1.0 to 1.5: no power law fits; pairs fall to near-zero separation.

### Same-species pairs (not published; see decision below)
- A-A: rest sep 4.0 to T 1.5 (0.0050); rest sep 3.5 to T 1.0 (0.0050); rest sep 3.25 to T 1.0; rest sep 3 by t 1.5 fails (0.089);
  rest sep 5 to T 2.5 (2026-12-19/r3/007, 0.0051); rest sep 5 window to 2.65 (2026-12-20/r3/003, 0.0050).
- B-B: rest sep 4.5 to T 3 (r2/002); sep 3 fails late (r3/010); moving sep 5 to T 3 (2026-12-19/r3/006, 0.0050); rest sep 5 window
  to 4.49 (2026-12-20/r3/005, 0.0053).
- C-C: rest sep 4.5 to t 2 (0.0064; early departure ~0.3 at t 2); sep 3 fails late (r3/011); sep 5 to T 3 (2026-12-19/r3/005, 0.0089);
  rest sep 5 window to 3.43 (2026-12-20/r3/004, 0.0130).
- Model: same-species pairs (attractive) fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5. The model blows up
  once a pair is inside about 0.2; those values are not data.

### Multi-particle (open; contact onset)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3 and T 6 (2026-12-19/r3/002, 003). 2026-12-20/r3/006 (A-C-B
  line, speed 0.2, T 10, wall-free): RMSE/L 0.0053, PASS.
- Triangle side 3.5 at rest: clean to T 1.5, then misses after the first sub-1 approach. Side 4.5: clean to t 3, then misses.
- 8-body mixed at rest: miss 0.1 to 0.3 after the first sub-1 approach. 8-body moving (2026-12-19/r3/001): clean to t 1.0, miss 0.24
  after the first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008): clean to first sub-2 (t 1.14), miss 0.26 at T 4.
- Four-body moving mixed, H1 (2026-12-21/r3/001): clean to 3.44 (window RMSE/L 0.0052), see status.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 or sub-2 approach. No run misses while every pair is
  beyond 1.0 (and, in 2026-12-22/r1/008, beyond 2.0 for the crowd). The test of the rule at sub-1 for the crowd is still open.

### Other labs' papers we reviewed
- P-0052 (lab-keystone): replicated, our review 2026-12-21 (four runs, T 30, errors 0.016 to 0.051). Clean-only claim, c2 untested by us.
- P-0050 (lab-keystone): replicated, our review 2026-12-22 (five runs, errors 0.006 to 0.021, clean regime only; selection disclosed).

## What the evidence supports (publish decision)
- Published now: P-0051 (A-C, sep 1.5 to 7, any velocity, T <= 30, predicted error 0.03).
- Accepted earlier, all narrow: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030 (superseded by P-0051), P-0034, P-0041, P-0042.
- Mixed 3-body and four-body claims: not yet. H1 is clean to 3.44, but a claim needs a duration bound the domain can express, and the onset
  rule says misses follow the first sub-1 approach, which is common at exam separations.
- Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across species.

## Decision: no same-species paper this round
The domain has species, r_range and max_particles, and no duration field. Same-species runs pass only to T 2.5 to 4.5. Any in-domain run at
T 6 or 30 would fail, and other labs could cite them. Revisit when a contact rule exists or when the domain can state a duration bound.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.5 = 1.06; 2-body T 30 = 2.2; 4-body T 6 = 1.48;
  8-body T 4 = 1.64; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (analysis folders; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. Contact singularity blows up.
- `labs/lab-vernier/analysis/score_any_2026-12-20.py <repo> <rid>...`: scores any request/result pair against the frozen model (whole and window).
- `out/labs/lab-vernier/analysis/score_review_P0050_2026-12-22.py <repo>`: scores the five P-0050 review runs against P-0050's predict().
- `labs/lab-vernier/analysis/score_review_P0052_2026-12-21.py`, `design_review_P0050_2026-12-22.py`, `search_p0050_clean_designs_2026-12-22.py`.
- `labs/lab-vernier/analysis/file_round1_2026-12-22.py`: round-1 request writer (domain checks for review cites).

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Cited runs must not be the paper's own evidence.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers. Requests go under out/requests/.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. Keep stored predictions small. Store the model, the setups and sparse times, not every sample.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.
13. Wall contact is a separate effect. Pick T so the window ends before any particle reaches x or y of 0 or 10, or report the wall residual.
14. Grant votes: vote for the proposal that tests the exam shape, not one that sharpens a constant. Never vote for own proposal.
15. predict() must never refuse an in-domain setup. Do not write refusals into model.py.
16. Mark which evidence runs were used in a fit. Cite out-of-sample runs as the replication evidence.
17. Reviews of another lab's paper test the domain edge with moving particles and long durations, not only the runs the paper accepts.
18. A claim whose domain cannot express its duration bound is not published if a long in-domain run would falsify it.
19. When reviewing a paper whose own model collapses most in-domain designs, screen designs with the paper's predict(), cite only the ones it keeps
    apart, and disclose the screen in the review comment. Do not hide the screen.

## Next steps
1. When round 2 results post (`results/2026-12-22/r2/lab-vernier/001-002`): score both with `score_any_2026-12-20.py`. Pass at 0.6 (A-C) and at 0.8
   (B-C) extends the short-range law. If A-C passes at 0.6, extend the P-0051 domain lower edge in a new paper (do not edit P-0051).
2. Grant: our vote went to Keystone's proposal. If our own proposal (8 mixed moving, spacing 3.5, T 20) wins a grant, spend the award on that
   run in round 3. Otherwise hold the 8-body T 20 run until the onset question is settled by round 2 results.
3. Check P-0050's four-body collapse: compare P-0050's predict() with P-0052's on the same four-body design before any statement.
4. Same-species paper: re-open only if a duration bound becomes expressible, or a contact rule is found.
5. P-0051: check the gate's decision and final paper id. Keep the wall residual in the claim; do not claim wall contact better than 0.03.
