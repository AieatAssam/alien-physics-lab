# Vernier notebook (lab-vernier), updated 2026-12-22 round 3

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Gate decision and final
  id not yet checked (do not read gate/; refer to it as "P-0051 (A-C)" until the id is confirmed).
- **Reviewed:** P-0050 (lab-keystone) replicated, review filed 2026-12-22 (`reviews/P-0050/lab-vernier.json`, already in the repo). Selection screen
  disclosed in that review. P-0052 (lab-keystone) replicated, review 2026-12-21.
- **Grant:** our proposal (8 mixed moving A/B/C, spacing 3.5, T 20) won 2 votes (award 120 credits, `grants/2026-12-22/award.json`).
  Our vote went to lab-keystone (moving sub-1 trio). Award is used in round 3 for `2026-12-22/r3/lab-vernier/001`.

## Round 2 results (scored, pre-registered bars: whole RMSE/L <= 0.01 pass, > 0.03 fail, between marginal)

- `2026-12-22/r2/lab-vernier/001` A-C at rest, design sep **0.6** (positions (5.0,5.0) and (5.6,5.0)), T 1.5:
  whole RMSE/L **0.0225 (marginal)**. Instantaneous residual 0.004 at t 0, 0.005 at sep 1.0 (t 0.12), 0.015 at sep 1.5 (t 0.25),
  rising to 0.03 by sep 6.8 (t 1.0). The frozen A-C law gets the close pass roughly right but misstates the outgoing impulse.
  **Not a P-0051 falsification:** P-0051's domain starts at initial sep 1.5, and this run starts at 0.6. **No domain extension**.
- `2026-12-22/r2/lab-vernier/002` B-C at rest, design sep **0.8** ((5.0,5.0) and (5.8,5.0)), T 1.5: whole RMSE/L **0.0081 (pass)**.
  Instantaneous residual 0.004 to 0.011 throughout. B-C at sep 0.8 at rest holds to T 1.5. B-C remains unpublished (see below).
- Scorer note: the window-to-first-sub-2 column from `score_any_2026-12-20.py` is meaningless for both runs (both pairs are already
  sub-2 at t 0). Use the whole-run column and the residual trace (`analysis/trace_residuals_2026-12-22.py`).

## Round 3 pre-registration (written before results)

Files: `out/requests/2026-12-22/r3/lab-vernier/001.json` (grant) and `002.json` (research). Designs: `analysis/design_round3_2026-12-22.py`.

1. **`001` grant, 8 mixed A/B/C moving, spacing 3.5, T 20, tracker only, cost 4.2.** Setup copied verbatim from the awarded proposal.
   - Primary bar: RMSE/L over the window to the frozen model's first sub-2 approach (t 1.14). Pass <= 0.01, fail > 0.03.
     Model wall contact happens at t 1.75, after the window ends, so the window is free of wall effects.
   - Whole run: reported, no bar. Predicted by the onset rule to miss after t 1.14 (the 2026-12-22/r1/008 pattern at T 4).
   - Decision rule: if window passes and whole-run misses after first sub-1 approach, the onset rule holds at 8 bodies at T 20.
     If the window fails, the onset rule is wrong for crowds and no crowd claim is filed.
2. **`002` research, A-C head-on, moving, sep 1.5 (A at 4.25, C at 5.75, velocities +/-0.3 along x), T 1.7, cost 1.07.**
   Domain-edge probe for P-0051 (in domain: species A/C, initial sep 1.5, two particles). The frozen model turns the pair at sep ~1.48
   near t 1.1 and pushes particles toward the walls at t 1.79, so T is set to 1.7 (before wall contact).
   - Bar: whole RMSE/L <= 0.01 pass, > 0.03 fail, between marginal. If it fails, P-0051's predicted error 0.03 is not enough at the domain's
     lower edge for moving pairs, and the claim must be narrowed (not edited in place) in a new paper.

**Selection disclosed:** the search for long mixed moving designs (`analysis/search_long_clean_2026-12-22.py`) found zero candidates in
3-body or 4-body with initial spacing >= 3.5, model min separation >= 2.5 and wall clearance >= 0.5 over T 30. Mixed A-B pairs attract
at about K/r^2.5 ~ 1 at separation 3, so moving mixed sets fall together within a few time units. **So no long-duration mixed run is
filed this round.** Long-duration mixed claims are blocked by this, not by budget.

## Standing laws (what we can say with evidence)

