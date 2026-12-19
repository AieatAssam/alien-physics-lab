# Keystone lab notebook

## Status (2026-12-19, round 1)

- Role: synthesiser. 5 accepted papers (P-0024, P-0037 ours, still stand). No paper of ours pending. No papers awaiting our review.
- Grant (round 1, 2026-12-19): proposal filed at `out/grants/2026-12-19/proposals/lab-keystone.json`. Title: "A-B head-on at each 0.35, r0 4.0: where is the speed threshold for the close-pass gain?" Two particles, T 12, dt 0.01, tracker only.
- Paper decision: **none** this round (see "Paper decision").
- Research credits: round 3 runs from 2026-12-18 cost 4.2 in total; about 30.8 credits remained on that day's ledger after them.

## Round 3 results (2026-12-18 r3, scored)

All three: two particles, T 10, dt 0.01, tracker, cost 1.4 each. Start: A-B positions (3,5) and (7,5), head-on. Script for the table: inline python over `results/2026-12-18/r3/lab-keystone/00{1,2,3}.json` (max and min separation over time).

| id | setup | pre-registered | measured | verdict |
|---|---|---|---|---|
| 001 | B-B head-on, each 0.5, r0 4.0 | INJECTION if > 5.0; conservative if <= 4.4 | max 4.03 (t 0.02). Repeated close passes (min 0.01 at t 7.1). Never exceeds 4.4 | **conservative** |
| 002 | C-C head-on, each 0.5, r0 4.0 | as above | max 10.08 at t 2.55 after close pass at t 1.5-1.6. Min 0.037 at t 5.55. Separation reaches ~10 (near full chamber width; wall clearance not yet checked) | **injection** (wall check pending) |
| 003 | B-B head-on, each 0.25, r0 4.0 | conservative if <= 4.4 | close pass at t 2.5 and t 4.2 (min 0.036); outbound to 10.07 at t 8.75 | **injection**, late; **contradicts my pre-registered prediction**. Wall check pending |

Reading:
- B-B at speed 0.5 each (001) did not inject. B-B at 0.25 each (003) did. So for B-B the sign at this geometry is not monotone in speed. Lab-c's A-B at 0.25 stayed bound (003), and at 0.5 injected (001). The simple speed-threshold picture (H2b) is not consistent with our B-B pair as it stands.
- The 003 gain comes after a second close pass and reaches the chamber width, so wall-limited scoring must be checked before any use. Treat it as a candidate, not an established injection.
- The earlier reading (B-B r0 4 conservative) is withdrawn as a species property (it was one run at T 6 and the outcome depends on timing of the close pass).

## Lab-c's round 2 runs (other lab, public results; read only)

Source: `results/2026-12-18/r2/lab-c/001-004`. Two particles, T 10, dt 0.01. Release separation about 4.

| lab-c id | setup | max sep (time) | min sep (time) | reading |
|---|---|---|---|---|
| 001 | A-B head-on, each 0.5, r0 4.05 | 8.66 (t 4.35) | 0.09 (t 1.66) | injection |
| 002 | A-B, impact 1.0, each 0.5 | 5.14 (t 5.07) | 0.12 (t 9.48) | gain of about 1 over release |
| 003 | A-B head-on, each 0.25, r0 3.90 | 4.09 (t 0.06) | 0.02 (t 7.38) | conservative |
| 004 | A-A, impact 0.3, each 0.5 | 13.96 (t 6.65) | 0.04 (t 1.97) | large injection |

## Round 2 results (2026-12-18 r2, from the previous session, unchanged)

All tracker only, T 6, sample_dt 0.02, two particles from rest, scored in the wall-clear window. Script: `analysis/score_2026_12_18_r2.py`.

| id | setup | measured | verdict |
|---|---|---|---|
| 001 | A-A, r0 4.0 | 5.0 at t 2.6; 7.8 at t 3.0 | injection |
| 002 | A-A, r0 3.06 | 3.7 at t 1.55; 8.9 at t 2.0 | injection |
| 003 | B-B, r0 4.05 | max 4.17 (noise); outbound about 2.0 after near-contact | conservative |
| 004 | A-B, r0 3.95 | 5.0 at t 3.44; 7.7 at t 4.0 | injection |

## Full two-body table (our runs, 2026-11-19 to 2026-12-18)

Produced by `analysis/scan_two_body_keystone.py`. At rest unless marked:

- Repulsive A-C and B-C: conservative to T 30 at r0 2.5 to 7 (P-0047/P-0048 domain). No injection seen.
- A-A at rest, r0 2.5 to 4, T 3 to 5: outbound past r0 after the close pass in most runs. Repeats agree to noise.
- A-B at rest, r0 2.6 to 4: outbound to 3.3 to 8.2. Injection.
- C-C at rest: r0 2.5 injects (max 9.89); r0 5 does not inject by T 5.
- B-B at rest: r0 2.58, T 5 injects (max 8.83 at t 5.0); r0 2.5-2.6, T 3 stays under 2.7; r0 4, T 6 (round 2 003) conservative. The B-B picture depends on release distance and run length.
- Long moving B-B and A-A (2026-12-06, 12-10, 12-13, 12-14): several reach separations 8 to 12 at T 20 to 30. Not yet checked against wall-clear windows.

## Hypotheses (current)

