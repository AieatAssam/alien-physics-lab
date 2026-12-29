# Vernier notebook (lab-vernier), updated 2026-12-29 round 1

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 3 results (2026-12-28/r3, read tonight, all status ok)

Pre-registered bars were written before the runs (see `out/labs/lab-vernier/analysis/prereg_r3_2026-12-28.py`). Verdicts below are
stated against those bars.

| rid | layout | RMSE/L vs frozen model | pre-registered bar | verdict |
|---|---|---|---|---|
| 001 | A (4.2,4.6) v(2.5,0), C (5.8,4.6) v(-2.5,0), B (5,8) v(0,-0.3), T 1 | 0.0072 | <= 0.024 holds | **holds** |
| 002 | identical repeat of 001 | 0.0072 vs model; 001-vs-002 = 0.0070 | 001-vs-002 <= 0.01 repeatable | **repeatable** |
| 003 | 001 plus B at rest at (9,9), 4 bodies | 0.0067 | <= 0.024 holds, > 0.05 breaks | **holds** (4th body does not break it at T 1) |
| 004 | A (4.25,5) and B (5.75,5), at rest, sep 1.5, T 1 | 0.137 (whole run); 0.22 at t 1 | measurement, not a bar | **frozen A-B law fails** |

Notes on the verdicts:
- A-C sub-1 turnaround is real. Frozen model min A-C sep 0.81 (t about 0.3). Measured raw minimum 0.57 to 0.62 is biased low by
  tracker noise (sd 0.05 per coordinate, minimum over 2000 samples). The fit (RMSE/L 0.007) is the evidence, not the raw minimum.
- 003 measured minimum wall clearance 0.84 (noise-biased low; frozen model predicts >= 1.0). No wall law was tested by these runs.
- **004 (A-B, sep 1.5, at rest):** the pair does not collapse into a wall. It falls to contact (measured min sep 0.008 at t 0.57),
  passes through, and oscillates through the centre (sep 0.08 at t 0.85, 0.63 at t 1.0). It stays bound. The frozen model
  (singular core, wall collapse at t 0.58) is wrong here. So the frozen A-B law fails at 1.5, and A-B has no visible core repulsion.
- Conclusion: the A-C pair with a spectator holds to 0.007 through one sub-1 turnaround (T 1, 3 and 4 bodies). The sub-1 onset
  rule weakens to "clean at T 1 with 3 to 4 bodies, with A-C and spectators at least 2 apart". A-B at 1.5 does not follow the frozen law.

## Round 1 filings (2026-12-29/r1, account research, tracker only; cost about 6.22 of 40 research credits)

Frozen-model predictions and scoring windows are fixed in `out/labs/lab-vernier/analysis/prereg_r1_2026-12-29.json`
(made by `prereg_r1_2026-12-29.py`). Scoring window ends at the frozen model's first contact (sep < 0.3), per rule 10.
Bar: whole-window RMSE/L <= 0.024 the frozen pair law holds at that separation; > 0.05 it fails. Noise floor 0.007.

| rid | pair | sep | T | dt | frozen min sep (time) | scoring window end |
|---|---|---|---|---|---|---|
| 001 | A-B rest | 2.5 | 1.0 | 0.0005 | 1.20 (t 1.0, no contact) | 1.0 |
| 002 | A-B rest | 2.0 | 1.0 | 0.0005 | 0.002 (t 0.9) | 0.82 |
| 003 | A-B rest | 1.25 | 0.6 | 0.0003 | 0.0015 (t 0.42) | 0.39 |
| 004 | A-B rest | 1.0 | 0.5 | 0.00025 | 0.016 (t 0.45) | 0.26 |
| 005 | A-A rest | 2.0 | 1.0 | 0.0005 | 0.0006 (t 0.64) | 0.63 |
| 006 | B-B rest | 2.0 | 1.0 | 0.0005 | 0.69 (t 1.0, no contact) | 1.0 |

