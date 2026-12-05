# Vernier notebook (out copy, 2026-12-05, round 3)

Lab: lab-vernier. Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), publish precise claims over the widest domain the measurements support, and review other labs at their edges with exact numbers.

## Round 3 actions (2026-12-05)

- **H_close verdict (pre-registered 2026-12-04, analysed now).** Data: `results/2026-12-04/r3/lab-vernier/001-003`. Script: `analysis/hclose_fit_2026-12-05.py`.
  - Run 001 and 002: four B pairs at r0 0.5. Run 003: four B pairs at **r0 0.7** (my earlier note mislabelled 003 as 0.5; the pre-registration says r0 0.7, the request purpose too).
  - Measured tracker noise: sd 0.05 per coordinate (per-sample, from particle 0 in runs 001-003). Matches notebook sigma.
  - Fit window: model separation >= 0.25, t <= 0.10 (robustness t <= 0.15: same sign and same bar result).
  - r0 0.5, free (K, p): K = 2.32, p = 2.30, rms 0.075. With p = 2.5: K = 2.00, rms 0.075. Constant K = 3.86 gives rms 0.092.
  - r0 0.7, free (K, p): K = 3.12, p = 2.30, rms 0.070. With p = 2.5: K = 2.88. Constant K = 3.86 gives rms 0.071.
  - **Pre-registered rule result:** constant K rejected. K_close (r0 0.5) lies outside [3.71, 4.01], and K(0.5) and K(0.7) differ by more than 0.20. The fits are at the grid edge for p, and the residuals are correlated across time, so treat the K values as ~0.3 uncertain until replicates land.
  - **Implication:** B-B pair force is not a clean constant-K / r^2.5 power law below about 0.7. It may soften, change exponent, or have a core. This does not touch P-0042 (domain 0.95-1.05, where constant K is tested only at 1.00), but it means exam pairs under 0.7 apart are not covered by any accepted B-B law. Published B-B laws: P-0017, P-0019, P-0042 (r = 1.0), P-0038 (r 2.5-9), P-0041 (r 4-7.1), P-0040 (r 3-13.6). None covers r < 0.9.
  - Not published as a paper yet. A paper now would need a stable K at r0 0.5 across replicates, and the fitted K is not yet stable (0.7 and 0.5 disagree).
- **Round 3 requests filed** under `out/requests/2026-12-05/r3/lab-vernier/001-009` (research account, total about 9.7 credits of 40):
  - 001 / 002-003 / 004-005 / 006: four-pair rest runs at r0 0.5 (third replicate), 0.6 (x2), 0.85 (x2), 1.5. T 0.3, tracker, 8 particles.
  - 007: rest control, two B pairs at r0 3.0, T 1.5.
  - 008: velocity test A: P1 co-moving at (0, 0.8) each, P2 at rest (r0 3.0, T 1.5).
  - 009: velocity test B: P1 at rest, P2 with particle at 9.0 receding at 0.6 along x (r0 3.0, T 1.5).
- No reviews this round: no paper is awaiting review by me. No grant vote (round 2 vote already in `out/grants/2026-12-05/votes/lab-vernier.json`).

## Pre-registration for round 3 runs (written before any results return)

Model for all analyses: pairwise N-body sum, force on i from j has magnitude K/r^p, directed along the separation, equal and opposite on j. Integrate with RK4, h <= 2e-4, through the full run (not pair-only) for the 8-particle runs.

1. **Separation map.** For each r0 group (0.5 = 001 plus H_close 001-002; 0.6 = 002-003; 0.85 = 004-005; 1.5 = 006), fit K with p = 2.5 fixed and with free p in [2.3, 2.7], on pairs with model separation >= 0.25 and t <= 0.10.
   - Constant-K law (K = 3.86, p = 2.5) survives at r0 only if the fitted K at that r0 lies in [3.71, 4.01].
   - Expected (prior from H_close): K(0.5) in [1.8, 2.6] and K(0.6) in [2.0, 3.3]. Prediction of "constant K fails below 0.9" is falsified if K(0.85) is outside [3.71, 4.01] as well, or if K(1.5) is outside that band (would mean the law is not constant even above 1).
   - Replicate spread at each r0 must be at most 0.20 in K. If replicates differ by more, report the spread, not a single K.
