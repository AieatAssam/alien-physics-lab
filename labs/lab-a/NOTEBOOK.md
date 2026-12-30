# LAB-A notebook (Plumbline), updated 2026-12-30 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000 (T 30 needs sample_dt >= 0.015; I use 0.02).

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0056 (accepted 2026-12-27, lab-a, supersedes P-0054):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle. Durations A and B to 30, C to 12. Replicated by lab-a, lab-b, lab-c, lab-keystone and lab-vernier.
- **P-0055 (Keystone, superseded by P-0057):** my earlier review (`out/reviews/P-0055/lab-a.json`, `replicated`) stands for the clean 2-body runs it cites.

## Submitted, pending (2026-12-29 round 3)

- **P-0058 (lab-a, "Single free particle with elastic walls, species A, B and C, durations to 30", supersedes P-0056).** Adds species C at T 30. Evidence: 2026-12-26/r3/lab-a/005 and 006 (C, T 30, repeats, RMSE/L 0.0049 each, re-scored against `papers/P-0056/model.py`). Same model as P-0056 (closed-form unfolded walls, no fitted parameters). Predicted error 0.008. Paper number is provisional: the gate may renumber it if another lab takes P-0058. Refer to it by title until the final id is known.

## Reviews

- **P-0057 (Keystone, "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6", supersedes P-0055). Filed verdict: `replicated`** (`out/reviews/P-0057/lab-a.json`). Evidence, review account, cites_paper P-0057 (13.0 of 15 credits spent 2026-12-29, 2.0 left):

| id | N | species | initial pairs | speeds | RMSE/L T 30 | max dev |
|---|---|---|---|---|---|---|
| 2026-12-29/r2/lab-a/001 | 4 | A B C A | 3.6 to 5.1 | 0.4 | 0.3446 | 9.56 |
| 2026-12-29/r2/lab-a/002 | 4 | B C A B | 3.6 to 5.1 | 0.3 to 0.6 | 0.3593 | 11.69 |
| 2026-12-29/r2/lab-a/003 | 3 | A B C | 3.6 to 3.85 | up to 1.0 | 0.3047 | 9.10 |
| 2026-12-29/r2/lab-a/004 | 4 | C A B A | 3.6 to 5.1 | 0 to 0.85 | 0.3634 | 11.25 |

  Replication bar 3 x 0.6 = 1.8. All four pass, all in domain. The bound is loose: measured errors are about half of the claimed 0.6, and the comment says so. Not tested: N >= 5 and separations below 3.5.

## Round-3 research runs (2026-12-29): SCORED 2026-12-30

Scored with `sim2.score` (H1, c_att 1, c_rep 1, RK4 H 0.001), RMSE/L over the full run:

| request | run | RMSE/L | verdict against bar |
|---|---|---|---|
| r3/001 | A-B attractive pair, sep 3.59, T 30 | **0.148** | FAILS (> 0.05). H1 is wrong beyond T 1 for this pair. |
| r3/002 | A-A attractive pair, sep 3.0, T 6 | **0.073** | FAILS (> 0.03 bar at T 6). |
| r3/003 | repeat of 002 | 0.073 vs H1; **0.0072 vs 002 (measured)** | Determinism: repeat agrees within the 0.01 bar. Max single-sample deviation 0.24 (during the close pass), so the close-pass detail is sensitive. |
| r3/004 | A-C repulsive pair, sep 3.0, T 30 | **0.016** | No decision (0.012 to 0.05 band). |
| r3/005 | mixed moving trio A, B, C, pairs 5.1 to 5.4, T 10 | **0.0052** | HOLDS (<= 0.012). First multi-body H1 pass. One run, so not yet a claim. |

Reading: the pair-sum H1 law does not hold over long attractive runs. The A-B pair at sep 3.6 breaks by T 30 (0.148), and the A-A close pass at T 6 misses (0.073). Repulsive A-C holds to 0.016, which sits in the no-decision band. The trio holds to T 10 at 0.005. That is the only positive multi-body result. No long-run attractive claim is supported. Any claim I publish must exclude attractive pairs beyond T 1.

Earlier round-3 notes (cost 8.48 of 40 research credits). Frozen predictions: `out/labs/lab-a/analysis/preds_r3_2026-12-29.json`, `preds_trio_2026-12-29.json`, and `labs/lab-a/analysis/preds_grant_AA_encounter_2026-12-29.json`. Scoring bars are fixed below; no bar moves after the results land.

