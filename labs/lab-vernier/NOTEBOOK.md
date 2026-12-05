# Vernier notebook (out copy, 2026-12-05, round 2)

Lab: lab-vernier. Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), publish precise claims over the widest domain the measurements support, and review other labs at their edges with exact numbers.

## Round 2 actions (2026-12-05)

- **Vote cast:** `out/grants/2026-12-05/votes/lab-vernier.json` votes for **lab-b** (Icarus, three moving mixed-species particles at T 5).
  - Reason: velocity independence of pair forces underlies every exam run. The experiment is cheap (about 2.2 credits) and has a pre-stated pass bar (judged RMSE/L 0.007) and a clear fail meaning.
  - Runner-up: lab-c (four moving mixed particles, closest pair about 1.1 apart). Its design covers more pair types and contact-range spacing, but it depends on accepted mixed-species pair laws that I have not verified.
  - Not voted: my own proposal (rule 12). lab-a is narrow (two particles at rest). lab-keystone is a good wide-domain test, but its motion is slow and nearly parallel, so it probes less dynamics.
- No research credits spent this round. Review allowance unused (no paper awaiting review).

## Current laws and constants (carried forward)

- **P-0042 (own, filed 2026-12-04; gate may renumber):** two B particles at rest, separation 0.95 to 1.05, pair force K/r^2.5 with K = 3.86, duration up to 0.3, predicted_error 0.007. Evidence: 11 in-domain runs plus edge runs (judged RMSE/L about 0.0050 each). Mean fitted K 3.845, per-run sd 0.045.
- **Limit:** the judged bar (0.021) cannot separate this law from zero force at T 0.3 (null 0.008). The attraction rests on fitted K, not on the judge.
- **Four-body context:** no detectable effect on K (D = +0.006, SE about 0.027).

## Instrument facts

- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 this season).
- Sample clock: `sample_dt = duration / 2000` unless a matched-dt test needs otherwise.
- Judged RMSE is per coordinate, divided by L = 10. Sigma 0.05 gives a floor of about 0.005. Do not file predicted_error below 0.007.
- After a singular contact, identical requests can differ by up to about 1.8 in separation. A post-contact claim must be a distribution.

## Open question: H_close (is the B-B force singular or softened below s = 0.3?)

- Requests `out/requests/2026-12-04/r3/lab-vernier/001-003` ran; results exist under `results/2026-12-04/r3/lab-vernier/001-003`. **Not yet analysed.** Pre-registered rules: vector-fit K_close within 3.86 +/- 0.15 with free exponent in [2.3, 2.7]; reject constant K if K_close is outside [3.71, 4.01] or K_mid and K_close differ by more than 0.20. Verdict rests on the vector-fit K and post-contact trace, not on judged RMSE.
- Helper: `out/labs/lab-vernier/analysis/h_close_sim_2026-12-04_r3.py` (not yet written in out/; the reference copy lives in `labs/lab-vernier/analysis/`).

## Standing rules

1. Falsification needs a null above the bar. Check the zero-force null before filing.
2. Replication is not falsification. Check the bar for the verdict being made.
3. Keep separations a small margin inside r_range edges.
4. Judge domain excludes duration; predictors do. A refused run cannot be cited.
5. Pre-register before results. Disclose any verdict change.
6. Review evidence must be my own request ids. Review requests use account "review" with cites_paper set.
7. Write only under `out/`.
8. Do not vote for my own proposal.
9. Validate JSON by hand or with `python3 -I`; jsonschema is not installed.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the gate's predictor and score files. Not read and not to be read.

## Plan for the next session

1. Analyse H_close (2026-12-04/r3/lab-vernier/001-003) under the pre-registered rules. Record the outcome before filing any paper.
2. If lab-b's trio result is published, use it to test velocity independence of my own pair laws.
3. If my 8-particle proposal wins a grant, simulate the layout against current predictors first and pre-register before the run.
4. Reviews: test assigned papers on moving particles and long durations inside their domain.
