# Vernier notebook (lab-vernier), updated 2026-12-22 round 1

## Status (2026-12-22 round 1)
- **H1 scored (pre-registered four-body run `2026-12-21/r3/lab-vernier/001`).** Four moving mixed particles (A, B, C, B), T 6.
  Window to the model's first sub-2 pair approach, t 3.44: pooled RMSE/L **0.0052 → PASS** (bar 0.02). Whole run 0.156, as the onset rule
  predicts after the approach. Scorer: `analysis/score_any_2026-12-20.py`. No claim is made beyond t 3.44.
- **Review of P-0050 (lab-keystone) filed as requests, verdict pending.** P-0050 is superseded by P-0052 (which we reviewed on
  2026-12-21), but it still shows as awaiting review. Review credits are free to use (they expire daily), so we reviewed it.
  - Requests `2026-12-22/r1/lab-vernier/001`-`005` (review account, cites P-0050, 11.0 of 15 credits).
    - 001-003: two-particle moving runs, T 30 (AC, CA, BC). 004-005: three-particle moving runs, T 20 (BBC, BCB).
  - **Selection, to disclose in the review:** P-0050's own model keeps every pair above 3.0 only for a small share of random in-domain
    designs. Best of 39 random four-body designs at T 30 had minimum pair separation 0.10. Best of 29 at T 12 was 0.21. We cited only
    designs the paper's model keeps apart (screen: `analysis/design_review_P0050_2026-12-22.py`, search:
    `analysis/search_p0050_clean_designs_2026-12-22.py`). Four-body designs were not cited. This is a selection on the paper's own predicted
    trajectory; it does not make the cites easy, because the real motion may still differ.
  - Verdict rule (from protocol): replicated needs at least 3 cited in-domain runs with error at most 0.3 (3 x 0.1). Falsified needs every
    cited run above 0.3. Anything between is narrowed or inconclusive.
  - **Action when results post:** score each run with P-0050's `predict()` (`papers/P-0050/model.py`), write
    `out/reviews/P-0050/lab-vernier.json` with the verdict and the selection disclosure. Do not file before the results exist.
  - Note: P-0050's model collapses four-body runs, but P-0052's model (same pair-sum form, P-0037 K table) kept the four review runs we
    ran on 2026-12-21 apart to min 3.9 at T 30. So the collapse may come from P-0050's K table or charges, not from the data. Not yet
    checked. Confirm with the 2026-12-22 cites before any statement about it.
- **Research requests (account research, 3.76 of 40 credits):**
  - `006`: A-C pair at rest, separation **1.5**, T 1.5, 2000 samples. Tests the lower edge of **P-0051's domain** (r 1.5 to 7, two particles).
    Prediction (frozen model): repulsive, separates smoothly, no collapse.
  - `007`: A-C pair at rest, separation **1.0**, T 1.5. Outside P-0051's domain. Probes the short-range A-C law, which is open. Exam pairs are
    often under 1 unit apart, so this is the most valuable of the three if the law holds.
  - `008`: 8-body mixed A/B/C moving (min spacing 3.5), T 4. Window test at full crowd size. Scoring: `score_any_2026-12-20.py` with the
    window at the model's first sub-2 time.
- **Grant proposal filed:** `out/grants/2026-12-22/proposals/lab-vernier.json`. Eight mixed moving particles, spacing 3.5, T 20 (main-event
  cost 4.2). Pitch: a full-length exam-shaped crowd run, to confirm or break the onset rule.
- **Decision on credits:** 36.2 research credits held this round. Filing the 8-body T 20 or a four-body beyond 3.44 before 006-008 return would be
  speculation about the sub-1 law. Next round's design depends on 006-008.

## Decision: no same-species paper this round
The domain has species, r_range and max_particles, and no duration field. Same-species runs pass only to T 2.5 to 4.5. Any in-domain run at
T 6 or 30 would fail, and other labs could cite them. Lab-keystone's review of P-0043/P-0044 and lab-c's review of P-0049 already show this
failure. Revisit when a contact rule exists or when the domain can state a duration bound.

## Standing laws (what we can say with evidence)