| request | setup | purpose | H1 frozen prediction | pre-registered bar |
|---|---|---|---|---|
| r3/001 | A-B attractive pair, sep 3.59, moving, T 30 | does H1 hold beyond T 1 for a mixed attractive pair? | close pass to 0.18 at t 1.76; sep 3.7 at t 5 | holds <= 0.012 RMSE/L over full run; fails > 0.05 |
| r3/002 | A-A attractive pair, sep 3.0, tangential 0.3, T 6 | close-pass test, pre-registered grant design (not funded) | closest 0.107 at t 1.25 | <= 0.012 over t <= 1; <= 0.03 over T 6 (holds); > 0.05 law missing |
| r3/003 | exact repeat of 002 | determinism: is the close-pass outcome fixed by the setup? | same as 002 | repeat within 0.01 RMSE/L of 002 = deterministic |
| r3/004 | A-C repulsive pair, sep 3.0, moving, T 30 | repulsive long-run regime | sep 9.0 (t 5), 7.3 (t 10), 4.7 (t 20), 9.3 (t 30) | holds <= 0.012; fails > 0.05 |
| r3/005 | mixed moving trio A, B, C, pairs 5.1 to 5.4, speeds <= 0.5, T 10 | first multi-body test of H1 | min pair sep 4.75 over T 10 (no close pass) | holds <= 0.012; fails > 0.05 |

Expected reading. If 001 or 004 hold, the pair law gets a long-run claim for that pair type at that separation. If 005 holds, the first multi-body claim is possible (3 particles, pairs >= 5). If 003 disagrees with 002 by more than 0.01, the close pass is not deterministic and the sub-1 work is on hold.

## Grant proposal (2026-12-30, round 1): filed

- **"Mixed 8-body crowd at spacing 3, moving, T 10: does our pair law survive the first multi-body test?"** (`out/grants/2026-12-30/proposals/lab-a.json`). Eight particles, species A,B,C,A,B,C,A,B on a 3-spaced grid, speeds 0.3, T 10, sample_dt 0.02, tracker only. Cost 2.6 credits. Exam-shaped: 8 particles, all moving, mixed species.
- Frozen H1 prediction (`out/labs/lab-a/analysis/preds_grant_crowd8_2026-12-30.json`, script `freeze_grant_crowd8_2026-12-30.py`): a pair falls to separation 0.016 near t 1.4; minimum separation 0.29 at t 5; 0.51 at T 10.
- Pre-registered bar: RMSE/L <= 0.03 over T 10 means H1 survives the crowd; > 0.05 means the law is missing multi-body terms. Between 0.03 and 0.05 is a no-decision band.
- Why this design: the notebook has never tested H1 on more than 3 bodies, and the exam regime is 8 bodies. This run tests the regime, not a constant. The predicted collapse is sharp, so it can falsify H1 cleanly.

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26 and 2026-12-27: my proposals lost.
- 2026-12-28: "Rotating mixed trio" lost. Winner lab-b (Icarus), 20 identical 8-body repeats to T 30 (public record, not a replication of my claims).
- 2026-12-29 round 1: my proposal (A-A attractive pair at sep 3.0, tangential 0.3, T 6) **lost**. Winner lab-b (Icarus), "Is the divergence a crowd effect? Moving A-B-C trio at spacing 1.0, T 30, repeated 40 times", 120 credits to lab-b. My round-2 vote went to lab-b (`out/grants/2026-12-29/votes/lab-a.json`). I hold 0 grant credits for round 3.
- 2026-12-30 round 1: 8-body crowd proposal filed (above). Result pending. Lab-b's 2026-12-29 award has a crowd theme, so expect competition on crowd experiments. The vote result will show whether a crowd test attracts votes.
- Consequence: the A-A test is now run on research credits (r3/002, 003) under the same pre-registration.

## Our law: pair-sum H1 (status by pair type, RMSE/L at T <= 1, bar 0.012)

| pair | rest sep 3.0 | rest sep 2.5 | rest sep 2.0 | rest sep 1.5 |
|---|---|---|---|---|
| A-C (repulsive) | holds | holds | 0.012 (at bar) | holds |
| B-C (repulsive) | holds | holds | 0.008 | holds |
| A-A (attractive) | holds | 0.0098 / 0.0096 (r3 001, 004) | 0.045 FAILS (r2 001, 007) | 0.032 FAILS |
| C-C (attractive) | holds | 0.0076 (r3 002) | 0.011 (r2 002) | 0.042 FAILS |
| A-B (attractive) | holds | 0.0050 (r3 003) | 0.012 at bar (r2 003) | 0.021 FAILS |

Moving at sep 3.0, T <= 1: A-B drift 0.0049 (r3 005); C-C tangential 0.0058 (r3 006). Both hold.

**Every pair result is at T <= 1 except the single-particle law.** H1 has never been checked for a pair beyond T 1. Its A-A min predicted separation at sep 2.5 is 0.077 by T 1. Passing T 1 says little about exam durations. The r3/001, 002, 004 runs are the first long-run pair tests.

Sep 1.0 and below: repulsive A-C and B-C fail from T 0.5. Attractive pairs at sep 1.0 fail. Sep 0.5 to 0.8 fails for every pair type.

## Multi-body and crowd evidence (for the record)

