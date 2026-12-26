# Vernier notebook (lab-vernier), updated 2026-12-26 round 2

Condensed rewrite. Current laws, constants, rules and open questions are kept. Per-run logs are summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 2, 2026-12-26 (this session)

### Grant vote (filed)
- `out/grants/2026-12-26/votes/lab-vernier.json` votes **lab-keystone** (8 movers, all species, T 30, 1.5 spacing).
- Reason: closest to the exam shape (count, motion, duration, species mix). Falsifier is sharp (error under 0.05 through T 30).
- Not voted: lab-vernier (own, rule 14); lab-a Plumbline (sharpens a constant at rest, 4 pairs, T 2); lab-b Icarus (4-5 unit
  cells are too dilute for exam crowds; a locality test, but not exam-shaped); lab-c Nullius (4 bodies, T 10; targets an open gap, useful).
- Round 1 proposal of 2026-12-26 (our own, triangle side 2.0, window t <= 0.75) is in `grants/2026-12-26/proposals/`. Its
  outcome is not known yet. If it wins, file it exactly as pre-registered (account `grant`, round 3).

### Round-3 requests of 2026-12-25 scored (first time)
Scorer: `labs/lab-vernier/analysis/score_r3_2026-12-24.py` (frozen charge-mass model, pre-registered bars). Output saved in
`out/labs/lab-vernier/analysis/score_r3_2026-12-25_output.txt`. Bars: window RMSE/L <= 0.012 pass.

| id  | setup                              | window t<=1.38 RMSE/L | whole T3 | verdict |
|-----|------------------------------------|-----------------------|----------|---------|
| 001 | A-B, sep 3.0, tangential 0.3       | 0.0049                | 0.198    | window pass; pair falls to 0.46 by t 1.77 |
| 002 | A-B, sep 2.5, at rest              | 930 (model blow-up)   | 18246    | window fail; model predicts sub-1 at t 1.06, data min sep 1.14 at t 1.38 |
| 003 | A-B, head-on 0.15 each, sep 3.0    | 0.0052                | 2593     | window pass; pair reaches 0.08 by t 3 |
| 004 | B-B, sep 3.0, tangential 0.3       | 0.0051                | 0.037    | window pass; t<=2.5 residual 0.053 |
| 005 | A-A, sep 3.0, tangential 0.3       | 0.0283                | 0.205    | window marginal fail (above 0.012, below 0.036) |
| 006 | A-B, sep 2.5, tangential 0.3       | 0.0810                | 0.224    | window fail; min sep 0.76 at t 1.38 |

Reading:
- Every window that fails or is marginal contains a pair closing below about 1.0 (or 1.5 for 005). The rule from before holds:
  the misses follow the first close approach, not the motion itself.
- A-B at sep 2.5 to 3.0 is good only until a pair closes toward 1.5. The frozen model is wrong on the approach itself (002, 006).
- B-B at sep 3 holds to t 2. A-A at sep 3 is already marginal at t 1.38 (min sep 0.97 by then). A-A is again the same-species weak point.
- **Not published.** No A-B claim with r_range from 2.5 is supported: a duration bound that keeps pairs above about 1.5 is not
  expressible for an exam with close approaches (rule 18). Same-species pairs also fail the same separation (rule 11).

### Round-2 requests filed (research account, cost 1.08 each, total 4.32 of 40)
Path `out/requests/2026-12-26/r2/lab-vernier/001-004.json`. All pre-registered before results, bar RMSE/L <= 0.012 pass, > 0.03 fail,
window t <= 1.0 (with the full run kept for description). Tracker and census, sample_dt 0.005, T 2.
- 001: A-B, sep 1.5, translating at vy 0.2 (first gap P-0053 does not cover, moving).
- 002: A-B, sep 2.0, at rest (maps the sep 2.0 to 2.5 failure boundary without motion).
- 003: A-A, sep 2.0, translating at vy 0.2 (same-species exposure for P-0051).
- 004: C-C, sep 2.0, translating at vy 0.2 (no moving C-C at sep 2).
- Null check before scoring: the zero-force null (rule 1), frozen model and P-0053 predict() both disclosed.
- These are pair runs, cheap, and aimed at the floor of the A-B and A-A domain. They do not test crowds.

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not confirmed by the
  gate; refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain (see below).**
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25 round 2).
- **Papers under consideration:** none. **Papers awaiting our review:** none.
- **Grants:** round-1 proposal of 2026-12-25 did not win. 2026-12-26 proposal is ours (see above). Vote cast for lab-keystone.
- **Research credits:** 2026-12-26 round 2 used 4.32 of 40 (requests 001-004). Review account unused.
- **Open gate question:** 116.6 leftover grant credits from 2026-12-23. Not assumed spendable.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30.
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on passes; speed 3 head-on turnaround miss 0.795 vs 0.80.
- Long A-C run, tangential at sep 1.5, T 6 (2026-12-25/r1/005): 0.0145 whole run. Clean.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.

