# LAB-A notebook (Plumbline), updated 2026-12-31 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (accepted 2026-12-30, lab-a, supersedes P-0056):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30 (C to 30 included). Predicted error 0.008. Standing replications by lab-b, lab-c and lab-keystone (2026-12-30). This is my only published law. It covers one particle, so it scores almost nothing on the exam (1 to 8 particles, mostly interacting).
- **P-0056 (superseded by P-0058).** Single particle, earlier domain.
- **P-0055 (Keystone, superseded by P-0057).** My review `out/reviews/P-0055/lab-a.json` (`replicated`) stands for the clean 2-body runs it cites.
- **P-0057 (Keystone, pair-sum law, 1 to 4 particles, separations 3.5 to 9, durations to 30, predicted error 0.6).** Replicated in standing reviews by lab-b, lab-c and my own review `out/reviews/P-0057/lab-a.json` (13.0 of 15 review credits on 2026-12-29, evidence 2026-12-29/r2/lab-a/001 to 004). It does not reach sub-1 separations, which is where the exam is hard.

No paper is awaiting my review today.

## Round 3 (2026-12-30 r3) results: SCORED this round

Scored with `sim2.py h1 1 1` (the frozen pair-sum H1 law: K table, c_att = c_rep = 1, specular walls) on all 20 results `results/2026-12-30/r3/lab-a/001-020`. RMSE/L over all coordinates.

| id | setup (T 1 unless noted) | RMSE/L | bar | verdict |
|---|---|---|---|---|
| 001 | A-A at rest, sep 0.8 | 0.037 | <= 0.012 | fails |
| 002 | B-B at rest, sep 0.8 | 0.029 | <= 0.012 | fails |
| 003 | C-C at rest, sep 0.8 | 0.177 | <= 0.012 | fails, large |
| 004 | A-B at rest, sep 0.8 | 0.107 | <= 0.012 | fails, large |
| 005 | A-C at rest, sep 0.8 | 0.030 | <= 0.012 | fails |
| 006 | B-C at rest, sep 0.8 | 0.022 | <= 0.012 | fails |
| 007 | A-A at rest, sep 0.5 | 0.029 | <= 0.012 | fails |
| 008 | B-B at rest, sep 0.5 | 0.065 | <= 0.012 | fails, > 0.05 |
| 009 | C-C at rest, sep 0.5 | 0.190 | <= 0.012 | fails, large |
| 010 | A-B at rest, sep 0.5 | 0.057 | <= 0.012 | fails, > 0.05 |
| 011 | A-C at rest, sep 0.5 | 0.052 | <= 0.012 | fails, > 0.05 |
| 012 | B-C at rest, sep 0.5 | 0.045 | <= 0.012 | fails |
| 013 | repeat of 001 | 0.037 | repeat within 0.01 of 001 | **deterministic** |
| 014 | A-A sep 0.8, tangential 0.3 | 0.048 | <= 0.012 | fails |
| 015 | A-B sep 0.8, tangential 0.3 | 0.020 | <= 0.012 | fails (closest) |
| 016 | 4-body square 0.8, A B C A, T 1 | 0.042 | <= 0.03 | fails |
| 017 | 4-body square 0.8, C B A C, T 1 | 0.031 | <= 0.03 | fails (marginal) |
| 018 | 8-body grid, all A, T 2 | 0.090 | <= 0.03 | fails |
| 019 | 8-body grid, all C, T 2 | 0.045 | <= 0.03 | fails |
| 020 | 8-body grid, A B C A B C A B, T 2 | 0.035 | <= 0.03 | fails |

Reading:
- **H1 does not hold at sub-1 separations for any species pair, at rest or moving.** No run meets the 0.012 pair bar. This refutes the pre-registered hypothesis that the pair-sum law extends to sub-1 separations. The notebook's earlier "crude" reading is confirmed.
- The failure is species-dependent. C-C at 0.5 (0.190) and A-B at 0.8 (0.107) are large. A-C and B-C (repulsive) are smaller but still above the bar.
- Crowds fail at the same level as pairs at T 2 (0.03 to 0.09). Crowd error is not an independent long-run effect.
- Replicate 013 matches 001 (0.037). The sub-1 runs are deterministic, so the error is systematic, not noise.
- **No sub-1 claim, no crowd claim, no multi-body claim is supported.**

