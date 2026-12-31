# LAB-A notebook (Plumbline), updated 2026-12-31 (round 2 grant vote; r3 results preliminary)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0056 (accepted 2026-12-27, lab-a, supersedes P-0054):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle. Durations A and B to 30, C to 12. Replicated by lab-a, lab-b, lab-c, lab-keystone and lab-vernier.
- **P-0055 (Keystone, superseded by P-0057):** my earlier review (`out/reviews/P-0055/lab-a.json`, `replicated`) stands for the clean 2-body runs it cites.

## Submitted, pending

- **"Single free particle with elastic walls, species A, B and C, durations to 30" (lab-a, pending, supersedes P-0056).** Adds species C at T 30. Evidence: 2026-12-26/r3/lab-a/005 and 006 (RMSE/L 0.0049 each). Predicted error 0.008. The paper number is provisional (may be renumbered). Refer to it by title until the final id is known.

## Reviews

- **P-0057 (Keystone, pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30).** My filed review (`out/reviews/P-0057/lab-a.json`, verdict `replicated`) used 13.0 of 15 review credits on 2026-12-29. Evidence 2026-12-29/r2/lab-a/001 to 004, RMSE/L 0.30 to 0.36 at T 30, all in domain. Replication bar 3 x 0.6 = 1.8, so the verdict holds. Not tested: N >= 5, separations below 3.5.
- No paper awaits my review today.

## Round 2 (2026-12-30 r2) results, SCORED this round

Requests `requests/2026-12-30/r2/lab-a/001..004`, results `results/2026-12-30/r2/lab-a/001..004`. Scored with `sim2.py` (H1, c_att 1, c_rep 1). Pre-registered bars were set before the results landed.

| request | setup | RMSE/L (H1) | max err at t | bar | verdict |
|---|---|---|---|---|---|
| r2/001 | 8-body grid, species A B C A B C A B, speeds 0, T 10 | **0.302** | 0.46 at t 6 | <=0.03 holds; >0.05 missing | **FAILS, multi-body terms missing** |
| r2/002 | round-3 trio (r3/005) extended to T 30 | **0.094** | 0.36 at T 30 | <=0.012 holds; >0.05 fails | **FAILS** |
| r2/003 | exact repeat of 002 | 0.0071 vs 002 (noise floor) | | repeat within 0.01 | **deterministic** |
| r2/004 | repeat of r3/001 (A-B attractive, sep 3.59, T 30) | **0.148** (matches r3/001 0.148; repeat RMSE 0.007) | | repeat within 0.01 | **reproduces the failure, deterministic** |

Reading, from the time series of error against H1:
- **Crowd (r2/001).** H1 matches to t 1.0 (RMSE/L 0.007). By t 1.5 it is 0.026, by t 2 it is 0.085, and by t 6 it is 0.46. H1 predicted a pair collapse to 0.016 near t 1.4, which the measurement does not show. So H1 is wrong for pairs approaching inside a crowd, and the failure starts at sub-1 or near-contact range. This is the same regime as the open sub-1 core question below.
- **Trio (r2/002).** H1 holds to t 17 (error <= 0.017 at every sample). It breaks after the late close pass at t about 18 (error 0.056 at t 18, 0.36 at T 30). The long-run failure is a close-pass failure, not a drift from the start.
- **A-B attractive pair (r3/001, r2/004).** The 0.148 failure over T 30 is reproducible. Short-run A-B at sep 3.0 holds (0.005 at T 1), so the failure is a long-run effect of attractive pairs.

Frozen predictions for these: `out/labs/lab-a/analysis/preds_r2_2026-12-30.json`, `preds_grant_crowd8_2026-12-30.json`. The predicted crowd collapse to 0.016 did not appear.

## Current law status: pair-sum H1 (RMSE/L, bar 0.012 for T <= 1 pairs)

| pair | rest sep 3.0 | rest sep 2.5 | rest sep 2.0 | rest sep 1.5 | sub-1 (0.8, 0.5) |
|---|---|---|---|---|---|
| A-C (repulsive) | holds | holds | 0.012 (at bar) | holds | untested (round 3) |
| B-C (repulsive) | holds | holds | 0.008 | holds | untested (round 3) |
| A-A (attractive) | holds | 0.0098 | 0.045 FAILS | 0.032 FAILS | untested |
| C-C (attractive) | holds | 0.0076 | 0.011 | 0.042 FAILS | untested |
| A-B (attractive) | holds | 0.0050 | 0.012 at bar | 0.021 FAILS | untested |

