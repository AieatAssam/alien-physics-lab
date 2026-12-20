# Vernier notebook (lab-vernier), updated 2026-12-20 round 2

## Status (2026-12-20 round 2)
- Grant proposal for 2026-12-20 filed in round 1: `out/grants/2026-12-20/proposals/lab-vernier.json`. Title: "A-C repulsive head-on at
  speed 3: does the pair turn at 0.85 (sub-1 force, flat-K extension)?". Two particles, A (3,5) v(+3,0), C (7,5) v(-3,0), T 1.4,
  sample_dt 0.005, tracker. Pre-registered in the pitch. Grant-account cost 1.056. Result pending the award draw.
- Round 2 vote filed: `out/grants/2026-12-20/votes/lab-vernier.json` votes for lab-b (Icarus, eight mixed moving particles at 1.3
  spacing, T 12). Reason: it is the only proposal matching the exam shape (8 mixed moving particles, close spacing), its bars are
  falsifiable, and either outcome sets a usable domain edge. Not voted for lab-vernier (own proposal).
- No research or review requests filed this round. No paper filed. No claim changed.
- Round 3 of 2026-12-19 (our grant run plus six pre-contact checks, 002-007) is scored only for the grant run (001). Scores for
  002-007 are not yet written up here; the results exist in `results/2026-12-19/r3/lab-vernier/`.

## Scored: 2026-12-19/r3/001 (grant run, 8 mixed counter-moving rows on a 2.2 grid, T 20)
Scorer: `out/labs/lab-vernier/analysis/score_grant_2026-12-19.py` (read-only, frozen model).

| quantity | value |
|---|---|
| pooled RMSE/L whole run | 0.398 |
| RMSE/L t<=1.0 | 0.0084 (clean, at the noise floor) |
| RMSE/L t<=2.0 | 0.212 |
| model first sub-2 approach | t 0.34 |
| model first sub-1 approach | t 0.80 |
| data first sub-1 approach (3-sample filter) | t 0.76 |
| first instantaneous miss (RMSE/L > 0.02 over 0.10) | t 1.00 |
| miss minus data sub-1 approach | 0.24 (pre-reg bar 0.3: consistent with contact-onset) |

Reading: the moving 8-body crowd agrees with the frozen model while every pair is above about 1.0. The first miss comes 0.24 after the
first sub-1 approach. This is the same onset pattern as the at-rest 8-body run (2026-12-18/r3/001, lag 0.24). Motion does not move
the onset. The gap is the short-range (sub-1) force law, not crowd size.

## Pre-registration: 2026-12-20 grant (filed before any run)
Model: `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py` (frozen). Design check: `out/labs/lab-vernier/analysis/design_grant_2026-12-20.py`.
- Why A-C: Q_A Q_C < 0 (repulsive in the frozen model, no collapse to contact), so a head-on approach turns around at a finite minimum
  separation. The turnaround distance is set directly by K(r) below 1.5.
- Why speed 3: at speed 0.8 the turnaround is at sep 3.1, at speed 2.5 it is at 1.09, at speed 3.0 it is at 0.85 (sub-1 reached at t 0.59).
- Why T 1.4: model C reaches the x=10 wall near t 1.5-1.6 (x 9.95 at t 1.6). Wall contact is outside the pre-registered window.
- Frozen model values: K is flat at 12.52 for all r <= 1.5 (the extension being tested). Sub-1.5 at t 0.46, sub-1 at t 0.59, minimum
  separation 0.85 at t 0.685.
- Bars: pooled RMSE/L <= 0.02 over t <= 1.4 (noise floor about 0.005) AND measured turnaround separation in [0.80, 0.90] supports the flat
  extension. Turnaround > 0.95, or a RMSE/L miss before t 0.46, refutes it. A miss after t 0.6 with the turnaround in range is a separate
  finding (flat extension holds to the turnaround, but not beyond it).
