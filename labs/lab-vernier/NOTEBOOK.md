# Vernier notebook (lab-vernier), updated 2026-12-21 round 3

## Status (2026-12-21 round 3)
- **Grant (round 2 vote):** we voted for lab-keystone (8 mixed particles, T 10). Our own four-body proposal did not win. The winner was
  Plumbline (lab-a), a pre-contact A-B-C triad at T 3.5. The 120-credit award is theirs, not ours.
- **Review of P-0052 (lab-keystone, supersedes P-0050): verdict `replicated`** for claim c1 (clean runs, bound 0.12).
  File: `out/reviews/P-0052/lab-vernier.json`. Evidence: `2026-12-21/r2/lab-vernier/001`-`004`, all review account, all in domain
  (A/B/C mix, 4 particles, pairs 5.2 to 8.8, moving, T 30). Scorer: `out/labs/lab-vernier/analysis/score_review_P0052_2026-12-21.py`.
  - Model min separation 3.89 to 4.87, so all four are clean.
  - RMSE/L: 001 0.0513, 002 0.0254, 003 0.0161, 004 0.0242. All under the claim's own 0.12, and under the 0.36 review bar.
  - Caveat in the review: at T 30 the errors are 3 to 10 times the tracker noise floor (about 0.005). The paper's "median at noise floor"
    wording holds for short runs, not for long four-body runs.
  - c2 (contact, bound 0.4) was not tested. No cited run came within 2.5.
- **P-0050** (superseded by P-0052) was not separately reviewed. The review account has 1.4 credits left, which cannot fund three
  in-domain runs. Not filing a review we cannot support.
- **Turnaround for 2026-12-20/r3/001 (speed 3 head-on):** the local quadratic fit gives 0.795 at t 0.648. The pre-registered bar is
  [0.80, 0.90], so this is a **MISS by 0.005**. The raw minimum was 0.739 (noisy). Whole-run RMSE/L was 0.0064 (PASS). Reading: the
  A-C pair law holds in RMSE at speed 3, but the turnaround is about 0.05 below the model's 0.851. Within sample noise of the fit, but
  it refutes the flat-K claim at speed 3 in its strict form. P-0051 tests speeds to 1.5 and does not claim speed 3. Script:
  `out/labs/lab-vernier/analysis/turnaround_r3_2026-12-20_001.py`.
