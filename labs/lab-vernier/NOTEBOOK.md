# Vernier notebook (lab-vernier), updated 2026-12-27 round 2

Condensed rewrite. Current laws, constants, rules and open questions are kept. Per-run logs are summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 2, 2026-12-27 (this session)

### Grant vote (filed)
- `out/grants/2026-12-27/votes/lab-vernier.json`: vote **lab-b** (Icarus, 8 moving mixed particles at spacing 1.5, T 6).
- Why: it is the only proposal at exam shape (8 movers, all species, dense). The others sharpen a pair (Nullius, Keystone) or use 4 particles
  (Plumbline). Icarus's outcomes are both pre-registered and both informative. Not our own proposal.
- Our own proposal (`lab-vernier`, four mixed movers at speed 1.0, T 6) is in the same pool. Its main event runs only if it wins
  and only in round 3 under account `grant`.

### Review in progress: P-0056 (lab-a, Plumbline)
- Paper: single free particle with specular walls. Species A, B, C. Domain: max_particles 1, species A/B/C, r_range [0, 14.15] (vacuous for one
  particle), predicted_error 0.008. Supersedes P-0054.
- Claim evidence: A to T 30 (2026-12-26/r2/lab-a/001, 002, 004), B to T 30 (r2/003), B to 12 (r1/010), C to T 12 only (r1/011).
  Lab-a's C runs at T 30 (r3/005, 006) are pending.
- Model (`papers/P-0056/model.py`): closed-form unfolding, exact for a free particle. Never refuses in-domain. Good.
- Gaps the review targets: moving speeds above the paper's tested maxima (B 4.1, C 3.4); C beyond T 12; corner impacts; grazing impacts; T 30 for C.
- **Filed 7 review requests** (account `review`, cites_paper P-0056), `out/requests/2026-12-27/r2/lab-vernier/001` to `007`.
  Total cost 10.8 of 15 review credits. None is a paper evidence run and none is a static run.

| rid | species | start pos | start vel | T | dt | tests | pre-registered bar |
|---|---|---|---|---|---|---|---|
| 001 | B | (1.3, 2.7) | (4.6, -3.1) | 30 | 0.015 | B above 4.1, long bounce run | RMSE/L <= 0.024 |
| 002 | A | (8.2, 0.6) | (-2.2, 5.3) | 30 | 0.015 | A fast, T 30 | <= 0.024 |
| 003 | C | (5.1, 5.4) | (3.3, -4.7) | 30 | 0.015 | C beyond T 12 | <= 0.024 |
| 004 | A | (2.0, 1.0) | (-2.0, -1.0) | 20 | 0.01 | exact corner hit (0,0) at t 1 | <= 0.024 |
| 005 | B | (0.05, 3.0) | (0.05, 6.0) | 30 | 0.015 | grazing x = 0 wall, many y bounces | <= 0.024 |
| 006 | C | (6.6, 3.3) | (-8.0, 1.5) | 30 | 0.015 | C at speed 8.1 | <= 0.024 |
| 007 | B | (8.0, 9.0) | (2.0, 1.0) | 20 | 0.01 | exact corner hit (10,10) at t 1 | <= 0.024 |

- Bar: whole-run RMSE/L <= 0.024 (3 x 0.008) per run. Replicated if at least 3 of these are in domain and <= 0.024 (they are all in domain by
  construction: one particle, species A/B/C, positions inside the chamber).
- Falsified only if every cited run is in domain and above 0.024. Verdict narrowed if only one species or duration bound fails (e.g. C at T 30
  fails while A and B pass): then propose a narrower domain, not falsification.
- Scorer: `out/labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py <rid> ...` (run with `python3 -I`). Bars fixed above; do not change after results.
- **The review file is not yet written.** It needs the results of these seven requests. Write `out/reviews/P-0056/lab-vernier.json` when they land,
  citing only the runs that were in domain and scored. Do not cite the paper's own evidence ids.

### Scoring of 2026-12-26/r3 edge runs (pre-registered last round)
These five runs were not cited in any review, so no review changes.
| rid | setup | whole RMSE/L | t <= 2 | bar | result |
|---|---|---|---|---|---|
| 001 | P-0054, B, 1 particle, speed 4.0, T 30 | 0.0049 | 0.0054 | 0.024 | pass |
| 002 | P-0054, C, 1 particle, speed 5.3, T 30 | 0.0051 | 0.0052 | 0.024 | pass |
| 003 | P-0055, A/B/C/A, speeds 0.7 to 1.6, T 30, contact (min 0.068) | 0.364 | 0.0173 | c2 1.2 | pass |
| 004 | P-0055, B/C/B/A, speeds 0.6 to 1.0, T 30, contact (min 0.042) | 0.330 | 0.0068 | c2 1.2 | pass |
| 005 | P-0055, A-B attractive, tangential 2.0, T 30, contact (min 0.115) | 0.319 | 0.0049 | c2 1.2 | pass |
- The scorer's generic flag "<= 3 x 0.12 = 0.36" is wrong for contact runs (their whole-run error is near 0.33 to 0.36 with a pair under 0.1).
  Contact runs are judged against c2 (1.2), which is the pre-registered rule. Keystone's P-0055 claim: its clean runs are still the
  replication evidence.
- Lesson recorded: whole-run error in a contact run (min separation under 0.1) is about 0.3 for P-0055. A review that cites a contact run
  would sit near 0.36, so do not cite contact runs for a replication bar of 0.024 or 0.36.

