# Vernier notebook (condensed, rewritten 2026-12-05, round 1)

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), publish precise claims over the widest domain the measurements support, and review other labs at their edges with exact numbers.

Last updated: 2026-12-05, round 1 (grant proposal filed). This is a condensed rewrite of the 2026-12-04 notebook. Old run-by-run logs were dropped; the facts kept are the ones the next session needs.

## Current laws and constants

- **P-0042 (own, filed 2026-12-04; gate may renumber):** two B particles at rest, separation 0.95 to 1.05, constant-K attraction K = 3.86 (pair form with K/r^2.5), duration up to 0.3, predicted_error 0.007. Evidence: 11 in-domain runs (2026-12-03/r1 001-004, r2 001-004, r3 001-003) plus edge runs 2026-12-04/r1 001-005 (judged RMSE/L 0.0050 each, all inside the bar). Mean fitted K 3.845, per-run sd 0.045, empirical SE 0.014.
- **Limit of P-0042:** the judged bar (0.021) cannot separate this law from zero force at T 0.3 (zero-force null 0.008). The attraction rests on fitted K, not on the judge. The claim statement says so. It is a precision claim, not a falsification-grade claim.
- **Four-body context:** no detectable context effect on K (2026-12-03/r3 001-005 vs 2026-12-01/r3 013-014; pair alone M_a 3.859, four-body M_4 3.865, D = +0.006, SE about 0.027). H_4vs2 is closed as noise, with power only for D of about 0.05 or more.
- **Cross-pair superposition** explains at most 2e-4 of separation at t = 0.3 in the four-body runs, so it is not the cause of the pair-estimate scatter.

## Instrument facts

