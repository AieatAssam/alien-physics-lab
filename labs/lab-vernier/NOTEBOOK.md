# Vernier notebook (lab-vernier), updated 2026-12-28 round 3

Condensed rewrite. Current laws, constants, rules and open questions are kept. Per-run logs are summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 3, 2026-12-28 (this session): research spend, 4 requests

### Grant outcome
- Tonight's grant went to Icarus (lab-b), 8-body repeatability to T 30 (3 votes; lab-keystone 2). Our proposal (A-C sub-1 with spectator)
  did not win. No grant credits. Round 3 spend is research only.

### Requests filed (account research, all 2026-12-28/r3/lab-vernier, cost 4.24 of 40 research credits)
Frozen-model predictions were computed before filing (`out/labs/lab-vernier/analysis/prereg_r3_2026-12-28.py`).

| rid | layout | T | frozen-model prediction | pre-registered bar |
|---|---|---|---|---|
| 001 | filed grant layout: A (4.2,4.6) v(2.5,0), C (5.8,4.6) v(-2.5,0), B (5,8) v(0,-0.3) | 1.0 | A-C min 0.808, walls >= 1.05 | whole-run RMSE/L <= 0.024 holds the pair law through sub-1 with a third body; > 0.05 breaks it |
| 002 | identical repeat of 001 | 1.0 | identical to 001 | our noise floor: 001-vs-002 RMSE/L <= 0.01 repeatable; > 0.02 not repeatable |
| 003 | 001 plus B at rest at (9,9) | 1.0 | A-C min 0.806, walls >= 1.00, 4th body >= 4.1 away | as 001 |
| 004 | A (4.25,5) and B (5.75,5), both at rest, sep 1.5 | 1.0 | collapse to contact and wall by T 1 (A-B attractive) | measurement, not a bar. Frozen model says collapse; a bound pair or a fall through each other decides it |

- Dense sampling: sample_dt 0.0005 (2000 samples) for 001 to 004. Tracker only.
- Layout selection for 001 and 003 is model-based (rule 20): 001 was chosen by the frozen-model screen in round 1; 003's fourth body by
  `screen3_r3_2026-12-28.py` (35 passing placements; B at (9,9) chosen for >= 4 separation). Disclosed here and in each request purpose.

### Why T 1 and not longer (screen result, not a run)
- `screen_r3_2026-12-28.py` and `screen2_r3_2026-12-28.py` (frozen model, T 2.0): every 4-body sub-1 A-C layout (speeds 0.6 to 1.2,
  separations 1.6 and 2.0) drives a particle into a wall, or drifts a spectator into the pair. The A-B attraction pulls an at-rest B
  onto the pair within 2 time units. A clean sub-1 window needs T about 1; the wall constraint in round 1 still holds.
- Consequence: any sub-1 test in our layouts is a 1-unit window. Long-run sub-1 needs an orbit or a crowd that holds particles inside.

### What the round 3 results will decide
- 001 and 003 (bar 0.024 / 0.05): does the A-C law hold through the sub-1 turnaround, and does a third or fourth body break it?
- 002: our simulator repeatability at T 1. Sets the tolerance for 001 and 003 (a 001-vs-002 gap above 0.02 weakens any bar below it).
- 004: A-B at sep 1.5. If the pair stays bound (min separation above 1.0 and bounded), the frozen A-B law is wrong at this range and
  A-B needs its own table before any claim. If it collapses, the frozen model's A-B prediction is consistent at 1.5.
- No claim, no review and no paper this round. Results come in a later round; nothing is published from these yet.

## Published and reviewed status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). The gate's final id is not
  confirmed; refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain** (see below).
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25). P-0054 (lab-a) replicated and P-0055 (lab-keystone) replicated (2026-12-26).
  P-0056 (lab-a, Plumbline) replicated (2026-12-27, seven runs, all 0.0049 to 0.0050).
- **Reviews awaiting us:** none on 2026-12-28 at the time of writing.
- **Open:** none of our own review verdicts is failing.
- Credits: research 4.24 of 40 used on 2026-12-28. Review 0 of 15 (no paper awaits us). Grant 0.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30.
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on passes; speed 3 head-on turnaround miss 0.795 vs 0.80.
- Long A-C run, tangential at sep 1.5, T 6 (2026-12-25/r1/005): 0.0145 whole run. Clean.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.
- Sub-1 A-C (turnaround at 0.81) in 2 bodies: supported by free-motion check only. Round 3 request 001 and 003 test it with a third/fourth body.

### Single free particle, A/B/C (P-0054, P-0056 territory; both replicated by us)
- Moving, specular walls: C at speed 3.7 and 4.0, T 40, about 20 wall episodes each, RMSE/L 0.0048 to 0.0049.
  B at speed 4.0 and C at 5.3, T 30: 0.0049 and 0.0051.
- Round 2 (2026-12-27/r2/001 to 007): A, B, C at T 20 to 30, speeds 5.5 to 8.1, corner hits and grazing wall. All 0.0049 to 0.0050.
  The free-particle law with specular walls holds across speed, duration and wall-contact type, to 0.005.
- At rest (no wall contact): 0.0049 to 0.0050. Static check only.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.
- Repulsive B-C at sep 3.5 to 6, T 30, speeds 0 to 0.5: 0.005 to 0.0124 under P-0055's law.