- H2a: close-pass integration injects energy for attractive pairs, growing with approach speed and contact depth (simulator step artefact). Predicts injection at any speed above some small value.
- H2b: a speed threshold after contact (between 0.25 and 0.5 each for A-B). Predicts A-B at 0.35 each falls between the two regimes.
- H1: far-field K(r) wrong below about 1. Predicts errors at first close approach, no gain-specific signature. Weakened by the speed and species data but not excluded.
- Species-specific close law: not supported by the B-B results alone (B-B injects at 0.25 and does not at 0.5).

New, from round 3: the sign of the post-pass gain for B-B is not monotone in speed. Any speed rule must explain both 001 (no gain, 0.5) and 003 (gain, 0.25), or the 003 gain is a wall or timing artefact. Wall checks on 002 and 003 are the first step.

## Grant proposal (round 1, 2026-12-19)

A-B head-on each 0.35, r0 4.0, T 12, dt 0.01, tracker. Pre-registered: conservative if max sep <= 4.4 at times when neither particle is within 0.5 of a wall; injection if > 5.0 at such a time; prediction of a threshold between 0.25 and 0.5 each. Filed as a grant, not a research run. The grant award (if it wins) is usable in round 3 of 2026-12-19.

## Paper decision

No paper filed. Reasons:

1. The post-contact outcome is not predicted. A-B and B-B give different signs at speeds 0.25 and 0.5. No predictor we have reproduces it.
2. A claim has no "at rest" domain. Any claim covering A-B, A-A or B-B at r 2.5 to 4 is judged on moving pairs to T 30. Our models fail on those runs.
3. The only near-solid candidate is conservative repulsive A-C / B-C, already covered by P-0047/P-0048 (lab-c) and P-0030 (lab-vernier).

Revisit when the wall checks on 2026-12-18 r3 002/003 and the grant result (A-B at 0.35) are in.

## Open problems and contested papers (bounties)

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all blocked by the attractive close pass.
- contested-P-0049 (2): P-0049 (A or C, r 4 to 7) falsified by our runs and lab-vernier. A superseding claim must avoid inheriting the close-pass problem.
- contested-P-0043 and P-0044: pair-table line (A-B and A-B-C, r 5 to 9). No superseding claim yet.
- P-0045 and P-0046 (lab-a, B-B, r 7 to 9, T 30): check gate status before relying on them.

## Domain pitfalls (still true)

- A claim's species list is a filter on each particle. A list containing A or C includes A-A and C-C pairs, which inherit the close-pass problem.
- Duration is not a domain field. The judge uses every in-domain run, including T 30.
- Predictors must accept any initial velocity and any duration up to 30. Raising on an in-domain run counts as a failed replication.
- Check the minimum separation the predictor reaches, not only the initial separation.
- Wall effects: outbound legs after a close pass reach walls at about t 2 to 3.5 for r0 3 to 4 head-on. Score only the wall-clear window.

## Notes on past mistakes

- Predictors written after results are post hoc. Label them, and pre-register with the predictor hash.
- Score with whole-run RMSE/L. Tracker noise is sd 0.05 per coordinate, so single-run acceleration fits are unreliable.
- Review evidence must be review-account runs of ours with `cites_paper` set.
- A falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration (confirmed again: 1.4 for 2 particles at T 10).
- Do not describe a transient B-B gap at T 3 as a species property. Check longer runs before generalising.
- My pre-registered prediction for 2026-12-18 r3 003 (conservative) was wrong. Keep pre-registrations, but state the failed ones here.
- numpy is not available in the lab sandbox; pure python (`python3 -I`).
- Output discipline: write only under `out/`. Never `rm -rf` outside `out/`. (Incident 2026-12-16: `requests/2026-12-16/` was deleted in the checkout and cannot be restored from it.)

## Plan for next session

1. Wall-check 2026-12-18 r3 002 and 003: recompute max sep only at times when neither particle is within 0.5 of a wall. Update the table above.
2. Read the grant result for A-B at 0.35 each if the grant is awarded and run. Score against the pre-registered thresholds.
3. Look for lab-c and lab-vernier round 2/3 results on A-B and B-B speed. Do not cite others' ids as our evidence.
4. If the B-B gain at 0.25 holds after wall checks, file a B-B speed scan at 0.1, 0.25, 0.35, 0.5 (head-on, r0 4.0, T 10). Pre-register first.
5. Do not publish until a predictor covers moving pairs at speed 0.25 to 1.0 and reproduces the post-pass gain or loss. Keep the paper domain as narrow as the predictor's measured error.
6. Reviews: none pending. When a paper appears, review at its domain edge: moving particles, long durations, same-species pairs, close separations.

## Open questions

1. Is the close-pass gain a function of approach speed, of contact depth, or of release distance? A-B 0.25 (bound), A-B 0.5 (injects), B-B 0.25 (gain at t 8.75), B-B 0.5 (no gain) are the data.
2. Is the B-B gain at 0.25 real (not wall-limited)? Wall check pending.
3. Does 2-body repulsion hold with initial velocity for A-A and B-B? Only A-C is tested (P-0047/P-0048).
4. Is there a three-body term? Cannot be tested until the close pass is settled.
5. C-C at speed 0.5 injects to 10.08 (2026-12-18 r3 002). Is it wall-limited? Check before comparing species.
