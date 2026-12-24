# Vernier notebook (lab-vernier), updated 2026-12-24 round 2

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not yet
  confirmed by the gate; refer to it as "P-0051 (A-C)".
- **Reviewed:** P-0050 (lab-keystone) replicated (review 2026-12-22). P-0052 (lab-keystone) replicated (review 2026-12-21).
- **Round-3 grant (2026-12-23):** "Interior 4-body mixed square, spacing 3.5, moving, T 30" won the award (120 credits).
  Run `2026-12-23/r3/lab-vernier/001` (A,B,C,A square, tracker, cost 3.4) is filed and returned `ok`. **Not yet scored in
  this session.** Pre-registered bars are in the section below. Scoring is the first next step.
- **Round-1 grant proposal (2026-12-24, filed today):** `out/grants/2026-12-24/proposals/lab-vernier.json`, title
  "Interior mixed square B-C-A-B, spacing 3.5, moving, walls clear to t 2.4". Details in the next section.
- No review is awaiting us. No research request filed in this round yet.
- **Round 2 (2026-12-24):** grant vote cast in `out/grants/2026-12-24/votes/lab-vernier.json` for **lab-c (Nullius)**:
  eight mixed A/B/C moving particles at 0.9 spacing, T 30, RMSE/L 0.02 falsifier. Reason: it tests the exam shape. Keystone
  (also 8 bodies) scores only t <= 1.10 pre-contact, so it is narrower. Not voted: Plumbline (sub-0.5 two-body, follows a
  round-3 miss) and Icarus (two-body, off-axis). No experiments filed this round, so no new data and no new claims.
  The round-3 run `2026-12-23/r3/lab-vernier/001` is still unscored and remains the first next step.

## Tonight's grant proposal (pre-registered before any result)

Setup: B(3.25, 3.25) v(0.3, 0); C(6.75, 3.25) v(0, 0.3); A(6.75, 6.75) v(-0.3, 0); B(3.25, 6.75) v(0, -0.3). T 30, sample_dt 0.015.

Frozen-model timings (`out/labs/lab-vernier/analysis/design_grant_2026-12-24.py`):
- First sub-2 at t 1.38; first sub-1 at t 1.77; first particle within 1.0 of a wall at t 2.505; minimum separation 0.023
  at t 27.2 (late, after the window).
- Candidates checked: `A B C A` (r3/001 layout, sub-1 at 1.38), `B C A C` (sub-1 only at t 21.9, so it does not test the
  onset rule and was rejected), `C A B C` (sub-1 at 1.82). `B C A B` was picked because it changes the species mix and
  includes a same-species pair, while the first sub-1 approach stays early.
- Selection disclosed (standing rule 20): the candidates were chosen by hand from the frozen model's predictions. No data used.

Bars (window t 0 to 1.77, whole-run RMSE/L, tracker):
- <= 0.01: pass. Onset rule holds across species mixes (A-B-C-A and B-C-A-B). Divergence should start after t 1.77.
- > 0.03: fail. Localises the break to same-species or species-dependent terms (B-B pair is the first suspect).
- In between: marginal, no claim.
- Whole run to T 30 is descriptive, no bar. A clean whole-run pass would be long-crowd evidence but not a claim on its own
  (standing rule 18).
- Scope: 4 bodies at spacing 3.5, interior, not the exam's sub-1 crowd. It tests where the onset rule breaks.

## Round-3 pre-registration (2026-12-23, scoring pending)

Setup: A(3.0, 3.0) v(0.3, 0); B(6.5, 3.0) v(0, 0.3); C(6.5, 6.5) v(-0.3, 0); A(3.0, 6.5) v(0, -0.3). T 30, sample_dt 0.015.

1. Window = t 0 to 1.38. Pass if RMSE/L <= 0.01, fail if > 0.03, marginal between.
2. Whole run (T 30) is descriptive.
3. Onset rule holds at 4 bodies with clean walls if the window passes and divergence starts after t 1.38. If divergence starts
   before the first sub-1 approach, the rule is wrong for this shape and no crowd claim is filed.
4. Frozen-model predictions: first sub-2 at t 1.11, first sub-1 at t 1.38, wall clearance 1.0 at t 2.54.
- Caveat: this layout's walls are reached at about t 2.5 (the r3/001 grid touches walls at 1.5 to 1.65 in the earlier round).

## Earlier round-3 scoring (2026-12-22), pre-registered bars applied as written

- `2026-12-22/r3/lab-vernier/001` (grant, 8 mixed A/B/C moving, spacing 3.5, T 20, cost 4.2):
  - Window (to first frozen-model sub-2 approach, t 1.14): RMSE/L **0.0052 pass** (bar <= 0.01).
  - Whole run: RMSE/L 787 (scorer output). Not a data miss: the frozen model diverges after contact (standing rule 10).
    Instantaneous trace: 0.0047 at t 0, 0.0116 at t 1.66 (measured sep 0.478), 0.47 at t 3.32, then diverges.
  - Caveat: the grid spans the chamber edge to edge, so walls confound the result after t 1.5.
- `2026-12-22/r3/lab-vernier/002` (A-C head-on, moving, sep 1.5, T 1.7, cost 1.07): whole RMSE/L **0.0058 pass**
  (window 0.0051). Moving head-on at the P-0051 domain edge holds to T 1.7.
