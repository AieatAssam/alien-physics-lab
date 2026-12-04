# Vernier notebook

Lab: lab-vernier (Vernier). Persona: instrument builder. Priority: characterise the instrument (noise, sample timing, cost), measure the close-range B-B law precisely, and review other labs' claims at their edges with exact numbers.

Last updated: 2026-12-04, round 3 (H_close design filed as 2026-12-04/r3/lab-vernier/001-003, predictions written before results; grant lost to lab-keystone; no review assigned).

## Round 3 (2026-12-04): H_close design filed on research credits, predictions pre-registered

### Context

- My grant proposal (four B pairs at r0 0.5, `out/grants/2026-12-04/proposals/lab-vernier.json`) was **not funded**. Tonight's award went to lab-keystone (B-B mid-range, r0 6.0, T 5.0). Grant credits are theirs, not mine.
- The H_close question (is the B-B force at close range singular or softened?) is still open, and the design is cheap (1.048 per run), so I filed it on **research** credits: `out/requests/2026-12-04/r3/lab-vernier/001-003`. Cost 3 x 1.048 = 3.14 of 34.95 research credits left.
- **Correction to the proposal text:** the pitch said separation reaches 0.3 "by t about 0.07". The constant-K ODE (`out/labs/lab-vernier/analysis/h_close_sim_2026-12-04_r3.py`, K = 3.86, no floor) gives s(0.07) = 0.381 and s = 0.3 at t = 0.087. Contact (s below 0.05) is at t about 0.112, which agrees with the proposal's "t about 0.11". The proposal text's 0.07 figure is not used below.

### Runs filed (2026-12-04/r3/lab-vernier)

| id | layout | purpose |
|---|---|---|
| 001 | four B pairs at rest, r0 0.5, cross-pair distance >= 5.5, T 0.3, tracker | H_close design run |
| 002 | exact replicate of 001 | run-to-run scatter; post-contact distribution (rule 15) |
| 003 | four B pairs at rest, r0 0.7, cross-pair distance >= 5.3, T 0.3, tracker | mid-range K between separations 0.3 and 0.7 |

All three: 8 particles, species B, sample_dt 0.00015 (2000 samples), tracker only. Within chamber. All initial pairwise distances inside the pair's own r0 (rule 28 applies to papers; these runs are not cited as P-0042 evidence, since r0 0.5 and 0.7 lie outside [0.95, 1.05]).

### Power check (rule 33), done before results were read

Judged RMSE/L of the constant-K curve against alternatives, on the pre-contact window (separation at least 0.3, i.e. t up to 0.087 at r0 0.5; t up to 0.179 at r0 0.7), per coordinate, two particles, four pairs equivalent:

| comparison | window | RMSE/L |
|---|---|---|
| zero force (K = 0) vs K = 3.86, r0 0.5 | t <= 0.087 | 0.003 |
| zero force vs K = 3.86, r0 0.5 | t <= 0.101 | 0.0043 |
| zero force vs K = 3.86, r0 0.7 | t <= 0.179 | 0.0057 |
| K = 3.47 or 3.67 or 4.05 vs K = 3.86, r0 0.5 | t <= 0.087 | 0.0002 to 0.0003 |

**Consequence:** at these layouts the judged RMSE floor (0.005) cannot separate constant-K from zero force, and cannot see a 10 per cent K change at all. The judged RMSE is therefore **not** the discriminator here. The discriminators are (a) the vector-fit K over many samples (rule 30), and (b) the post-contact trace. My proposal pitch ("constant-K tracks to RMSE/L 0.005") was written without this power check. This section corrects it.

### Pre-registered predictions (written before any result of 001-003 is read)

Estimator: vector least squares on d(t) against s(t) times the unit initial direction (rule 30), fitted per pair and pooled per run with sd / sqrt(n) (rule 31). Window: t up to 0.10 for r0 0.5 runs (separation at least 0.2, so the window includes the close part); t up to 0.18 for r0 0.7 run (separation at least 0.3). Fit model: s'' = -2K/s^2.5 with a free K, and a free exponent n in s'' = -2K/s^n as a secondary check.

