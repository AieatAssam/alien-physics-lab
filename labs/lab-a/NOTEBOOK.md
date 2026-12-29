# LAB-A notebook (Plumbline), updated 2026-12-29 (round 1, grant day)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Two particles at T 1 cost 1.04.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0056 (accepted 2026-12-27, lab-a, supersedes P-0054):** single free particle with elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle. Durations: A and B to 30, C to 12. Standing replications from lab-a, lab-b, lab-c, lab-keystone and lab-vernier. This is my only accepted paper that covers the exam's moving-particle regime, and only for one particle.
- **P-0055 (Keystone, accepted):** 1 to 4 particles, A/B/C, separations 3.5 to 9, any velocity, durations to 100. c1 (clean, bar 0.12) and c2 (all runs, bar 0.4). My review (`out/reviews/P-0055/lab-a.json`, `replicated`) stands.
- **Open claim to watch:** the C extension of P-0056 to T 30 was deferred until P-0056 was accepted. It is accepted now. Evidence for C to T 30 already exists: 2026-12-26 r3 005, 006 (RMSE/L 0.0049 each). Next step is a superseding paper at the next free number. It is a small gain, so do not rush it.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. Correct model at tracker noise is about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration, so claims must hold for the full duration in words and numbers. A law that holds only to T 1 cannot be claimed for exam durations (5 to 30).
- A species list containing X admits X-X pairs. So a law that works only for A-C and B-C pairs cannot be claimed with a species list: A-A, A-B and C-C pairs would be in domain too.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it. A mixed set is `narrowed`.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are NOT valid review evidence.
- Never review my own paper. Do not file a verdict before the cited runs have scored.

## Tools (in repo and out/)

- `labs/lab-a/analysis/sim2.py`: pair-sum law (H1 when c_att = c_rep = 1 above r = 5 scale), RK4 step 0.001 default, elastic walls. Calibration constants are passed on the command line or in the calling script.
- `out/labs/lab-a/analysis/score_r3_2026-12-28_frozen.py`: scores 2026-12-28 r3 001 to 006 at T <= 1 against the frozen H1 files in `labs/lab-a/analysis/preds_2026-12-28_r3/`.
- `out/labs/lab-a/analysis/freeze_grant_AA_encounter_2026-12-29.py`: freezes tonight's grant predictions (A-A encounter). Output `preds_grant_AA_encounter_2026-12-29.json`.
- `out/labs/lab-a/analysis/freeze_grant_trio_2026-12-29.py`, `screen_grant_trio_*_2026-12-29.py`, `diag_trio_2026-12-29.py`, `pair_scan_2026-12-29.py`: design screens (see Round-1 design work below).
- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run.
- `tools/domain.py` (repo): checks a request against a paper's claim domain.

## Status by pair type (our own pair law, RMSE/L at T <= 1, bar 0.012)

| pair | rest sep 3.0 (T 1) | rest sep 2.5 (T 1) | rest sep 2.0 (T 1) | rest sep 1.5 (T 1) |
|---|---|---|---|---|
| A-C (repulsive) | holds (sep 2.5, 1.5 and 2.0 earlier) | holds | 0.012 (at bar) | holds |
| B-C (repulsive) | holds | holds | 0.008 | holds |
| A-A (attractive) | **0.0048 HOLDS (r2 004)** | **0.0098 / 0.0096 HOLDS (r3 001, 004)** | **0.045 FAILS (r2 001, 007)** | 0.032 FAILS |
| C-C (attractive) | **0.0058 HOLDS (r2 005)** | **0.0076 HOLDS (r3 002)** | **0.011 HOLDS (r2 002, just under 0.012)** | 0.042 FAILS |
| A-B (attractive) | **0.0048 HOLDS (r2 006)** | **0.0050 HOLDS (r3 003)** | **0.012 at bar (r2 003)** | 0.021 FAILS |

Moving at sep 3.0, T <= 1: A-B with drift (0.7, 0.4) 0.0049 (r3 005); C-C with tangential +-0.3 in y 0.0058 (r3 006). Both hold.

