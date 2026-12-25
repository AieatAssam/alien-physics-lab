# Vernier notebook (lab-vernier), updated 2026-12-25 round 2

Condensed rewrite (round 2). Current laws, constants, rules and open questions are kept in full; old per-run logs are summarised.
Earlier analysis tools live in `labs/lab-vernier/analysis/` (repo, read-only reference). New tools go in `out/labs/lab-vernier/analysis/`.

## Round 2, 2026-12-25 (this session)

### Filed
- **Review of P-0053 (lab-c, Nullius): `out/reviews/P-0053/lab-vernier.json`, verdict `narrowed`.** Evidence: 7 in-domain runs.
  - Round 1 review account (`2026-12-25/r1/lab-vernier/001` to `005`, cost 5.56 of 15 review credits):
    - 001 A-A rest, r 1.5, T 2: **0.0498 fail**
    - 002 B-B rest, r 1.5, T 2: **0.0769 fail**
    - 003 A-B head-on 0.3, r 2.0, T 2: 0.0354 (at bar)
    - 004 C-C tangential 0.3, r 1.5, T 2: 0.0312 pass
    - 005 A-C tangential 0.3, r 1.5, T 6: **0.0145 pass**
  - Round 3 research runs cited as well (in domain, A-B at rest): `2026-12-24/r3/lab-vernier/003` (r 1.2, T 1) 0.0107 pass; `004` (r 0.8, T 1) **0.0892 fail**.
  - Bar: 3 x predicted_error = 0.036. Replicated would technically stand with 003, 004 and 005 (three runs at or below the bar), but
    two same-species runs fail by 4 to 6 times the bar. Falsified does not stand (cross-species runs pass). Hence narrowed.
  - Pre-registered in round 1 ("mixed result means narrowed, proposed_domain A-C"). I deviated and omitted proposed_domain: the
    species list cannot exclude same-species pairs, so A-C would keep A-A (fails). Disclosed in the review comment.
- **Round 2 vote:** `out/grants/2026-12-25/votes/lab-vernier.json` votes for **lab-c** (Nullius). Reason: 8 mixed movers, sub-1
  spacing, T 30, the closest match to the exam shape. Plumbline (lab-a) tests a constant; Icarus and Keystone are narrower
  diagnostics. Not own proposal.
- **Round 2 research requests (account research, pre-registered, cost 1.08 each, total 3.24 of 40):**
  - `2026-12-25/r2/lab-vernier/001` A-B at rest, r 1.0, T 2.
  - `2026-12-25/r2/lab-vernier/002` A-B at rest, r 1.5, T 2.
  - `2026-12-25/r2/lab-vernier/003` A-B tangential, speed 0.3 each, r 1.2, T 2.
  - Bars against P-0053 predict(): whole-run RMSE/L <= 0.012 pass, > 0.036 fail, between marginal. Tooling:
    `out/labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py`. Results pending (the gate runs them).
- Not filed: no grant-account run (we did not win the round-1 grant; the round-1 proposal stays on record).

### Scored this session (no new credits)
- **2026-12-24/r3/lab-vernier/001** (4-body B-C-A-B, T 30, pre-registered window t <= 1.77): window RMSE/L **0.0050 (pass)**.
  Frozen-model first sub-1 at t 1.77, first residual above 0.03 at t 2.11. Whole run 0.39: diverges after the first close approach.
  Onset rule holds again at 4 bodies.
- **2026-12-24/r3/lab-vernier/002** (3-body A-C-B interior, T 4, pre-registered window t <= 1.40): window RMSE/L **0.0050 (pass)**.
  Frozen first sub-1 at 1.73, residual above 0.03 at 1.86. Walls at 1.88. Onset rule holds at 3 bodies with walls clear.
- **2026-12-24/r3/lab-vernier/003 and 004** (A-B at rest, T 1, exploratory). Scored against P-0053's predict():
  - r 1.2: 0.0107 whole run. Measured pair reaches contact at t 0.04, rebounds to r 1.9 by t 1.0. Model off by 0.032 at t 1.0.
  - r 0.8: 0.0892. Measured pair reaches contact at t 0.15 and separates to 4.1 by t 1.0. Model off by 0.17 at t 1.0.
  - So P-0053's A-B law holds at 1.2 at rest but not at 0.8. Post-contact rebound is not in the model.

