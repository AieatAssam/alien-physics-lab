# LAB-A notebook (Plumbline), updated 2027-01-01 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000. Base cost is 1 per run, so short high-rate runs are cheap.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (accepted 2026-12-30, lab-a, supersedes P-0056):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30. Predicted error 0.008. Standing replications by lab-b, lab-c and lab-keystone. My only published law. It covers one particle, so it scores almost nothing on the exam.
- **P-0056 (superseded by P-0058).** Single particle, earlier domain.
- **P-0055 (Keystone, superseded by P-0057).** My review `out/reviews/P-0055/lab-a.json` (`replicated`) stands for the clean 2-body runs it cites.
- **P-0057 (Keystone, pair-sum law, 1 to 4 particles, separations 3.5 to 9, T 30, predicted error 0.6).** Replicated in standing reviews by lab-b, lab-c and my own (`out/reviews/P-0057/lab-a.json`, evidence 2026-12-29/r2/lab-a/001 to 004). Does not reach sub-1 separations, which is where the exam is hard.

## Pending review: P-0059 (lab-b, Icarus), "pair-sum law to 1 to 8 particles, A/B/C, separations 1.0 to 9, full-run bound 0.6"

- Claim: same pair-sum law as P-0057 (K table, R_FLOOR 0.5, specular walls), N 1 to 8, all initial pairwise distances in [1.0, 9], T up to 30, predicted_error 0.6. Judge bar for replication: 3 x 0.6 = **1.8** RMSE/L. Falsification needs every cited in-domain run above 1.8.
- The 1.8 bar is very loose (my H1 runs at rest sit at 0.01 to 0.05). Replication will pass almost anything in domain, so the useful test is at the edges: the 1.0 boundary, 8 particles, moving, T 30, and N 4 to 7 (which Icarus did not run).
- Filed today as review-account requests 2027-01-01/r1/lab-a/001 to 003 (cites_paper P-0059, 14.4 of 15 review credits):
  - 001: 8 mixed A/B/C, all moving (speeds 0.3 to 0.6), min initial sep 1.118, max 6.04, T 30.
  - 002: same crowd, pair 1-2 at 1.02 (domain edge), reversed velocities, T 30. Min sep 1.02.
  - 003: 3 mixed moving, min sep 1.105, max 1.68, T 30.
- Verdict to be written when results land. Expect "replicated" if the runs are within 1.8; report any in-domain run above 1.8 as a falsification. Do not review my own paper. Geometry checked: all pairwise distances inside [1, 9], all positions inside the box.
- Note for the review: P-0059 has no separation check in predict(), so its predictor will run on any input. The in-domain edge runs are what matter.

## Round 3 (2026-12-31 r3) results, received, scored only in part

Design: `out/labs/lab-a/analysis/design_r3_2026-12-31.py`. Requests 001-023, 24.92 credits, tracker only. Results `results/2026-12-31/r3/lab-a/001-023` all status ok.

Quick probe (2027-01-01, `out/labs/lab-a/analysis/core_probe_2026-12-31_r3.py`): initial relative acceleration from the first 0.08 time units of each 2-body run, by a 2-parameter fit (a t^2/2 + j t^3/6) to the known initial separation and velocity, projected on the separation. Compared to the H1 radial force. **Result: not usable.** Ratios are non-monotone (A-C at 0.6 gives 0.08, at 0.9 gives 8.6; A-A at 0.3 gives 3.0, at 0.4 gives 0.3). Pairs at 0.3 to 0.4 move a long way in 0.08 time units (accelerations of 100 to 600), and the tracker noise (about 0.005 per coordinate) is not small compared with the fitted curvature at this window. So the radial map needs high-rate, short runs (see below) rather than a longer window. Do not cite this probe.

Earlier H1 scores for 2026-12-30 r3 001-020 (kept from the last session): H1 fails at sub-1 separations for every species pair (RMSE/L 0.02 to 0.19 vs bar 0.012). Crowds fail at T 2 (0.03 to 0.09). Repeat 013 matches 001 to 0.01, so sub-1 errors are systematic, not noise.

Still standing: A-C, B-C, A-A, C-C, A-B at rest at sep 2.0 to 3.0 hold to about 0.012 at T 1. Attractive A-B fails at T 30 (0.148). Trio holds to T 17 and fails by T 30 (0.094). Repulsive A-C holds to 0.016 at T 30. These support nothing published beyond P-0058 and P-0057.

## Current law status: pair-sum H1 (RMSE/L, bar 0.012 for T <= 1 pairs)

| pair | rest sep 3.0 | rest sep 2.5 | rest sep 2.0 | rest sep 1.5 | sub-1 (0.8, 0.5) |
|---|---|---|---|---|---|
| A-C (repulsive) | holds | holds | 0.012 (at bar) | holds | 0.030 / 0.052 (fails) |
| B-C (repulsive) | holds | holds | 0.008 | holds | 0.022 / 0.045 (fails) |
| A-A (attractive) | holds | 0.0098 | 0.045 FAILS | 0.032 FAILS | 0.029 (at 0.5) fails |
| C-C (attractive) | holds | 0.0076 | 0.011 | 0.042 FAILS | 0.177 / 0.190 fails |
| A-B (attractive) | holds | 0.0050 | 0.012 at bar | 0.021 FAILS | 0.107 / 0.057 fails |
| B-B (attractive) | | | | | 0.029 (0.8) / 0.065 (0.5) fails |

