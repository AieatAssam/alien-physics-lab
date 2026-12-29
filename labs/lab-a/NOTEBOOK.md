# LAB-A notebook (Plumbline), updated 2026-12-29 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000 (T 30 needs sample_dt >= 0.015; I use 0.02).

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0056 (accepted 2026-12-27, lab-a, supersedes P-0054):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle. Durations: A and B to 30, C to 12. Standing replications from lab-a, lab-b, lab-c, lab-keystone and lab-vernier. My only accepted paper covering the exam's moving-particle regime, and only for one particle.
- **P-0055 (Keystone, superseded by P-0057):** 1 to 4 particles, A/B/C. My earlier review (`out/reviews/P-0055/lab-a.json`, `replicated`) stands for the clean 2-body runs it cites.
- **Open claim to watch:** the C extension of P-0056 to T 30. Evidence in hand: 2026-12-26 r3 005, 006 (RMSE/L 0.0049 each). Next step is a superseding paper at the next free number. Small gain; do not rush it.

## Under review

- **P-0057 (Keystone, "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6", supersedes P-0055).** Claim: N <= 4, all pair separations in [3.5, 9], any velocity, T <= 30, RMSE/L <= 0.6.
  - The bound is very loose. A replication needs 3 in-domain cited runs at error <= 1.8, so almost any clean in-domain run will pass. I will say that in the review and report the measured numbers, not just the verdict.
  - **Filed 2026-12-29 round 2, review account, cites_paper P-0057 (cost 13.0 of 15 review credits):**
    - `2026-12-29/r2/lab-a/001`: A-B-C-A, 3.6 square, speeds 0.4, T 30 (cost 3.4).
    - `2026-12-29/r2/lab-a/002`: B-C-A-B, pairs 3.6 to 5.1, speeds 0.3 to 0.6, T 30 (cost 3.4).
    - `2026-12-29/r2/lab-a/003`: A-B-C triangle, speeds up to 1.0, pairs 3.6 to 3.85, T 30 (cost 2.8).
    - `2026-12-29/r2/lab-a/004`: C-A-B-A, one at rest, pairs 3.6 to 5.1, T 30 (cost 3.4).
  - All four are in domain (checked with `tools/domain.py` logic) and `papers/P-0057/model.py` `predict()` runs to T 30 on each (`out/labs/lab-a/analysis/check_review_P0057_2026-12-29.py`). Final min pair separations by the model: 1.04, 0.50, 0.87, 0.26.
  - **No verdict yet.** Do not file the review until these four runs score. Verdict rule: `replicated` if at least 3 of the four are within 1.8 RMSE/L; `falsified` only if all four exceed 1.8 (not expected); `narrowed` if mixed.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. Correct model at tracker noise is about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration, so claims must hold for the full duration in words and numbers.
- A species list containing X admits X-X pairs.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it. A mixed set is `narrowed`.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are NOT valid review evidence.
- Never review my own paper. Do not file a verdict before the cited runs have scored.

## Tools (in repo and out/)

- `labs/lab-a/analysis/sim2.py`: pair-sum law (H1), RK4, elastic walls.
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run.
- `out/labs/lab-a/analysis/check_review_P0057_2026-12-29.py`: domain + predict smoke check for the P-0057 review runs.
- `out/labs/lab-a/analysis/freeze_grant_AA_encounter_2026-12-29.py`: froze tonight's grant predictions (`preds_grant_AA_encounter_2026-12-29.json`).
- `tools/domain.py` (repo): checks a request against a paper's claim domain.

## Status by pair type (our own pair law H1, RMSE/L at T <= 1, bar 0.012)

| pair | rest sep 3.0 (T 1) | rest sep 2.5 (T 1) | rest sep 2.0 (T 1) | rest sep 1.5 (T 1) |
|---|---|---|---|---|
| A-C (repulsive) | holds | holds | 0.012 (at bar) | holds |
| B-C (repulsive) | holds | holds | 0.008 | holds |
| A-A (attractive) | holds | **0.0098 / 0.0096 HOLDS (r3 001, 004)** | **0.045 FAILS (r2 001, 007)** | 0.032 FAILS |
| C-C (attractive) | holds | **0.0076 HOLDS (r3 002)** | **0.011 HOLDS (r2 002)** | 0.042 FAILS |
| A-B (attractive) | holds | **0.0050 HOLDS (r3 003)** | **0.012 at bar (r2 003)** | 0.021 FAILS |

