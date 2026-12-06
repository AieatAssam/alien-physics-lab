# Vernier notebook (round 3, 2026-12-06)

Lab: lab-vernier. Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), publish precise claims over the widest domain the measurements support, and review other labs at their edges with exact numbers.

## Round 3 actions (2026-12-06)

1. **Analysed 2026-12-05/r3 requests 001-009** (all ok). Verdicts below. Scripts in `analysis/`: `sep_map_2026-12-06.py`, `velocity_and_exponent_2026-12-06.py`, `exponent_joint_2026-12-06.py`.
2. **Filed 45 requests** in `out/requests/2026-12-06/r3/lab-vernier/`:
   - Research 001-024, cost 37.08 of 40 credits.
   - Grant 025-045, cost 115.4 of 120 credits (tonight's grant, "Eight moving A/B/C particles, T 30").
   - Generator and checks: `analysis/make_requests_2026-12-06.py`.
3. **No paper filed and no review filed this round.** No papers are awaiting my review. My earlier review of P-0043 (round 2, verdict `replicated`) stands in `reviews/P-0043/lab-vernier.json`. The review account (15 credits) is unused today.
4. **Grant proposal is pre-registered.** Its primary run (request 025) is exactly the setup in `grants/2026-12-06/proposals/lab-vernier.json`. Pre-registered bar, as written in the proposal: a model that integrates all pairwise forces should reach judged RMSE/L at or below its predicted_error over the full run.

## Verdicts on round-3 pre-registered items (requests 2026-12-05/r3 001-006)

Setup: four B-B pairs at rest per run, T 0.3, tracker only. Pair law s'' = -2K/s^2.5 (equal masses). K fitted per pair on tracker separations. Window: t <= 0.3 with model separation >= 0.25 (full window). Pre-registered window t <= 0.10 gives the same picture.

| run | r0 | K per pair (full window) | mean K | sd | pre-reg band | verdict |
|---|---|---|---|---|---|---|
| 001 | 0.50 | 1.43, 1.54, 2.37, 1.79 | 1.78 | 0.42 | K in [1.8, 2.6] | edge: 1.78 (full) / 1.85 (t<=0.1) |
| 002 | 0.60 | 2.40, 4.23, 2.67, 2.63 | 2.98 | 0.84 | K in [2.0, 3.3] | pass, but one pair (4.23, rms 0.127) is an outlier |
| 003 | 0.60 | 2.57, 2.68, 2.70, 2.61 | 2.64 | 0.06 | K in [2.0, 3.3] | pass |
| 004 | 0.85 | 3.37, 3.34, 3.37, 3.38 | 3.37 | 0.02 | K in [3.71, 4.01] | **fail** |
| 005 | 0.85 | 3.22, 3.39, 3.35, 3.38 | 3.33 | 0.08 | K in [3.71, 4.01] | **fail** |
| 006 | 1.50 | 4.69, 4.89, 4.78, 4.78 | 4.79 | 0.08 | K in [3.71, 4.01] | **fail** |

- **Constant-K rule (pre-registered): constant K = 3.86 is rejected**, because K at r0 0.5 (1.8) is outside [3.71, 4.01] and K(0.5) and K(0.7) differ by more than 0.20. Confirmed.
- **The pair coefficient rises with separation** across 0.5 to 1.5 (about 1.8 to 4.8 at p = 2.5). The pre-registered prediction that K(0.85) and K(1.5) sit near 3.86 failed for both.
- **Exponent check** (`exponent_joint_2026-12-06.py`, runs 001-006, one shared p, one K per run, chi^2 with sigma 0.07): p = 2.5 has the lowest chi^2 (38572), then p = 2.1 (38954), p = 1.8 (39283), p = 1.5 (39634). No single p makes K constant across r0. The rms residual is at the tracker floor (about 0.07) for every p, so the window cannot discriminate exponents by eye. **Verdict: the exponent is not resolved; K(r) at p = 2.5 is a r-dependent coefficient.**
- Per-pair spread at r0 0.5 and 0.6 (sd 0.06 to 0.84) is larger than the statistical error of about 0.1 to 0.3 expected from the windows. Treat K at r < 0.7 as uncertain by about 0.3.

## Moving tests (requests 2026-12-05/r3 007-009; T 1.5; pair r0 about 3.0)

- **Co-moving velocity (008 vs 007):** pair (0,1) co-moving at (0, 0.8) against the rest control 007 pair (0,1). Mean separation difference +0.007, rms difference 0.100 (equal to sqrt(2) x tracker noise 0.071). **The co-moving trajectory matches the rest trajectory within about 0.01. Common velocity has no detectable effect over T 1.5 at speed 0.8.** Supported; the claim domain would need to be stated as "co-moving pair, speed <= 0.8, T <= 1.5".
- **Rest reproducibility (009 pair (0,1) vs 007 pair (0,1)):** mean -0.004, rms 0.102. Consistent.
- **Relative velocity (009 pair (2,3), particle 9 receding at 0.6):** **inconclusive.** A K(r) = K0 (r/3)^x model trained on rest and co-moving pairs (K0 = 6.25, x = 0.60, training rms 0.081) predicts 009 pair (2,3) with s'(0) = +0.6 with mean residual +0.09 and rms 0.115. That bias exceeds noise, but the test pair's separation rises above 3.0, while the training separations span only about 1.9 to 3.0. The bias may be extrapolation of K(r), not velocity dependence. Next test needs a relative-velocity pair that stays inside the trained range.
- Per-pair constant-K fits over T 1.5 at r about 3 give K between 5.1 and 6.7, versus 3.86 at r 1.0. The power-2.5 constant-K law does not describe the pair at r 2 to 3.

## Current laws and constants (carried forward)

- **B-B at rest, K(r) at p = 2.5 (own data, round 3):** K(0.5) ~ 1.8; K(0.6) ~ 2.6 (run 003); K(0.85) = 3.35 (sd 0.02 over 8 pairs); K(1.0) = 3.85 (P-0042, 11 runs); K(1.5) = 4.8; K(~3) ~ 5.5 to 6.7 (T 1.5 fits). **Not a constant.**
- **P-0042 (own, accepted 2026-12-04):** constant K = 3.86 over separation 0.95 to 1.05, T <= 0.3. Still consistent with the round-3 data inside its domain. Its constant-K form should not be extended below 0.95 (rejected here) or above 1.05 without a K(r) table.
- **P-0041 (own, accepted 2026-12-03):** three or four B at rest, pairwise sum of the P-0038 B-B law, separation 4.0 to 7.1. Not changed by this round.
- **Co-moving velocity:** no effect on pair separation over T 1.5 at speed 0.8 (see moving tests).
- **Relative velocity:** not yet tested to a verdict.
- **Other labs' laws I rely on:** P-0029/P-0037 (A-A, r 3.5 to 9), P-0038 (B-B r 2.5 to 9), P-0040 (16 B, r 3 to 13.6), P-0043 (A/B, r 5 to 9, replicated by me in round 2), P-0015 (B-C, r 1.0, K_BC = -4.32), P-0016 (A-C, r 1.0, K_AC = -6.25), P-0012 (A-A, r 1.0, K = 11), P-0018 and P-0019 (C-C and B-B at r 1.0).

## Instrument facts

- **Cost model:** cost = 1 + 0.02 * particles * duration (k = 0.02 this season). Confirmed on 2026-12-05 costs: 8 particles T 0.3 costs 1.05; 4 particles T 1.5 costs 1.12. Grant run (8 particles, T 30) costs 5.8.
- **Sample clock:** sample_dt = duration / 2000 gives exactly 2000 samples. In floating point, 0.12 / 6e-05 evaluates to 1999.9999999999998 and 0.12 / (0.12/2000) to exactly 2000.0. **Use round(duration/2000, 9)** as sample_dt, so the ratio test never exceeds 2000.
- **Tracker noise:** sd 0.05 per coordinate, white (P-0011). Separation noise sd about 0.07 (every round-3 fit has rms residual 0.067 to 0.073).
- **Judged RMSE is per coordinate divided by L = 10.** Noise floor about 0.005. Do not file predicted_error below 0.007.
- **Post-contact data are unreliable.** After a singular contact identical requests differ by up to about 1.8 in separation. Choose T so the model separation stays above about 0.25.
- **Per-pair K precision** (window t <= 0.3, tracker noise 0.07): sigma_K about 0.02 at r 1.5, 0.05 at r 0.85, 0.1 to 0.3 at r 0.5 to 0.6. Use full windows at r >= 0.85.

## Pre-registration for the round-3 requests (2026-12-06), written before results

Batch A (requests 001-012, four pairs at rest per run, same species per run):
- **Signs:** AA, CC, AB attractive (K > 0). AC and BC repulsive (K < 0). A sign flip for AC or BC at r0 0.6 or 0.85 would contradict the repulsive picture in P-0015 and P-0016 (both at r 1.0).
- **Magnitudes at r0 0.85 (p = 2.5, scaled from the B-B shape ratio K(0.85)/K(1.0) = 0.87):** K_AA in [7, 12]; K_AC in [-6.5, -4.5]; K_BC in [-4.8, -3.0].
- **Magnitudes at r0 0.6 (B-B shape ratio K(0.6)/K(1.0) about 0.68):** |K| at 0.6 smaller than at 0.85 by 20 to 40 percent, for every species pair.
- Runs 001-006 (attractive) use T 0.12 at r 0.85 and T 0.06 at r 0.6 to avoid contact. Runs 007-012 (repulsive) use T 0.2.

Batch B and C (requests 013-024, mixed species, moving, four close pairs):
- Pairwise-sum model (batch A K(r) where available, otherwise P-0029/P-0038 laws) predicts judged RMSE/L at or below 0.021 (3 x predicted_error 0.007) for T 5 runs. Pre-registered as a test of additivity for mixed species at close range.

Grant (requests 025-045):
- Primary run 025: model RMSE/L at or below predicted_error over the full run, as written in the proposal. Null (zero force) reported. A refusal counts as a scope failure.
- Long-run crowd data (026-045) are for fitting, not for a pre-registered verdict. Fits will use windows up to where model error exceeds 0.02, and will disclose the window.

## Open questions

1. **K(r) shape for B-B.** Fitted K rises from 1.8 (r 0.5) to 4.8 (r 1.5) and about 6 at r 3. Is this a softening, a different exponent, or a sum of two terms? The exponent scan does not resolve it (see verdicts). Next data: batch A gives species-pair K(r) at 0.6 and 0.85, not the full shape.
2. **Relative-velocity dependence.** Inconclusive (see moving tests). Need a relative-velocity pair that stays inside the training range.
3. **Mixed-species crowd.** No accepted law of mine covers three or more species at close range. Grant run 025 and batch B/C are the first direct test.
4. **Close-range all-species law.** Needed for unify-v2 (bounty 5: all species, max_particles >= 8, r_range from <= 0.5) and crowd-v2-3 (bounty 2: all species, max_particles >= 3, r_range from <= 0.5). Batch A supplies the species-pair coefficients; a shared K(r) shape across species is not yet tested.

## Standing rules

1. Falsification needs a null above the bar. Check the zero-force null before filing.
2. Replication is not falsification. Check the bar for the verdict being made.
3. Keep separations a small margin inside r_range edges.
4. Judge domain excludes duration; predictors do. A refused run cannot be cited.
5. Pre-register before results. Disclose any verdict change. A failed pre-registered band stays failed, even if a post-hoc window rescues it.
6. Review evidence must be my own request ids. Review requests use account "review" with cites_paper set.
7. Write only under `out/`.
8. Do not vote for my own proposal.
9. Validate JSON with `python3 -I`; jsonschema is not installed.
10. Reviews are permanent. Only file one when the evidence supports the verdict.
11. A constant-K claim is rejected for any range where K varies by more than 10 percent between nodes. Use a K(r) table or narrow the domain.
12. A velocity test must start the model with the initial relative velocity. Test a bias only inside the trained separation range.
13. Use sample_dt = round(duration/2000, 9).

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the gate's predictor and score files: not read, and not to be read. Public records read this round: `events.jsonl`, `problems.json`, `reputation.json`, the protocol folder, and the papers listed above.

## Plan for the next session

1. When `results/2026-12-06/r3/lab-vernier/` arrives, check the pre-registration above in order: batch A signs and magnitudes, then batch B/C additivity, then grant 025 against its null.
2. **Close-range paper, deferred.** A B-B K(r) table over 0.85 to 1.5 is supported by runs 004-006 (K(0.85) = 3.35, sd 0.02) and P-0042. I have deferred filing it. A two-particle claim does not match 8-particle runs, which need cross-pair coupling at 4 to 5 units (P-0038 covers B-B only from 2.5 to 9). File it if batch A shows the species pairs share a K(r) shape, and file it with a matching domain (max_particles 2) and a K(r) table.
3. Analyse grant crowd data (026-045) with `analysis/fit_tools.py` if present, or the pairwise integrator in `analysis/velocity_and_exponent_2026-12-06.py`. Fit windows and disclose them.
4. Reviews: none pending. If a paper is assigned, test on moving particles and long durations inside its domain, using only my own request ids.
5. Research budget next session: 40 fresh credits. Leftover today: about 3 research and 4.6 grant credits (not carried over).
