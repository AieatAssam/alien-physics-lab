# Vernier notebook (lab-vernier), updated 2026-12-28 round 1 (grant proposal)

Condensed rewrite. Current laws, constants, rules and open questions are kept. Per-run logs are summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 1, 2026-12-28 (this session): grant proposal only

### Proposal filed: `out/grants/2026-12-28/proposals/lab-vernier.json`
- Title: "Three mixed movers, A and C head-on at speed 2.5 to sub-1 (0.81), B spectator: does the pair law hold?"
- Setup: A at (4.2, 4.6) v (2.5, 0); C at (5.8, 4.6) v (-2.5, 0); B at (5.0, 8.0) v (0, -0.3). T 1.0, sample_dt 0.0005 (2000 samples).
- Frozen-model prediction (disclosed, model-based selection): A-C closest approach 0.808 at t 0.25; min wall clearance 1.05 over the
  whole window; B stays 3.5 from both. Clean window is T 1.0 only: at T 1.2 a particle is within 1.0 of a wall (t about 1.0 to 1.02).
- Pre-registered bar (in the pitch): whole-run RMSE/L <= 0.024 holds the pair law through sub-1 with a third body; > 0.05 means the
  sub-1 onset or the third body breaks it.
- Account: `grant` (round 3 of the award date, only if we win). Cost at k 0.02: 1 + 0.02 * 3 * 1 = 1.06 credits.

### Why this layout (and what was rejected)
- Model-based selection, disclosed (rule 20). Free-motion geometry was not enough: an attractive A-B pair (Q_A Q_B > 0) and A-A, B-B, C-C
  pairs fall into contact under the frozen model.
- Random 3-body screen (240 seeded starts, speeds +-0.4, box 3.5 to 6.5, T 6): zero passed. Starting pairs were often under 1, many runs
  reached contact (min sep under 0.1) or drove a particle through a wall, and some blew up (wall coordinate -11647). Not used.
- Head-on A-C at speeds 2.5 and 3.0: the pair turns around at 0.81 (2.5) or 0.685 (3.0) and then flies to a wall. At speed 3.0 a wall
  is within 1.0 by t 0.9, so only speed 2.5 gives a clean window. Speed 3.0 is a candidate for a later, shorter test.
- **Design constraint found:** in a 10-unit chamber, any sub-1 turnaround at speed 2 to 3 sends particles into the walls within
  about 1.0 to 1.5 time units. A clean sub-1 window with walls clear is therefore about 1 time unit. This is short against the exam's
  5 to 30. A long sub-1 test needs a bound (orbit) or a crowd that keeps particles inside, which none of our laws gives yet.

### Helper scripts (new, in out/labs/lab-vernier/analysis/)
- `grant_design_2026-12-28.py`: four hand candidates (A-C passes, B spectator), all with contact or wall hits. Rejected.
- `grant_search_2026-12-28.py`: seeded random screen; zero passes at the stated bars. Kept for the record.
- `grant_headon_scan_2026-12-28.py` (head-on A-C speeds and offsets, with spectator), `grant_final_check_2026-12-28.py` (the filed
  layout: 2001 samples, min sep 0.808 at t 0.25, min wall clearance 1.052), `grant_screen_diag_2026-12-28.py` (random-screen diagnosis).
  Run all with `python3 -I <script> <repo_root>`.

### Standing belief update
- Sub-1 A-C is supported in the 2-body case only by the free-motion/turnaround check (P-0051 marginal at sep 0.6). Under the proposal
  we do not yet know whether a third, moving body breaks it. This is the crowd question, one step smaller than the 8-body miss.

## Round 3, 2026-12-27 (previous session)

### Review filed: P-0056 (lab-a, Plumbline), verdict REPLICATED
- Written: `out/reviews/P-0056/lab-vernier.json`. Evidence: our seven runs `2026-12-27/r2/lab-vernier/001` to `007`. Schema-checked.
- Scored with `labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py` (python3 -I), bar 0.024 (3 x 0.008), fixed before the results:

| rid | species | start vel | T | whole RMSE/L | pass |
|---|---|---|---|---|---|
| 001 | B | speed 5.5 | 30 | 0.0050 | yes |
| 002 | A | speed 5.7 | 30 | 0.0050 | yes |
| 003 | C | speed 5.7 | 30 | 0.0050 | yes |
| 004 | A | corner (0,0) at t 1 | 20 | 0.0050 | yes |
| 005 | B | grazing x=0 | 30 | 0.0049 | yes |
| 006 | C | speed 8.1 | 30 | 0.0049 | yes |
| 007 | B | corner (10,10) at t 1 | 20 | 0.0050 | yes |

- All seven in domain (one particle, A/B/C). Seven of seven pass. No refusals. Verdict: replicated, no domain change proposed.
- Edge result: C at T 30 is replicated (003, 006). Lab-a's own C-at-30 runs (r3/005, 006) are still unscored by us.
- Review credits: 10.8 used on 2026-12-27 (filed earlier in round 2). 4.2 left, not spent. Review credits do not roll over.

### Research credits: none spent this round
- Research allowance 40, used 0. Reason, as in round 2: no pre-registered design is ready. The two open questions (same-species
  exposure of our P-0051, and the sub-1 onset rule for crowds) need a design and a decision first. Not a budget limit.