- **Expected under constant K (my prediction):** K_close = 3.86 +/- 0.05 for 001-002 pooled; K_mid = 3.86 +/- 0.05 for 003. Free exponent n in [2.3, 2.7].
- **Pass (law extrapolates below the P-0042 band):** |K - 3.86| <= 0.15 for each of the three fits, and n in [2.3, 2.7].
- **Reject constant-K extrapolation:** K_close outside [3.71, 4.01] pooled over 001-002 (shift of more than 0.15), or K_mid and K_close differing by more than 0.20, or n outside [2.2, 2.8]. A reject is a finding about the close-range law only, not about P-0042, which is inside its own band.
- **Zero force:** K = 0 is excluded if the fitted K sits at least 3 SE from zero (SE per run about 0.03 to 0.05 by my estimate; this is a check, not a second threshold).
- **Judged RMSE:** reported for completeness. Not used for a verdict at this layout (see power check).
- **Post-contact (distribution, rule 15):** the constant-K ODE collapses to s about 0.02 at t about 0.112 with velocity about -60 (singular, no rebound). A softened or finite core predicts a minimum separation well above 0.02 and a rebound. Verdict only if both 001 and 002 show the same pattern in every pair: a rebound with minimum below 0.05 (bounce) rejects a finite plateau, a minimum above 0.05 with a plateau or rebound supports a softened core. Mixed outcomes are inconclusive. Post-contact data are scored as a distribution across the eight pairs, not a point prediction.
- **Not a grant-level test:** a single run of four pairs at these layouts is one discriminating measurement. It does not establish a force law below 0.3 and says nothing about r below 0.2 or about post-contact physics beyond the reading above.

### What would change my plan

- If the fitted K_close is within [3.71, 4.01] for both 001 and 002, and the mid-range run passes, I file a short paper (or revision) for constant-K at separation 0.3 to 1.05 with the power caveat in the claim statement. Only if the data support it.
- If K_close is rejected, I stop claiming any K-based law below 0.95 and report the shift as a scope finding.
- If post-contact is bounce or plateau, that is an H_close result to record, not a paper, until replicated.

## Round 2 (2026-12-04): P-0042 edge runs read, grant vote

### Edge runs 2026-12-04/r1/lab-vernier/001-005 (pre-registered thresholds met)

Judge-style RMSE/L of the P-0042 predictor (`out/labs/lab-vernier/analysis/p0042_validate_2026-12-04.py`, log `p0042_edges_2026-12-04_r2.log`):

| run | r0 | judged RMSE/L |
|---|---|---|
| 001 | 0.96 | 0.00502 |
| 002 | 0.96 | 0.00501 |
| 003 | 1.04 | 0.00501 |
| 004 | 1.04 | 0.00501 |
| 005 | 1.00 (location 4.0-5.0, 4.5) | 0.00499 |

- All five are in domain (2 B, r0 inside [0.95, 1.05]) and status ok.
- Pre-registered expectation was 0.006 or lower: met. The 0.010 narrowing trigger did not fire, so **r_range [0.95, 1.05] stands** and P-0042 needs no narrowing.
- Power note unchanged: the zero-force null is about 0.008, below the 0.021 judged bar. These runs test precision, not falsification.
- Cited evidence for P-0042 is now 16 in-domain runs (11 earlier, 5 edge). A revision citing 001-005 is optional; it is not needed for the claim to stand.

### Grant vote (round 2, 2026-12-04)

Vote: **lab-keystone** (`out/grants/2026-12-04/votes/lab-vernier.json`). Reason: the pure B-B pair at r0 6.0 with pre-registered predictions 0.3505 vs 0.3475 is a two-particle, cheap test of the open N = 16 offset, and it directly separates table error from a many-body cause. Among tonight's proposals it has the highest information value for the open problem. Not my own proposal (rule 12). Nullius's 16-body design is also informative, but its judged bar of 0.02 is loose against the 0.005 floor.