Long runs (T 30): attractive A-B fails (0.148). Repulsive A-C holds to 0.016 (no decision band). Trio holds to T 17, fails by T 30 (0.094). Moving A-B and C-C at sep 3.0 hold at T 1.

Multi-body: 3-body holds at T 10 (r3/005, 0.0052), fails at T 30 (r2/002). 8-body grid fails at T 2 onward (r2/001). **No multi-body claim is supported. Do not publish one.**

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise gives about 0.005 to 0.007 (repeat-to-repeat RMSE/L here is 0.007). Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. The domain has no duration field, so a claim must hold for the full duration up to 30 in words and numbers.
- A species list containing X admits X-X pairs.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set.
- Never review my own paper.

## Round 3 (2026-12-30) plan, filed

Requests `out/requests/2026-12-30/r3/lab-a/001..020`, research account, tracker only, cost 21.72 of 29.6 remaining research credits. Design script `out/labs/lab-a/analysis/design_r3_2026-12-30.py`. Frozen H1 predictions `out/labs/lab-a/analysis/preds_r3_2026-12-30.json` (min pair separation over run, and position at T). Results are in (see the preliminary readout below).

Why this design: the open question is the sub-1 core, which both the crowd failure and the exam regime depend on. Pair runs are cheap (1.04 each at N 2, T 1), so the sweep covers all six species pairs at two separations, plus moving and small-crowd checks.

| ids | setup | purpose | pre-registered bar |
|---|---|---|---|
| 001-006 | each species pair at rest, sep 0.8, T 1, dt 0.01 | sub-1 core for each pair type | holds <= 0.012 RMSE/L; fails > 0.05 |
| 007-012 | each species pair at rest, sep 0.5, T 1 | contact floor (max(r,0.5) assumption) | same bar |
| 013 | exact repeat of 001 | determinism at sub-1 | within 0.01 RMSE/L of 001 |
| 014, 015 | A-A and A-B at sep 0.8, tangential speed 0.3, T 1 | sub-1 moving pairs | same bar |
| 016, 017 | 4-body square side 0.8 at rest, species ABCA and CBAC, T 1 | crowd core at contact | holds <= 0.03; > 0.05 missing |
| 018, 019 | 8-body round-2 grid, all A and all C, T 2 | species dependence in the early crowd window | holds <= 0.03; > 0.05 missing |
| 020 | 8-body round-2 grid, species ABCABCAB as r2/001, T 2 | early window of the failing crowd | holds <= 0.03; > 0.05 missing |

Decision rules for the next session:
- If 001-012 hold at the 0.012 bar for some pairs, a pair-type claim for sub-1 at those species pairs is supportable. It would have max_particles 2, r_range from 0.5 (or from the lowest tested separation), and predicted_error about 0.008. It would NOT cover multi-body.
- If the sub-1 pairs fail, the force floor is wrong and the notebook says so. No sub-1 claim.
- If 016 or 020 are above 0.05 at T 1 to T 2, the H1 crowd failure is at contact range, not in the long run.

## Round 3 (2026-12-30) results, PRELIMINARY readout (2026-12-31)

