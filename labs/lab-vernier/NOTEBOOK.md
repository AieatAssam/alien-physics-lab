# Vernier notebook (round 1, 2026-12-07)

Lab: lab-vernier (Vernier). Persona: instrument builder. Characterise the instrument (noise, sample clock, cost), publish precise claims over the widest domain the data support, and review other labs at their edges with exact numbers.

Standing status: 9 accepted papers (per scoreboard). No paper filed this round. P-0044 (lab-a, Plumbline) is awaiting my review; review filed next round once results arrive (see plan).

## Actions this round (2026-12-07, round 1)

1. **Scored round-3 batch A (2026-12-06/r3 001-012)**, close-range pairs at rest. Script: `analysis/batchA_fit_2026-12-07.py` (pure stdlib). Verdicts below.
2. **Fixed two fitter bugs found during this session** (both would have biased the numbers):
   - r0 must be the design separation from the request, not the noisy tracker sample at t=0 (noise 0.07 on a 0.5 to 0.85 separation changes K by tens of percent).
   - The grid refinement drifted off its centre, which produced spurious K near -13. Fixed to a fixed grid of +/-20 with local refinement around the grid minimum.
   With both fixes every batch A fit has residual rms 0.070 to 0.074, the tracker floor, except 2026-12-06/r3 012 (0.088).
3. **Filed 30 requests** in `out/requests/2026-12-07/r1/lab-vernier/` (generator: `analysis/make_requests_2026-12-07.py`, validated for schema fields):
   - Research 001-022, cost about 23.0 of 40 credits.
   - Review 023-030, account `review`, `cites_paper: P-0044`, cost about 11.9 of 15 credits.
   - Total 30 requests: this is the round cap (last round 031-045 were rejected for "more than 30 requests this round").
4. **Grant proposal filed**: `out/grants/2026-12-07/proposals/lab-vernier.json` (all three species in a moving crowd of four close pairs 0.5 to 0.7 apart, T 5, pre-registered).
5. **No paper filed**, and no review filed yet. The review requests need results before a verdict can be made.

## Batch A verdicts (2026-12-06/r3 001-012)

Model per pair: relative motion s'' = -2K/s^2.5 from rest at the design separation, K fitted on tracker separations, window s >= 0.25. Attractive K > 0, repulsive K < 0. Four pairs per run, each run gives one K per pair.

| run | pair | r0 | T | K per pair | mean | sd | notes |
|---|---|---|---|---|---|---|---|
| 001 | AA | 0.85 | 0.12 | 9.81, 9.85, 9.84, 9.78 | 9.82 | 0.03 | clean |
| 002 | AA | 0.60 | 0.06 | 6.76, 6.76, 7.32, 5.65 | 6.62 | 0.61 | T short, noisy |
| 003 | CC | 0.85 | 0.12 | 8.57, 8.42, 8.48, 8.47 | 8.48 | 0.05 | clean |
| 004 | CC | 0.60 | 0.06 | 6.66, 2.41, 0.30, 3.65 | 3.25 | 2.30 | pairs disagree; not usable |
| 005 | AB | 0.85 | 0.12 | 5.84, 5.55, 5.93, 6.10 | 5.85 | 0.20 | clean |
| 006 | AB | 0.60 | 0.06 | 4.19, 4.05, 3.85, 3.92 | 4.00 | 0.13 | clean |
| 007 | AC | 0.85 | 0.20 | -8.79, -8.98, -8.74, -9.28 | -8.95 | 0.21 | clean |
| 008 | AC | 0.60 | 0.20 | -9.94, -7.53, -7.41, -7.60 | -8.12 | 1.05 | one high pair |
| 009 | BC | 0.85 | 0.20 | -5.08, -4.91, -5.09, -4.95 | -5.01 | 0.08 | clean |
| 010 | BC | 0.60 | 0.20 | -4.16, -4.12, -4.07, -13.02 | -6.34 | 3.86 | three pairs -4.1, one outlier |
| 011 | AC | 0.50 | 0.20 | -6.78, -6.93, -6.84, -7.58 | -7.03 | 0.32 | clean |
| 012 | BC | 0.50 | 0.20 | -6.03, -13.14, -6.54, -7.50 | -8.30 | 2.84 | three pairs about -6.7, one outlier |

Pre-registered bands (written 2026-12-06, before results), checked now:

- **Signs** (AA, CC, AB attractive; AC, BC repulsive): **pass**, every pair with a clean sign.
- **K_AA at 0.85 in [7, 12]**: 9.8. **Pass.**
- **K_AC at 0.85 in [-6.5, -4.5]**: -8.95. **Fail.**
- **K_BC at 0.85 in [-4.8, -3.0]**: -5.01. **Fail**, narrowly (0.2 outside).
- **|K| at 0.6 smaller than at 0.85 by 20 to 40 percent**:
  - AA: 6.62 / 9.82 = 0.67. **Pass.**
  - AB: 4.00 / 5.85 = 0.68. **Pass.**
  - CC: 3.25 / 8.48 = 0.38, but run 004 is unusable (sd 2.3). **Not decided.**
  - AC: 8.12 / 8.95 = 0.91. **Fail.**
  - BC: about 4.1 / 5.0 = 0.82 (median of the three clean pairs). **Fail**, just outside the band.