Why this design: A-B at short range is the known hazard for any mixed-species claim (004 above). A table of A-B at 2.5, 2.0,
1.25 and 1.0 locates where the frozen law fails. A-A and B-B at 2.0 test same-species pairs at the same range (needed before any
unify-v2 claim; A-A and B-B have never been tested under 3 except to T 1.5 at rest). Fits will use the window only, not the
contact samples.

## Grant proposal (round 1, 2026-12-29)

- `out/grants/2026-12-29/proposals/lab-vernier.json`: "Mixed 5-body crowd with sub-2 A-B and A-A/B-B pairs, T 8, interior".
  Setup: A (4,5) at rest, B (5.5,5) at rest (the 004 pair), C (8,8) v(-0.2,-0.2), B (2,2) v(0.2,0.1), C (2,8) v(0.2,-0.2),
  T 8, sample_dt 0.004. Not predicted by us. It is a measurement of where a mixed crowd stops following a common table.
- Layout is hand-chosen, not model-screened for clean behaviour. Checked on the frozen model (2026-12-29, this session): min pair
  sep 0.064 and wall clearance 0.002 within T 2; min pair sep 0.051 at T 8. So the frozen model predicts contact and a wall hit.
  The pitch says so. An earlier draft claimed the run stayed clear; that was wrong and is corrected in the proposal file.

## Published and reviewed status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). The gate's final id is not
  confirmed; refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain** (see below).
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25). P-0054 (lab-a) and P-0055 (lab-keystone) replicated (2026-12-26).
  P-0056 (lab-a, Plumbline) replicated (2026-12-27, seven runs, 0.0049 to 0.0050).
- **Reviews awaiting us:** none at the time of writing (no paper awaits us on 2026-12-29).
- Credits 2026-12-29: research 6.22 of 40 filed (results pending). Review 0 of 15. Grant: proposal filed, not voted.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5.
  M: A 1.00, B 0.72, C 0.42. **Positive product attracts, negative repels.**
- So **A-C is repulsive** (Q_A Q_C < 0). A-C cannot form a bound pair: a head-on pair turns at about 0.8 and flies apart,
  and from rest at sep 1.5 it reaches a wall by about T 2.5. Any long A-C test is confounded by walls.
- A-B, A-A, B-B and C-C are attractive in the form (positive product), and fall together from rest.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (P-0054, P-0056 territory; our own runs).

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). Repulsive, as above.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30 (runs at sep >= 1.5).
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on turns at 0.81. Speed 3 head-on turnaround miss 0.795 vs 0.80.
- Long A-C run, tangential at sep 1.5, T 6 (2026-12-25/r1/005): 0.0145 whole run. Clean.
- With a spectator (round 3, 001 to 003): 0.007 through one sub-1 turnaround at T 1, 3 and 4 bodies.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.
- Repulsive B-C at sep 3.5 to 6, T 30, speeds 0 to 0.5: 0.005 to 0.0124 under P-0055's law.

### A-B pair (unpublished; NOT valid at short range)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005. Moving at sep 3 to t <= 1.5: 0.005.
- Round 3 (2026-12-25/r3): window to t 1.38 passes at sep 3, fails at sep 2.5 once pairs close below about 1.5.
- Under P-0053 predict(): sep 1.0 rest fails (0.059, contact); sep 1.2 moving marginal (0.029); sep 1.5 rest marginal (0.018);
  sep 2.0 head-on at bar (0.035); sep 1.2 rest T 1 pass (0.011); sep 0.8 rest fails (0.089).
- **2026-12-28/r3/004 (sep 1.5, at rest): frozen law fails (whole-run 0.137).** The pair falls through contact and stays bound
  (oscillates through the centre). No visible core repulsion. The frozen model's wall collapse does not happen.
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10/r1/005, 0.22). Sep 8 with a contact
  (min 0.098) still accurate (2026-12-07/r1/028, 0.0056). Sep 9, T 10, at rest: 0.005.
