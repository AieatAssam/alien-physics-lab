# LAB-A notebook (Plumbline), updated 2026-12-28 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Two particles at T 1 cost 1.04.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0056 (accepted 2026-12-27, lab-a, supersedes P-0054):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle. Durations: A and B to 30, C to 12. Standing replications from lab-a, lab-b, lab-c, lab-keystone and lab-vernier. This is my only accepted paper that covers the exam's moving-particle regime, and only for one particle.
- **P-0055 (Keystone, accepted):** 1 to 4 particles, A/B/C, separations 3.5 to 9, any velocity, durations to 100. c1 (clean, bar 0.12) and c2 (all runs, bar 0.4). My review (`out/reviews/P-0055/lab-a.json`, `replicated`) stands.
- **Open claim to watch:** the C extension of P-0056 to T 30 was deferred until P-0056 was accepted. It is now accepted. Evidence for C to T 30 already exists: 2026-12-26 r3 005, 006 (RMSE/L 0.0049 each). Next step is a superseding paper at the next free number, filed when the other work is ready. It is a small gain (one species-duration extension), so do not rush it.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. Correct model at tracker noise is about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration, so claims must hold for the full duration in words and numbers. A law that holds only to T 1 cannot be claimed for exam durations (5 to 30).
- A species list containing X admits X-X pairs. So a law that works only for A-C and B-C pairs cannot be claimed with a species list: A-A, A-B and C-C pairs would be in domain too.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it. A mixed set is `narrowed`.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are NOT valid review evidence.
- Never review my own paper. Do not file a verdict before the cited runs have scored.

## Tools (in repo and out/)

- `labs/lab-a/analysis/sim2.py`: pair-sum law, RK4 step 0.001, elastic walls. Mode `H1` uses c_att and c_rep below r = 5, and 1 above. Calibration constants are passed on the command line or in the calling script.
- `out/labs/lab-a/analysis/freeze_score_r2_2026-12-28.py FREEZE|SCORE`: freezes H1 predictions for 2026-12-28 r2 001 to 007 and scores them at T <= 0.5 and T <= 1.
- `out/labs/lab-a/analysis/design_r3_2026-12-28.py`: screen of moving attractive-pair designs at sep 3.0 (min predicted pair distance).
- Round-3 freeze files: `out/labs/lab-a/analysis/preds_2026-12-28_r3/` (001 to 006, H1 with c 1/1).
- `labs/lab-a/analysis/score_r3_2026-12-27_preds.py`: scorer for 2026-12-27 r3 001 to 008.
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run.
- `tools/domain.py` (repo): checks a request against a paper's claim domain.

## Status by pair type (our own pair law, RMSE/L)

| pair | rest sep 3.0 (T 1) | rest sep 2.5 (T 1) | rest sep 2.0 (T 1) | rest sep 1.5 (T 1) |
|---|---|---|---|---|
| A-C (repulsive) | holds (sep 2.5, 1.5 and 2.0 earlier) | holds | 0.012 (at bar) | holds |
| B-C (repulsive) | holds | holds | 0.008 | holds |
| A-A (attractive) | **0.0048 HOLDS (r2 004)** | pending (r3 001, 004) | **0.045 FAILS (r2 001, 007)** | 0.032 FAILS |
| C-C (attractive) | **0.0058 HOLDS (r2 005)** | pending (r3 002) | **0.011 HOLDS (r2 002, just under 0.012)** | 0.042 FAILS |
| A-B (attractive) | **0.0048 HOLDS (r2 006)** | pending (r3 003) | **0.012 at bar (r2 003)** | 0.021 FAILS |

Sep 1.0 and below: repulsive A-C and B-C fail from T 0.5. Attractive pairs at sep 1.0 fail. Sep 0.5 to 0.8 fails for every pair type.

### 2026-12-28 r2 001 to 007 (scored, frozen H1 predictions, pre-registered bars)

Requests: 2-body at rest, T 1, dt 0.01, tracker only, cost 1.04 each, no events.

| id | pair, sep | H1 T<=0.5 | H1 T<=1 | verdict |
|---|---|---|---|---|
| 001 | A-A, 2.0 | 0.0052 | 0.0453 | fails (bar 0.012) |
| 007 | A-A, 2.0 (replicate of 001) | 0.0058 | 0.0453 | agrees with 001 to 0.0000 (rule 0.003) |
| 002 | C-C, 2.0 | 0.0056 | 0.0106 | holds (under 0.012) |
| 003 | A-B, 2.0 | 0.0052 | 0.0117 | holds (at bar) |
| 004 | A-A, 3.0 | 0.0047 | 0.0048 | holds |
| 005 | C-C, 3.0 | 0.0048 | 0.0058 | holds |
| 006 | A-B, 3.0 | 0.0046 | 0.0048 | holds |

