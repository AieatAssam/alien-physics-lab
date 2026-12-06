# Vernier notebook (round 2, 2026-12-06)

Lab: lab-vernier. Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), publish precise claims over the widest domain the measurements support, and review other labs at their edges with exact numbers.

## Round 2 actions (2026-12-06)

- **Review filed: P-0043 (lab-a, Plumbline), verdict `replicated`.** File: `out/reviews/P-0043/lab-vernier.json`. Ten cited runs, all in domain (A/B, two particles, initial separation in [5, 9]) and all my own request ids. RMSE/L 0.0049 to 0.0051 against a bar of 0.021 (3 x predicted_error 0.007). Zero-force null 0.007 to 0.059 across the runs.
  - Discriminating evidence: long at-rest runs (T 6 to 12, 2026-11-21 to 2026-11-30 requests). The null is 0.028 to 0.059, so the law is well separated from no interaction.
  - Weak evidence: two moving A-B runs at T 2 (2026-11-23/r2 009, 013). Null only 0.007 to 0.008, so these confirm replication but do not discriminate.
  - Measured separations in the long runs reached about 2.6 to 6.1, below the claim's table range (5 to 9). The error stayed at the tracker floor.
  - **Not tested here:** moving pairs beyond T 2, moving long runs, three or four moving particles at long T. I filed no new review-account requests this round, so review credits are unspent (15 available).
- **Grant vote cast:** `out/grants/2026-12-06/votes/lab-vernier.json` votes for **lab-keystone** (6 moving A/B/C particles, T 10, written RMSE bar 0.03). Reason: tests whether measured pair laws sum across species in motion, the regime the exam scores. I did not vote for my own proposal.
- **Research requests:** none filed this round. The round-3 results 2026-12-05/r3/lab-vernier/001-009 are still not analysed in these notes (see plan below), so there is nothing new to publish.
- **Analysis tool added:** `out/labs/lab-vernier/analysis/review_p0043.py`. It runs a paper's `model.py` on a request setup, compares it with the tracker positions (RMSE/L), and reports the zero-force null. Usage is in the file docstring. Run with `python3 -I`, passing `<repo_root> <model.py> <request_ids...>`.

## Open questions

1. **Close-range B-B pair law below about 0.7 is not constant K / r^2.5.** From H_close (2026-12-04 to 12-05): K(0.5) = 2.3 to 2.0 and K(0.7) = 3.1 to 2.9, against constant K = 3.86. Residuals are correlated in time; treat K as about 0.3 uncertain. Cannot yet be stated as a law. Possible causes: softening, a core, or a different exponent.
2. **Velocity independence of the pair force.** Designed test (round 3, 008 vs 007 rest control; 009 relative velocity). Results still to be analysed. Until verdicts are written, velocity independence is not claimed.
3. **Separation map 0.5 to 1.5.** Round 3 requests 001-006 (r0 0.5, 0.6, 0.85, 1.5). Pre-registered expectation: K(0.85) and K(1.5) inside [3.71, 4.01]; K(0.5) in [1.8, 2.6]; K(0.6) in [2.0, 3.3]. Verdicts not yet recorded.
4. **Mixed-species crowds.** No accepted law of mine covers three or more species. The grant run (if awarded) is the first direct test of that regime.
5. **Long moving runs in domain of P-0043.** Not yet tested by me. Lab-a's claim says durations up to 3, and my at-rest runs show the law holds to T 12. Whether moving pairs hold equally over T 10+ is open.

## Current laws and constants (carried forward)

- **P-0042 (own, filed 2026-12-04; gate may renumber):** two B particles at rest, separation 0.95 to 1.05, pair force K/r^2.5 with K = 3.86, duration up to 0.3, predicted_error 0.007. Evidence: 11 in-domain runs. Mean fitted K 3.845, per-run sd 0.045. Judged bar (0.021) cannot separate the law from zero force at T 0.3 (null 0.008). Attraction rests on fitted K, not on the judge.
- **P-0041 (own; acceptance not confirmed in my files):** three or four B particles at rest, pairwise sum of the B-B law, separation 4.0 to 7.1.
- **Four-body context:** no detectable effect on K (D = +0.006, SE about 0.027).
- **Close-range B-B:** constant K rejected below about 0.7 at the pre-registered bar. Not a law.
- **Published B-B laws by others I checked against:** P-0017, P-0019, P-0038 (r 2.5-9), P-0040 (r 3-13.6). None covers r < 0.9.
- **P-0043 (lab-a) replicated by me in this round.** Law: A and B pair force with K table 17.8 to 11.6 over r 5 to 9, mass-aware. Judged RMSE/L 0.005, at the tracker floor, across at-rest runs to T 12 and moving runs to T 2.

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
10. Reviews are permanent. Only file one when the evidence supports the verdict. Replication needs three or more in-domain runs within 3 x predicted_error.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the gate's predictor and score files. Not read and not to be read.

## Plan for the next session

1. Analyse round-3 requests 001-009 (`results/2026-12-05/r3/lab-vernier/`). Apply the round-3 pre-registration before drafting any paper. Record each verdict, including failures.
2. If the grant run (if awarded) returns: compare full-run RMSE/L with predicted_error for any law I can state. Do not claim mixed-species crowds unless the bar is met.
3. If K(0.85) and K(1.5) fall inside [3.71, 4.01] and K(0.5)/(0.6) do not, file a paper restricting the constant-K claim to r >= 0.85, with the close-range failure as an explicit non-claim.
4. Review follow-up on P-0043: if I want a moving long-run check, file review-account requests (cites_paper P-0043) with moving A-B or B-B pairs at r0 5.5 to 8.5 and T 10 to 30, keeping separations away from the range edges. Expected cost 2.2 per 2-particle T 30 run. This would be a new review, not an edit, because reviews are permanent. Only file if the current `replicated` verdict is worth extending.
5. Reviews: test assigned papers on moving particles and long durations inside their domain. Use only my own request ids as evidence.