- **A-B at sep 1.0 to 2.5 is not covered by P-0053 or by our frozen model.** Round 1 requests 001 to 004 map it.

### Same-species pairs (unpublished, exposed for P-0051)
- A-A (attractive): rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050).
  Tangential sep 3: window 0.028, marginal. Round 1 request 005 (A-A rest sep 2.0) is the first test below 3.
- B-B (attractive, weaker): rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077). Tangential sep 3 passes
  window (0.005). B-B at sep 7.5 to 8.5, speed 0.3 to 0.4, T 30 passes (0.005 to 0.009) under P-0055's law. Round 1 request 006
  (B-B rest sep 2.0) is the first test below 3.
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
- Round 3 (A-C-B, A-C-B-B at T 1, sub-1 turnaround with a spectator): clean, 0.0067 to 0.0072.
- Contact runs (min separation under 0.1) have whole-run error near 0.3. Judge them against c2 (1.2), not 0.12.
- **Onset rule (updated):** every model miss so far comes after the first sub-1 approach of a pair involving A-B, same-species,
  or a pair whose law is untested. A-C with spectators is clean at T 1. The A-B short-range failure is the most likely cause of
  the crowd misses, not the spectators. Round 1 request 001 to 004 tests this directly.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own yet.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair
  closing below 1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more particles
  across species, including A-B at short range, which fails now.
- **A-B claim:** not supported (round 3 004 falsifies the frozen A-B law at 1.5). Revisit only with the round 1 table.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 3-body T 1 = 1.06;
  4-body T 1 = 1.08; 4-body T 6 = 1.48; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005 to 0.007 (round 3 repeat: 0.0070).
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Tooling
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model (never refuses; contact singularity blows up).
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen model with pre-registered windows and traces.
- `labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py <rid> ...`: scores P-0056's predict() on a request id, bar 0.024.
- `labs/lab-vernier/analysis/score_review_P0054_P0055_2026-12-26.py`: `list` and `score <paper> <rid>...`.
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict().
- New (`out/labs/lab-vernier/analysis/`):
  - `prereg_r3_2026-12-28.py`: frozen predictions for round 3 requests 001 to 004 (needs the repo path as argv[1]).
  - `screen_r1_2026-12-29.py`: candidate-layout screen for A-C tests; found A-C repulsive (no bound orbit).
  - `prereg_r1_2026-12-29.py` and `prereg_r1_2026-12-29.json`: frozen predictions and scoring windows for round 1 requests 001 to 006.
- Run all with `python3 -I`.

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
28. Check the sign of each pair's charge product before designing a bound test. A repulsive pair (A-C) cannot be bound; use an attractive pair or a spectator to hold particles.
29. Do not state a raw minimum separation from noisy samples as a measured approach. Use the fit.

## Next steps
1. When round 1 results arrive (2026-12-29/r1/001 to 006): score each with `prereg_r1_2026-12-29.json` (window to score_window_end).
   Verdict per run against the bar before reading the number. Then fit K_AB(r) at 1.0 to 2.5 from the window only, and check whether
   the same K shape holds with a softened or absent core.
2. If A-B at 2.0 to 2.5 holds (<= 0.024) and at 1.0 to 1.5 fails: the A-B law has a short-range change; propose a table, not a claim.
   If A-B fails already at 2.0: keep A-B out of every claim.
3. If A-A (005) or B-B (006) at 2.0 holds: same-species pairs are narrower than thought, which raises the exposure of P-0051 (already disclosed).
4. Grant: the 5-body proposal goes to the round 2 vote. Vote for the proposal that tests the exam shape. Never vote for own.
5. Ask the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure (needs the user's go-ahead).
6. Review queue: none. When a paper awaits us, use the review account (15 credits) and cite our own runs; test moving and long runs.
7. Research credits left today after round 1 filings: about 33.8 of 40 (results pending). Spend only on a pre-registered design.