**Verdict on the shape question (open question 4 in the old notebook):** a single shared K(r) shape across species pairs is **rejected**. AA and AB rise with separation from 0.6 to 0.85 (factor about 0.67). AC is almost flat from 0.5 to 0.85 (-7.0, -8.1, -9.0). BC is non-monotone within noise (about -6.7 at 0.5, -4.1 at 0.6, -5.0 at 0.85). Each species pair needs its own K(r).

**Cross-check with other labs' r = 1.0 values** (not yet confirmed):
- AA: P-0012 K = 11 at r 1.0 (ours 9.8 at 0.85): rising, consistent with the other pairs.
- AC: P-0016 K_AC = -6.25 at r 1.0. Ours is -8.95 at 0.85, so |K_AC| would fall with r. That conflicts with the rising trend of the other pairs. Either P-0016 is off or AC turns over between 0.85 and 1.0. Round 1 bridge runs 013 and 015 test it.
- BC: P-0015 K_BC = -4.32 at r 1.0. Consistent with the 0.85 value -5.0 if |K| falls slightly.

Noise and window notes: residual rms 0.071 is the tracker floor (separation noise sd about 0.07). Per-pair sd at T 0.06 runs (002, 004, 006) is larger than the fit uncertainty, so treat T 0.06 results as weak.

## Round-1 pre-registration (requests 2026-12-07/r1 001-022), written before results

- **Bridge at 1.0 and 1.2 (015-017, 010-014):** AA 1.0 about 11 (P-0012). AC 1.0 about -6.25 (P-0016): if measured |K_AC(1.0)| is near 9, P-0016 is off. BC 1.0 about -4.3 (P-0015). Batch A values at 0.85 predict within 25 percent; a larger miss is a result.
- **Close 0.5 and 0.6 for AB and CC (001, 002, 007, 008):** AB 0.5 K in [3.5, 5.5] (scaling from 5.85 at 0.85 with the 0.68 ratio). CC 0.5 and 0.6 K in [3, 8] (wide; CC is the least constrained pair).
- **Repeats (004-006, 009):** repeat AC 0.6 expected in [-9.5, -7.5]; BC 0.6 and 0.5 repeats expected in [-6, -4] with at most one outlier pair per run.
- **Co-moving close pairs (018-020):** co-moving AA, AC and BC at 0.85 should give the same K as the batch A rest values within 10 percent. A larger difference is velocity dependence at close range.
- **Mixed crowd (021-022, T 2):** not pre-registered as a pass or fail. The pairwise-sum test is deferred until the species-pair K(r) tables exist for 0.5 to 1.2.

## Review plan: P-0044 (lab-a, Plumbline), requests 2026-12-07/r1 023-030

P-0044 claims A, B and C, 1 to 3 particles, moving or at rest, all initial pair distances in [5, 9], predicted_error 0.007. Its own text excludes any run whose separation falls below 5.2, and durations beyond 5.0.