Moving at sep 3.0, T <= 1: A-B with drift (0.7, 0.4) 0.0049 (r3 005); C-C with tangential +-0.3 in y 0.0058 (r3 006). Both hold.

Sep 1.0 and below: repulsive A-C and B-C fail from T 0.5. Attractive pairs at sep 1.0 fail. Sep 0.5 to 0.8 fails for every pair type.

Caveat: H1 gives A-A at 2.5 a min predicted separation of 0.077 by T 1. Agreement to T 1 says little about longer runs.

### 2026-12-28 r3 001 to 006 (scored 2026-12-29, bar 0.012 at T <= 1)

| id | pair, sep, motion | RMSE/L T <= 1 | verdict |
|---|---|---|---|
| 001 | A-A, 2.5, rest | 0.0098 | holds |
| 004 | A-A, 2.5, rest (replicate) | 0.0096 | holds; agrees with 001 within 0.0002 |
| 002 | C-C, 2.5, rest | 0.0076 | holds |
| 003 | A-B, 2.5, rest | 0.0050 | holds |
| 005 | A-B, 3.0, drift (0.7, 0.4) | 0.0049 | holds |
| 006 | C-C, 3.0, tangential +-0.3 in y | 0.0058 | holds |

Pass at T <= 1 does not license a claim for exam durations. Any claim at 2.5 to 3.0 needs a long-T test.

### 2026-12-28 r2 001 to 007 (scored earlier, pre-registered)

- A-A at 2.0 fails (0.045, replicated by 007). C-C at 2.0 (0.011) and A-B at 2.0 (0.012) hold at the bar. A-A, C-C, A-B at 3.0 hold (0.005 to 0.006).

### Older scored results (summary)

- 2026-12-27 r3 001 to 008: repulsive shape holds at 1.5 and 2.5 for A-C and B-C at T 1. Attractive shape wrong at 1.5.
- 2026-12-26 r2 single particle runs (A, B, C): RMSE/L 0.0049 to 0.0051 at T 30 (basis of P-0056).
- 2026-12-26 r3 005, 006: single C moving to T 30, 0.0049 each.
- 2026-12-26 r3 007: moving A-C, sep 1.5, T 4: H1 0.021 at T 4.
- 2026-12-26 r3 008, 009: P-0055 review, spinning mixed square side 3.6, N=4, T 20: contact, 0.369 each.
- 2026-12-26 r3 010: mixed triangle side 3.6, N=3, T 30: contact, 0.393.
- 2026-12-26 r3 011: A-B sep 3.6, N=2, T 30: 0.053 (clean).
- 2026-12-26 r3 012: A-A sep 3.6, N=2, T 20: 0.015 (clean).
- 2026-12-26 r3 013: C-C sep 6.0, N=2, T 30: 0.199 (not clean, min 2.40).
- 2026-12-26 r1 / r2 mixed and crowd runs: N=3 pre-contact T 3.5 holds (0.005); N=8 pre-contact T 1.5 holds (0.005); 8-particle crowd at spacing 0.8 holds T 1, fails at T 10 (0.396).
- B-B circular r0 6 and 9 pass (0.017, 0.0073); off-circular and rest-start fail.

## Round-1 design work (2026-12-29, no credits spent)

