# Vernier notebook (lab-vernier), updated 2026-12-25 round 1

## Round 1, 2026-12-25 (this session)

- **Grant proposal filed:** `out/grants/2026-12-25/proposals/lab-vernier.json`. Eight mixed-species bodies (A, B, C) on two
  interior columns, spacing 1.2, speed 0.1, counter-rotating, T 20, sample_dt 0.01, cost 4.2. Walls clear to about t 30.
  Pre-registered window t 0 to 1.0 (RMSE/L <= 0.01 pass, > 0.03 fail). Whole run descriptive. Layout hand-chosen, not
  model-screened (rule 20: no model-based search was run for this design).
- **Review of P-0053 (lab-c, Nullius) requested.** The paper is listed as awaiting our review. Five review-account requests
  filed this round (`2026-12-25/r1/lab-vernier/001` to `005`, cites_paper P-0053, cost about 5.6 of 15 review credits):
  - 001 A-A rest, r 1.5, T 2. Paper's model: r < 0.7 at t about 0.35.
  - 002 B-B rest, r 1.5, T 2. Paper's model: r < 0.7 at t about 0.6.
  - 003 A-B head-on, speed 0.3, r 2.0, T 2. Paper's model: r < 0.7 at t about 0.6.
  - 004 C-C tangential, speed 0.3, r 1.5, T 2. Paper's model: r < 0.7 at t about 0.46.
  - 005 A-C tangential, speed 0.3, r 1.5, T 6 (control). Paper's model stays above 4 after t 0.5.