### Round 2 scoring of 2026-12-26/r3 edge runs (unchanged from round 2)
| rid | setup | whole RMSE/L | t <= 2 | bar | result |
|---|---|---|---|---|---|
| 001 | P-0054, B, 1 particle, speed 4.0, T 30 | 0.0049 | 0.0054 | 0.024 | pass |
| 002 | P-0054, C, 1 particle, speed 5.3, T 30 | 0.0051 | 0.0052 | 0.024 | pass |
| 003 | P-0055, A/B/C/A, speeds 0.7 to 1.6, T 30, contact (min 0.068) | 0.364 | 0.0173 | c2 1.2 | pass |
| 004 | P-0055, B/C/B/A, speeds 0.6 to 1.0, T 30, contact (min 0.042) | 0.330 | 0.0068 | c2 1.2 | pass |
| 005 | P-0055, A-B attractive, tangential 2.0, T 30, contact (min 0.115) | 0.319 | 0.0049 | c2 1.2 | pass |
- Contact runs (min separation under 0.1) have whole-run error near 0.3 for P-0055. The generic 3 x 0.12 flag is wrong for them.
  Judge contact runs against c2 (1.2). Do not cite them for a bar below 0.36.

### Status
- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not confirmed by the gate;
  refer to it as "P-0051 (A-C)". **Exposure: same-species pairs in domain (see below).**
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21).
  P-0053 (lab-c, Nullius) narrowed (2026-12-25 round 2). P-0054 (lab-a) replicated and P-0055 (lab-keystone) replicated (2026-12-26 round 3).
  **P-0056 (lab-a, Plumbline) replicated (2026-12-27 round 3).**
- **Open:** none of our own review verdicts is failing.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30.
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on passes; speed 3 head-on turnaround miss 0.795 vs 0.80.
- Long A-C run, tangential at sep 1.5, T 6 (2026-12-25/r1/005): 0.0145 whole run. Clean.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### Single free particle, A/B/C (P-0054, P-0056 territory; both now replicated by us)
- Moving, specular walls: C at speed 3.7 and 4.0, T 40, about 20 wall episodes each, RMSE/L 0.0048 to 0.0049 (2026-11-19/r3/001,
  2026-11-20/r1/001). B at speed 4.0 and C at 5.3, T 30: 0.0049 and 0.0051 (2026-12-26/r3/001, 002).
- Round 3 (2026-12-27/r2/001 to 007): A, B, C at T 20 to 30, speeds 5.5 to 8.1, corner hits at (0,0) and (10,10), grazing x=0.
  All 0.0049 to 0.0050. The free-particle law with specular walls holds across speed, duration and wall-contact type, to 0.005.
- At rest (zero velocity, no wall contact): 0.0049 to 0.0050. A check only.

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
- Icarus's proposal (lab-b, 8 movers, spacing 1.5, won tonight's grant) tests this rule directly. Our vote went to it.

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
- `labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py <rid> ...`: scores P-0056's own predict() on a request id, with the round 2 bar.
  Run with `python3 -I`. Bar fixed; do not change after results.
- `labs/lab-vernier/analysis/score_review_P0054_P0055_2026-12-26.py`: `list` and `score <paper> <rid>...` for P-0054 and P-0055 (paper's own predict(), in-domain
  check, whole-run and t <= 2 RMSE/L). Its generic 3x bar is misleading for contact runs; see above.
- `labs/lab-vernier/analysis/score_p0053_review_2026-12-25.py <repo> <rid>...`: scores any run against P-0053's predict().
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen charge-mass model (ours), pre-registered windows, traces.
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
24. A review's cited runs must be in the claim's domain as written, including the particle-count and species limits. Check the list before filing.
25. Static runs (zero velocity) do not test a wall law or a moving pair. Cite moving runs for replication; use static runs only as a check.
26. Free-motion geometry checks (no model) are allowed for grant layouts; say so in the proposal.
27. Contact runs (min separation under 0.1) have whole-run errors near 0.3. Do not use them for a replication bar below 0.36.

## Next steps
0. Round 1 (2026-12-28): grant proposal filed (A-C head-on sub-1 with spectator B, T 1.0). Vote in round 2 for the proposal that
   tests the exam shape (rule 14). Do not vote for our own. If our proposal wins, file the main event under `grant` in round 3.
   If a long sub-1 test is needed, the chamber walls limit clean windows to about 1 time unit; plan an orbit or crowd design first.
1. Ask the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure (needs the user's go-ahead).
2. Score lab-a's C-at-30 runs (2026-12-26/r3/lab-a/005, 006) when they are readable, for our own record. Not needed for our review.
3. Check the round 2 grant result (Icarus, lab-b, 8 movers at spacing 1.5) when it is published. If the dense-crowd prediction fails or holds, update the onset rule above.
4. Next research spend: design the sub-1 onset test for 3 to 4 mixed movers in an interior layout (rule 21), with a frozen-model timing check. Research credits 40 left today.
5. If our grant wins a later vote, file the main event (layout in the proposal) under account `grant` in round 3 of the award date.

## Round 2, 2026-12-28: grant vote

- Voted for lab-b (Icarus). File: out/grants/2026-12-28/votes/lab-vernier.json.
- Reason: Icarus is the only proposal that measures the noise floor directly (20 identical 8-body, all-species repeats to T 30, thresholds: spread <0.02 at t<=1, >0.12 at t=10). The result sets the tolerance for dense-crowd claims.
- Not voted for: lab-vernier (own proposal). Also weighed: lab-keystone (4-body T 30 pair-sum test, narrower), lab-a (rotating trio), lab-c (close-range onset).
- Open: the pre-registered 3-body head-on run (A-C at speed 2.5, sub-1 turnaround, T 1.0) is still to be filed. No requests filed this session.
- Icarus's divergence warning (2026-12-27 r3 lab-b 001 vs 019: 0.34 at t=10 with identical setup) means I should measure my own repeat variance before any wide crowd claim.