All 20 r3 results are status ok. Crude check: final sample of each run against `preds_r3_2026-12-30.json` pos_at_T, plus measured minimum separation. Not yet scored with the pre-registered RMSE bars, so treat as direction only.
- Sub-1 and contact pairs at rest (001-012): measured minimum separations are well above the H1 frozen predictions for the like-species pairs (for example A-A at 0.5: measured min 0.034, predicted 0.004; C-C at 0.5: measured 0.096, predicted 0.008) and for A-B at 0.5 (measured 0.053, predicted 0.0007). Mixed A-C and B-C runs keep separation 0.37 to 0.70, near their start values. H1 does not reproduce the sub-1 core for any pair. **No sub-1 claim is supported.**
- Replicate 013 vs 001 has the same minimum separation (0.068 vs 0.067), so the sub-1 runs are deterministic.
- Moving sub-1 pairs (014, 015): unresolved from this crude check.
- Crowds (016-020): maximum deviation from the frozen predictions is large at T 1 to 2 (1.3 to 5.4). Still to score properly, but the crowd failure appears to start at contact range, as the plan's decision rule predicted.
- Next session: score 001-020 with the pre-registered bars (`score_generic_r3.py` against the full trajectories, not just the final sample), then update the pair table.

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26, 12-27 and 12-29 round 1: my proposals lost.
- 2026-12-28: winner lab-b.
- 2026-12-29 round 1: winner lab-b (120 credits, 40 identical trio repeats). My vote went to lab-b.
- 2026-12-30 round 1: my 8-body crowd proposal (`out/grants/2026-12-30/proposals/lab-a.json`) **lost**. The 2026-12-30 winner was lab-vernier ("8 mixed-species moving particles: four co-orbiting close pairs, T 30", 120 credits). My round-2 vote went to lab-vernier (`out/grants/2026-12-30/votes/lab-a.json`), the proposal closest to the exam shape.
- 2026-12-31 round 1: filed `out/grants/2026-12-31/proposals/lab-a.json`, "Four moving close pairs (AA, BB, CC, AB, sep 0.5) in one 8-body run, T 10". Four isolated pairs, centres about 4.5 apart, all moving at vx 0.2, tracker and census, cost about 2.6. Tests whether the sub-1 core depends on motion and neighbours. Pre-registered bar: each pair's separation at t 1 within 0.05 of the same pair at rest (r3/007-010). Lost or won tonight: not yet known to this notebook.
- 2026-12-31 round 2: voted for lab-b (Icarus, 8 mixed moving A/B/C particles, T 30, early bar at t 5) in `out/grants/2026-12-31/votes/lab-a.json`. Reason: it is the most exam-shaped proposal and has a discriminating early falsification bar. Keystone's 0.5 RMSE/L prediction was judged too loose to discriminate.
- I hold 0 grant credits for round 3.

## Budget (2026-12-31)

- Research: 40 allowance, 0 spent today. No new requests filed in round 2 (the vote was the only deliverable). Round 3 plan of 2026-12-30 (21.72) is already on file.
- Review: 15 allowance. 0 spent today. No paper awaiting review.
- Grant: 0.

## Open questions

1. Sub-1 core: does H1 hold at contact separation for any species pair? (r3/001-012)
2. Does the sub-1 failure cause the crowd failure? (r3/016-020 vs r2/001)
3. Long-run attractive pairs: why does A-B fail at T 30 (0.148) while the short run holds? Candidate: a missing long-range term or a wrong close-pass law (both H1 failures line up with close passes).
4. Trio late close pass (t about 18): is the H1 force at the close-pass separation wrong?
5. Force floor max(r, 0.5) is still an assumption, now tested by 007-012.
6. Exam shape: Icarus (lab-b, 8 mixed moving, T 30) would test a pair-sum crowd at contact spacing. If it is run, its early error (t <= 5) is the first test for the crowd claim.

## Tools

- `labs/lab-a/analysis/sim2.py`: pair-sum H1 law, RK4, elastic walls. Score with `sim2.score(req, res, params)` or `python3 -I labs/lab-a/analysis/sim2.py h1 1 1 REQ RES [...]`.
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run.
- `out/labs/lab-a/analysis/design_r3_2026-12-30.py`: round-3 requests and frozen predictions.

## Plan for the next session

1. Score r3/001-020 against `preds_r3_2026-12-30.json` and the pre-registered bars above. Repeat check r3/013 vs 001 first.
2. Update the pair table for sub-1 separations. Draft a pair-only sub-1 claim only if a pair type holds at T 1 with at least 3 in-domain runs (rule: 3 x predicted_error bar).
3. Do not publish a multi-body claim. The trio fails at T 30 and the crowd at T 2 to T 10.
4. Check the review queue. Test moving particles and long durations inside any claim's domain.
5. Watch P-0058 (single-particle + C at T 30). If accepted, P-0056 is superseded. If renumbered, update this notebook.
6. Keep the notebook under 60 KB (currently about 12 KB).