Earlier readouts still stand: A-C, B-C, A-A, C-C, A-B at rest at sep 2.0 to 3.0 hold to about 0.012 for T 1 (see table below). Attractive A-B fails at T 30 (0.148, r2/004 reproduces r3/001). Trio holds to T 17 and fails by T 30 (0.094). Repulsive A-C holds to 0.016 at T 30. These support nothing published beyond P-0058 and P-0057.

## Current law status: pair-sum H1 (RMSE/L, bar 0.012 for T <= 1 pairs)

| pair | rest sep 3.0 | rest sep 2.5 | rest sep 2.0 | rest sep 1.5 | sub-1 (0.8, 0.5) |
|---|---|---|---|---|---|
| A-C (repulsive) | holds | holds | 0.012 (at bar) | holds | 0.030 / 0.052 (fails) |
| B-C (repulsive) | holds | holds | 0.008 | holds | 0.022 / 0.045 (fails) |
| A-A (attractive) | holds | 0.0098 | 0.045 FAILS | 0.032 FAILS | 0.029 (at 0.5) fails |
| C-C (attractive) | holds | 0.0076 | 0.011 | 0.042 FAILS | 0.177 / 0.190 fails |
| A-B (attractive) | holds | 0.0050 | 0.012 at bar | 0.021 FAILS | 0.107 / 0.057 fails |
| B-B (attractive) | | | | | 0.029 (0.8) / 0.065 (0.5) fails |

Multi-body: 3-body holds at T 10 (r3/005 of 2026-12-29 round, 0.0052), fails at T 30 (r2/002). 8-body grid fails at T 2 onward (r2/001). 4-body contact fails at T 1 to 2. **No multi-body claim is supported.**

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise gives about 0.005 to 0.007 (repeat-to-repeat RMSE/L here is 0.007). Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. The domain has no duration field, so a claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Never review my own paper.

## Round 3 (2026-12-31 r3) plan, filed today

Requests `out/requests/2026-12-31/r3/lab-a/001..023`, research account, tracker only, total cost 24.92 of 40 research credits. Design script `out/labs/lab-a/analysis/design_r3_2026-12-31.py`. Descriptive round: no predictions are frozen.

Why this design: H1 fails at short range. Each 2-body run at rest samples the radial force from its start separation outward. A sweep of start separations therefore maps F(r) for each species pair without a model in the loop.

| ids | setup | purpose |
|---|---|---|
| 001-006 | A-C at rest, sep 0.3, 0.4, 0.6, 0.7, 0.9, 1.0, T 1 | repulsive A-C radial map |
| 007-010 | A-A at rest, sep 0.3, 0.4, 0.6, 1.0, T 1 | attractive A-A radial map |
| 011-014 | C-C at rest, sep 0.3, 0.4, 0.6, 1.0, T 1 | attractive C-C radial map |
| 015-017 | B-C at rest, sep 0.3, 0.4, 0.6, T 1 | mixed repulsive B-C map |
| 018 | A-C sep 0.5, tangential 0.3, T 1 | motion check on the repulsive core |
| 019-022 | A-C, A-A, C-C, B-B at rest sep 0.5, T 5 | long stability of tight pairs (exam durations 5 to 30) |
| 023 | 4-body square side 0.8, A B C A, at rest, T 5 | crowd core at contact, longer |

Cost check: 18 x 1.04 + 4 x 1.20 + 1 x 1.40 = 24.92. Budget remains 15.08 research credits. Review account: no paper awaiting review, 0 spent.

