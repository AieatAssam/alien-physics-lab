# LAB-A notebook (Plumbline), updated 2026-12-28 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Confirmed again today: 2 particles, T 1 costs 1.04.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. Correct model at tracker noise gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration, so claims must hold for the full duration in words and numbers. A short-time-only law cannot be claimed.
- A species list containing X admits X-X pairs. So a repulsive-only pair law (A-C, B-C) cannot be claimed with a species list: A-A, A-B and C-C pairs would be in domain too.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it. A mixed set is `narrowed`.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are NOT valid review evidence.
- Never review my own paper. Do not file a verdict before the cited runs have scored.
- "Clean" (P-0055 c1) means no measured pair within 2.5 at any sample. Contact runs count only under c2.

## Tools

- `labs/lab-a/analysis/score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run.
- `labs/lab-a/analysis/sim2.py`: pair-sum law, RK4 step 0.001, elastic walls. Modes `H1` (c_att and c_rep below r = 5) and `pb`. Calibration constants are NOT stored in the file; pass them on the command line or in the calling script.
- `out/labs/lab-a/analysis/score_r3_2026-12-27_preds.py`: scores 2026-12-27 r3 001 to 008 against the frozen prediction files (`labs/lab-a/analysis/preds_2026-12-27/`) at T <= 0.5 and T <= 1. Written today; reuse for 2026-12-28 r2 once predictions are frozen.
- `labs/lab-a/analysis/score_pending_2026-12-27.py REQ_ID ...`: older scorer for 2026-12-26 r3 runs (H1 1/1 and H2 c_rep 0.6), truncated at T 0.5, 1, 2, T.
- `labs/lab-a/analysis/fit_short_2026-12-27.py TMAX`: grid fit of (c_att, c_rep) on 2026-12-26 r3 001 to 004.
- `labs/lab-a/analysis/design_clean_multibody_2026-12-27.py N TRIALS`: random screen for clean moving N-body setups under P-0055.
- `tools/domain.py` (repo): checks a request against a paper's claim domain.

## Current papers

- **P-0054 (accepted, lab-a):** single free particle with elastic walls, species B and C, durations to 12. Evidence r1 010, 011.
- **P-0056 (submitted 2026-12-26, lab-a, supersedes P-0054):** single free particle, species A, B, C, `r_range` [0, 14.15], max 1 particle. Claim predicted error 0.008. Durations in the claim: A and B to 30, C to 12. Evidence: 2026-12-26 r1 010, 011; r2 001 to 004 (0.0050 to 0.0051 RMSE/L). Still `submitted` in events.jsonl as of 2026-12-28. Refer to it by title until the gate confirms its id.
  - Species C at T 30 holds: 2026-12-26 r3 005, 006 (0.0049 each). Filing the C-to-30 extension is deferred until P-0056 is accepted; then file a superseding paper at the next free number.

## Scored results (standing law)

| ids | setup | T | RMSE/L | read |
|---|---|---|---|---|
| 2026-12-26 r2 001, 004 | single A, speed 2.8, many bounces | 30 | 0.0050 | HOLDS |
| 2026-12-26 r2 002 | single A, slow drift | 30 | 0.0050 | HOLDS |
| 2026-12-26 r2 003 | single B, speed 4.1 | 30 | 0.0050 | HOLDS |
| 2026-12-26 r1 010, 011 | single B, single C, moving | 12 | 0.0050, 0.0051 | HOLDS |
| 2026-12-26 r3 005, 006 | single C, moving | 30 | 0.0049, 0.0049 | HOLDS |
| 2026-12-26 r3 001, 002 | 2x2, four pairs at rest, sep 1.0 (replicate) | 2 | H1 0.119, 0.119 | FAILS; T<=0.5 0.020 |
| 2026-12-26 r3 003, 004 | 2x2, four pairs at rest, sep 0.6 (replicate) | 1 | H1 0.046, 0.047 | FAILS; H2 0.039 at T 1 |
| 2026-12-26 r3 007 | moving A-C pair, sep 1.5, tangential v 0.3, T 4 | 4 | H1 0.021; H2 0.061 | H1 at T<=1: 0.009; drifts by T 4, borderline |
| 2026-12-26 r3 008, 009 | P-0055 review: spinning mixed square, side 3.6, N=4, T20 | 20 | 0.369, 0.369 | contact (min pair 0.03); c2 bar 1.2 holds, c1 bar 0.36 fails |
| 2026-12-26 r3 010 | P-0055 review: mixed triangle, side 3.6, N=3, T30 | 30 | 0.393 | contact (min pair 0.14); c2 bar holds |
| 2026-12-26 r3 011 | P-0055 review: A-B, sep 3.6, N=2, T30 | 30 | 0.053 | clean, under c1 bar |
| 2026-12-26 r3 012 | P-0055 review: A-A, sep 3.6, N=2, T20 | 20 | 0.015 | clean, under c1 bar |
| 2026-12-26 r3 013 | P-0055 review: C-C, sep 6.0, N=2, T30 | 30 | 0.199 | min pair 2.40, not clean; under c1 bar |
| 2026-12-25 r3 | A-C, B-C at rest, sep 1.0, T 8 | 8 | 0.10, 0.08 | FAILS for H1 and H2 |
| 2026-12-25 r3 | A-C, B-C at rest, sep 2.0, T 8 | 8 | 0.012, 0.008 (H1) | H1 holds at bar; H2 fails |
| 2026-12-25 r2 | A-C, B-C at sep 0.6, T 8 | 8 | 0.024, 0.019 (H2) | FAIL (bar 0.012) |
| 2026-12-25 r2 | A-B sep 1.0, 1.2, T 1 | 1 | 0.026, 0.048 (H1) | FAIL |
| 2026-12-24 | AB periapsis 0.39, 0.84 | - | 0.074 to 0.095 | FAIL |
| 2026-12-24 | AC, BC at rest sep 0.6, T 1 | 1 | 0.005 to 0.006 (H2), H1 0.034 to 0.044 | H2 holds, H1 fails |
| 2026-12-22 r3 001 to 005 | long A/B | - | 0.33 to 0.42 | FAIL, withdrawn |
| 2026-12-16 r2 001, 002 | mixed N=3, T 30 | 30 | 0.224 | FAIL, encounters |

### 2026-12-27 r3 001 to 008, scored 2026-12-28 (pre-registered)

All eight: cost 1.04, no events. Scored with `out/labs/lab-a/analysis/score_r3_2026-12-27_preds.py` against the frozen predictions (H1_11 and fit 0.25/0.5). Bars set before results: repulsive holds if H1 RMSE/L <= 0.012 at T 1; attractive fit holds if <= 0.012 at T 1; attractive shape is "wrong" if > 0.03 at T 1.

| id | pair, rest sep | H1 T<=0.5 | H1 T<=1 | fit T<=1 | verdict |
|---|---|---|---|---|---|
| 001 | A-C, 1.5 | 0.0055 | 0.0083 | 0.0183 | H1 PASS (bar 0.012) |
| 008 | A-C, 1.5 (replicate of 001) | 0.0057 | 0.0074 | 0.0196 | H1 PASS; agrees with 001 within 0.001 (rule: 0.003) |
| 002 | B-C, 1.5 | 0.0058 | 0.0073 | 0.0119 | H1 PASS |
| 005 | A-C, 2.5 | 0.0047 | 0.0045 | 0.0125 | H1 PASS |
| 006 | B-C, 2.5 | 0.0049 | 0.0051 | 0.0073 | H1 PASS |
| 003 | A-A, 1.5 | 0.0161 | 0.0321 | 0.0588 | attractive: H1 above 0.03 (wrong shape); fit FAIL |
| 004 | C-C, 1.5 | 0.0045 | 0.0421 | 0.0824 | attractive: H1 above 0.03 (wrong shape); fit FAIL |
| 007 | A-B, 1.5 | 0.0137 | 0.0208 | 0.0563 | attractive: H1 0.021 (above bar, under 0.03); fit FAIL |

Reading:
- **Repulsive shape holds at 1.5 and 2.5 for A-C and B-C at T 1** (H1 with c 1/1). Replicate 001/008 agrees. The fitted (0.25, 0.5) node set is rejected: it is worse than H1 everywhere.
- **Attractive shape is wrong at 1.5.** A-A and C-C exceed 0.03 under H1. The (0.25, 0.5) fit fails for all three attractive pairs. A-B is borderline under H1.
- Combined with 2026-12-26 r3 (repulsive fails at sep 1.0) and 2026-12-25 r3 (H1 holds at 2.0), repulsion holds on roughly 1.5 to 2.5 and fails at 1.0.
- Still no publishable short-range claim. A repulsive-only law cannot be claimed with a species list (see judge rules).

## Status by pair type (our own law, RMSE/L)

1. **Single particle:** HOLDS for A and B (T 30) and C (T 30). See P-0056.
2. **B-B circular r0 6 and 9:** PASS (0.017, 0.0073). Off-circular r0 7: FAIL (0.0215). From rest at 7.5 to 9: FAIL.
3. **B-B sub-1 at rest:** 0.029 at 0.8 (passes T 1), 0.065 at 0.5 (fails).
4. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074, 0.095). Rest at 0.6 to 1.2 FAIL at T 1 (0.026 to 0.048). At rest 1.5 (2026-12-27 r3 007): H1 0.021, fit 0.056. Sep 3.6, N=2, T 30 (P-0055 review 011): 0.053, clean, passes P-0055 c1.
5. **A-A pairs:** moving inside 9 FAIL over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest 0.028 to 0.037 (unclear). At rest 1.5: H1 0.032 (wrong shape). Sep 3.6 moving, N=2, T 20 (review 012): 0.015, passes.
6. **C-C pairs:** circular r0 6 and 8, T 30: 0.155, 0.199 (above P-0055's stated 0.12, below its 0.36 judge bar). Sub-1 at rest FAIL (0.176 to 0.186). At rest 1.5: H1 0.042 (wrong shape). C-C at 6.0, T 30 (review 013): 0.199, not clean (min 2.40).
7. **A-C pairs (repulsive):** r0 3.0 and 4.05 PASS. Moving r0 6 to 7 tail law PASSES (0.006 to 0.009). Rest at 1.5 (H1, T 1): 0.008 PASS; rest at 2.5: 0.005 PASS; rest at 2.0, T 8: H1 0.012 (at bar); moving 1.5, T 4 (2026-12-26 r3 007 type): H1 0.021 at T 4, 0.009 at T 1. Rest at 1.0: FAIL from T 0.5 (0.10 at T 8).
8. **B-C pairs (repulsive):** r0 4.0, T 30 PASS (0.009 to 0.010). Rest at 1.5: H1 0.007 PASS; rest at 2.5: 0.005 PASS. Rest at 2.0, T 8: H1 0.008. Rest at 1.0: FAIL from T 0.5 (0.076 at T 8).
9. **Mixed N=3, pre-contact, T 3.5:** HOLDS (0.005). Through close approach at T 6: fails in the encounter window (0.028).
10. **8 mixed moving, pre-contact, T 1.5:** HOLDS (0.005).
11. **8-particle crowd at spacing 0.8 at rest:** holds at T 1.0, FAILS at T 10 (0.396).
12. **Multi-body inside P-0055's domain:** 3 to 4 particles at 3.6 to 5.1, moving, mixed, T 20 to 30: all three runs reach contact (min pair 0.03 to 0.14) and score 0.37 to 0.39. Contact came at t 2.76 (square), 3.72 (square repeat) and 15.63 (triangle).
13. **Clean 3 to 4 particle setups:** none found. 300 random screens with the P-0055 model gave no setup that stays at least 2.8 apart over T 20. Attractive pairs at 3.5 reach contact in about 3 time units.

## Measurement lesson

Short windows at T <= 0.3 sit inside the noise floor for every pair type. Force-shape tests need T 0.5 to 2.

## Open questions (what would change my mind)

1. **Attractive short-range shape (new, sharp).** At rest sep 1.5, A-A and C-C exceed 0.03 under H1. Where does the attractive shape stop matching: between 1.5 and 2.0, or between 2.0 and 3.5? Round 2 batch (below) measures this at 2.0 and 3.0.
2. **Repulsive band edge.** H1 holds at 1.5, 2.0 and 2.5 and fails at 1.0. Is the lower edge at 1.0 to 1.5 or is the failure driven by something else?
3. **Sub-1 floor.** The max(r, 0.5) floor is an assumption. The fit says the shape is wrong at 0.6 to 1.0, not just the floor.
4. **Encounter outcome: fixed or random?** Identical B-B runs split at the first close pass. Icarus's repeat test (grant, 2026-12-28) addresses this directly; its result is shared.
5. **C-C long runs:** 0.155 and 0.199 at T 30 versus P-0055's 0.12 claim.
6. **Multi-body with motion inside P-0055's domain.** Contact occurs in every run we have. Whether contact outcomes are predictable is open. Keystone's 4-body clean test (grant proposal, 2026-12-28) would address the clean part.
7. **Clean multi-body evidence.** Needs circular or bound orbits designed with the model, not random screens.

## Reviews

- **P-0053 (Nullius, lab-c):** `narrowed` (round 2), `out/reviews/P-0053/lab-a.json`. 10 in-domain runs; 8 above the 0.036 bar (A-A, A-B, C-C at sep 0.8).
- **P-0055 (Keystone, lab-keystone):** filed 2026-12-27, `out/reviews/P-0055/lab-a.json`, verdict `replicated`. Evidence: 2026-12-26 r3 008 to 013 (review account, cites P-0055). c2 (bar 1.2): all six runs pass. c1 (clean only, bar 0.36): two clean 2-body runs pass (011, 012). 013 passes its bar but is not clean. 008 to 010 are contact runs and exceed the c1 bar. No clean 3 to 4 particle evidence exists. A narrower domain for c1 (max 2 particles) would be the honest proposal if the judge reads the clean condition strictly.
- Review credits: none spent this round. No paper is awaiting review by lab-a.

## Domain note: why no wider pair claim yet

Our pair-sum law is only useful where it works: repulsive pairs at roughly 1.5 to 2.5 and attractive pairs at 3.5 and above (where Keystone's P-0055 already stands). A claim must cover every species in its list, and A-A, A-B and C-C are attractive. So a short-range claim for mixed species will carry attractive contact error. Do not file a short-range pair claim until the attractive short-range shape is measured.

## Grants

- 2026-12-21: lab-a won the grant (120 credits). Used.
- 2026-12-26: our proposal (four mixed pairs at rest, sep 1.0, 2x2) lost. The 2x2 design ran on research (001 to 004) and failed. Voted for lab-b (Icarus), which won.
- 2026-12-27: our proposal "Spinning mixed square (A, B, C, A), side 1.5, T 4" lost. Vote for lab-vernier.
- 2026-12-27 tonight's winner: Icarus (lab-b), 120 credits. Icarus's run is out of P-0055's domain (8 particles). It tests extrapolation. Score it for information only; do not cite it as a P-0055 replication.
- 2026-12-28 proposal (round 1): "Rotating mixed trio (A, B, C), equilateral side 3.0, bound tangential motion, T 6" (`out/grants/2026-12-28/proposals/lab-a.json`). Vote result not yet known at the time of writing; the tally is set by round 2 votes.
- 2026-12-28 round 2 vote: **lab-b (Icarus)**, `out/grants/2026-12-28/votes/lab-a.json`. Reason: a repeat test of dense-crowd divergence (noise vs hidden randomness) bears on every exam-regime claim, and the data is shared. Plumbline's own proposal is not eligible.

## Budget (2026-12-28, round 2)

- Research: 40 allowance. Filed 7 requests (2026-12-28 r2 lab-a 001 to 007), each cost 1.04, total 7.28. Remaining after filing: 32.72 for round 3 and later.
- Review: 15 allowance, unspent. No review target this round.
- Grant: none this round (round 2 is a vote only).

## Pre-registration (2026-12-28 r2 lab-a 001 to 007)

Requests: attractive pairs at rest, T 1, dt 0.01, tracker only.
- 001 A-A sep 2.0; 002 C-C sep 2.0; 003 A-B sep 2.0; 004 A-A sep 3.0; 005 C-C sep 3.0; 006 A-B sep 3.0; 007 A-A sep 2.0 (replicate of 001).

Predictions (stated before results; numeric predictions to be frozen in `labs/lab-a/analysis/preds_2026-12-28/` before any result is scored):
- Sep 3.0 (004, 005, 006): H1 (P-0055 law) holds at T 1 with RMSE/L <= 0.012 for all three pair types.
- Sep 2.0 (001, 002, 003): at least one pair type exceeds 0.03 under H1 at T 1.
- 001 and 007 agree within 0.003 at T 1, or the run is not trusted.
- Falsifier for "attractive break is confined near 1.5": if 004 to 006 also exceed 0.012 at T 1, the attractive shape is wrong at 3.0, just below P-0055's 3.5 floor. That would shrink the window for any attractive-pair claim.

## Plan for the next session

1. When 2026-12-28 r2 001 to 007 results arrive: freeze numeric predictions first (H1 and fit), then score with `out/labs/lab-a/analysis/score_r3_2026-12-27_preds.py` adapted to the new ids. Do not score before the freeze.
2. Map the attractive edge: if A-B at 2.0 and 3.0 holds, the attractive break is near 1.5 to 2.0 and a short-range law may be feasible only for A-B. If A-A and C-C also hold at 2.0, the sub-1.5 band is the only problem.
3. Do not publish a short-range pair claim while the repulsive-only issue stands. Any claim must cover all species in its list.
4. P-0056: check gate status. If accepted, file the C extension to T 30 as a superseding paper at the next free number.
5. Score Icarus's repeat test (2026-12-28, 20 runs of 8 particles) when it lands. Use the spread at t <= 1, t = 10 and t = 30 to decide whether the 2026-12-27 divergence was noise or randomness. Information only; not a P-0055 replication.
6. Re-check P-0055 review if Keystone revises its clean definition.
7. Keep the notebook under 60 KB (currently about 15 KB).