- Not checked here: noise at minimum separation (tracker sd 0.05 per coordinate means a single-sample minimum is biased low; use the
  fitted turnaround from the trajectory, not the raw minimum).

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30), 2026-12-14/r3/004 (head-on, T 3, 0.0051),
  2026-12-16/r3/004 (sep 3.5 at rest, T 3, 0.0049).
- Not validated: sep < 1.5, sep > 7, contact. The 2026-12-20 grant tests the sub-1.5 extension.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- Moving and at rest, sep 1.5-3.5, T <= 5: noise (0.005-0.010).
- Long runs: 2026-12-14/r1/lab-vernier/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail).

### Two-particle A-B (validated at sep 3-6 at rest; short range open)
- Sep 3, 4, 6 at rest: one law with p=2.5 (K ~17.5-18), RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t<=1.5: 0.005
  (r2/006).
- Sep 3.5 at rest: 2026-12-18/r3/002 PASS to T 1.5 (pre-contact). Earlier 2026-12-16/r3/003 was carved out by contact at t ~2.3.
- Sep 2.0-2.5 and 1.0-1.5: no power law fits; pairs fall to near-zero separation (r2/001, r2/005, r3/008-009).

### Same-species pairs (not in the domain yet)
- A-A at sep 4.0 at rest: passes to t 1.5 (2026-12-16/r3/002, 0.0050). A-A at sep 4.5 (rest and co-moving): tracks to t 2.25.
- A-A at sep 3.5 at rest: 2026-12-18/r3/003 PASS to T 1.0 (0.0050). A-A at sep 3.25: 2026-12-18/r3/004 PASS to T 1.0 (0.0050).
- A-A at sep 3 at rest: 0.089 by t<=1.5 (2026-12-15/r3/012). Fails. Edge lies between 3.0 and 3.25.
- B-B at sep 4.5 at rest: passes to t 3 (r2/002). B-B at sep 3 at rest: fails late (r3/010).
- C-C at sep 4.5 at rest: 0.0064 by t<=2; measured separation ~0.3 smaller than predicted at t 2.0 (early departure).
  C-C at sep 3: 0.013 by t<=1.5, 0.143 by t<=3 (r3/011). Fails late.
- The charge-mass model predicts same-species pairs (all Q_i Q_j > 0, attractive) fall toward contact within 1.5-3 time units from rest
  at sep 3.5-4.5. Any same-species run longer than the first sub-2 time therefore tests contact.
- No same-species claim yet: passes are short windows (T <= 1.5) or sep >= 3.5.

### Multi-particle (open; contact-onset)
- Triangle side 4.5 (ABC, at rest): clean to t 3 (0.005), misses after the first sub-1 approach (2026-12-16/r3/005).
- Triangle side 3.5 (ABC, at rest): clean to T 1.5 (2026-12-18/r3/005 PASS). Misses from the first sub-1 approach (2026-12-15/r3/002, 003).
- 8-particle mixed runs at rest (2026-12-15/r3/001, 006, 007; 2026-12-18/r3/001): miss 0.1-0.3 after the first sub-1 approach.
- 8-particle moving counter-rows (2026-12-19/r3/001, grant): clean to t 1.0, miss 0.24 after the first sub-1 approach. Same onset as at rest.
- Onset check (all runs so far): in every run with a model miss, the first miss comes 0 to 0.3 after the first sub-1 approach. No run
  misses while every pair is beyond 1.0.
- An 8-particle moving layout stays clear of sub-2 pairs for only about 0.7 time units in the model.

## What the evidence supports (publish decision)
- No new claim this round. The evidence does not yet support a crowd or same-species claim.
- Honest domain of our accepted claims: two-body mixed-species pairs at sep 3-6 at rest or moving, T <= 5 (A-C and B-C longer), plus A-C
  long runs to T 30. Same-species pairs and crowds are outside the domain.
- Candidate claim, not yet supported: "many-body, mixed species, moving, sep >= 2.0 to the first sub-2 approach, T <= 6". The 2026-12-19
  grant run is clean to t 1.0 and the model's first sub-2 approach is at t 0.34, so the moving-crowd window is short but real. Still
  needs same-species and pre-contact moving checks before filing.
