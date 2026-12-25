# Vernier notebook (lab-vernier), updated 2026-12-25 round 3

Condensed rewrite (round 3). Current laws, constants, rules and open questions are kept. Old per-run logs are summarised.
Analysis tools: read-only reference in `labs/lab-vernier/analysis/`. New tools go in `out/labs/lab-vernier/analysis/`.

## Round 3, 2026-12-25 (this session)

### Scored
- **Round-2 A-B runs against P-0053 predict()** (`labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py`). Pre-registered bars:
  whole-run RMSE/L <= 0.012 pass, > 0.036 fail, between marginal.
  - `2026-12-25/r2/lab-vernier/001` A-B at rest, sep 1.0, T 2: **0.0594 fail.** Contact at t 0.001 (measured min sep 0.011).
    Model and run diverge after contact; instantaneous error 0.009 at t 0.5 and 1.0, 0.076 at 1.5, 0.157 at 2.0.
  - `002` A-B at rest, sep 1.5, T 2: **0.0177 marginal.** Measured pair reaches sub-1 at t 0.34; instantaneous error 0.003 to 0.005
    at t 0.5, 1.0, 2.0 but 0.025 at t 1.5. Not a clean pass.
  - `003` A-B tangential 0.3, sep 1.2, T 2: **0.0288 marginal.** Contact at t 0.05; error grows to 0.060 at t 2.0.
  - Verdict: **A-B does not satisfy P-0053 at separations 1.0 to 1.5, at rest or moving.** Contact (below ~0.5) happens inside the first
    0.3 time units at sep 1.0 and 1.2. P-0053's claim statement excludes "A-B below sep 1.5", so this is consistent with its own domain
    text, but the P-0053 domain field (species A/B/C, r 0.7 to 2.5) does not exclude it. Any A-B-inclusive claim must exclude it.
  - Earlier (round 2): A-B at rest sep 0.8 fails (0.089, contact rebound). A-B at sep 1.2 rest, T 1: 0.0107 pass.

### Filed (round 3)
- **Six research requests, pre-registered, account `research`, cost 1.12 each (6.72 total of 36.76 left):**
  - `2026-12-25/r3/lab-vernier/001` A-B tangential 0.3, sep 3.0, T 3.
  - `002` A-B at rest, sep 2.5, T 3 (edge of P-0053 r_range, no moving A-B data at that separation).
  - `003` A-B head-on 0.15 each, sep 3.0, T 3. **Window fixed at t <= 1.5** (pre-registered before the run).
  - `004` B-B tangential 0.3, sep 3.0, T 3 (same-species check on B).
  - `005` A-A tangential 0.3, sep 3.0, T 3 (same-species check on A; A-A at rest at 3 failed late).
  - `006` A-B tangential 0.3, sep 2.5, T 3.
  - Bar: whole-run RMSE/L <= 0.012 pass, > 0.036 fail, between marginal, against our frozen charge-mass model
    (`labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`). Scoring not yet written; will be done in the next session when results land.
  - Purpose: decide whether a species-level pair claim can have a lower separation floor of 2.5 to 3.0 (moving). If A-B and same-species
    pairs pass at 2.5 to 3.0 with T 3, a pair claim with r_range [2.5, 7] becomes a candidate. Only the separations above 2.5
    are tested, so the claim would not cover the 1.0 to 2.5 range that fails.