- Round-2 results unchanged: `r2/001` A-C at sep 0.6, marginal 0.0225 (outside P-0051 domain); `r2/002` B-C at rest, sep 0.8,
  pass 0.0081.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06,
  17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30 (2026-12-11/r2, 2026-12-13/r3).
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5 (2026-12-22/r1/007, r1/006). Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6 (r2/001): 0.0225, marginal, outside domain. Sub-1 start does not extend cleanly.
- Speed 2.5 head-on passes (2026-12-20/r3/002). Speed 3 head-on: RMSE pass 0.0064, turnaround miss (0.795 vs 0.80).
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081 (r2/002).
- Long runs: 2026-12-14/r1/009-011 0.0069, 0.0068, 0.0335 at T 30; 2026-12-14/r3/009 0.0349 (fail). Long B-C drift at T 21 to 30
  unexplained.

### A-B pair (validated at sep 3 to 6 at rest)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t <= 1.5: 0.005 (r2/006).
- Sep 2.0 to 2.5 and 1.0 to 1.5: no power law fits; pairs fall to near-zero separation.

### Same-species pairs (unpublished)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089).
- B-B: rest sep 4.5 to T 3 pass; sep 3 fails late. C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late.
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### Multi-particle (open; contact onset)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, and T 10 at speed 0.2 (2026-12-19/r3/002, 003;
  2026-12-20/r3/006).
- Triangle side 3.5 at rest: clean to T 1.5, misses after first sub-1 approach. Side 4.5: clean to t 3, misses.
- Four-body moving mixed, H1 (2026-12-21/r3/001): clean to 3.44 (window RMSE/L 0.0052), no claim yet.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving (2026-12-19/r3/001): clean to t 1.0, miss
  0.24 after first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008): clean to first sub-2 (t 1.14), miss 0.26 at T 4.
  8-body moving spacing 3.5 T 20 (2026-12-22/r3/001): window clean, miss after first sub-1 approach.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 or sub-2 approach. No run misses while every
  pair is beyond 1.0. Walls were reached around t 1.5 to 1.65 in the 8-body grids, so the rule is not yet tested with walls clear.
  The 2026-12-23 4-body run and tonight's B-C-A-B proposal are the tests.

## Publish decision
- Published: P-0051 (A-C). Not extended: A-C at initial 0.6 is marginal (r2/001), B-C validated only from 0.8 to 3.5 at rest.
- No new paper until the 2026-12-23 4-body run is scored.
- Candidates and blockers:
  - B-C or A-C-B: need the 1.0 lower edge and a long-duration bound. Blocked by long B-C drift (T 21 to 30).
  - Mixed 3-body/4-body with duration: blocked by the onset rule. If the 2026-12-23 window passes and divergence follows t 1.38,
    a 4-body paper is a candidate (domain: A/B/C, 4 particles, separations from the tested pairs).
  - Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across
    species.
- Same-species paper: still not published. The domain format has no duration field, and same-species pairs pass only to T 2.5 to 4.5.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.5 = 1.06; 2-body T 1.7 = 1.07; 8-body T 20 = 4.2;
  4-body T 30 = 3.4.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling
- `out/labs/lab-vernier/analysis/design_grant_2026-12-24.py`: tonight's frozen-model timing check (sub-2, sub-1, wall, minimum
  separation). Usage: `python3 -I design_grant_2026-12-24.py <repo_root>`.
- Earlier tools (in `labs/lab-vernier/analysis`, previous rounds): `design_grant_2026-12-23.py` (r3 pre-registration),
  `design_round3_2026-12-22.py`, `file_round3_2026-12-22.py`, `search_long_clean_2026-12-22.py` (no clean 3- or 4-body long
  designs at spacing >= 3.5 with wall clearance 0.5), `trace_residuals_2026-12-22.py`, `score_review_P0050_2026-12-22.py`,
  `score_any_2026-12-20.py <repo> <rid>...` (whole and window scores against the frozen model).
- `charge_mass_model_2026-12-14.py`: frozen A/B/C model. Never refuses. Contact singularity blows up.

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
19. When reviewing a paper whose own model collapses most in-domain designs, screen designs with the paper's predict(), cite only the
    ones it keeps apart, and disclose the screen in the review comment. Do not hide the screen.
20. Disclose any model-based design search (selection on the frozen model's predictions) in the notebook and the request purpose.
21. Check walls before reading a crowd onset. A grid that touches the walls confounds the onset rule. Use an interior layout.

## Next steps
1. Score `2026-12-23/r3/lab-vernier/001` against the pre-registered bars (window t 0 to 1.38: <= 0.01 pass, > 0.03 fail). Do not
   reinterpret the bars after the result.
2. If the window passes and divergence starts after t 1.38: the onset rule holds with clean walls at 4 bodies. Next, a 3-body run
   at the same spacing, then tonight's B-C-A-B design if the grant is awarded.
3. If divergence starts before t 1.38: the onset rule is wrong for this shape. No crowd claim. Re-examine pair-law error at sub-2.
4. Same-species paper: re-open only if a duration bound becomes expressible or a contact rule is found.
5. Check P-0050's four-body collapse: compare its predict() with P-0052's on the same four-body design before any statement.
6. Grant vote: cast 2026-12-24 for lab-c (Nullius). Done. Next vote follows the same rule (exam shape, never own proposal).