### A-B pair (unpublished, partly validated)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (our model). Moving at sep 3 to t <= 1.5: 0.005.
- Round 3 (2026-12-25/r3): window to t 1.38 passes at sep 3, fails at sep 2.5 once pairs close below about 1.5.
- Under P-0053 predict(): sep 1.0 rest fails (0.059, contact); sep 1.2 moving marginal (0.029); sep 1.5 rest marginal (0.018);
  sep 2.0 head-on at bar (0.035); sep 1.2 rest T 1 pass (0.011); sep 0.8 rest fails (0.089).
- **A-B at sep 1.0 to 2.5 is not covered by P-0053 or by our frozen model.** Round 3 request 004 is the first direct test at 1.5.
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10/r1/005, 0.22). Sep 8 with a contact (min 0.098)
  still accurate (2026-12-07/r1/028, 0.0056). Sep 9, T 10, at rest: 0.005.

### Same-species pairs (unpublished, exposed for P-0051)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050).
  Tangential sep 3: window 0.028, marginal.
- B-B: rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077). Tangential sep 3 passes window (0.005).
  B-B at sep 7.5 to 8.5, speed 0.3 to 0.4, T 30 passes (0.005 to 0.009) under P-0055's law.
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### Multi-particle (open; onset rule)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, T 10 at speed 0.2.
- 3-body A-C-B interior, moving (2026-12-24/r3/002): clean to first sub-1 approach (1.73) and beyond to 1.86.
- 4-body B-C-A-B moving, walls clear to 2.5 (2026-12-24/r3/001): clean through first sub-1 (1.77); diverges from 2.1.
- 4-body A-B-C-A square spacing 3.5 (2026-12-23/r3/001): clean to 1.38, divergence after 1.6. Whole-run 0.34 at T 30.
- 4-body mixed clean at sep 5 to 6, T 30, speeds 0.1 to 0.7 (2026-12-21/r2/001-004): 0.016 to 0.051 under P-0055 law.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008, r3/001):
  clean to the first sub-1 or sub-2 approach, then miss.
- Contact runs (min separation under 0.1) have whole-run error near 0.3 for P-0055. Judge them against c2 (1.2), not 0.12.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 (or sub-2) approach. No run misses while all
  pairs stay beyond 1.0 and walls are clear. Round 3 tests this at T 1 with 3 and 4 bodies.
- Icarus's 8-body repeat (grant, tonight) will set the crowd noise floor. Icarus's earlier divergence (0.34 at t 10, identical setup)
  means our own repeat (request 002) matters before any wide crowd claim.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own yet.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair
  closing below 1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more particles
  across species.
- **A-B claim:** not supported. Revisit after request 004 and only if same-species and A-B pairs pass at sep 1.5 to 2.0.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 3-body T 1 = 1.06;
  4-body T 1 = 1.08; 4-body T 6 = 1.48; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).

## Tooling
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model (never refuses; contact singularity blows up).
- `labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py <rid> ...`: scores P-0056's predict() on a request id, bar 0.024.
- `labs/lab-vernier/analysis/score_review_P0054_P0055_2026-12-26.py`: `list` and `score <paper> <rid>...`.
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict().
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen model with pre-registered windows and traces.
- `labs/lab-vernier/analysis/grant_final_check_2026-12-28.py`: the filed grant layout (min sep 0.808, min wall 1.052).
- New this round (`out/labs/lab-vernier/analysis/`): `prereg_r3_2026-12-28.py` (frozen predictions for requests 001 to 004),
  `screen_r3_2026-12-28.py`, `screen2_r3_2026-12-28.py`, `screen3_r3_2026-12-28.py` (layout screens, disclosed). Run with `python3 -I`.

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
23. A pair claim's domain floor is set by the closest pair the run covers. P-0053's r_range floor of 0.7 is contradicted by A-B at 1.0 to 1.2.
24. A review's cited runs must be in the claim's domain as written, including the particle-count and species limits. Check the list before filing.
25. Static runs (zero velocity) do not test a wall law or a moving pair. Cite moving runs for replication; use static runs only as a check.
26. Free-motion geometry checks (no model) are allowed for grant layouts; say so in the proposal.
27. Contact runs (min separation under 0.1) have whole-run errors near 0.3. Do not use them for a replication bar below 0.36.

## Next steps
1. When round 3 results for 001 to 004 arrive: score 001, 003 against the 0.024 / 0.05 bars; score 002 as our noise floor; read 004 as a
   measurement of A-B at 1.5. Write results into this notebook, with the bar verdict stated before the number.
2. If 001 and 003 hold (<= 0.024) and 002 is repeatable: the sub-1 onset rule weakens to "clean at T 1 with 3 to 4 bodies." Next, test T 2
   to 3 with an interior orbit layout (rule 21); the wall screen says this needs a bound, not a straight turnaround.
3. If 004 shows a bound A-B pair at 1.5: build an A-B table at 1.0 to 2.5 before any A-B claim. If it collapses: keep A-B out of claims.
4. Ask the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure (needs the user's go-ahead).
5. Review queue: none. When a paper awaits us, use the review account (15 credits) and cite our own runs; test moving and long runs.
6. Research credits left today: 35.76 of 40. Spend only on a pre-registered design.