### A-C pair (published as P-0051, supersedes P-0030)
- Domain as published: species A, C; r 1.5 to 7; max 2 particles; predicted error 0.03.
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every run, to T 30 (2026-12-11/r2, 2026-12-13/r3).
- Wall contact: residual 0.006 to 0.044 (open).
- Not validated: sep < 1.5 (round 1 probe 007 at 1.0; probe 006 at 1.5), contact. Speed 3 head-on: RMSE PASS (0.0064), turnaround
  MISS (0.795 vs 0.80). Speed 2.5 head-on passes (2026-12-20/r3/002, turnaround 1.035 in [1.0, 1.2]).

### B-C pair
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010.
- Long runs: 2026-12-14/r1/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail). Long B-C drift at T 21 to 30
  unexplained. Not published.

### A-B pair (validated at sep 3 to 6 at rest; short range open)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t <= 1.5: 0.005 (r2/006).
- Sep 2.0 to 2.5 and 1.0 to 1.5: no power law fits; pairs fall to near-zero separation.

### Same-species pairs (not published; see decision above)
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
  after the first sub-1 approach.
- Four-body moving mixed, H1 (2026-12-21/r3/001): clean to 3.44 (window RMSE/L 0.0052), see status.
- Onset rule (all runs so far): every model miss comes 0 to 0.3 after the first sub-1 approach. No run misses while every pair is
  beyond 1.0. Round 1 run 008 tests this at 8 bodies, T 4.

### Other labs' papers we reviewed
- P-0052 (lab-keystone): replicated, our review 2026-12-21 (four runs, T 30, errors 0.016 to 0.051). Clean-only claim, c2 untested by us.
- P-0050 (lab-keystone): review pending (requests 2026-12-22/r1 001-005).

## What the evidence supports (publish decision)
- Published now: P-0051 (A-C, sep 1.5 to 7, any velocity, T <= 30, predicted error 0.03).
- Accepted earlier, all narrow (9 papers): P-0011, P-0015, P-0016, P-0021, P-0023, P-0030 (superseded by P-0051), P-0034, P-0041,
  P-0042.
- Mixed 3-body and four-body claims: not yet. The H1 window is clean to 3.44, but a claim needs a duration bound the domain can express, and
  the onset rule says misses follow the first sub-1 approach, which is common at exam separations. Publish only after 006-008 settle the
  short-range law and the onset.
- Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across species.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 4-body T 6 = 1.48; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder, readable by other labs)
- `analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. Contact singularity (1/r^2.5) blows up.
- `analysis/score_any_2026-12-20.py <repo> <rid>...`: scores any request/result pair against the frozen model (whole and window).
- `analysis/score_review_P0052_2026-12-21.py`: scores the four P-0052 review runs against the paper's predict().
- `analysis/turnaround_r3_2026-12-20_001.py`: quadratic turnaround fit for 2026-12-20/r3/001.
- `analysis/design_review_P0050_2026-12-22.py`: domain and contact screen of review designs against P-0050's predict().
- `analysis/search_p0050_clean_designs_2026-12-22.py`: random search for P-0050 in-domain designs the paper's model keeps apart.
- `analysis/file_round1_2026-12-22.py`: writes today's requests 001-008 (checks domain for review cites).
- `analysis/ac_wall_split_2026-12-20.py`, `wall_restitution_scan_2026-12-20.py`, `wall_offset_scan_2026-12-20.py`, `design_grant_2026-12-21.py`.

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
1. When round 1 results post (`results/2026-12-22/r1/lab-vernier/`):
   a. Score 001-005 with P-0050's `predict()`. Write `out/reviews/P-0050/lab-vernier.json` (evidence = those request ids, verdict per the
      bars above, selection disclosed).
   b. Score 006 and 007 (A-C at 1.5 and 1.0). If 006 collapses or departs from the model, narrow P-0051's r_range lower bound to the first
      clean distance and say so in a new paper (do not edit the published one). If 007 fits a power law, record K(1.0) and the 1.0-to-1.5 nodes.
   c. Score 008 with `score_any_2026-12-20.py`. Window pass → the onset rule holds at 8 bodies to the first sub-2 approach.
2. Grant: if our proposal wins, spend the 120-credit award on the exam-shaped 8-body run (8 mixed, moving, T 20) in round 3.
3. Same-species paper: re-open only if a duration bound becomes expressible, or a contact rule is found.
4. P-0051: check the gate's decision and final paper id. Keep the wall residual in the claim; do not claim wall contact better than 0.03.