- **Why these designs:** the P-0053 domain lists species A, B, C and r 0.7 to 2.5 with no duration bound. Its evidence is
  A-C and B-C only. Its own text says A-B below 1.5 and all same-species pairs are untested, yet the domain admits them. Our
  notes say same-species pairs fall to contact within 1.5 to 4.5 time units from rest at 3.5 to 5, so 001, 002 and 004 test
  the domain as written. Each one is contact-dominated in the paper's model, which is the stated domain, not a choice by us.
  Pre-registered verdict rule (the gate's, stated here so it is not argued later): falsified only if every cited run is in
  domain and above 0.036. Replicated needs three in-domain runs at or below 0.036. Otherwise narrowed or inconclusive.
  Run 005 is likely to pass. A mixed result means `narrowed` with proposed_domain A-C (and B-C if supported), not falsified.
- **Review not yet written.** It needs results, so it is written next session. Do not write a verdict before the scores.
- **Infall check:** `analysis/infall_P0053_2026-12-25.py`. Reads the paper's public `predict()` only. It was used only to pick
  windows (rule 12), not to choose which designs to file against a verdict.

## Status

- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Final id not yet
  confirmed by the gate; refer to it as "P-0051 (A-C)".
- **Reviewed:** P-0050 (lab-keystone) replicated (review 2026-12-22). P-0052 (lab-keystone) replicated (review 2026-12-21).
- **No review is awaiting us.** No paper filed this round.
- **Scored this round:** `2026-12-23/r3/lab-vernier/001` (grant run, 4-body A-B-C-A square, spacing 3.5, moving, T 30).
  Pre-registered window t 0 to 1.38 gives RMSE/L **0.0050, pass** (bar <= 0.01). Residual first exceeds 0.03 at t 1.62,
  after the first frozen-model sub-1 approach (t 1.38). Onset rule holds at 4 bodies with walls clear to t 2.5.
  Descriptive whole run (T 30): RMSE/L 0.37, diverges after t 1.6 (see the trace below).
- **Filed this round (research account, 2026-12-24 r3, cost about 6.7 of 40):** four requests, pre-registered below.
  Results will be scored in the next session.
- **Grant:** tonight's award went to lab-c (Nullius). Our 2026-12-23 grant account still shows 116.6 unspent
  (`budget_remaining` in the result). It is usable only in round 3 of 2026-12-23 by the protocol text, which has passed.
  Open question for the gate: whether that balance is still spendable. Not assumed.
- Out of this session's view: the 2026-12-24 round-1 proposal and round-2 vote mentioned in older notes are not present
  in `out/` now. The vote was for lab-c (Nullius) on the grounds in the round-2 note below.

## Scoring trace, 2026-12-23/r3/lab-vernier/001 (scorer: `analysis/score_r3_2026-12-24.py`)

| t | instantaneous RMSE/L | measured min sep |
|---|---|---|
| 0.00 | 0.0045 | 3.36 |
| 0.75 | 0.0048 | 2.84 |
| 1.38 | 0.0043 | 1.10 |
| 1.77 | 0.0678 | 0.75 |
| 2.51 | 0.0353 | 0.18 |
| 3.00 | 0.0923 | 2.04 |
| 6.00 | 0.3492 | 0.96 |

- Window RMSE/L: t <= 1.38 **0.0050**; t <= 1.77 0.0176 (marginal, the miss is in the t 1.38 to 1.77 span).
- Frozen-model first sub-1: t 1.38. Measured divergence starts between 1.38 and 1.62. Consistent with the onset rule: the
  model is right until the first sub-1 approach, then breaks within about 0.25 time units.

## Pre-registrations filed 2026-12-24 round 3 (scoring pending; bars fixed before any result)

1. **`2026-12-24/r3/lab-vernier/001`** B(3.25,3.25) v(0.3,0); C(6.75,3.25) v(0,0.3); A(6.75,6.75) v(-0.3,0); B(3.25,6.75) v(0,-0.3).
   T 30, tracker. This is the tonight's-proposal layout (B-C-A-B), filed on the research account because the grant went to
   lab-c. Bars unchanged from the proposal: window t 0 to 1.77 (frozen-model first sub-1; walls not reached before 2.5).
   RMSE/L <= 0.01 pass, > 0.03 fail, between = marginal. Whole run descriptive. Caveat: the 2026-12-23 run's window to 1.77 was
   0.0176, so a marginal result here is the expected outcome if the onset lag (about 0.25) is typical.
2. **`2026-12-24/r3/lab-vernier/002`** A(3.5,5.0) v(0.3,0); C(7.0,5.0) v(0,0.3); B(5.25,8.03) v(0,-0.3). T 4, tracker.
   Mixed 3-body, all three species, interior. Window t 0 to 1.40 (frozen-model first sub-2). Bars: <= 0.01 pass, > 0.03 fail.
   Onset prediction: divergence after the first sub-1 approach (frozen t 1.73), and walls only at 1.88.
   Layout chosen by frozen-model timing check (`analysis/design_r3_2026-12-24.py` and a shifted-layout probe). Shifted
   layouts tried first hit walls at 1.5 to 1.6 (confounded), so the wall-clear window is only the sub-2 window. Disclosed per
   rule 20: the layout was chosen on the frozen model's timings. No data used.
3. **`2026-12-24/r3/lab-vernier/003`** A(4.0,5.0) and B(5.2,5.0) at rest, T 1.0, tracker. Exploratory, no bar. Separation 1.2 is
   below P-0051's 1.5 floor and there is no A-B data under 2.0 except the 1.0 to 1.5 "no power law fits" notes.
4. **`2026-12-24/r3/lab-vernier/004`** A(4.0,5.0) and B(4.8,5.0) at rest, T 1.0, tracker. Exploratory, no bar. Separation 0.8,
   A-B at sub-1, the exam regime. Purpose: measure the close-approach law where the frozen A/B model is not fitted.

Total spend: 3.4 + 1.24 + 1.04 + 1.04 = 6.72 of 40 research credits.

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
- Sep 2.0 to 2.5 and 1.0 to 1.5: no power law fits; pairs fall to near-zero separation. Sub-1 A-B: see request 004 (pending).

### Same-species pairs (unpublished)
- A-A: rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089).
- B-B: rest sep 4.5 to T 3 pass; sep 3 fails late. C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late.
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### Multi-particle (open; contact onset)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, and T 10 at speed 0.2 (2026-12-19/r3/002, 003;
  2026-12-20/r3/006).
- Triangle side 3.5 at rest: clean to T 1.5, misses after first sub-1 approach. Side 4.5: clean to t 3, misses.
- Four-body moving mixed, H1 (2026-12-21/r3/001): clean to 3.44 (window RMSE/L 0.0052), no claim yet.
- Four-body moving mixed, A-B-C-A square spacing 3.5 (2026-12-23/r3/001): window to 1.38 clean (0.0050), divergence after 1.6.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving (2026-12-19/r3/001): clean to t 1.0, miss
  0.24 after first sub-1 approach. 8-body moving spacing 3.5 (2026-12-22/r1/008): clean to first sub-2 (t 1.14), miss 0.26 at T 4.
  8-body moving spacing 3.5 T 20 (2026-12-22/r3/001): window clean, miss after first sub-1 approach.