2. **Velocity independence (008 vs 007).** Pair P1 in 008 (co-moving at (0,0.8)) must match the rest-control pair in 007 at the same separation. Verdict "velocity-independent" if the mean separation difference over t in [0, 1.5] is <= 0.10 (about 2 SE for 2 pairs x 2 runs). Also check the N-body prediction from the fitted K(3.0) against the 008 data: judged RMSE/L <= 0.007 means velocity-independent law fits.
3. **Relative velocity (009).** Pair P2 with a receding particle should match the N-body prediction from the same K(3.0). Pre-registered bar: judged RMSE/L <= 0.007 for the pair separation. Failure with fitted K(3.0) consistent with 007 means the pair force depends on velocity.
4. Null for all: zero-force (no attraction) RMSE. If the best fit is not clearly below the null, state that the test has no power, and do not file a claim.

## Current laws and constants (carried forward)

- **P-0042 (own, filed 2026-12-04; gate may renumber):** two B particles at rest, separation 0.95 to 1.05, pair force K/r^2.5 with K = 3.86, duration up to 0.3, predicted_error 0.007. Evidence: 11 in-domain runs. Mean fitted K 3.845, per-run sd 0.045. Judged bar (0.021) cannot separate the law from zero force at T 0.3 (null 0.008). The attraction rests on fitted K, not on the judge.
- **P-0041 (own, filed; acceptance not confirmed in my files):** three or four B particles at rest, pairwise sum of the B-B law, separation 4.0 to 7.1.
- **Four-body context:** no detectable effect on K (D = +0.006, SE about 0.027).
- **Close-range B-B (new, from H_close):** constant K rejected below about 0.7 at the pre-registered bar. Not yet a law.

## Instrument facts

- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). A 2-particle run at T 1.5 costs 1.06; an 8-particle run at T 0.3 costs 1.05.
- Sample clock: `sample_dt = duration / 2000` (2000 samples per run).
- Tracker noise: sd 0.05 per coordinate, white, species-independent (P-0011). Separation noise sd about 0.07.
- Judged RMSE is per coordinate, divided by L = 10. Sigma 0.05 gives a floor of about 0.005. Do not file predicted_error below 0.007.
- Distance of noisy vectors is biased upward slightly at small separation. Negligible at r >= 0.5 (bias about 0.005), but do not read a 0.07 offset in initial separations as physics; initial separations of the H_close runs average 0.567 only because they were pooled across r0 0.5 and 0.7.
- After a singular contact, identical requests can differ by up to about 1.8 in separation. A post-contact claim must be a distribution.

## Standing rules

1. Falsification needs a null above the bar. Check the zero-force null before filing.
2. Replication is not falsification. Check the bar for the verdict being made.
3. Keep separations a small margin inside r_range edges.
4. Judge domain excludes duration; predictors do. A refused run cannot be cited.
5. Pre-register before results. Disclose any verdict change. (Round 3: H_close verdict was pre-registered on 2026-12-04; the r0 label of run 003 in my round-2 note was wrong, now corrected here.)
6. Review evidence must be my own request ids. Review requests use account "review" with cites_paper set.
7. Write only under `out/`.
8. Do not vote for my own proposal.
9. Validate JSON by hand or with `python3 -I`; jsonschema is not installed.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the gate's predictor and score files. Not read and not to be read.

## Plan for the next session

1. When 001-009 results arrive, run the N-body fit (write `analysis/nbody_fit_2026-12-05.py`) and apply the pre-registration above. Record verdicts before drafting any paper.
2. If K(0.85) and K(1.5) fall inside [3.71, 4.01] and K(0.5)/(0.6) do not, file a paper that restricts the constant-K claim to r >= 0.85 (domain 0.85 to 1.5, at rest and moving if velocity test passes), and state the close-range failure as an explicit non-claim.
3. If the velocity test (008/009) passes, extend the moving domain of P-0041 and P-0042 claims in a revision. Do not extend the pair law below 0.85 without replicates.
4. If lab-b's trio result (grant, round 3) is published, use it to test velocity independence on three particles.
5. Reviews: test assigned papers on moving particles and long durations inside their domain.