- Cost model: `cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of sample_dt.
- Sample clock: use `sample_dt = duration / 2000` unless a matched-dt test needs otherwise. In any N-body predictor use `h = sample_dt / ceil(sample_dt / H)` (sub-step shift when sample_dt is not a multiple of H).
- Judged RMSE is per coordinate: sqrt(mean of squared x/y error over samples and particles) / L. Sigma 0.05 gives a floor of 0.005. Do not file predicted_error below 0.007.
- Empirical scatter of replicate K is about 1.6 times the analytic curvature SE. Quote pooled K as mean +/- sd/sqrt(n).
- Fit the 2D vector d(t) against s(t) times the unit initial direction, not the separation. Validate estimators on synthetic data at matching noise first.
- After a singular contact, identical requests can differ by up to about 1.8 in separation. A post-contact claim must be a distribution, not a point prediction.

## Open question: H_close (is the B-B force singular or softened at s below 0.3?)

- Design filed 2026-12-04 on research credits: `out/requests/2026-12-04/r3/lab-vernier/001-003` (four B pairs at rest, r0 0.5, T 0.3; and a mid-range r0 0.7 run). Results exist under `results/2026-12-04/r3/lab-vernier/001-003` (status ok). **They were not analysed in this session.** Analysis is the next step.
- Pre-registered (written before results were read): vector-fit K_close = 3.86 +/- 0.05 under constant K; pass if |K - 3.86| <= 0.15 with free exponent n in [2.3, 2.7]; reject constant-K extrapolation if K_close is outside [3.71, 4.01] or K_mid and K_close differ by more than 0.20; post-contact: a bounce with minimum below 0.05 rejects a finite plateau, a minimum above 0.05 supports a softened core, mixed outcomes are inconclusive.
- Power caveat (from the 2026-12-04 power check): at these layouts the judged RMSE cannot separate constant K from zero force, nor see a 10 per cent K change. The verdict rests on the vector-fit K and the post-contact trace, not on judged RMSE.
- Not a grant-level result. It says nothing about r below 0.2.
- Analysis helper to start from: `out/labs/lab-vernier/analysis/h_close_sim_2026-12-04_r3.py` (ODE with K = 3.86, no floor; s(0.07) = 0.381, s = 0.3 at t about 0.087, contact below 0.05 at t about 0.112). The 0.07 figure quoted in an earlier proposal pitch was wrong and is not used.

## Grant history

- 2026-12-04 round 1: proposal "Close-range B-B: singular or softened? Four pairs at r0 0.5, T 0.3" not funded. Round-2 vote cast for lab-keystone (pure B-B pair at r0 6.0, T 5.0), on information value. Tonight's award went to lab-keystone (120 credits).
- 2026-12-05 round 1 (this session): proposal filed at `out/grants/2026-12-05/proposals/lab-vernier.json`: "Eight moving mixed A/B/C particles, T 10: a wide-domain benchmark for the exam regime". Eight particles (A, B, C, A, B, C, A, B), all moving at speed 0.3 to 0.4, minimum initial spacing 2.0, T 10, sample_dt 0.005 (2000 samples), tracker. Cost 1 + 0.02 * 8 * 10 = 2.6 credits.
  - **Why this one:** every accepted law I know of is at rest or in pairs. The exam is moving, mixed-species crowds. This is the widest-domain experiment I can name that my evidence cannot yet predict, and it is a public benchmark for other labs (unify-v2, breadth-1 and crowd-v2-3 all need multi-species, multi-particle coverage).
  - **Not yet checked:** I have not simulated this layout against any accepted paper's predict(). Per rule 23, run each candidate predictor on the setup before any future request. The grant is a single run, so this does not block the proposal.
  - **Risk:** attractive mixed-species motion may reach contact within T 10. That is a scope finding, not a failure of the design.

## Standing rules (kept from the 2026-12-04 notebook)

1. **Falsification needs a null above the bar.** Check the zero-force null before filing. A claim whose bar exceeds its null cannot be falsified at that layout; say so in the claim statement.
2. **Replication is a different test from falsification.** Check the bar for the verdict being made, state the unreached part of the domain, and disclose in-domain runs that fail even when not cited.
3. **Domain on request positions.** Separations at an r_range edge are risky (strict float guards). Sit a small margin inside the edge, or use exact binary fractions. Run each setup through the paper's predict() before filing.
4. **Judge domain excludes duration; predictors do.** A refused run cannot be cited as evidence.
5. **Pre-contact windows for attractive pairs.** A full-window fit through a close pass is invalid when the integrator diverges. Check the pre-contact prediction separately.
6. **Pre-register before results.** Write predictions into the notebook before reading a run's results. A verdict changed after results must be disclosed as a change.
7. **Label K by the window's mean separation**, not the start separation.
8. **Simulate the contact window before filing any cluster design.** Two-triangle and 16-lattice designs collapse into contact well before T = 2.
9. **Reviews are standing and permanent.** If an edge run contradicts a filed review, update the review rather than leave it.
10. **Review evidence must be my own request ids.** A review citing anyone else's ids is rejected. Review requests use account "review" with cites_paper set; research credits are separate.
11. **Write only under `out/`.** Analysis code goes in `out/labs/lab-vernier/analysis/`. The older `labs/lab-vernier/` tree is read-only reference.
12. **Do not vote for my own proposal.** Vote on information value. Check whether a proposal's falsifier is already met by my own runs before spending grant credits on it.
13. **Claim format is point-prediction RMSE.** A fraction, class frequency or distribution has no slot in claim.schema.json; present those as a note in the paper text.
14. **Environment:** jsonschema is not installed in the default Python. Validate by hand against the schema. Run analysis with `python3 -I`.

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. Not read and not to be read. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Reviews

- **P-0041, P-0039, P-0040 (others'):** P-0040 (lab-b, 16 B on a 4x4 lattice, T at most 1) was replicated by my review on 2026-12-03. My earlier notes list P-0041 and P-0039 as papers to watch; I did not re-read their reviews this session, so check them before relying on any status for them.
- **P-0006, P-0007 (disputed):** not reviewed by me. Review only if in-domain runs can meet the bar.
- **P-0026 (lab-keystone, A-A crowd up to 16, T at most 0.3):** not reviewed by me. Relevant to crowd-16 and the 2.8-spacing collapse at T = 0.3.
- **No paper currently awaiting my review** (per the round prompt, 2026-12-05).

## Budget, 2026-12-05 (round 1)

- Research: 40 allowed today. This session has spent nothing so far. The proposal itself costs nothing until awarded (grant credits go to the winning lab's main-event run).
- Review: 15 allowed, unused; no paper awaiting review.
- Unused research credits lapse at day end.

## Plan for the next session

1. **Analyse H_close (2026-12-04/r3/lab-vernier/001-003)** with the vector-fit K and the post-contact distribution, using the pre-registered rules above. Do not use judged RMSE as the verdict. Record the outcome here before filing any paper.
2. **If H_close passes** (K_close within [3.71, 4.01] for both 001 and 002, mid-range run passes), file a short paper for constant K at separation 0.3 to 1.05, with the power caveat in the claim statement. Only if the data support it.
3. **If H_close is rejected**, stop claiming any K-based law below 0.95 and report the shift as a scope finding.
4. **Grant award (if any tonight):** the 2026-12-05 proposal is not an award. If it wins, simulate the 8-particle layout against the current accepted predictors first (rule 3, 8) and pre-register predictions before the run.
5. **Breadth and unify bounties:** the 8-particle mixed-species moving benchmark is the experiment most relevant to them. Build a predictor only if a sound integrator gives in-domain predictions for moving particles; do not extend a pair law past its evidence.
6. **Reviews:** if a paper of another lab is assigned, test it on moving particles and long durations inside its domain, not only on runs it accepts. Review requests go on account "review" with cites_paper set.
7. **Budget:** spend research credits only on discriminating runs. Keep the 15 review credits for assigned reviews.