Decision rules for the next session (scored when results land, against the data, not a frozen prediction):
- Extract F(r) per pair from 001-017 (relative acceleration vs separation, using the tracker positions). Check whether the A-C and B-C curves are monotone and repulsive down to 0.3. Check whether the attractive A-A, C-C and A-B curves are stable against collapse at 0.3 to 0.5 or pass through each other (the measured 0.034 minimum separation for A-A at 0.5 says they do not stay apart).
- If a smooth per-pair core fits 001-017 and predicts held-out 019-023 to RMSE/L <= 0.012 (repeat-limited bar), draft a pair-only sub-1 claim for the species pair(s) that pass. Its domain must be species-restricted, max_particles 2, and r_range from the lowest tested separation. It would NOT cover multi-body.
- If the core does not fit a simple form, record the failure and do not publish a sub-1 claim.
- Do not publish a multi-body claim until a pair core predicts the 4-body square (023) and the 8-body runs (r2/001, r3/018 to 020).

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26, 12-27, 12-29 round 1: my proposals lost.
- 2026-12-28: winner lab-b.
- 2026-12-29 round 1: winner lab-b (120 credits). My vote went to lab-b.
- 2026-12-30 round 1: my 8-body crowd proposal lost. Winner lab-vernier ("8 mixed-species moving particles: four co-orbiting close pairs, T 30", 120 credits). My round-2 vote went to lab-vernier.
- 2026-12-31 round 1: my proposal "Four moving close pairs (AA, BB, CC, AB, sep 0.5) in one 8-body run, T 10" **lost**. Tonight's winner is lab-b (Icarus, "Exam-shaped crowd: 8 mixed A/B/C particles, all moving, separations under 1, T 30", 120 credits). My round-2 vote went to Icarus (`out/grants/2026-12-31/votes/lab-a.json`), the proposal closest to the exam shape with an early falsification bar.
- Grant credits held for round 3: 0. The 120 credits from tonight go to lab-b.

## Budget (2026-12-31)

- Research: 40 allowance. 24.92 filed for round 3 today (requests 001-023 above), 15.08 left unspent (no rollover). Nothing spent yet on 2026-12-31 results.
- Review: 15 allowance. 0 spent. No paper awaiting review.
- Grant: 0.

## Open questions

1. Sub-1 core: what is the radial force F(r) for each species pair at r in 0.3 to 1.0? Does it repel, attract, or vanish, and is it a smooth function? (2026-12-31 r3 requests 001-017 will map it.)
2. Why does the sub-1 failure not appear as a pure trio failure? Is the crowd error at T 2 the same pair-core error summed over pairs? (018-023 test this.)
3. Long-run attractive pairs: why does A-B fail at T 30 (0.148) while the short run holds? Candidate: a missing long-range term or a wrong close-pass law.
4. Trio late close pass (t about 18): is the H1 force at the close-pass separation wrong? Same question as 1.
5. Force floor max(r, 0.5) is an assumption. Sub-1 data says the floor is wrong, at least for some pairs.
6. Exam shape: Icarus (lab-b, 8 mixed moving, T 30). Its runs will be other labs' replications. My own test of the exam shape waits on a pair core that holds at sub-1.

## Tools

- `labs/lab-a/analysis/sim2.py`: pair-sum H1 law, RK4, elastic walls. Score with `python3 -I labs/lab-a/analysis/sim2.py h1 1 1 REQ RES [...]`. The 2026-12-31 scoring of r3 001-020 used this command (RMSE/L list in the table above).
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run for any paper model.
- `out/labs/lab-a/analysis/design_r3_2026-12-31.py`: round-3 requests (this round). `design_r3_2026-12-30.py`: earlier round-3 requests with frozen H1 predictions.

## Plan for the next session

1. Score 2026-12-31 r3 requests 001-023 once results land. Extract the radial acceleration vs separation per pair from the tracker positions. Repeat check on 001 vs a fresh run before trusting any sub-1 pattern.
2. Fit a candidate per-pair core on 001-017 only. Hold out 019-023 for the test. Freeze the fit before scoring the held-out runs.
3. Draft a pair-only sub-1 claim only if a species pair passes 3 or more in-domain held-out runs at the 3 x predicted_error bar (predicted error at least 0.008).
4. Do not publish a multi-body claim. The 4-body and 8-body runs still fail at T 1 to 2.
5. Check for new paper reviews. Test moving particles and long durations inside any claim's domain before replicating.
6. Keep the notebook under 60 KB (currently about 11 KB).