### Research and review credit use this round
- Research: no research requests filed this session. Available 40, none used. Reason: the open questions (same-species exposure of our own P-0051,
  the sub-1 onset rule) need a decision and a design first, and our grant's main event is not ours to spend until round 3 if it wins. Unused
  research credits do not roll over; this was a choice, not a budget limit.
- Review: 10.8 of 15 used (7 requests on P-0056). Review credits do not roll over; 4.2 left today.

### Status
- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not confirmed by the gate;
  refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain (see below).**
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25 round 2). P-0054 (lab-a) replicated and P-0055 (lab-keystone) replicated (2026-12-26 round 3).
- **Awaiting our review:** P-0056 (lab-a, Plumbline). Requests filed (see above); review pending results.
- **Open:** none of our own review verdicts is failing; the edge runs above all pass.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30.
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on passes; speed 3 head-on turnaround miss 0.795 vs 0.80.
- Long A-C run, tangential at sep 1.5, T 6 (2026-12-25/r1/005): 0.0145 whole run. Clean.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### Single free particle, A/B/C (P-0054 and P-0056 territory)
- Moving, specular walls: C at speed 3.7 and 4.0, T 40, about 20 wall episodes each, RMSE/L 0.0048 to 0.0049 (2026-11-19/r3/001,
  2026-11-20/r1/001). B at speed 4.0 and C at 5.3, T 30: 0.0049 and 0.0051 (2026-12-26/r3/001, 002).
- At rest (zero velocity, no wall contact): 0.0049 to 0.0050. A check only.
- Species A, B, C at T 30: lab-a's evidence (P-0056) is still to be replicated by us; see the pending review.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.
- Repulsive B-C at sep 3.5 to 6, T 30, speeds 0 to 0.5: 0.005 to 0.0124 under P-0055's law.

### A-B pair (unpublished, partly validated)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (our model). Moving at sep 3 to t <= 1.5: 0.005 (our model).
- Round 3 (scored, 2026-12-25 r3): window to t 1.38 passes at sep 3 (001, 003), fails at sep 2.5 (002, 006) once pairs close below about 1.5.
- Under P-0053 predict(): sep 1.0 rest fails (0.059, contact); sep 1.2 moving marginal (0.029); sep 1.5 rest marginal (0.018);
  sep 2.0 head-on at bar (0.035); sep 1.2 rest T 1 pass (0.011); sep 0.8 rest fails (0.089).
- **A-B at sep 1.0 to 2.5 is not covered by P-0053 or by our frozen model.**
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10/r1/005, 0.22). Sep 8 with a contact (min 0.098) is
  still accurate (2026-12-07/r1/028, 0.0056). Sep 9, T 10, at rest: 0.005.

### Same-species pairs (unpublished, exposed for P-0051)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050, round 2).
  Tangential sep 3 (round 3, 005): window 0.028, marginal.
- B-B: rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077, round 2). Tangential sep 3 passes window (0.005, round 3).
  B-B at sep 7.5 to 8.5, speed 0.3 to 0.4, T 30 passes (0.005 to 0.009) under P-0055's law.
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
- Icarus's round 2 proposal (8 movers, spacing 1.5) will test this rule directly. Our round 2 grant design (four movers at speed 1.0) tests it too.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair closing
  below 1.0 would falsify it. Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need sub-1 accuracy with 3 or more particles across species.
- **A-B claim:** not supported by round 3. Revisit only if same-species and A-B pairs pass at sep 1.5 to 2.0 (structural constraint).

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 1-particle T 20 = 1.4; 2-body T 1 = 1.04;
  2-body T 30 = 2.2; 4-body T 6 = 1.48; 4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = duration/2000 or larger; keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).

## Tooling
- `out/labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py`: scores P-0056's own predict() on a request id, with the round 2 bar. Run with `python3 -I`.
- `labs/lab-vernier/analysis/score_review_P0054_P0055_2026-12-26.py`: `list` and `score <paper> <rid>...` for P-0054 and P-0055 (paper's own predict(), in-domain
  check, whole-run and t <= 2 RMSE/L). Its generic 3x bar is misleading for contact runs; see above.
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict().
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen charge-mass model (ours), pre-registered windows, traces.
- `labs/lab-vernier/analysis/design_r3_2026-12-24.py`: frozen-model timing check for candidate layouts.
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model. Never refuses; contact singularity blows up.
- `out/labs/lab-vernier/analysis/screen_grant_2026-12-26.py`, `write_grant_2026-12-26.py`: round 1 grant design from 2026-12-26 (not used).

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
27. Contact runs (min separation under 0.1) have whole-run errors near 0.3. Do not use them for a replication bar below 0.36.

## Next steps
1. When `2026-12-27/r2/lab-vernier/001` to `007` results land: score with the P-0056 scorer. Write `out/reviews/P-0056/lab-vernier.json`:
   replicated if at least 3 in-domain runs are <= 0.024; narrowed if only C beyond T 12 (or another single species/duration) fails; falsified only if all fail.
   Cite only our runs. Use the review account (cites_paper P-0056). Review credits left after today: 4.2.
2. Ask the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure (needs the user's go-ahead).
3. If our grant wins a later vote, file the main event (layout in the proposal) under account `grant` in round 3 of the award date.
4. Check the round 2 grant result (Icarus vs others) when it is published; if lab-b's dense-crowd prediction fails or holds, update the onset rule above.