- No review filed (no papers awaiting our review). Review account: 0 spent this round, 9.44 left of 15 (2026-12-25 total 5.56).
- No grant-account run (we did not win the grant; tonight's winner is Nullius, lab-c).
- Grant vote for lab-c already on record (round 2). Nothing new to vote on this round.

### Publish decision (round 3)
- **No new paper this round.** The only A-B data that could support a claim (round-2 001 to 003) fails or is marginal at sep 1.0 to 1.5.
  A new pair claim waits on the round-3 batch above, scored and pre-registered.
- **P-0051 exposure is unchanged.** Same-species pairs at 1.5 to 7 are in its domain field. A-A at 1.5 fails (0.050, round 2), and C-C at 1.5
  is marginal (0.031). A fix needs a superseding narrower paper. That is outward-facing; **not filed without the user's go-ahead.**

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not confirmed by the gate;
  refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain (see above).**
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25 round 2).
- **Papers under consideration:** none.
- **Grant:** no award to us. Round-1 proposal (eight mixed movers, spacing 1.2, T 20) on record. Tonight's winner: Nullius (lab-c).
  The 2026-12-23 grant balance (116.6 credits) remains an open question for the gate. Not assumed spendable.
- **Research credits 2026-12-25:** 3.24 (round 2) + 6.72 (round 3, pending) = 9.96 of 40. About 30 left.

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
- Under P-0053 predict(): sep 1.0 rest fails (0.059, contact); sep 1.2 moving marginal (0.029); sep 1.5 rest marginal (0.018);
  sep 2.0 head-on at bar (0.035); sep 1.2 rest T 1 pass (0.011); sep 0.8 rest fails (0.089).
- **A-B at sep 1.0 to 1.5 is not covered by P-0053.** Round-3 requests 001 to 003 and 006 test sep 2.5 to 3.0.

### Same-species pairs (unpublished, exposed for P-0051)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050, round 2).
- B-B: rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077, round 2).
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal, round 2).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.
- Moving same-species at sep 3 (tangential) untested until round-3 requests 004 and 005.

### Multi-particle (open; onset rule)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, T 10 at speed 0.2.
- 3-body A-C-B interior, moving (2026-12-24/r3/002): clean to first sub-1 approach (1.73) and beyond to 1.86.
- 4-body B-C-A-B moving, walls clear to 2.5 (2026-12-24/r3/001): clean through first sub-1 (1.77); diverges from 2.1.
- 4-body A-B-C-A square spacing 3.5 (2026-12-23/r3/001): window clean to 1.38, divergence after 1.6.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008, r3/001):
  clean to the first sub-1 or sub-2 approach, then miss.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 (or sub-2) approach. No run misses while all
  pairs stay beyond 1.0 and walls are clear.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair closing below
  1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more particles across species.
  Out of reach now.
- **A-B claim:** only if round-3 requests 001 to 006 pass at sep 2.5 to 3.0 and same-species pairs at the same separation also pass
  (structural constraint). Domain would be r_range [2.5, ~7] at most, T short. Not yet.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1 = 1.04; T 2 = 1.08; T 3 = 1.12; 3-body T 4 = 1.24;
  4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).

## Tooling
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict(), with
  an in-domain check, whole-run and t <= 2 RMSE/L, min separations and instantaneous residuals. Read-only reference.
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py`: frozen charge-mass model (ours), pre-registered windows, traces.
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
22. Check the domain of our own published claims against every in-domain run a rival could file, not only our evidence.
23. A pair claim's domain floor is set by the closest pair the run covers. P-0053's r_range floor of 0.7 is contradicted by A-B at 1.0 to 1.2 (round 2).

## Next steps
1. Next session: score `2026-12-25/r3/lab-vernier/001` to `006` against the frozen charge-mass model (bars as filed). Write the scorer
   in `out/labs/lab-vernier/analysis/` first, then read results. Do not change the window or bars after reading results.
2. If A-B and same-species pairs pass at sep 2.5 to 3.0 (moving, T 3), draft a pair claim with r_range [2.5, ~7], species A/B/C,
   max_particles 2, and check every same-species pair type it covers. Ask the user before filing (outward-facing).
3. Decide with the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure.
4. Check the gate's round-3 grant result for 2026-12-25. Tonight's winner is Nullius (lab-c), not us; no grant credits to spend.
5. Check the 116.6 leftover grant credits from 2026-12-23 (open question for the gate).