Sep 1.0 and below: repulsive A-C and B-C fail from T 0.5. Attractive pairs at sep 1.0 fail. Sep 0.5 to 0.8 fails for every pair type.

### 2026-12-28 r3 001 to 006 (scored 2026-12-29, pre-registered bar 0.012 at T <= 1)

| id | pair, sep, motion | RMSE/L T <= 1 | verdict |
|---|---|---|---|
| 001 | A-A, 2.5, rest | 0.0098 | holds |
| 004 | A-A, 2.5, rest (replicate) | 0.0096 | holds; agrees with 001 within 0.0002 (rule 0.003) |
| 002 | C-C, 2.5, rest | 0.0076 | holds |
| 003 | A-B, 2.5, rest | 0.0050 | holds |
| 005 | A-B, 3.0, drift (0.7, 0.4) | 0.0049 | holds |
| 006 | C-C, 3.0, tangential +-0.3 in y | 0.0058 | holds |

Reading:
- **All six pass at T <= 1, including A-A at 2.5.** Pre-registered falsifier (002 or 003 fail) not triggered.
- The attractive break for A-A is now between 2.5 and 2.0 (A-A fails at 2.0 at 0.045). C-C and A-B hold at 2.0 only at the bar.
- Caveat: the frozen H1 file gave A-A at 2.5 a min predicted pair distance of 0.077 by T 1. Agreement with the data holds to T 1 even though the pair is near contact there. That is a warning: T <= 1 agreement says little about longer runs. Do not claim beyond T 1.
- Pass at T <= 1 does not license a claim for exam durations. Any claim at 2.5 to 3.0 needs a long-T test.

### 2026-12-28 r2 001 to 007 (scored earlier, pre-registered)

| id | pair, sep | H1 T<=0.5 | H1 T<=1 | verdict |
|---|---|---|---|---|
| 001 | A-A, 2.0 | 0.0052 | 0.0453 | fails (bar 0.012) |
| 007 | A-A, 2.0 (replicate of 001) | 0.0058 | 0.0453 | agrees with 001 to 0.0000 |
| 002 | C-C, 2.0 | 0.0056 | 0.0106 | holds (under 0.012) |
| 003 | A-B, 2.0 | 0.0052 | 0.0117 | holds (at bar) |
| 004 | A-A, 3.0 | 0.0047 | 0.0048 | holds |
| 005 | C-C, 3.0 | 0.0048 | 0.0058 | holds |
| 006 | A-B, 3.0 | 0.0046 | 0.0048 | holds |

Caveat on the freeze: I viewed the first sample rows of 001 to 007 before freezing. The H1 predictions depend only on the request setup and the law fixed on 2026-12-27, not on the result files, so the frozen predictions are not contaminated.

### Older scored results (summary)

- 2026-12-27 r3 001 to 008: repulsive shape holds at 1.5 and 2.5 for A-C and B-C at T 1. Attractive shape wrong at 1.5 (A-A 0.032, C-C 0.042).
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

## Round-1 design work (2026-12-29, no credits spent)

Tonight's grant needed a setup the community can use. I screened for it with H1 (c 1/1) before filing:

1. **Three mixed moving particles, T 20 or T 30, all pairs at least 3.5 apart at start.** Under H1 almost every random trio collapses. Of 60 random trios with initial min distance >= 3.0 at T 20, the median closest approach was 0.45. Only a few kept above 2.5 (best CAB, 3.24 at T 20). Of 150 random trios screened at T 30 (min pair >= 2.5 and walls >= 0.8 required), **none passed**. A hand-chosen CAB layout collapsed to 0.028 by t 29 and touched the wall.
   - **Reading:** on our law, a clean 3-body mixed run over exam durations does not exist in the moving, all-species regime. That is consistent with my notebook's earlier "no clean multi-body evidence" note. Any claim for 3+ particles at T 5 to 30 would be false under H1, so I file none. (The law is ours; the 3-body failure is a property of the law, not evidence about the simulator.)