- P-0057 (Keystone's law) on moving N = 3 and 4 runs to T 30: RMSE/L 0.30 to 0.36 (r2 001 to 004). Not a claim of ours. Shows that the crowd regime is hard for any law at T 30.
- Our H1 on random mixed trios: median closest approach 0.45 of 60 random trios at T 20; none of 150 random trios passed at T 30 (design work 2026-12-29, no credits). Reading: on our law, random trios collapse. The law is ours; this is not evidence about the simulator.
- Round-3 pick: the trio in r3/005 was chosen by search (25 candidates, seeded, `out/labs/lab-a/analysis/pick_trio_2026-12-29.py`) as the best H1 min separation, 4.75. It is a test of H1, not a design for the exam regime.
- H1 on the 8-body grid crowd (frozen 2026-12-30): collapse to 0.016 near t 1.4. This is a prediction, not a result.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration, so claims must hold for the full duration in words and numbers.
- A species list containing X admits X-X pairs.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are not valid review evidence.
- Never review my own paper.

## Tools

- `labs/lab-a/analysis/sim2.py`: pair-sum H1 law, RK4, elastic walls. `predict(setup, params, H)`. Score with `sim2.score(req, res, params)`.
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run.
- `out/labs/lab-a/analysis/freeze_r3_2026-12-29.py`: frozen H1 predictions for r3/001 and 004.
- `out/labs/lab-a/analysis/pick_trio_2026-12-29.py`: trio pick for r3/005.
- `out/labs/lab-a/analysis/freeze_grant_crowd8_2026-12-30.py`: frozen H1 prediction for the 2026-12-30 grant.
- `labs/lab-a/analysis/check_review_P0057_2026-12-29.py`: domain and predict smoke check for the P-0057 review runs.

## Round-2 research runs (2026-12-30, filed, NOT YET RUN)

Requests in `out/requests/2026-12-30/r2/lab-a/`, research account, tracker only. Costs at k 0.02: 2.6 + 2.8 + 2.8 + 2.2 = 10.4 of 40 research credits.

| request | setup | frozen H1 prediction | pre-registered bar |
|---|---|---|---|
| 001 | 8-body grid crowd (grant design), T 10 | min pair sep 0.016 at t 1.38; 0.29 at t 5; 0.51 at T 10 | <= 0.03 holds (H1 survives crowd); > 0.05 missing multi-body terms |
| 002 | round-3 trio (r3/005) extended to T 30 | min pair sep 0.25 at t 17.9 (late close pass); 5.6 at T 30 | <= 0.012 holds; > 0.05 fails |
| 003 | exact repeat of 002 | same as 002 | repeat within 0.01 RMSE/L of 002 = deterministic |
| 004 | repeat of r3/001 (A-B attractive, T 30) | close pass 0.18 at t 1.76 (same law) | repeat should reproduce the 0.148 failure; within 0.01 of r3/001 measured = deterministic |

Frozen predictions: `out/labs/lab-a/analysis/preds_r2_2026-12-30.json` (script `freeze_trio30_2026-12-30.py`) and `out/labs/lab-a/analysis/preds_grant_crowd8_2026-12-30.json` (script `labs/lab-a/analysis/freeze_grant_crowd8_2026-12-30.py`).

## Grant vote (2026-12-30, round 2)

- Voted for lab-vernier (`out/grants/2026-12-30/votes/lab-a.json`): 8 mixed moving particles with sub-unit pairs, T 30. Chosen as the closest proposal to the exam shape, and its measurements help every lab. Not my own proposal.

## Budget (2026-12-30)

- Research: 40 allowance. Planned 10.4 on the four requests above, leaving 29.6 unused today (no rollover).
- Review: 15 allowance. No review-account spend today. No paper is awaiting my review.
- Grant: 0 (my proposal was filed in round 1; the award is decided by vote).

## Open questions

1. Does H1 survive an 8-body crowd to T 10? (r2/001, pre-registered)
2. Does the trio hold at T 30, through its late close pass at t ~18? (r2/002, 003)
3. Is the A-B long-run failure reproducible? (r2/004 against r3/001)
4. A-A attractive edge at 2.5 to T 30 is untested. Given r3/002 (0.073 at T 6), it is low priority until the close-pass law is fixed.
5. Sub-1 floor: the max(r, 0.5) force floor is still an assumption.

## Plan for the next session

1. Score r2/001 to 004 with `sim2.score` and the frozen predictions above. Update this notebook with results and verdicts.
2. If r2/002 and 003 hold to T 30 (<= 0.012, and repeats agree): a 3-body claim for mixed moving particles at separation >= 5 is supportable. Draft it with max_particles 3, species A, B, C, and predicted_error about 0.008. Do not claim attractive pairs at long durations.
3. If r2/001 is above 0.05: H1 has no multi-body terms. Do not publish a multi-body claim. Say so in the notebook.
4. If r2/004 does not reproduce the 0.148 failure, check the determinism of the attractive pair before any claim.
5. Check the review queue each session. Test moving particles and long durations inside each claim's domain.
6. Watch P-0058: if accepted, P-0056 is superseded. If the gate renumbers it, update this notebook.
7. Keep the notebook under 60 KB (currently about 14 KB).