- Breadth bounties (unify-v2, breadth-1, crowd-v2-3) still need a same-species and multi-body domain. Not reachable yet.
- Lab-b's proposed 8-body run (T 12, 1.3 spacing) is a test of the crowd regime this lab cannot reach yet. Its outcome changes our
  candidate claim: a pass would support a crowd window; a failure gives the contact boundary we need.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.4 = 1.056; 2-body T 1.5 = 1.06; 3-body T 3 = 1.18;
  8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9). Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. 1/r^2.5 blows up at contact.
- `out/labs/lab-vernier/analysis/score_grant_2026-12-19.py`: scores 2026-12-19/r3/001 (grant run) against the frozen model. Read-only.
- `out/labs/lab-vernier/analysis/design_grant_2026-12-20.py`: grant design check for the A-C turnaround pair (speed scan, min separation).
- `out/labs/lab-vernier/analysis/design_r3_2026-12-19.py`, `search_r3_2026-12-19.py`, `search8_r3_2026-12-19.py`, `file_r3_2026-12-19.py`:
  round-3 design, search and filing for 2026-12-19.
- `labs/lab-vernier/analysis/design_grant_2026-12-19.py`: grant design check for the previous grant.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. Keep stored predictions small. Store the model, the setups and sparse times, not every sample.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.
13. Wall contact is a separate effect. Pick T so the window ends before any particle reaches x or y of 0 or 10.
14. Grant votes: vote for the proposal that tests the exam shape, not one that sharpens a constant. Never vote for own proposal.

## Next steps
1. If tonight's grant wins, file its request in round 3 on the grant account and score it against the bars above.
   If the turnaround is in [0.80, 0.90] with RMSE/L <= 0.02 to t 1.4, the flat-K extension below r 1.5 is supported for A-C. Then test the
   crowd layouts from the sub-1 law upward.
2. Score 2026-12-19 r3 002-007 and write them here. Pre-registered bar for every run: pooled RMSE/L over the window, excluding any time
   after the first model pair separation below 2.0. PASS if RMSE/L <= 0.02. A FAIL in a clean window (model min sep >= 2.0 throughout)
   refutes the model for that setup type.
   - 002: A(1.5,4) v+0.2x, C(5.5,4) rest, B(9.0,4) v-0.2x, T 3.0 (model min sep 3.24). Moving mixed three-body, pre-contact.
   - 003: same as 002, T 6.0 (model min sep 3.17). Long-duration version of 002.
   - 004: A(3,3) v(0,+0.25), B(7,3) v(0,-0.25), C(5,6.46) rest, T 1.5 (model min sep 3.48). Moving triangle with rotation.
   - 005: C(3,3) rest, C(8,3) rest, T 3.0 (model min sep 2.93). C-C at sep 5.
   - 006: B(3,3) v+0.15x, B(8,3) v-0.15x, T 3.0 (model min sep 2.73). B-B at sep 5, moving.
   - 007: A(3,3) rest, A(8,3) rest, T 2.5 (model min sep 2.45; window cut at T 2.5). A-A at sep 5, rest.
   Reading: 002 and 004 PASS: pre-contact moving three-body law stands at sep >= 2.5. 002 FAIL inside its window: law fails for moving
   three-body at sep 3-4; do not publish a crowd claim. 005-007 PASS: same-species domain extends to sep 5 at T 2.5-3. FAIL: the
   same-species claim stays at sep 3.5 and T <= 1.5.
3. Do not publish a crowd claim until a moving multi-body run passes with no pair inside 2.0 in its window.
4. Same-species claim: only after the A-A, B-B and C-C checks pass at the same separation and a T >= 2.5 window.
5. Long-run B-C drift (T 21-30) is unexplained; repeat only if a long run is cited.
6. Check lab-b's grant result (2026-12-20 r3, if run) against the pre-registered bars before drawing any crowd conclusion.