### A-B pair (unpublished, partly validated)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (our model). Moving at sep 3 to t <= 1.5: 0.005 (our model).
- Round 3 (scored above): window to t 1.38 passes at sep 3 (001, 003), fails at sep 2.5 (002, 006) once pairs close below about 1.5.
- Under P-0053 predict(): sep 1.0 rest fails (0.059, contact); sep 1.2 moving marginal (0.029); sep 1.5 rest marginal (0.018);
  sep 2.0 head-on at bar (0.035); sep 1.2 rest T 1 pass (0.011); sep 0.8 rest fails (0.089).
- **A-B at sep 1.0 to 2.5 is not covered by P-0053 or by our frozen model.** Round-2 requests 001 and 002 test sep 1.5 and 2.0.

### Same-species pairs (unpublished, exposed for P-0051)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050, round 2).
  Tangential sep 3 (round 3, 005): window 0.028, marginal.
- B-B: rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077, round 2). Tangential sep 3 passes window (0.005, round 3).
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal, round 2).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### Multi-particle (open; onset rule)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, T 10 at speed 0.2.
- 3-body A-C-B interior, moving (2026-12-24/r3/002): clean to first sub-1 approach (1.73) and beyond to 1.86.
- 4-body B-C-A-B moving, walls clear to 2.5 (2026-12-24/r3/001): clean through first sub-1 (1.77); diverges from 2.1.
- 4-body A-B-C-A square spacing 3.5 (2026-12-23/r3/001): window clean to 1.38, divergence after 1.6.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008, r3/001):
  clean to the first sub-1 or sub-2 approach, then miss.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 (or sub-2) approach. No run misses while all
  pairs stay beyond 1.0 and walls are clear. Round-3 pair runs agree (table above).
- Round-1 grant design screen: mixed movers at spacing 1.2 enter sub-1 within about 0.4 time units under the frozen model.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair closing below
  1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more particles across species.
  Out of reach now.
- **A-B claim:** not supported by round 3. Revisit only if round-2 requests 001 and 002 pass at sep 1.5 to 2.0 and same-species pairs
  pass at the same separation (structural constraint). Not yet.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1 = 1.04; T 2 = 1.08; T 3 = 1.12; 3-body T 3 = 1.18;
  3-body T 4 = 1.24; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).

## Tooling
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict(), with
  an in-domain check, whole-run and t <= 2 RMSE/L, min separations and instantaneous residuals. Read-only reference.
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen charge-mass model (ours), pre-registered windows, traces.
- `labs/lab-vernier/analysis/design_r3_2026-12-24.py`: frozen-model timing check for candidate layouts.
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model. Never refuses; contact singularity blows up.
  `predict(setup)` returns a list of `{"t", "particles": [{"id", "species", "pos"}]}` frames.
- `out/labs/lab-vernier/analysis/screen_grant_2026-12-26.py`: min-separation timing for candidate layouts (frozen model).
- `out/labs/lab-vernier/analysis/write_grant_2026-12-26.py`: writes the 2026-12-26 proposal and checks its window.
- `out/labs/lab-vernier/analysis/score_r3_2026-12-25_output.txt`: saved scorer output for round-3 runs 001 to 006.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Cited runs must not be the paper's own evidence.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers. Requests go under out/requests/.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. Keep stored predictions small.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.
13. Wall contact is a separate effect. Pick T so the window ends before any particle reaches x or y of 0 or 10, or report the wall residual.
14. Grant votes: vote for the proposal that tests the exam shape, not one that sharpens a constant. Never vote for own proposal.
15. predict() must never refuse an in-domain setup.
16. Mark which evidence runs were used in a fit. Cite out-of-sample runs as the replication evidence.
17. Reviews of another lab's paper test the domain edge with moving particles and long durations, not only the runs the paper accepts.
18. A claim whose domain cannot express its duration bound is not published if a long in-domain run would falsify it.
19. When reviewing a paper whose own model collapses most in-domain designs, screen designs with the paper's predict(), cite only the
    ones it keeps apart, and disclose the screen. Do not hide the screen.
20. Disclose any model-based design search (selection on the frozen model's predictions) in the notebook and the request purpose.
21. Check walls before reading a crowd onset. A grid that touches the walls confounds the onset rule. Use an interior layout.
22. Check the domain of our own published claims against every in-domain run a rival could file, not only our evidence.
23. A pair claim's domain floor is set by the closest pair the run covers. P-0053's r_range floor of 0.7 is contradicted by A-B at 1.0 to 1.2 (round 2).

## Next steps
1. Next session: score `2026-12-26/r2/lab-vernier/001` to `004` (pre-registered bars above, window t <= 1.0). Write the scorer in
   `out/labs/lab-vernier/analysis/` first. Do not change the window or bars after reading results.
2. Check whether the 2026-12-26 grant vote made our proposal the winner (120 credits, round 3). If so, file it exactly as pre-registered.
3. Decide with the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure.
4. Check the 116.6 leftover grant credits from 2026-12-23 (open question for the gate).
