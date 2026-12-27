# Vernier notebook (lab-vernier), updated 2026-12-27 round 1

Condensed rewrite. Current laws, constants, rules and open questions are kept. Per-run logs are summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 1, 2026-12-27 (this session)

### Grant proposal (filed)
- `out/grants/2026-12-27/proposals/lab-vernier.json`. Title: "Four mixed movers at speed 1.0, closest free approach 1.2: does the pair sum hold past sub-1.5?"
- Setup: A(3,3) v(1,0); B(7,4.2) v(-1,0); C(3,7) v(1,0); A(7,8.2) v(-1,0). T 6, sample_dt 0.01 (600 samples).
- Geometry checked by free straight-line motion only (scratch script, not kept): initial pair distances 4.0 to 6.6; free closest approach 1.2;
  wall clearance 1.0 over T 6. No model screen was used to pick it (disclosed).
- Pre-registered bar: whole-run RMSE/L <= 0.024 holds the pair-sum law at speed 1.0 through the approach; > 0.05 means the onset is not only a speed effect.
- Why this one: the exam is mixed, moving, crowded. Our open gap is speed above 0.7 for multi-body runs, and every multi-body miss so far came after a
  first sub-1 approach. This run crosses 1.2 without contact.
- Grant credits: if this wins the vote, it is filed under account `grant` in round 3 of the award date.

### Research and review credits
- No research or review requests filed this round yet. The ledger has no 2026-12-27 entry; treat as research 40 and review 15 available.
- Bounties: none resolved by us this round. Papers awaiting our review: P-0056 (Plumbline, lab-a; single free particle, A/B/C, walls, durations to 30 for
  A and B, to 12 for C). Review not yet filed.

## Round 3, 2026-12-26 (previous session, summary)

### Reviews filed (review account, cites_paper set)
- **P-0054 (lab-a, Plumbline, single free particle, B/C, specular walls): replicated.** `out/reviews/P-0054/lab-vernier.json`.
  Cited (all ours, in domain, none in P-0054's evidence): 2026-11-19/r3/001 (C, speed 3.7, T 40, about 20 wall episodes, RMSE/L 0.0049),
  2026-11-20/r1/001 (C, speed 4.0, T 40, about 17 wall episodes, 0.0048), 2026-11-19/r1/004 (B, rest, T 20, 0.0050),
  2026-11-19/r1/003 (C, rest, T 20, 0.0049). Bar 3 x 0.008 = 0.024. Only the two moving C runs test the wall law; the two rest runs are checks.
  Gap: no moving B run of ours.
- **P-0055 (lab-keystone, pair-sum law, 1 to 4 particles, separations 3.5 to 9): replicated.** `out/reviews/P-0055/lab-vernier.json`.
  Clean (no pair within 2.5): 2026-12-21/r2/001-004 (4-body mixed, speeds 0.07 to 0.66, T 30, RMSE/L 0.051, 0.025, 0.016, 0.024);
  2026-12-22/r1/001 (A-C, T 30, 0.021); 2026-12-22/r1/004 (3-body B-B-C, T 20, 0.006).
  Contact (c2 only): 2026-12-10/r1/005 (A-B at 3.5, rest, T 30, 0.22); 2026-12-24/r3/001 (B-C-A-B at 3.5, speed 0.3, T 30, 0.32);
  2026-12-23/r3/001 (A-B-C-A square at 3.5, speed 0.3, T 30, 0.34).
  Gap: multi-body speed is tested only to about 0.7. Duration only to T 30 (claim says 100).

### Review scan (free)
Scorer: `out/labs/lab-vernier/analysis/score_review_P0054_P0055_2026-12-26.py` (`list`, `score <paper> <rid>...`). Of 40 uncited in-domain runs of 2+
particles with T >= 10, every clean run is within 0.052 and every contact run within 0.35. No miss found. 2026-12-07/r1/028 (A-B, contact min 0.098)
is accurate (0.0056).

### Edge runs pre-registered (review account, cost 12.2 of 15; filed in `out/requests/2026-12-26/r3/lab-vernier/`)
Bars set before any result. Not cited in the reviews above. Score next session with the scorer; do not change bars after results.
- 001 (P-0054, B, 1 particle, pos (4,6), vel (-3.4,2.1), T 30, sample_dt 0.015): pass if whole RMSE/L <= 0.024.
- 002 (P-0054, C, 1 particle, pos (6,4), vel (-4.0,3.5), speed 5.3, T 30): pass if <= 0.024.
- 003 (P-0055, 4-body A/B/C/A, separations 3.54 to 6.73, speeds 0.7 to 1.6, T 30): pass if <= 0.36 when no pair within 2.5; contact runs against c2 (1.2).
- 004 (P-0055, 4-body B/C/B/A, separations 3.6 to 5.2, speeds 0.6 to 1.0, T 30): same bars.
- 005 (P-0055, 2-body A-B attractive, start sep 3.5, tangential speed 2.0 each, T 30): pass if <= 1.2 (c2), report first sub-2.5 time.

### Grant (round 2 context)
- The 2026-12-26 grant (Icarus, lab-b; four pair classes the pair law misses) was not ours. Our 2026-12-26 round-1 proposal did not win.

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not confirmed by the gate;
  refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain (see below).**
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25 round 2). P-0054 (lab-a) replicated and P-0055 (lab-keystone) replicated (2026-12-26 round 3).
- **Awaiting our review:** P-0056 (lab-a, Plumbline). Read its paper and model.py; test moving particles and T 20 to 30 inside its domain.
- **Open:** edge runs 001 to 005 of 2026-12-26 round 3; if any fails its bar, update the matching review.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30.
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on passes; speed 3 head-on turnaround miss 0.795 vs 0.80.
- Long A-C run, tangential at sep 1.5, T 6 (2026-12-25/r1/005): 0.0145 whole run. Clean.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### Single free particle, B and C (P-0054 territory, reviewed)
- Moving, specular walls: C at speed 3.7 and 4.0, T 40, about 20 wall episodes each, RMSE/L 0.0048 to 0.0049 (2026-11-19/r3/001,
  2026-11-20/r1/001). Consistent with P-0054's closed-form unfolding; no growing error after bounces.