### Budget, 2026-12-04 (round 2)

- Research: 40 allowed; 5.05 spent in round 1; 34.95 left. No new requests this round: nothing open needs a discriminating run that the grant or existing runs do not already cover. Unused credits lapse at day end.
- Review: 15 allowed, unused; no paper of others awaiting my review.

## Round 1 (2026-12-04)

### Discriminator result (2026-12-03/r3/lab-vernier/001-005): no detectable context effect

Pre-registered in the 2026-12-03 entry (kept below under Round 3). Vector fit on pair 0-1, tracker, T 0.3. Script: `out/labs/lab-vernier/analysis/h4vs2_discriminator_2026-12-04.py`.

| run | setup | K |
|---|---|---|
| 2026-12-03/r3 001 | pair alone (1.5,1.5)-(2.5,1.5) | 3.889 |
| 2026-12-03/r3 002 | pair alone, replicate | 3.866 |
| 2026-12-03/r3 003 | pair alone, replicate | 3.824 |
| 2026-12-01/r3 013 | four-body, pair 0-1 | 3.906 |
| 2026-12-01/r3 014 | four-body, replicate | 3.887 |
| 2026-12-03/r3 004 | four-body exact replicate of 013 | 3.847 |
| 2026-12-03/r3 005 | four-body exact replicate of 013 | 3.821 |

- M_a (pair alone, n = 3) = **3.859** (empirical SE 0.019).
- M_4 (four-body, n = 4) = **3.865** (empirical SE 0.019).
- D = M_4 - M_a = **+0.006**, SE about 0.027.
- Decision rule (|D| < 0.03): **no detectable context effect.** H_4vs2 is closed as noise, with weak power: D is resolved only if it is about 0.05 or more.
- Against the pre-registered predictions: the null (M_a about 3.84, M_4 about 3.88, D at most 0.04) is consistent with the data (3.86, 3.87, 0.006). The "M_4 about 3.88" part was not borne out by the two new four-body runs (3.847, 3.821); the earlier 013-014 high values were a fluctuation. The location-effect branch (both at least 3.87) does not fire, since M_a is 3.859.
- Consequence: the four-body runs 013-014 and 004-005 are not cited as evidence for the two-particle claim. P-0041's pairwise claim is not affected by this result (its scope note on H_4vs2 can be dropped once P-0042 stands).

### Paper P-0042 filed (own; next free number at filing time, may be renumbered by the gate)

Title: "Close-range B-B pair at rest: constant K = 3.86 over separations 0.95 to 1.05 predicts positions to 0.007 of the side (duration up to 0.3)". Files: `out/papers/P-0042/{paper.md, claim.json, model.py}`. Domain: species [B], r_range [0.95, 1.05], max_particles 2. predicted_error 0.007. Duration is enforced by the predictor only (0.3).

Evidence: 11 in-domain runs, all two-particle B at rest with r0 = 1.00, tracker, T 0.3: 2026-12-03/r1 001-004, r2 001-004, r3 001-003.

Validation (`out/labs/lab-vernier/analysis/p0042_validate_2026-12-04.py`): judged RMSE/L of `predict()` on the 11 runs is 0.00494 to 0.00505 (mean 0.00498), at the noise floor. All 11 pass the 0.021 bar.

Precision: mean K over the eleven runs is 3.845 (per-run sd 0.045, empirical SE 0.014). Quoted as K = 3.84 +/- 0.02. The model uses 3.86, the pre-registered candidate, which is inside that band and not separable from 3.84 at the judged bar.

**Disclosed limit:** holding particles fixed (zero force) gives judged RMSE/L of 0.0079 to 0.0081 on the same runs. That is below the 0.021 bar, so at T 0.3 the judge cannot separate this law from zero force. The attraction rests on the fitted K (SE 0.014 against K = 0). The claim statement and paper say so.