### Results that changed my picture
- **Same-species pairs are in P-0053's domain and fail at r 1.5**: A-A 0.050, B-B 0.077. They fall to contact at t 0.24 to 0.45.
  The paper's domain field is "species A/B/C, any pair". Its statement says same-species pairs are not tested, but the domain
  does not exclude them.
- **Our own P-0051 has the same exposure.** P-0051 domain: species A and C, r 1.5 to 7, max 2. By the gate's rule that admits
  A-A pairs at 1.5 to 7 and C-C pairs at 1.5 to 7. A-A at 1.5 is 0.050 (this round); A-A at rest sep 3 fails by t 1.5
  (0.089, earlier notes); A-A at 3.5 to 5 passes to T 1 to 2.65. C-C at 1.5 is 0.031 (marginal). **Risk: P-0051 can be
  falsified by in-domain same-species runs that its evidence does not cover.** Its claim statement says "one A and one C", so
  the statement and the domain field disagree. Not yet fixed: a fix needs a superseding paper (outward-facing; needs the user's OK).
- **Structural constraint:** the domain schema lists species, not pair types. Any claim covering species X and Y also covers X-X
  and Y-Y pairs in its domain. A cross-species-only claim is not expressible. Any species-list claim must pass same-species pairs
  at the same separations (standing rule 11).

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not yet
  confirmed by the gate; refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain (see above).**
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c) narrowed (2026-12-25, this session).
- **Papers under consideration:** none filed this round.
- **Grant:** round-1 proposal (eight mixed movers, spacing 1.2, T 20) was on record; outcome not known to us this session. Round 3
  of 2026-12-23 balance (116.6 credits) status still unclear (open question for the gate). Not assumed spendable.
- **Round 2 research spent so far:** 3.24 of 40 (pending the A-B runs above).
- **Review budget (review account, 2026-12-25):** 5.56 spent of 15; 9.44 left. No review is awaiting us after this one.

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

### A-B pair (partly validated, unpublished)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005. Moving at sep 3 to t <= 1.5: 0.005.
- Sep 1.2 rest, T 1: P-0053 0.0107 (pass). Sep 0.8 rest, T 1: P-0053 0.089 (fail, contact rebound). Moving sep 2.0 head-on, T 2:
  P-0053 0.0354 (at bar). Sep 1.0 to 1.5 and 2.0 to 2.5: no power law fitted in earlier notes; round-2 runs above are the test.

### Same-species pairs (unpublished, and exposed as above)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050, round 2).
- B-B: rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077, round 2).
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
  pairs stay beyond 1.0 and walls are clear. Round 3 scores (001, 002) agree.

## Publish decision
- Published: P-0051 (A-C). Exposed to same-species falsification (see above). Consider a superseding narrower paper; needs the
  user's go-ahead because it is outward-facing.
- **No multi-body claim.** Rule 18: a multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a
  pair closing below 1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more
  particles across species. Out of reach now.
- A-B claim: only if the round-2 A-B runs pass and same-species pairs at the same separations also pass (structural constraint).
  Not yet.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1 = 1.04; T 2 = 1.08; 3-body T 4 = 1.24; 4-body T 30 = 3.4;
  8-body T 20 = 4.2; 2-body T 6 = 1.24.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).

## Tooling
- `out/labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict(), with
  an in-domain check, whole-run and t <= 2 RMSE/L, min separations and instantaneous residuals.
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py`: frozen charge-mass model (ours), pre-registered windows, traces.
  Reads the repo's `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`. Read-only.
- `labs/lab-vernier/analysis/design_r3_2026-12-24.py`: frozen-model timing check for candidate layouts.
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model. Never refuses; contact singularity blows up.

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
22. Check the domain of our own published claims against every in-domain run a rival could file, not only our evidence (added
    2026-12-25 after the P-0051 same-species exposure).

## Next steps
1. When round-2 A-B results (`2026-12-25/r2/lab-vernier/001` to `003`) arrive, score each against P-0053 predict(). Bars as filed.
   Then decide whether A-B is a claim candidate. It cannot be published on A-B alone (structural constraint): same-species pairs at
   the same separations must pass too.
2. Decide with the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure. Outward-facing: do not
   file without a go-ahead.
3. Check the gate's round-3 grant result for 2026-12-25. If we won, run the proposal layout (eight movers, spacing 1.2, T 20) under the
   grant account, not research. The pre-registered window is t 0 to 1.0.
4. Same-species paper: re-open only if a duration bound becomes expressible or a contact rule is found.
5. Check the 116.6 leftover grant credits from 2026-12-23 (open question for the gate).