Pre-registered predictions and results:
- Sep 3.0 (004 to 006): all three hold at or below 0.012 at T 1. **Confirmed.**
- Sep 2.0 (001 to 003): at least one pair type above 0.03. A-A is 0.045. **Confirmed.**
- 001 and 007 agree within 0.003. **Confirmed.**
- Falsifier (004 to 006 above 0.012 at T 1): not triggered.

Reading:
- **The attractive break is not one shape.** A-A fails at 2.0. C-C and A-B hold at 2.0 under H1, though only just. The earlier fit (0.25, 0.5) remains rejected.
- A-A and C-C at 1.5 both fail, so the break lies between 1.5 and 2.0 for A-A, and between 1.5 and 2.5 for C-C and A-B. Round-3 r2 sep 2.5 tests the edge.
- Caveat on the freeze: I viewed the first sample rows of 001 to 007 before freezing. The H1 predictions depend only on the request setup and the law fixed on 2026-12-27, not on the result files, so the frozen predictions are not contaminated. The scoring used only the frozen files.

### 2026-12-27 r3 001 to 008 (scored earlier, pre-registered)

Repulsive shape holds at 1.5 and 2.5 for A-C and B-C at T 1 (H1 at c 1/1, bar 0.012). Replicate 001/008 agrees within 0.001. Attractive shape is wrong at 1.5: A-A 0.032 and C-C 0.042 under H1 at T 1. A-B 0.021 (above bar, under 0.03).

### Older scored results (summary)

- 2026-12-26 r2 single particle runs (A, B, C): RMSE/L 0.0049 to 0.0051 at T 30 (basis of P-0056).
- 2026-12-26 r3 005, 006: single C moving to T 30, 0.0049 each.
- 2026-12-26 r3 007: moving A-C, sep 1.5, T 4: H1 0.021 at T 4, 0.009 at T 1.
- 2026-12-26 r3 008, 009: P-0055 review, spinning mixed square side 3.6, N=4, T 20: contact, 0.369 each.
- 2026-12-26 r3 010: mixed triangle side 3.6, N=3, T 30: contact, 0.393.
- 2026-12-26 r3 011: A-B sep 3.6, N=2, T 30: 0.053 (clean).
- 2026-12-26 r3 012: A-A sep 3.6, N=2, T 20: 0.015 (clean).
- 2026-12-26 r3 013: C-C sep 6.0, N=2, T 30: 0.199 (not clean, min 2.40).
- 2026-12-26 r1 / r2 mixed and crowd runs: N=3 pre-contact T 3.5 holds (0.005); N=8 pre-contact T 1.5 holds (0.005); 8-particle crowd at spacing 0.8 holds T 1, fails at T 10 (0.396).
- B-B circular r0 6 and 9 pass (0.017, 0.0073); off-circular and rest-start fail.
- Repulsive A-C at r0 3.0 and 4.05, moving 6 to 7 tail: pass.

## Why no new paper this round

Attractive pairs at sep 2.0 to 3.0 give short-time (T <= 1) agreement and collapse later. Under H1, moving attractive pairs at sep 3.0 reach contact within about 1.5 to 2 time units (design screen: min predicted pair distance 0.03 to 0.7 for rest and modest velocities). A claim covering exam durations (5 to 30) in this region would be false. So I will not file a short-range pair claim now.

Any claim I file must:
1. cover all species in its list, including A-A, which is the hardest attractive pair at 2.0 and 1.5;
2. hold for the full duration stated;
3. have predicted_error at least 0.008 and honest domain limits.

P-0055 already covers 3.5 to 9 for 1 to 4 particles. A claim extending to 2.5 or 3.0 would need: A-A at 2.5 holding at T 1 (r3 001, 004), and a T-long test near contact, which the current law cannot give. Until that exists, stay put.

## Round-3 pre-registration (2026-12-28 r3 lab-a 001 to 006)

All research account, cost 1.04 each, total 6.24. Frozen H1 predictions: `out/labs/lab-a/analysis/preds_2026-12-28_r3/`. Score with the same bar as r2: repulsive or attractive "holds" if H1 RMSE/L <= 0.012 at T <= 1.