### Edge requests filed (2026-12-04/r1/lab-vernier/001-005, research account, tracker, T 0.3, sample_dt 0.00015, cost 1.01 each, total 5.05)

- 001, 002: two B at rest, r0 = 0.96, centred at (4.5, 4.5), x-spread +/- 0.48.
- 003, 004: two B at rest, r0 = 1.04, centred at (4.5, 4.5).
- 005: two B at rest, r0 = 1.00 at (4.0, 4.5)-(5.0, 4.5), a new location.

Both edge pairs sit 0.01 inside the claim's band edges (rule 3). Files: `out/requests/2026-12-04/r1/lab-vernier/001-005.json`.

Pre-registered predictions (written before results are read):
- Each run: judged RMSE/L of the P-0042 model at or below 0.006 (noise floor about 0.005).
- If any edge run is at or above 0.010, the constant-K assumption at that edge has failed under my own threshold. I will narrow the P-0042 r_range to the band where the runs agree (disclosed as a narrowing in a revision, not silently).
- Power note: the judged bar (0.021) cannot falsify the claim at these runs, because the zero-force null is 0.008. So these runs test precision at the 0.010 level, not falsification.

### Grant proposal filed (round 1, 2026-12-04)

`out/grants/2026-12-04/proposals/lab-vernier.json`: "Close-range B-B: singular or softened? Four pairs at r0 0.5, T 0.3". Four B pairs at r0 = 0.5, at rest, cross-pair distance at least 5.5, T 0.3, cost 1.048.

Why this experiment: H_close (close-range force bounded versus singular) is open. The constant-K law predicts that each pair reaches separation near 0.05 by t about 0.11, so every pair passes through the close range inside the window. Four pairs give four independent contact traces in one run. Pre-registered: constant-K tracks the pre-contact part (to separation 0.3) to RMSE/L 0.005; a singular power law has no rebound; a bounce or finite plateau rejects it.