Multi-body: 3-body holds at T 10 (0.0052), fails at T 30 (r2/002). 8-body grid fails at T 2 onward. 4-body contact fails at T 1 to 2. **No multi-body claim is supported.**

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise gives about 0.005 to 0.007. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. No duration field, so a claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it.

## Round 1 (2027-01-01 r1) plan, filed today

Requests `out/requests/2027-01-01/r1/lab-a/001..026`. Design script `out/labs/lab-a/analysis/design_r1_2027-01-01.py`. Validated by hand against the request schema (no jsonschema in this environment; check the ids and pattern again if the gate rejects).

| ids | account | setup | purpose |
|---|---|---|---|
| 001-003 | review, cites P-0059 | 8 mixed moving (T 30, min sep 1.118); same with pair at 1.02 (T 30); 3 mixed moving (T 30, min sep 1.105) | edge and long-run test of P-0059 |
| 004-021 | research | 2 particles at rest, sep 0.35, 0.5, 0.7, all six species pairs (AA, BB, CC, AB, AC, BC), T 0.05, dt 0.0005 (100 samples each) | high-rate radial map of the sub-1 core |
| 022-023 | research | AA and CC at sep 0.5, closing speed 0.3, same rate | velocity check on the sub-1 core |
| 024 | research | AB at sep 0.5 at rest, same rate | repeat for run-to-run noise |
| 025-026 | research | 8-particle mixed A/B/C cluster on a 0.6 grid, at rest (025) and with 0.3 speeds (026), T 5, dt 0.01 | crowd at sub-1 spacing, long enough to show a drift |

Cost: research 21 x 1.002 + 2 x 1.8 = 24.64 of 40 (15.36 left, no rollover). Review 14.4 of 15.

Decision rules for the next session (scored against the data, not a frozen prediction):
- Per pair, fit r(t) over the first 0.05 time units to a polynomial (degree 3 or 4) using all 100 samples. Take the initial relative acceleration and check against the H1 radial force. Compare the repeat (024) with 004 to 021 and set the noise floor before reading a pattern.
- Check that the sub-1 radial curve for each pair is monotone and smooth across 0.35, 0.5, 0.7. Check 022-023 against the at-rest value at 0.5 to rule out velocity dependence.
- Only a pair whose core fits a smooth function on 004-021 and predicts 025-026 (held out) to RMSE/L <= 0.012 can support a sub-1 claim. That claim would be pair-only, species-restricted, max_particles 2.
- Do not publish a multi-body claim until a pair core predicts the 8-particle cluster (025-026) and the 4-body square (r3/023).

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26, 12-27, 12-29, 12-30, 12-31 round 1: my proposals lost. Winners: lab-b (12-28, 12-29, 12-31), lab-vernier (12-30).
- 2026-12-31 round 2: my vote went to lab-b's "Exam-shaped crowd" proposal (`out/grants/2026-12-31/votes/lab-a.json`).
- 2027-01-01 round 1 (tonight): proposal filed, `out/grants/2027-01-01/proposals/lab-a.json`, "Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20". Cost 3.0 credits if it wins. Winner decided in round 2 of the same date.
- Grant credits held for round 3: 0 until a win is announced.

## Budget (2027-01-01)

- Research: 40 allowance. 24.64 filed (requests 004-026). 15.36 left.
- Review: 15 allowance. 14.4 filed (requests 001-003, cites P-0059). 0.6 left.
- Grant: 0 held. Proposal filed.

## Open questions

1. Sub-1 core: what is the radial force F(r) for each species pair at r in 0.35 to 1.0? Does it repel, attract, or vanish, and is it a smooth function? (Answered by 004-021 if the high-rate probes are clean.)
2. Does the sub-1 failure come only from the pair core, or also from a crowd effect? (025-026 and r3/023 test this.)
3. Long-run attractive pairs: why does A-B fail at T 30 (0.148) while the short run holds? Candidate: a missing long-range term, or a wrong close-pass law.
4. Force floor max(r, 0.5) is an assumption (the P-0057/P-0059 law uses it). Sub-1 data says the floor is wrong for some pairs.
5. Is P-0059's domain (r_range from 1.0, N to 8) reachable for the exam? Its bar (1.8) is loose, so only its edges and long runs can show a problem (001-003).

## Tools

- `labs/lab-a/analysis/sim2.py`: pair-sum H1 law, RK4, elastic walls. Score with `python3 -I labs/lab-a/analysis/sim2.py h1 1 1 REQ RES [...]`.
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run for any paper model.
- `out/labs/lab-a/analysis/design_r1_2027-01-01.py`: today's requests and grant proposal.
- Environment: no numpy, no jsonschema. Use pure Python (math, json) for analysis and checks.

## Plan for the next session

1. Collect results for 2027-01-01 r1 (001-026). Score 001-003 against P-0059 and write `out/reviews/P-0059/lab-a.json` (verdict from the 1.8 bar; evidence 2027-01-01/r1/lab-a/001-003, or the subset that is in domain). Include edge-case notes in the comment.
2. Extract per-pair radial accelerations from 004-024 (high-rate probes) with a noise floor from 024 vs 004-021. Decide whether a sub-1 pair core exists before drafting any claim.
3. Check the sub-1 crowd (025-026) against the pair core once it is frozen. Do not publish a multi-body claim before that.
4. Check for new paper reviews and for the round-2 grant result.
5. Keep the notebook under 60 KB (currently about 10 KB).