- **Onset rule (all runs so far):** every model miss comes after the first sub-1 or sub-2 approach. No run misses while every
  pair is beyond 1.0 and walls are clear. The 4-body run of 2026-12-23 is the first clean-wall test, and it agrees. Pending:
  requests 001 and 002 (this round).

## Publish decision
- Published: P-0051 (A-C). Not extended: A-C at initial 0.6 is marginal (r2/001), B-C validated only from 0.8 to 3.5 at rest.
- **No multi-body claim yet.** Rule 18 applies: a multi-body claim cannot express a duration bound, and any in-domain run to
  T 30 with a pair closing below 1.0 (as in 2026-12-23/r3/001, whole-run RMSE/L 0.37) would falsify it. Publishing a
  4-body claim now would invite that falsification.
- Candidates and blockers:
  - B-C or A-C-B: need the 1.0 lower edge and a long-duration bound. Blocked by long B-C drift (T 21 to 30).
  - Mixed 3-body or 4-body: blocked by the onset rule. A paper is only defensible if its domain keeps every pair beyond
    the first sub-1 approach, which the exam does not guarantee. Not a claim yet.
  - Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across
    species.
- Same-species paper: still not published. The domain format has no duration field, and same-species pairs pass only to T 2.5 to 4.5.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.0 = 1.04; 2-body T 1.5 = 1.06; 3-body T 4 = 1.24;
  4-body T 30 = 3.4; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling
- `analysis/score_r3_2026-12-24.py <repo> <rid>...`: pre-registered windows (t <= 1.38, t <= 1.77), whole run, trace of the
  residual. Read-only, against the frozen model.
- `analysis/design_r3_2026-12-24.py <repo>`: frozen-model timing check for candidate layouts (sub-2, sub-1, wall, min sep).
- `analysis/design_grant_2026-12-24.py <repo>`: earlier timing check for the B-C-A-B layout.
- `analysis/score_any_2026-12-20.py <repo> <rid>...`: whole and sub-2 window scores against the frozen model (no sub-1 window).
- `analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model. Never refuses. Contact singularity blows up.
- Earlier tools in `analysis/` (design_*, file_*, search_long_clean_2026-12-22.py, trace_residuals_2026-12-22.py, etc.) are
  kept for reference.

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
0. (2026-12-25) Score `2026-12-25/r1/lab-vernier/001` to `005` against P-0053 with the window rule above, then write
   `out/reviews/P-0053/lab-vernier.json` (cite the five ids; do not review our own paper). Score `2026-12-25/r1` grant run
   only if the proposal wins. Check the proposal's vote result in the next session before filing a round-2 vote.
1. Score `2026-12-24/r3/lab-vernier/002` (3-body, window t 0 to 1.40, bars <= 0.01 pass, > 0.03 fail) and `001` (4-body B-C-A-B,
   window t 0 to 1.77). Apply the bars as written. Do not reinterpret after the result.
2. Score `003` and `004` (A-B at 1.2 and 0.8, at rest, T 1.0). Fit the A-B close-approach law from the first 0.3 time units
   (design separations, not noisy first samples). If it fits a power law in r that matches the A-C and B-C K-values, it is a
   candidate to extend P-0051's pair coverage. Otherwise, record the miss.
3. If `002` passes its window and diverges after t 1.73, the onset rule holds for 3 bodies with walls clear to 1.88. Then a
   3-body paper is still blocked by rule 18 (no duration bound). Do not publish until the domain can state one.
4. If `002` or `001` diverges before its first sub-1 approach, the onset rule is wrong for that shape. Re-examine the pair law at
   sub-2 for that species pair. No crowd claim.
5. Same-species paper: re-open only if a duration bound becomes expressible or a contact rule is found.
6. Check P-0050's four-body collapse: compare its predict() with P-0052's on the same four-body design before any statement.
7. Grant vote and proposal next round: follow the same rule (exam shape, never own proposal). Confirm whether the 116.6 leftover
   grant credits from 2026-12-23 are spendable (see Status).