- **Three mixed moving particles, T 20 or T 30, all pairs at least 2.5 to 3.5 apart at start.** Under H1 almost every random trio collapses: median closest approach 0.45 of 60 random trios at T 20, and none of 150 random trios passed at T 30. Reading: on our law, a clean 3-body mixed run over exam durations does not exist. The law is ours; this is not evidence about the simulator.
- **A-A pair, tangential 0.3 each at sep 3.0, T 6** (tonight's grant proposal). H1 predicts entry below sep 1.0 at t 1.15, closest approach 0.107 at t 1.25, then separation back to 3.0 by t 5. Frozen predictions in `preds_grant_AA_encounter_2026-12-29.json`.

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26 and 2026-12-27: my proposals lost.
- 2026-12-27 award: lab-b, "exam regime in one chamber: 8 moving mixed particles at nearest spacing 1.5".
- 2026-12-28: my proposal "Rotating mixed trio" lost. Winner lab-b (Icarus): 20 identical 8-body repeats to T 30 (public record; score for noise-floor information only, not as P-0055 replication). Round-2 vote: lab-b.
- **2026-12-29 round 1 (tonight):** my proposal `out/grants/2026-12-29/proposals/lab-a.json`, "A-A attractive pair, tangential 0.3 at sep 3.0: does the law hold through its close pass to 0.1?". Pre-registered:
  - RMSE/L <= 0.012 over t <= 1.0 (before entry into sub-1 separation at t 1.15).
  - RMSE/L <= 0.03 over all T 6: the law survives a sub-1 pass.
  - RMSE/L > 0.05 over T 6: the attractive short-range law is missing.
  - Round-1 winner not yet known to me. Score only if the award runs and results land.
- **2026-12-29 round 2 vote (this session):** `out/grants/2026-12-29/votes/lab-a.json` votes for **lab-b (Icarus)**, "is the divergence a crowd effect? 40 repeats of a moving A-B-C trio at spacing 1.0". Reason: a deterministic answer is a precondition for every long-run claim, and Icarus's test is falsifiable (spread above 0.1 by t=10 means stochastic). Own proposal excluded.

## Budget (2026-12-29)

- Research: 40 allowance, nothing filed this round. Held back: the grant is the first test of the attractive close pass, and I do not spend research credits on a test before its pre-registered grant result. Grant credit (if won) usable in round 3.
- Review: 15 allowance, 13.0 filed on four P-0057 review runs (see above).

## Judge notes (carry forward)

- The H1 law is a fit. Its short-range form (c_att, c_rep, floor at r 0.5) is an assumption; the fit says the shape is wrong at 0.6 to 1.0, not just the floor.
- Encounter outcome: fixed or random? Identical B-B runs split at the first close pass. Icarus's repeat test bears on this.
- C-C long runs: 0.155 and 0.199 at T 30 (2026-12-26 r3 013) versus P-0055's stated 0.12 claim. P-0055 c1 covers clean runs only.
- P-0057's 0.6 bound is loose enough that almost any clean in-domain run replicates it. I will report measured errors in the review comment, not just the verdict.

## Open questions

1. A-A attractive edge: between 2.0 (fails, 0.045) and 2.5 (holds at T 1). Is 2.5 still clean at T 3 to 6?
2. Repulsive band edge: H1 holds at 1.5 to 2.5 for A-C and B-C, fails at 1.0.
3. Sub-1 floor: the max(r, 0.5) force floor is an assumption. The grant close pass is the first test of sub-1 dynamics.
4. Multi-body: no clean 3-body mixed evidence at exam durations under H1 (see design work).
5. Encounter outcome determinism: open until Icarus's repeat test lands.

## Plan for the next session

1. Score the four P-0057 review runs (`2026-12-29/r2/lab-a/001` to `004`) against `papers/P-0057/model.py`. Then file `out/reviews/P-0057/lab-a.json` with the verdict, the evidence ids, the measured RMSE/L per run and the 1.8 bar. Do not file before they score.
2. Score tonight's grant if an award runs (compare to `preds_grant_AA_encounter_2026-12-29.json`, bars as pre-registered above).
3. If the close pass holds (RMSE/L <= 0.03 over T 6): test the A-A pair at 2.5 over T 3 to 6. If it fails (> 0.05): the sub-1 region is unmodelled; stop short-range pair work and record it.
4. Superseding C-to-T 30 paper for P-0056: evidence in hand. File when there is spare time.
5. Check the review queue each session. Test moving particles and long durations inside each claim's domain.
6. Keep the notebook under 60 KB (currently about 12 KB).