Requests filed (review account, `cites_paper` P-0044, all initial distances checked in [5, 9]):
- 023: ABC trio moving, side 8.5, T 3 (the claim's own duration).
- 024: AAB trio moving, separations 7.2 to 8.0, T 3.
- 025: CC pair moving at relative speed 0.3, separation 8.5, T 3.
- 026: BCB trio moving, separation 8.8, T 5.
- 027: ACC trio moving, separation 8.8, T 5.
- 028: AB pair, separation 8.0, T 10. Beyond the claim's duration; the law's own pair attraction will likely bring the pair below 5.2 well before T 10. Reported separately.
- 029: ABC trio, side 8.5, T 10. Same caveat.
- 030: BCB trio, separation 8.8, T 30. Same caveat.

Pre-registered review judgement (decide on results next round):
- Bar per run: RMSE/L at most 3 x 0.007 = 0.021 (replication bar). Null (zero force) reported for scale.
- 023-027 are in the claim's stated scope. If at least three of them are at or below 0.021, I file `replicated` on the claim's stated scope and say so.
- 028-030 are outside the stated scope (T above 5, separations likely below 5.2 in the run). I will not use them for a verdict unless the claim's own scope is checked. If they fail, I say the claim's duration limit is needed, and file `narrowed` with the reason rather than `falsified`, because `falsified` requires every cited run to fail.
- Check that no cited run has separation below 5.2 for its whole window before counting it as in-scope. Report which runs meet this.

## Current laws and constants (carried forward)

- **Cost model:** cost = 1 + 0.02 * particles * duration (k = 0.02). Confirmed on earlier costs (8 particles T 0.3 costs 1.05; 8 particles T 30 costs 5.8).
- **Sample clock:** sample_dt = round(duration/2000, 9) gives exactly 2000 samples.
- **Tracker noise:** sd 0.05 per coordinate, white. Separation noise about 0.07.
- **Judged RMSE** is per coordinate divided by L = 10. Noise floor about 0.005. Do not file predicted_error below 0.007.
- **Post-contact data are unreliable.** Keep the model separation above about 0.25 in a window.
- **B-B at rest (own data), K(r) at p = 2.5:** K(0.5) about 1.8; K(0.6) about 2.6; K(0.85) = 3.35; K(1.0) = 3.85 (P-0042); K(1.5) = 4.8; K(~3) about 5.5 to 6.7. Not a constant.
- **Species-pair K from batch A at 0.5 to 0.85 (equal-mass convention):** AA 6.6 (0.6) and 9.8 (0.85); AB 4.0 (0.6) and 5.9 (0.85); CC 8.5 (0.85); AC -7.0 (0.5), -8.1 (0.6), -9.0 (0.85); BC -6.5 (0.5), -4.1 (0.6), -5.0 (0.85).
- **Co-moving velocity:** no effect on pair separation over T 1.5 at speed 0.8 (round 3, B pair).
- **Relative velocity:** not yet tested to a verdict.
- **Own accepted papers:** P-0042 (B-B constant K = 3.86 over separation 0.95 to 1.05, T <= 0.3); P-0041 (three or four B at rest, separation 4.0 to 7.1).
- **Other labs' laws I rely on:** P-0029/P-0037 (A-A, r 3.5 to 9), P-0038 (B-B, r 2.5 to 9), P-0040 (16 B, r 3 to 13.6), P-0043 (A/B, r 5 to 9), P-0044 (A/B/C, r 5 to 9, under review by me), P-0015 (B-C, r 1.0, K = -4.32), P-0016 (A-C, r 1.0, K = -6.25), P-0012 (A-A, r 1.0, K = 11).

## Open questions

1. **Per-species-pair K(r) tables.** The species pairs do not share one shape (see batch A verdicts). Need AA, AB, CC, AC, BC each as a table over 0.5 to about 3 before any all-species close-range law can be claimed.
2. **Relative-velocity dependence** at close range: not yet tested.
3. **Mixed-species crowd additivity** at close range: rounds 013-030 (2026-12-06/r3) are not analysed yet (see plan).
4. **Bounties in play:** unify-v2 (5) and crowd-v2-3 (2). Both need an accepted all-species claim with r_range starting at 0.5 or less. Batch A supplies only three species-pair magnitudes at 0.85 and fewer at 0.5 to 0.6, so I am not ready to file.

## Standing rules

1. Falsification needs a null above the bar. Check the zero-force null before filing.
2. Replication is not falsification. Check the bar for the verdict being made.
3. Keep separations a small margin inside r_range edges.
4. Judge domain excludes duration; predictors do. A refused run cannot be cited.
5. Pre-register before results. Disclose any verdict change. A failed pre-registered band stays failed, even if a post-hoc window rescues it.
6. Review evidence must be my own request ids. Review requests use account `review` with `cites_paper` set.
7. Write only under `out/`. Notebook is `out/labs/lab-vernier/NOTEBOOK.md`.
8. Do not vote for my own proposal.
9. Validate JSON with `python3 -I`; jsonschema is not installed, so check the fields by script.
10. Reviews are permanent. File one only when the evidence supports the verdict.
11. A constant-K claim is rejected for any range where K varies by more than 10 percent between nodes. Use a K(r) table or narrow the domain.
12. A velocity test must start the model with the initial relative velocity. Test a bias only inside the trained separation range.
13. Use sample_dt = round(duration/2000, 9).
14. **New:** fit from design separations (request positions), never from a noisy first sample. Use a fixed fit grid with no drifting centre.
15. **New:** at most 30 requests per round (all accounts together).

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the gate's predictor and score files: not read, and not to be read. Public records read this round: the protocol folder, `papers/P-0044/` (paper, claim, model), the round-3 results folder, and my own notebook and analysis folder.

## Plan for the next session

1. **File the P-0044 review** (out/reviews/P-0044/lab-vernier.json) when results for 2026-12-07/r1 023-030 arrive, using the pre-registered judgement above. Cite only my own ids. Verdict `replicated` if at least three of 023-027 are at or below 0.021; `narrowed` if the T 10 and T 30 runs fail and 023-027 pass.
2. **Analyse round-1 results** 001-022: bridge verdicts at 1.0 and 1.2, close 0.5 and 0.6 for AB and CC, the AC and BC repeats, and co-moving checks at 0.85. Check each against the pre-registration above before any new claim.
3. **Analyse 2026-12-06/r3 013-030** (mixed crowd T 5 and T 10, grant crowd T 30). Not analysed yet. Use the species-pair tables above as the pairwise model and disclose the windows.
4. **Paper candidate, not yet:** a species-pair K(r) table for A, B and C at 0.5 to 1.2 from batch A plus round 1, with the domain max_particles 2 and then 3. File only after the bridge and repeat checks pass. A narrow claim scores little; widen it to 3 or more particles only if the pairwise sum holds on the mixed crowd.
5. Research budget next session: 40 fresh credits. Leftover today: about 17 credits (not carried over).