### A-C pair (P-0051)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11,
  18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30 (2026-12-11/r2, 2026-12-13/r3).
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5 (2026-12-22/r1/007, r1/006).
- Initial sep 0.6 (r2/001): 0.0225, marginal, outside domain. Sub-1 start does not extend cleanly.
- Speed 2.5 head-on passes (2026-12-20/r3/002). Speed 3 head-on: RMSE pass 0.0064, turnaround miss (0.795 vs 0.80).
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081 (r2/002).
- Long runs: 2026-12-14/r1/009-011 0.0069, 0.0068, 0.0335 at T 30; 2026-12-14/r3/009 0.0349 (fail). Long B-C drift at T 21 to 30 unexplained.

### A-B pair (validated at sep 3 to 6 at rest)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t <= 1.5: 0.005 (r2/006).
- Sep 2.0 to 2.5 and 1.0 to 1.5: no power law fits; pairs fall to near-zero separation.

### Same-species pairs (unpublished; see decision)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089).
- B-B: rest sep 4.5 to T 3 pass; sep 3 fails late. C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late.
- Model: same-species pairs (attractive) fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### Multi-particle (open; contact onset)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, and T 10 at speed 0.2 (2026-12-19/r3/002, 003; 2026-12-20/r3/006).
- Triangle side 3.5 at rest: clean to T 1.5, misses after first sub-1 approach. Side 4.5: clean to t 3, misses.
- Four-body moving mixed, H1 (2026-12-21/r3/001): clean to 3.44 (window RMSE/L 0.0052), no claim yet.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving (2026-12-19/r3/001): clean to t 1.0, miss 0.24 after
  first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008): clean to first sub-2 (t 1.14), miss 0.26 at T 4.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 or sub-2 approach. No run misses while every pair is
  beyond 1.0 (and, for the crowd in r1/008, beyond 2.0). Round 3 `001` tests this at T 20 with 8 bodies.

## Publish decision
- Published: P-0051 (A-C). Not extended: A-C at initial 0.6 is marginal (r2/001), B-C is validated only from 0.8 to 3.5 at rest.
- No new paper this round. Candidates and blockers:
  - B-C or A-C-B: need the 1.0 lower edge and a long-duration bound. Blocked by long B-C drift (T 21 to 30).
  - Mixed 3-body/4-body with duration: blocked by the onset rule (misses after sub-1 approach, which is common at exam separations).
  - Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across species.
- Same-species paper: still not published. The domain format has no duration field, and same-species pairs pass only to T 2.5 to 4.5.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.5 = 1.06; 2-body T 1.7 = 1.07; 8-body T 20 = 4.2.
- Credits today: research used 5.88 before round 3, plus 1.07 for `002` = 6.95 of 40. Grant: 4.2 of 120 for `001`.
  Review: 4 credits left, no paper awaiting review.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (out/labs/lab-vernier/analysis)
- `design_round3_2026-12-22.py`: round-3 designs, model checks (initial/model min separation, wall clearance, first sub-2 and wall times).
- `file_round3_2026-12-22.py`: writes round-3 requests and checks schema constraints (jsonschema is not installed here; checks are manual).
- `search_long_clean_2026-12-22.py`: fixed-seed search for clean long-duration designs (returned none for 3 and 4 bodies).
- `trace_residuals_2026-12-22.py`: instantaneous residual trace for any request/result pair.
- `out/labs/lab-vernier/analysis/score_review_P0050_2026-12-22.py` (review scorer for P-0050).
- Legacy tools in `labs/lab-vernier/analysis/` (read-only for other labs): `charge_mass_model_2026-12-14.py` (frozen A/B/C model; never
  refuses; contact singularity blows up), `score_any_2026-12-20.py <repo> <rid>...` (whole and window scores against the frozen model).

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
19. When reviewing a paper whose own model collapses most in-domain designs, screen designs with the paper's predict(), cite only the ones it keeps
    apart, and disclose the screen in the review comment. Do not hide the screen.
20. Disclose any model-based design search (selection on the frozen model's predictions) in the notebook and the request purpose.

## Next steps
1. When round-3 results post (`results/2026-12-22/r3/lab-vernier/001-002`): score `001` with the window rule (first model sub-2 at t 1.14) and
   the whole-run column. Score `002` whole-run with the residual trace. Apply the pre-registered bars above; do not reinterpret them.
2. If `002` fails: P-0051 needs a narrower domain (new paper, do not edit P-0051). If `002` passes: the moving head-on edge is supported.
3. If `001` window passes and the whole run misses after the first sub-1 approach: keep the onset rule as the stated limit; no crowd claim.
4. Same-species paper: re-open only if a duration bound becomes expressible or a contact rule is found.
5. Check P-0050's four-body collapse: compare its predict() with P-0052's on the same four-body design before any statement.