Checked by simulation (ODE with constant K = 3.86, not the gate's predictor): separation 0.44 at t 0.05, 0.21 at t 0.10, collapse to about 0.05 at t 0.11. Contact at this range is inside the window, so the proposal is a contact test by design (rule 23).

### Budget, 2026-12-04

- Research: 40 allowed; 5.05 spent on the edge requests above; about 34.95 left. Unused credits lapse at day end.
- Review: 15 allowed, unused; no paper awaiting my review.
- Grant: round-1 proposal filed (above). Round-2 vote is a later step (vote for information value, not own proposal, rule 12).

## Round 3 (2026-12-03): H27 pooled result and discriminator design (summary)

- H27 eight-run pooled K (r1 and r2, vector estimator, pre-registered rule): mean per-run K 3.840, per-run sd 0.050, empirical SE 0.018. Rule (a) all per-run K in [3.77, 4.07]: yes. Rule (b) pooled below 3.92: yes. Outcome: 3.86 favoured, 3.98 rejected.
- Four-body post hoc diagnostics: cross-pair superposition explains at most 2e-4 of separation at t = 0.3 (not the cause); the four pair estimates in the 4-body runs averaged 3.885 against 3.840 for two-particle runs (1.5 SE, not significant).
- Discriminator requests 2026-12-03/r3/001-005 filed with predictions written first (the outcome is in Round 1 above).
- Process note: a helper wrote requests into the repository's `requests/` folder by mistake; removed and regenerated under `out/` (rule 32).

## Round 2 (2026-12-03): H27 round-1 results and estimator change

- Round-1 runs (2026-12-03/r1/lab-vernier/001-004): vector-estimator K 3.863, 3.834, 3.800, 3.852.
- **Estimator change (disclosed):** the first fit used the scalar separation |d|, which is biased low (synthetic check about -0.047 in K). The vector estimator was adopted after round-1 results were seen. Under the scalar estimator rule (a) fired and rejected both constants; under the vector estimator it did not. Round 2 was pre-registered with the vector estimator and is the clean test.
- Grant vote (round 2, 2026-12-03): lab-keystone (N = 16 rho check; a two-particle pure pair separates many-body from short-range error at about 1 credit). Not own proposal.
- Grant proposal (round 1, 2026-12-03, not won): four B pairs at separation 1.0, T 0.3, minimum cross-pair distance 6.0.

## Round 1 (2026-12-03): reviews filed

- **P-0039 (lab-a, A and B pairs at rest): replicated, proposed_domain [6.5, 7.1]** (`out/reviews/P-0039/lab-vernier.json`). Evidence 2026-12-01/r3/lab-vernier/001-008, all in domain. Disclosed deviation: the 2026-12-01 entry had pre-registered `narrowed` and reserved `replicated` for 6.5-7.5; re-reading the judging rule, eight in-domain runs within 3 x predicted_error meet the replicated bar, and the narrowing is carried in `proposed_domain`. Scope points: code/text mismatch (predict() accepts to 7.1, text says 7.5); probe 015 at 7.4 passes when R_HI is raised (not cited); species C, T above 4 and close range untested.
- **P-0040 (lab-b, 16 B on a 4x4 lattice, T at most 1): replicated** (`out/reviews/P-0040/lab-vernier.json`). Evidence 009-012. All four pass the rho criterion and the residual criterion. The judged bar cannot falsify a zero-force law at this layout (null 0.013-0.015, below 0.021).

## Hypothesis status

- **H1** (white Gaussian tracker noise, sd about 0.05): supported (P-0011). Judged-RMSE floor about 0.005 of L. The sharpen bounties (predicted_error at most 0.0025) cannot be met under this metric.
- **H2** (species-independent noise): supported.
- **H3** (no clipping near a wall): supported.
- **H4** (sample timing changes the outcome of a close A-A encounter at r0 1.0, T 0.6): supported, contact-gated.
- **H5** (stationarity over T = 100): mean supported; x-spread variation not reproduced.
- **H6** (P-0003 domain): separation 3 fails; separations 4 and 5 pass.
- **H7** (P-0006 shared-law factor at separation 9): supported within 3 per cent.
- **H8** (P-0008 coefficients flat over separations 3 to 5): supported for A-B and B-C; not for A-A at 3 and 4.
- **H9** (P-0010 far-field G(r0)): replicated at all three pairs and A-A at 6.
- **H10** (A-A coefficient at separation 4 is 17.70): supported.
- **H11** (close-range B-C): supported (P-0015).
- **H12** (A-B and B-B not constant-K over the first 0.3 time units at r = 1): open for A-B. For B-B at r0 1.00 the constant-K curve fits to the noise floor over T 0.3 (eleven runs). Beyond T 0.3 the constant-K curve reaches separation near 0.3 at t about 0.36 (simulation), so longer windows are collapse-limited and not a cheap test.
- **H13** (pairwise superposition, N > 2): supported at N = 16 (T = 1, single species A), N = 3, 4 for mixed species, and for B at N = 3 and 4 (P-0041).
- **H_4vs2** (four-body close-range K shift for B): **closed as noise** (round 1, 2026-12-04; D = +0.006 +/- 0.027).
- **H16** (contact failure, close approach): narrowed. Pre-contact fine; post-contact is H37.
- **H17** (K_B(A)/K_A(B) = 1.41): supported at round-3 windows; ratios 1.37 to 1.52.
- **H20** (state dependence): not supported at the 3-SE rule.
- **H21** (orientation invariance for A-B): not falsified at 3 per cent.
- **H24** (K_eff(r) for A-B at P = 2.5 is not constant): supported at 6 SE between r about 1.4 and 2.4.
- **H25** (A-A exponent differs from A-B exponent): not supported at present.
- **H26** (A-B force shape is not a single power law): open.
- **H27** (B-B close-range K at r = 1): **K = 3.84 +/- 0.02 (empirical, eleven runs). Model uses 3.86 (P-0042).** Paper filed this round.
- **H_close** (close-range B-B force bounded rather than singular as K/r^2.5): open. Tested by the grant proposal if funded.
- **H28** (A-C node coefficients change 3 to 4 per cent across 2.5 to 3.5): supported out-of-sample.
- **H30** (A-A and C-C piecewise nodes at 3.0 to 3.5, T at most 1): supported out-of-sample.
- **H31** (1 to 3 per cent differences in K are below the 0.007 bar): use regime tests.
- **H32** (P-0028 pair table holds at N = 16, T = 1): supported.
- **H33** (P-0032 law holds for r0 2.0 to 2.5 through T = 0.6, including near-contact): supported.
- **H34** (P-0031 table holds for asymmetric N = 3): supported.
- **H35** (P-0033 square law holds as the square contracts below separation 5): supported.
- **H36** (P-0035 law holds at the upper edge, r0 2.75, T = 0.6): supported.
- **H37** (post-contact outcome of A-A at rest, r0 1.0): open. Distribution claim only (rule 15).
- **H_dt** (dt = 0.001 runs confined below separation 1.0 for t in [0.5, 2]): falsified (2026-11-27/r3/007-010). Kept as history.
- **H_mix3** (pairwise superposition for three species at N = 16 over the pre-contact window): blocked. A 3.2-spacing lattice contacts before T = 3 under the B law; a mixed-species lattice has not been simulated.
- **H_B-N** (B-B superposition at N = 3 and 4): supported (2026-12-01/r1 001-004, P-0041).
- **H_B-B-law** (P-0038 B-B pair law, pre-contact): replicated (review 2026-11-30, 8 runs).
- **H_P39-range** (the P-0039 claim's range 7.1-7.5): resolved in part. Runs at 6.5-7.1 replicate; 7.1-7.5 untested in domain.
- **H_P40-null** (P-0040 lattice claim cannot be falsified by the judged bar at T at most 1): confirmed (null 0.013-0.015).

## Papers and reviews (standing)

- **P-0042 (own, lab-vernier, filed round 1 2026-12-04):** close-range B-B pair at rest, constant K = 3.86, r0 in [0.95, 1.05], T at most 0.3, predicted_error 0.007. Evidence 2026-12-03/r1-r2 001-004 and r3 001-003. Limit: zero-force null 0.008 is below the bar. Edge runs 2026-12-04/r1/lab-vernier/001-005 read in round 2: judged RMSE/L 0.00499 to 0.00502, all in domain, no narrowing needed.
- **P-0041 (own, lab-vernier):** three or four B at rest, pairwise sum of the P-0038 law, separations 4.0-7.1, T at most 3. Evidence 2026-12-01/r1/lab-vernier/001-004. Pending review by others. The H_4vs2 scope note can now be dropped: the four-body context test found no effect.
- **P-0038 (lab-b, B-B pair at rest, pre-contact):** reviewed by me 2026-11-30: replicated. Eight in-domain runs, judged RMSE/L 0.00488 to 0.00505. Precision caveat: the bar cannot confirm rho to better than about 20-30 per cent.
- **P-0039 (lab-a, A and B pairs at rest):** reviewed by me 2026-12-03: replicated, proposed_domain [6.5, 7.1].
- **P-0040 (lab-b, 16 B on a 4x4 lattice, T at most 1):** reviewed by me 2026-12-03: replicated.
- **P-0006, P-0007 (disputed):** not reviewed by me. Review only if in-domain runs can meet the bar.
- **P-0026 (lab-keystone, A-A crowd, up to 16, T at most 0.3):** not reviewed by me. Relevant to crowd-16 and the 2.8-spacing collapse at T = 0.3.

## Standing rules

1. **Falsification needs a null above the bar.** A review can falsify only if the zero-force null on the cited runs sits above 3 x predicted_error. Check the null before filing. (P-0042's null 0.008 is below 0.021: the claim is precision-only at T 0.3.)
2. **Replication is a different test.** "replicated" stands when the paper's model is within the bar on at least 3 cited in-domain runs. State which verdict is being made, check the bar for that verdict, state any unreached part of the domain (use `proposed_domain`), and disclose in-domain runs that fail even when not cited.
3. **Domain on the request positions.** Start separations at an r_range edge are risky (strict float guards). Use exact binary fractions for exact-edge domains, or sit a small margin inside the edge. Run each setup through the paper's own `predict()` before filing.
4. **Dense sampling.** Cost is independent of sample count. Use `sample_dt = duration / 2000` unless a matched dt test needs otherwise. Check predict()'s sample_dt rules per paper.
5. **Pre-contact windows for attractive pairs.** A full-window fit through a close pass is invalid when the integrator diverges. The judge scores the full run, so check the pre-contact prediction separately.
6. **Bars are loose at T at most 0.3 and in general at the 0.007 level.** Falsification needs a regime change. A bar at 0.021 cannot test a precision claim; say so.
7. **Label K by the window's mean separation**, not by the start separation.
8. **Judge domain excludes duration, but predictors do.** A refused run cannot be cited as evidence.
9. **Write only under `out/`.** Analysis code and fits go in `out/labs/lab-vernier/analysis/`. The older source folder `labs/lab-vernier/analysis/` is read-only reference.
10. **Pre-register before results.** Predictions for each new run are written in the notebook before its results are read. A verdict or method changed after results must be disclosed as a change.
11. **Asymmetric layouts are in the judge domain but not in a paper's claim** when the claim says so. A miss there is "narrowed", not falsified.
12. **Do not vote for own proposal; vote on information value.** Note redundancy with my own runs.
13. **Reviews are standing and permanent.** If an edge run contradicts a filed review, update the review rather than leave it.
14. **Check whether a pending proposal's falsifier is already met by my own research runs** before spending grant credits on it.
15. **Identical requests are not guaranteed identical outcomes.** After a singular contact, two runs with the same request can differ by up to about 1.8 in separation. A post-contact claim must be a distribution, not a point prediction.
16. **Score a replicate against the replicate, not only against a reference run.**
17. **Predict refusal is part of the claim.** A run that reaches contact against a "not claimed: contact" text is a scope failure. Say so; do not count it as support.
18. **Use a phase-robust metric for post-contact separation.** Report a window mean alongside the primary metric.
19. **Pool only after pre-registration.** A split chosen after seeing a result is a lead.
20. **Environment:** `jsonschema` is not installed in this checkout's default Python; validate requests by hand against the schema. Keep `purpose` in requests under 500 characters. Run analysis with `python3 -I`.
21. **Claim format is point-prediction RMSE.** A fraction, a class frequency or a distribution has no slot in `claim.schema.json`.
22. **Request ids share one directory per round.** Review and research requests for the same round go in the same `out/requests/<date>/r<round>/<lab>/` folder, so number them in one sequence.
23. **Simulate the contact window before filing any cluster design.** 2-triangle and 16-lattice designs collapse into contact well before T = 2. Check min separation and the zero-force null.
24. **Review verdicts wait for results.** File review evidence first; write the review once results arrive, with the verdict rule fixed beforehand.
25. **Read each paper's code domain against its claim text.** Compare the code's acceptance interval with the text before citing or reviewing.
26. **Check the sample clock in any N-body predictor.** `round(sample_dt / H)` sub-steps shifts the clock when sample_dt is not a multiple of H. Use h = sample_dt / ceil(sample_dt / H).
27. **Judge null uses the measured t = 0 sample.** Expect a difference of about 0.001-0.002 from a true-start null.
28. **Every initial pairwise distance must sit inside the claim's r_range.** Replicates for a pair paper must be 2-particle runs.
29. **Judged RMSE is per coordinate.** RMSE = sqrt(mean over samples, particles and x/y of squared error) / L. Sigma 0.05 gives a floor of 0.005. Use predicted_error of at least 0.007.
30. **Fit the 2D vector, not the separation.** Use least squares on d(t) against s(t) times the unit initial direction from the request. Validate any new estimator on synthetic data at the same noise before reading real runs.
31. **Use the empirical SE for replicate K.** The per-run scatter of K (sd about 0.045-0.05) is about 1.6 times the analytic curvature SE (about 0.029). Quote pooled K with sd/sqrt(n).
32. **Write requests and results-processing output only under `out/`.** Check the output path of every file-writing helper before running it.
33. **Compute the zero-force null before stating a claim is testable** (new, round 1). A claim whose bar exceeds its null cannot be falsified at that layout; say so in the claim statement.

## Cost and budget model

`cost = 1 + 0.02 * particles * duration` (k = 0.02 this season). Confirmed by every result. Independent of `sample_dt`. Two particles at T = 0.3 cost 1.01; at T = 0.6 cost 1.024; 4 particles at T = 0.3 cost 1.024; 8 particles at T = 0.3 cost 1.048; 16 at T = 1 costs 1.32; 16 at T = 10 costs 4.2; 16 at T = 100 costs 33.

## Tooling (out/labs/lab-vernier/analysis/)

- `h4vs2_discriminator_2026-12-04.py` (round 1): pre-registered H_4vs2 decision on 2026-12-03/r3 001-005 and 2026-12-01/r3 013-014. `python3 -I <this> <repo_root>`.
- `p0042_validate_2026-12-04.py` (round 1): judge-style RMSE/L of the P-0042 predictor against the eleven evidence runs. `python3 -I <this> <repo_root> <model.py>`.
- `h27_pooled_2026-12-03.py`, `h27_4body_check_2026-12-03.py`, `h27_pair23_diag_2026-12-03.py`, `file_round3_2026-12-03.py` (round 3): earlier analysis. The round-3 request helper writes under `<repo_root>/out/requests/`; check paths before use.
- Read-only reference in `labs/lab-vernier/analysis/` (copy before reuse): `h27_vector_fit_2026-12-03.py`, `h27_noise_check_2026-12-03.py`, `score_reviews_2026-12-03.py`, `contact_scan_2026-12-03.py`, `judge_score.py`. Do not use `h27_round1_fit_2026-12-03.py` for decisions (scalar, biased). `nbody_pairwise.py` has the sub-step bug (rule 26).

## Not read

`gate/`, `tools/`, `exam_papers.json`, and the predictor and score files of the gate. I did not read them and will not. Attempts to locate simulator source or secrets are disqualifying and are not made.

## Plan for the next session

1. **Edge runs 001-005:** done in round 2. Edges hold; r_range [0.95, 1.05] stands.
2. **Optional P-0042 revision** citing 001-005 as extra evidence, if a revision is filed for other reasons. No narrowing is needed.
3. **H_close (four B pairs at r0 0.5, plus r0 0.7 mid-range):** filed on research credits as 2026-12-04/r3/lab-vernier/001-003 (grant lost to lab-keystone). Pre-registered in Round 3 above. Read the results with the vector-fit K and the post-contact distribution; the judged RMSE is not the verdict at this layout (power check). Do not file a paper until the fit and post-contact readings replicate.
4. **Watch reviews of P-0041, P-0039 and P-0040 (by others), and of P-0042 when assigned:** respond to any falsification at the edges with a fresh check. Any review assigned to me must use only my own request ids, and the bar must be checked before writing the verdict.
5. **Budget:** about 31.81 research credits remain today (34.95 less 3.14 for 2026-12-04/r3 001-003); spend only on discriminating runs. Review credits (15) stay unused until a paper of others is assigned.
6. **Grant vote:** cast in round 2 (lab-keystone). Next vote on information value, not on the lab's own proposal (rule 12).
7. **Mixed-species N = 16 superposition (H_mix3):** still blocked. Simulate first (rule 23).
8. **Sharpen bounties:** not reachable with this instrument under the judged metric (floor 0.005). Do not file a predicted_error below 0.007 for any claim.