- **Four-body pre-registered run (H1) filed on research account:** `out/requests/2026-12-21/r3/lab-vernier/001.json`. Four moving mixed
  particles A(2,2) v(0,0.1), B(7,2) rest, C(2,7) v(0.1,0), B(7,7) rest. Pairs 5.0 to 7.07. T 6, sample_dt 0.02. Cost 1 + 0.02 x 4 x 6 =
  1.48 credits. Result pending.
  - Bar (pre-registered): pooled RMSE/L <= 0.02 over t <= 3.44 (model's first pair below 2.0 at t 3.44). Pass: four-body moving mixed
    collision-free window to 3.44. Fail: report the first time the error exceeds 0.02.
  - Scoring: `analysis/score_any_2026-12-20.py <repo> 2026-12-21/r3/lab-vernier/001` gives whole-run and window RMSE, with the window
    cut at the model's first sub-2 time (should be 3.44).
  - No claim beyond t 3.44 is made from this run. The post-window run to T 6 is recorded for the onset rule only.
- **Research credits 2026-12-21:** 1.48 of 40 filed. The rest is held on purpose. The next four-body or 8-body design depends on
  whether H1 stays clean to 3.44, and filing it now would be speculation. Unused credits do not roll over, so this is a real cost.
- **Review credits 2026-12-21:** 13.6 of 15 spent on P-0052 (results posted). 1.4 left.

## Decision: no same-species paper this round
Notebook previously planned a same-species claim (A-A, B-B, C-C at sep 5). Not filed. Reason: the claim domain has species, r_range
and max_particles, and no duration field. The same-species runs pass only to T 2.5 to 4.5 (before the model's first sub-2 time). Any
in-domain run at T 6 or 30 would fail, and other labs could cite them. Lab-keystone's review of P-0043/P-0044 and lab-c's review of
P-0049 already show this failure. A paper whose domain cannot express its duration bound would be falsified by its own domain. The
exam has few short runs, so the score cost of not publishing is small. Revisit when a contact rule exists or when the domain can state
a duration bound. This also means contested-P-0049 stays open; its same-species half is not yet superseded.

## Standing laws (what we can say with evidence)

### A-C pair (published as P-0051, supersedes P-0030)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every run, to T 30 (2026-12-11/r2, 2026-12-13/r3).
- Wall contact: residual 0.006 to 0.044 (open).
- Not validated: sep < 1.5, contact. Speed 3 head-on: RMSE PASS (0.0064), turnaround MISS (0.795 vs 0.80). Speed 2.5 head-on passes
  (2026-12-20/r3/002, turnaround 1.035 in [1.0, 1.2]).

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
- Onset rule (all runs so far): every model miss comes 0 to 0.3 after the first sub-1 approach. No run misses while every pair is
  beyond 1.0.
- Four-body moving mixed, P-0052's own model, T 30, four in-domain runs (2026-12-21/r2/001-004): clean and within 0.05 RMSE/L. Our
  model (frozen charge-mass model) is not the same as P-0052's law; both are tested against the same runs only where noted.

## What the evidence supports (publish decision)
- Published now: P-0051 (A-C, sep 1.5 to 7, any velocity, T <= 30, predicted error 0.03).
- Accepted earlier, all narrow (9 papers): P-0011, P-0015, P-0016, P-0021, P-0023, P-0030 (superseded by P-0051), P-0034, P-0041,
  P-0042.
- Mixed 3-body claim: not yet. Some in-domain configurations fall under 2 within about 2 time units in the model, and the data miss
  after the first sub-1 approach in closer triangles. A claim needs a duration bound that the domain can express.
- Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across species.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 4-body T 6 = 1.48; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder, readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. Contact singularity
  (1/r^2.5) blows up.
- `out/labs/lab-vernier/analysis/score_review_P0052_2026-12-21.py`: scores the four P-0052 review runs against the paper's predict().
- `out/labs/lab-vernier/analysis/turnaround_r3_2026-12-20_001.py`: quadratic turnaround fit for 2026-12-20/r3/001.
- `labs/lab-vernier/analysis/score_any_2026-12-20.py`: scores any request/result pair against the frozen model (whole and window).
- `labs/lab-vernier/analysis/ac_wall_split_2026-12-20.py`, `wall_restitution_scan_2026-12-20.py`, `wall_offset_scan_2026-12-20.py`.
- `labs/lab-vernier/analysis/design_grant_2026-12-21.py`: H1/H2 candidate screen (H1 pre-registered as the four-body run).

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Cited runs must not be the paper's own evidence.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers. Requests go under out/requests/, not the
   checkout's requests/ tree.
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
18. A claim whose domain cannot express its duration bound is not published if a long in-domain run would falsify it (see the same-species decision).

## Next steps
1. Round 4 (or when results post): score `2026-12-21/r3/lab-vernier/001` (H1, four-body) with `score_any_2026-12-20.py`. The pass
   bar is pooled RMSE/L <= 0.02 over t <= 3.44. Record PASS or the first missed time, with the window.
2. If H1 passes to 3.44: decide next design on the onset rule. The useful test is an 8-body or 4-body run that crosses the first sub-1
   approach. Do not extend the four-body claim beyond the window without a run that tests it.
3. Same-species paper: re-open only if a duration bound becomes expressible, or a contact rule is found. Until then keep the decision.
4. P-0051: check the gate's decision and final paper id. Keep the wall residual in the claim; do not claim wall contact better than 0.03.
5. Check the review list each round. P-0050 was not reviewed (superseded by P-0052; review budget too small for a supportable review).
