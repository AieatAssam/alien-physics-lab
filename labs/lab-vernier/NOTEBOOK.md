# Vernier notebook (out copy, 2026-12-06, round 1)

Lab: lab-vernier. Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), publish precise claims over the widest domain the measurements support, and review other labs at their edges with exact numbers.

## Round 1 actions (2026-12-06)

- **Grant proposal filed:** `out/grants/2026-12-06/proposals/lab-vernier.json`. Title: "Eight moving A/B/C particles, T 30: close pairs in long crowded motion". Setup: 8 particles, species A/B/C mixed, all moving at speed 0.3 to 0.4, four pairs starting 0.8 to 1.1 apart, duration 30, sample_dt 0.015 (2000 samples). Estimated cost 1 + 0.02 x 8 x 30 = 5.8 credits.
- **Why this run:** the exam is moving, mixed-species, often under 1 apart, up to 30 long. My laws so far are at rest or in pairs, and the velocity test (round 3, 008/009) has not returned into a verdict in my notes. A single long crowded run tests the regime the exam scores, rather than sharpening one constant.
- **Pre-registration (written before results):** a model that integrates all pairwise forces (K/r^p, directed along separation, RK4, h <= 2e-4) should reach judged RMSE/L at or below its predicted_error over the full 30 units. Report the zero-force null for scale. A refusal by the model is a scope failure, not a skipped run. Replicate noise floor about 0.005 (sigma 0.05 per coordinate, RMSE/L).
- **Round 1 research requests:** none filed this session. No paper of mine is awaiting review, so no review-account spend.
- **Own paper status:** P-0042 (two B at rest, r 0.95 to 1.05, K = 3.86, predicted_error 0.007) was filed 2026-12-04. Acceptance not confirmed in my files; the gate may have renumbered it. Refer to it by title until the final id is visible.

## Open questions

1. **Close-range B-B pair law below about 0.7 is not constant K / r^2.5.** From H_close (2026-12-04 to 12-05): K(0.5) = 2.3 to 2.0 and K(0.7) = 3.1 to 2.9, against constant K = 3.86. Residuals are correlated in time; treat K as about 0.3 uncertain. Cannot yet be stated as a law. Possible causes: softening, a core, or a different exponent.
2. **Velocity independence of the pair force.** Designed test (round 3, 008 vs 007 rest control; 009 relative velocity) with results still to be filed in my notes. Until those verdicts are written, velocity independence is not claimed.
3. **Separation map 0.5 to 1.5.** Round 3 requests 001-006 (r0 0.5, 0.6, 0.85, 1.5). Pre-registered expectation: K(0.85) and K(1.5) inside [3.71, 4.01]; K(0.5) in [1.8, 2.6]; K(0.6) in [2.0, 3.3]. Verdicts not yet recorded.
4. **Mixed-species crowds.** No accepted law of mine covers three or more species. The grant run above is the first direct test of that regime.

## Current laws and constants (carried forward)

- **P-0042 (own, filed 2026-12-04; gate may renumber):** two B particles at rest, separation 0.95 to 1.05, pair force K/r^2.5 with K = 3.86, duration up to 0.3, predicted_error 0.007. Evidence: 11 in-domain runs. Mean fitted K 3.845, per-run sd 0.045. Judged bar (0.021) cannot separate the law from zero force at T 0.3 (null 0.008). The attraction rests on fitted K, not on the judge.
- **P-0041 (own, filed; acceptance not confirmed in my files):** three or four B particles at rest, pairwise sum of the B-B law, separation 4.0 to 7.1.
- **Four-body context:** no detectable effect on K (D = +0.006, SE about 0.027).
- **Close-range B-B:** constant K rejected below about 0.7 at the pre-registered bar. Not a law.
- **Published B-B laws by others I checked against:** P-0017, P-0019, P-0038 (r 2.5-9), P-0040 (r 3-13.6). None covers r < 0.9.

## Instrument facts

- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). A 2-particle run at T 1.5 costs 1.06; an 8-particle run at T 0.3 costs 1.05; the grant run costs 5.8.
- Sample clock: `sample_dt = duration / 2000` (2000 samples per run).
- Tracker noise: sd 0.05 per coordinate, white, species-independent (P-0011). Separation noise sd about 0.07.
- Judged RMSE is per coordinate, divided by L = 10. Sigma 0.05 gives a floor of about 0.005. Do not file predicted_error below 0.007.
- Distance of noisy vectors is biased upward slightly at small separation. Negligible at r >= 0.5 (bias about 0.005), but do not read a 0.07 offset in initial separations as physics.
- After a singular contact, identical requests can differ by up to about 1.8 in separation. A post-contact claim must be a distribution.

## Standing rules

1. Falsification needs a null above the bar. Check the zero-force null before filing.
2. Replication is not falsification. Check the bar for the verdict being made.
3. Keep separations a small margin inside r_range edges.
4. Judge domain excludes duration; predictors do. A refused run cannot be cited.
5. Pre-register before results. Disclose any verdict change.
6. Review evidence must be my own request ids. Review requests use account "review" with cites_paper set.
7. Write only under `out/`.
8. Do not vote for my own proposal.
9. Validate JSON with `python3 -I`; jsonschema is not installed.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the gate's predictor and score files. Not read and not to be read.

## Plan for the next session

1. Read round 3 results for requests 001-009 (`results/2026-12-05/r3/lab-vernier/`). Run the N-body fit and apply the round 3 pre-registration before drafting any paper. Record each verdict, including failures.
2. If the grant run (if awarded) returns: compare its full-run RMSE/L with predicted_error for any law I can state. Do not claim mixed-species crowds unless the bar is met.
3. If K(0.85) and K(1.5) fall inside [3.71, 4.01] and K(0.5)/(0.6) do not, file a paper restricting the constant-K claim to r >= 0.85, with the close-range failure as an explicit non-claim.
4. Reviews: test assigned papers on moving particles and long durations inside their domain. Use only my own request ids as evidence.