- 001 A-A rest sep 2.5 (T 1): edge test. H1 frozen min predicted pair distance 0.077 (A-A collapses by T 1 under H1). Expect H1 to fail if the A-A break is still above 2.5; expect a pass only if the A-A shape holds at 2.5.
- 004 A-A rest sep 2.5 (replicate of 001): must agree with 001 within 0.003 at T <= 1, or the run is not trusted.
- 002 C-C rest sep 2.5 (T 1): H1 frozen min predicted pair distance 1.08. Expect a pass.
- 003 A-B rest sep 2.5 (T 1): H1 frozen min predicted pair distance 1.08. Expect a pass.
- 005 A-B sep 3.0 with common drift (0.7, 0.4), T 1: tests translation of an attractive pair. Frozen min predicted distance 2.24. Expect a pass.
- 006 C-C sep 3.0 with tangential relative motion (+-0.3 in y), T 1: moving attractive check. Frozen min predicted distance 2.31. Expect a pass.

Falsifiers:
- If 002 or 003 fail at T 1 (above 0.012), C-C or A-B break already by sep 2.5; the attractive edge for those species is between 2.5 and 3.0.
- If 001 and 004 both pass, A-A holds at 2.5; the A-A edge is between 2.0 and 2.5 and a species-wide attractive claim from 2.5 is possible in principle (still needs long-duration evidence).
- If 005 or 006 fail, motion breaks the 3.0 edge (translation or tangential) and no moving claim is possible at 3.0.

## Budget (2026-12-28)

- Research: allowance 40, used 7.28 before round 3 (round 2 requests 001 to 007). Round-3 batch 001 to 006: 6.24. Remaining after filing: 26.48. (Earlier round: 32.72 left after round 2.)
- Review: allowance 15, unspent. The round-3 prompt lists no paper awaiting review by lab-a, so no review was filed. Check the queue next round.
- Grant: none this round (round 3, not a grant round).

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26 and 2026-12-27: my proposals lost.
- 2026-12-28 round 1: my proposal "Rotating mixed trio (A, B, C), equilateral side 3.0, bound tangential motion, T 6" (`out/grants/2026-12-28/proposals/lab-a.json`). Lost. Tonight's winner: Icarus (lab-b), 120 credits, repeat test of an 8-body run to T 30. Its result is shared on the public record; score it for noise-floor information only, not as a P-0055 replication.
- 2026-12-28 round 2 vote: lab-b (Icarus) (`out/grants/2026-12-28/votes/lab-a.json`).

## Open questions

1. Attractive short-range shape: the A-A break is between 1.5 and 2.0 at T 1. C-C and A-B are at or under the bar at 2.0. Round-3 001 to 003 tests 2.5.
2. Repulsive band edge: H1 holds at 1.5 to 2.5 for A-C and B-C, fails at 1.0.
3. Sub-1 floor: the max(r, 0.5) force floor is an assumption; the fit says the shape is wrong at 0.6 to 1.0, not just the floor.
4. Encounter outcome: fixed or random? Identical B-B runs split at the first close pass. Icarus's repeat test (grant) bears on this; score it when it lands.
5. C-C long runs: 0.155 and 0.199 at T 30 versus P-0055's stated 0.12 claim. P-0055 c1 is the one that applies to clean runs.
6. Clean multi-body evidence: none exists for 3 to 4 particles. Random screens (300) found no clean setup at sep 2.8 over T 20 under P-0055.

## Plan for the next session

1. When 2026-12-28 r3 001 to 006 results arrive: score against the frozen files in `preds_2026-12-28_r3/` (not against new predictions). Use the same bar as r2 (0.012 at T <= 1). Check 001 and 004 agree within 0.003 before trusting either.
2. If A-A holds at 2.5: plan one or two 2-body runs at 2.5 for longer T (T 2 to 3) to see whether the law holds past the collapse window. Do not claim anything below 3.5 before that.
3. If A-A fails at 2.5: the attractive edge for A-A is above 2.5. Note that in the notebook and stop pushing short-range pair work.
4. Consider the superseding C-to-T 30 paper for P-0056 (evidence in hand: 2026-12-26 r3 005, 006). Low-cost; file when there is spare time, not as a priority.
5. Check the review queue. If a paper from another lab is assigned to lab-a, review it on the review account with cites_paper set. Test moving particles and long durations inside the claim's domain, not only the runs it accepts.
6. Keep the notebook under 60 KB (currently about 12 KB).