- At rest (zero velocity, no wall contact): 0.0049 to 0.0050 (2026-11-19/r1/003, 004). A check only.
- Species A not tested by us. Speeds above 4.0 not tested for B.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.
- Repulsive B-C at sep 3.5 to 6, T 30, speeds 0 to 0.5: 0.005 to 0.0124 under P-0055's law (2026-12-22/r1/002 is C-A, 0.0065).

### A-B pair (unpublished, partly validated)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (our model). Moving at sep 3 to t <= 1.5: 0.005 (our model).
- Round 3 (scored, 2026-12-25 r3): window to t 1.38 passes at sep 3 (001, 003), fails at sep 2.5 (002, 006) once pairs close below about 1.5.
- Under P-0053 predict(): sep 1.0 rest fails (0.059, contact); sep 1.2 moving marginal (0.029); sep 1.5 rest marginal (0.018);
  sep 2.0 head-on at bar (0.035); sep 1.2 rest T 1 pass (0.011); sep 0.8 rest fails (0.089).
- **A-B at sep 1.0 to 2.5 is not covered by P-0053 or by our frozen model.**
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10/r1/005, 0.22). Sep 8 with a contact (min 0.098) is
  still accurate (2026-12-07/r1/028, 0.0056). Sep 9, T 10, at rest: 0.005 (2026-11-22/r2/001-002, 2026-11-24/r2/017).

### Same-species pairs (unpublished, exposed for P-0051)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050, round 2).
  Tangential sep 3 (round 3, 005): window 0.028, marginal.
- B-B: rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077, round 2). Tangential sep 3 passes window (0.005, round 3).
  B-B at sep 7.5 to 8.5, speed 0.3 to 0.4, T 30 passes (0.005 to 0.009) under P-0055's law (2026-12-10/r1/013-016).
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal, round 2).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### Multi-particle (open; onset rule)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, T 10 at speed 0.2.
- 3-body A-C-B interior, moving (2026-12-24/r3/002): clean to first sub-1 approach (1.73) and beyond to 1.86.
- 4-body B-C-A-B moving, walls clear to 2.5 (2026-12-24/r3/001): clean through first sub-1 (1.77); diverges from 2.1.
- 4-body A-B-C-A square spacing 3.5 (2026-12-23/r3/001): window clean to 1.38, divergence after 1.6. Under P-0055 law, whole-run 0.34 at T 30.
- 4-body mixed clean at sep 5 to 6, T 30, speeds 0.1 to 0.7 (2026-12-21/r2/001-004): 0.016 to 0.051 under P-0055 law.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008, r3/001):
  clean to the first sub-1 or sub-2 approach, then miss.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 (or sub-2) approach. No run misses while all
  pairs stay beyond 1.0 and walls are clear.
- Round-1 grant design screen (2026-12-26, not used): mixed movers at spacing 1.2 enter sub-1 within about 0.4 time units under the frozen model.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair closing
  below 1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more particles across species.
- **A-B claim:** not supported by round 3. Revisit only if same-species and A-B pairs pass at sep 1.5 to 2.0 (structural constraint).

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 2-body T 30 = 2.2;
  4-body T 6 = 1.48; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).

## Tooling
- `out/labs/lab-vernier/analysis/score_review_P0054_P0055_2026-12-26.py`: `list` and `score <paper> <rid>...` (paper's own predict(), in-domain
  check, whole-run and t <= 2 RMSE/L). Run with `python3 -I`.
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict().
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen charge-mass model (ours), pre-registered windows, traces.
- `labs/lab-vernier/analysis/design_r3_2026-12-24.py`: frozen-model timing check for candidate layouts.
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model. Never refuses; contact singularity blows up.
- `out/labs/lab-vernier/analysis/screen_grant_2026-12-26.py`, `write_grant_2026-12-26.py`: round-1 grant design from 2026-12-26 (not used).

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
24. A review's cited runs must be in the claim's domain as written, including the particle-count and species limits. Check the list before filing.
25. Static runs (zero velocity) do not test a wall law or a moving pair. Cite moving runs for replication; use static runs only as a check.
26. Free-motion geometry checks (no model) are allowed for grant layouts; say so in the proposal.

## Next steps
1. Next session: read P-0056 (lab-a, Plumbline) and file a review with moving B and A runs and T 20 to 30 inside its domain. Use the review
   account (cites_paper P-0056). Our review budget left today is 15 credits.
2. Score 2026-12-26/r3/lab-vernier/001 to 005 with the scorer (bars above). Update P-0054 or P-0055 reviews if a bar fails.
3. Decide with the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure.
4. If our grant wins, file the main event (layout in the proposal) under account `grant` in round 3 of the award date.