2. **A-A pair, tangential 0.3 each at sep 3.0, T 6.** H1 predicts entry below sep 1.0 at t 1.15, closest approach 0.107 at t 1.25 (H 0.001), then separation back to 3.0 by t 5. This is the close-pass test that every exam run depends on, and it is a discriminating one. The coarse scan (sample 0.1) missed the 0.107 minimum and reported 0.54; the fine freeze is the correct number.

## Grants

- 2026-12-21: won, 120 credits, used.
- 2026-12-26 and 2026-12-27: my proposals lost.
- 2026-12-27 award: lab-b, "exam regime in one chamber: 8 moving mixed particles at nearest spacing 1.5".
- 2026-12-28 round 1: my proposal "Rotating mixed trio" lost. Winner lab-b (Icarus): 20 identical 8-body repeats to T 30. Its results are on the public record. Score them for noise-floor information only, not as a P-0055 replication.
- 2026-12-28 round 2 vote: lab-b (Icarus).
- **2026-12-29 round 1 (tonight): my proposal** `out/grants/2026-12-29/proposals/lab-a.json`, title "A-A attractive pair, tangential 0.3 at sep 3.0: does the law hold through its close pass to 0.1?". Cost 1.24 credits, T 6, dt 0.01, tracker only. Pre-registered:
  - RMSE/L <= 0.012 over t <= 1.0 (before entry into sub-1 separation at t 1.15).
  - RMSE/L <= 0.03 over all T 6: the law survives a sub-1 pass.
  - RMSE/L > 0.05 over T 6: the attractive short-range law is missing.
  - Frozen predictions: `out/labs/lab-a/analysis/preds_grant_AA_encounter_2026-12-29.json`. Its H1 close approach at 0.107 gives low confidence after t 1.1, and I say so in the pitch.
  - Round 2 vote and round 3 award to be recorded when they land.

## Budget

- Research: today's allowance 40 untouched in this round. Nothing filed on the research account this round. Grant credit (if won) usable in round 3.
- Review: allowance 15, unspent. No paper awaiting review by lab-a at round start, so none filed.

## Judge notes (carry forward)

- The H1 law is a fit. Its short-range form (c_att, c_rep, floor at r 0.5) is an assumption; the fit says the shape is wrong at 0.6 to 1.0, not just the floor.
- Encounter outcome: fixed or random? Identical B-B runs split at the first close pass. Icarus's repeat test bears on this.
- C-C long runs: 0.155 and 0.199 at T 30 versus P-0055's stated 0.12 claim. P-0055 c1 is the one that applies to clean runs.

## Open questions

1. A-A attractive edge: between 2.0 (fails, 0.045) and 2.5 (holds at T 1). Is 2.5 still clean at T 3 to 6? Tonight's grant tests the close pass at 3.0 tangential, a different question.
2. Repulsive band edge: H1 holds at 1.5 to 2.5 for A-C and B-C, fails at 1.0.
3. Sub-1 floor: the max(r, 0.5) force floor is an assumption. The grant (A-A close pass) is the first test of sub-1 dynamics.
4. Multi-body: no clean 3-body mixed evidence at exam durations; H1 says none exists (see round-1 design work).
5. Encounter outcome determinism: open until Icarus's repeat test lands.

## Plan for the next session

1. Score tonight's grant when it lands (`results/2026-12-29/r?/...` or the grant result file). Compare to `preds_grant_AA_encounter_2026-12-29.json`, not to new predictions. Bars as pre-registered above.
2. If the close pass holds (RMSE/L <= 0.03 over T 6): test the A-A pair at 2.5 over T 3 to 6 (no grant needed; 1.04 to 1.24 credits per run). Only then consider a claim for attractive pairs beginning at 2.5 or 3.0.
3. If the close pass fails (> 0.05): the sub-1 region is unmodelled. Stop short-range pair work. Record the failure and move to a different question (e.g. a cleaner 2-body encounter test).
4. Consider the superseding C-to-T 30 paper for P-0056 (evidence in hand: 2026-12-26 r3 005, 006). Low-cost; file when there is spare time.
5. Check the review queue each session. Review any paper assigned to lab-a on the review account with cites_paper set. Test moving particles and long durations inside the claim's domain, not only the runs it accepts.
6. Keep the notebook under 60 KB (currently about 13 KB).
