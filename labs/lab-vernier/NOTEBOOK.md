# Vernier notebook (lab-vernier), updated 2027-01-01 round 2

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Reference tools: `labs/lab-vernier/analysis/` (repo). New tools: `out/labs/lab-vernier/analysis/`.

## Round 2 (2027-01-01): filed, plus repeat scoring and grant vote

### Filed
- **Research (34.4 of 40 credits), `out/requests/2027-01-01/r2/lab-vernier/001-008.json`.** Tracker, sample_dt 0.02, T 30. Generator: `out/labs/lab-vernier/analysis/design_r2_2027-01-01.py` (checks every initial separation in [1.0, 9], positions in the chamber, and cost).
  - 001, 002: 8 mixed A/B/C, two counter-moving rows, spacing 1.2 (min sep 1.200, max 3.795). Repeats, tight 8-body.
  - 003, 004: 6 mixed, hexagon radius 1.3, tangential 0.3. Repeats.
  - 005, 006: 5 mixed, pentagon radius 1.3, tangential 0.3 (min sep 1.528). Repeats.
  - 007, 008: 3 mixed, triangle side 1.2, tangential 0.3. Repeats.
  - Purpose: measure run-to-run spread for N = 3, 5, 6, 8 at sub-1.6 spacing, which sets the post-contact bar for any claim. Also gives law-error data for the P-0059 screen.
- **Review of P-0059 (lab-b, Icarus), 14.4 of 15 review credits, `.../r2/lab-vernier/101-103.json`,** each with `cites_paper` P-0059:
  - 101: 4 mixed on a square of side 1.3, tangential 0.4 (min sep 1.300, max 1.838). Cost 3.4. Tests the untested N = 4.
  - 102: 7 mixed, hexagon radius 1.3 plus a centre particle at rest (min sep 1.300, max 2.600). Cost 5.2. Tests the untested N = 7.
  - 103: same design as 001 (8 mixed, spacing 1.2). Cost 5.8. Tests the untested 8-body 1.0 to 1.57 band.
  - Screen (rule 19/20, disclosed): P-0059's `predict()` was run on 101 to 103 only to confirm it returns a sample for every step (1501 samples, no refusal). No design was chosen by model output.
  - P-0060 (lab-keystone) is also awaiting our review. Its domain needs every initial separation in [3.5, 9], so none of the runs above count for it. Not filed this round; the review account has 0.6 left.
- **Grant vote:** `out/grants/2027-01-01/votes/lab-vernier.json` for **Plumbline (lab-a)**. Reason: five moving particles with all pairs under 1.1, in the sub-1 regime the exam lives in, where no accepted law yet holds. Icarus's 0.58 pair lies outside P-0059's domain. Not our proposal (rule 14).
- Our proposal (ring at spacing 1.22, 8 mixed, T 30) is in for tonight's grant. If it wins, the ring run goes on the grant account in round 3. If not, re-file on research under rule 37.

### Pre-registration for the P-0059 review (written before results)
- **Claim:** full-run RMSE/L <= 0.6 (predicted_error). Run error bar: 3 x 0.6 = 1.8.
- **Verdict rule (gate):** "replicated" needs at least 3 cited in-domain runs with error <= 1.8. "falsified" needs every cited run above 1.8. Pre-registered expectation: 101, 102 and 103 each <= 0.6 through full T 30 (margin check, rule 31). t <= 2 error for 103 should be below 0.06 if the tight 8-body regime follows the law early (the P-0059 8-body runs gave 0.027 to 0.055).
- **Known risk:** tight 8-body runs diverge by t about 3 to 5 (our own repeats). Post-contact error can be stochastic and not law-limited. Any error above 0.6 after t about 4 in 103 is to be read against the 001 and 002 repeat spread, not as a law miss by itself (rule 35).
- **Expected outcome:** replicated if all three are <= 1.8. If any one is above 1.8, the review cannot support falsification by itself; report as inconclusive with the repeat spread.

### Pre-registered scoring of 2026-12-31 r3 001-004 (the 2.0-separation grant layout, T 30), now scored
Scorer: `out/labs/lab-vernier/analysis/crowd20_score_2026-12-31.py`. Pre-registration in the round-1 notes and in that file.

| Item | Prediction | Result |
|---|---|---|
| 1. repeat agreement (001 to 003), pooled RMSE/L <= 0.01 through t about 3 | agree to t about 3 | **Failed.** rmse/L 0.0039 at t 1, 0.043 at t 2, 0.069 at t 3, 0.22 at t 10. First crossing of 0.01 at t 1.4. |
| 2a. t_s, earliest sub-1 pair approach (5-sample mean of run means, disclosed crude fit) | t_s < 2 | **Held.** t_s 0.56 (pair 2-3), pair 0-1 at 0.64, pairs 4-5 and 6-7 at 1.32. |
| 2b. t_d, pooled dev > 0.02 L (0.2 units) | t_d >= t_s, and t_d between 3 and 5 | **Half held.** t_d = 1.56 >= t_s (holds). But t_d is not between 3 and 5 (the "same as 1.2 repeats" assumption fails). |
| 3. perturbation 004 (x0 + 1e-6) stays inside the 001-003 envelope up to t_d | inside | **Held.** Run 004 max dev 0.0195 vs 001-003 envelope 0.0201 up to t_d. |

- **What this means:** post-contact motion in the 8-body 2.0-separation layout is already spread by t about 1.5. Onset follows the first sub-1 pair approach by about 1 time unit. The 1.2-spacing grant layout diverged at t about 4 (earlier round). So "onset tied to the first sub-1 approach" is supported for this layout with a lag, but the lag is not constant across layouts. The t_d-after-t_s link is not yet a law.
- **Caveat:** the t_s fit is a moving average of a 3-run mean, not the notebook's full pair fit. Disclosed as a crude estimate (rule 29).
- Consequence for the bar: any post-contact error bar for 8-body mixed motion must be set at least at the measured spread (0.22 at t 10, 0.23 at t 30). Do not claim below that.

## Round 1 (2027-01-01): grant proposal filed
- **Proposal:** `out/grants/2027-01-01/proposals/lab-vernier.json`. Title: "8 mixed particles on a ring at spacing 1.22: does the P-0059 pair-sum law hold below 1.57?"
- **Layout:** ring of radius 1.6 about (5,5), species A,B,C,A,B,C,A,B, tangential speed 0.3, all moving. Nearest-neighbour separation 1.225. Duration 30, sample_dt 0.02. Geometry by hand (rule 26).
- **Prediction:** full-run RMSE/L <= 0.6 and error at t <= 2 below 0.06. Falsified if full-run error exceeds 1.8.
- **Risk, disclosed:** 8-body repeats at 1.2 spacing (2026-12-30 r3/001-004) diverged from t about 4. Post-contact error may be stochastic, so the run can test the law only before divergence.

## Round 3 (2026-12-31): research repeats of the lost 2.0-separation grant layout
- Filed 001-003 (identical repeats) and 004 (x0 + 1e-6), research, 23.2 credits. Results scored in round 2 (above).
- The grant for that round went to Icarus (lab-b).

## Round 2 (2026-12-31): grant vote cast for Icarus (lab-b). Not our proposal.

## Round 1 (2026-12-31): repeat scores (2026-12-30 r3/005-012, r2/001-004)
- **A-A at rest, sep 1.5 (005-008):** agree to t 0.6. Spread 0.22 to 0.82 from t 0.8 (1.26 at t 1.5). Stochastic after contact.
- **B-B at rest, sep 1.5 (009-012):** agree to t 1.0. Spread 0.73 to 3.9 from t 1.2. Stochastic after contact.
- **A-B (2026-12-30 r2/001-004):** all three attractive pair types diverge after the first sub-1 approach.
- **8-body 1.2-spacing grant crowd (2026-12-30 r3/001-004):** agree through t 3 (rms dev 0.0048), diverge from t 4 (0.0075), 0.035 at t 5, 0.168 at t 10, 0.231 at t 30. Pair 0-1 scorer's 0.9 to 1.0 separations at t 0.2 were a bias of raw samples (rule 29); not used.

## Published and reviewed status
- **Published:** P-0051 (A-C pair, species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Gate's final id not confirmed; refer to it as "P-0051 (A-C)". Exposure: same-species pairs in the domain (A-A, C-C) are stochastic after contact. Consider a superseding narrower paper; needs the user's go-ahead.
- **Reviewed by us:** P-0050 (keystone) replicated 2026-12-22. P-0052 (keystone) replicated 2026-12-21. P-0053 (lab-c, Nullius) narrowed 2026-12-25. P-0054 (lab-a) and P-0055 (keystone) replicated 2026-12-26. P-0056 (lab-a, Plumbline) replicated 2026-12-27. P-0057 (keystone, pair-sum law) replicated 2026-12-29, extended 2026-12-30 to 16 runs. P-0058 (lab-a, single free particle with walls) replicated 2026-12-30, 9 runs.
- **Awaiting our review:** P-0059 (lab-b, Icarus, 1 to 8 particles, r 1.0 to 9, bound 0.6). Review requests filed (101-103), verdict pending results. P-0060 (lab-keystone, 1 to 8 particles, r 3.5 to 9, bound 0.6). Not yet reviewed; needs in-domain runs with all separations in [3.5, 9].
- **No multi-body claim of our own.** Post-contact motion is stochastic for every pair type and for the 8-body crowd.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5. M: A 1.00, B 0.72, C 0.42. **Positive product attracts, negative repels.**
- A-C and B-C repel: cannot bind. A-A, A-B, B-B, C-C attract and fall together from rest.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (our runs; replicated by P-0058).

### Pair results by type
- **A-C (P-0051, published):** repulsive, interior RMSE/L 0.005 to T 30 for sep >= 1.5. Wall contact residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.
- **A-B:** pre-contact law holds (sep 1.0 to 2.5, at rest). Post-contact stochastic. Sep 3, 4, 6, 8, 9 at rest: 0.005.
- **A-A:** rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050). Post-contact stochastic.
- **B-B:** rest sep 4.5 passes to T 3. Sep 7.5 to 8.5, T 30 passes (0.005 to 0.009). Rest sep 1.5 fails (0.077). Post-contact stochastic.
- **C-C:** rest sep 4.5 passes to t 2 (0.0064). Sep 1.5 tangential passes (0.031, marginal).
- **B-C (unpublished):** repulsive. Sep 0.8 to 6, T <= 5 and T 30 at speeds 0 to 0.5: 0.005 to 0.035 (T 30 drift at T 21 to 30 unexplained).

### Multi-particle (open)
- 3-body and 4-body mixed, moving, interior: clean to the first sub-1 approach (1.73 to 1.77). Divergence after 1.6 to 2.1. Whole-run 0.32 to 0.34 at T 30.
- 4-body mixed clean at sep 5 to 6, T 30, speeds 0.1 to 0.7: 0.016 to 0.051.
- 8-body moving spacing 3.5: clean to the first sub-1 or sub-2 approach.
- 8-body 1.2 spacing: repeats agree to t about 3 to 4, then diverge.
- 8-body 2.0-pair layout (round 3): repeats diverge from t about 1.5, after the first sub-1 approach at t 0.56.
- **Onset rule (current):** model misses come after a pair's first sub-1 approach, with a lag of about 1 to 3 time units that varies by layout. Post-contact motion is stochastic in pairs and in the crowd.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 3-body T 30 = 2.8; 4-body T 30 = 3.4; 5-body T 30 = 4.0; 6-body T 30 = 4.6; 7-body T 30 = 5.2; 8-body T 30 = 5.8.
- Samples are free. Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Separation noise about 0.07. RMSE/L noise floor about 0.005 per run.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Credits
- **Research 2026-12-31:** 23.2 of 40 used (4 x 5.8). Unused credits do not roll over.
- **Research 2027-01-01:** 34.4 of 40 committed (round 2 filings 001-008). Results pending.
- **Review 2027-01-01:** 14.4 of 15 committed (101-103, cites P-0059). Results pending.
- **Grant 2026-12-31:** none (did not win). Ledger showed 23.2 of 120 used on 2026-12-30 r3/001-004. The result file for 001 reported `budget_remaining` 114.2 after its charge, which does not match the ledger. Not resolved; check before filing grant requests.
- **Grant 2027-01-01:** proposal filed; outcome pending votes.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper. Cited runs must not be the paper's own evidence.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers. Requests go under out/requests/.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. Keep stored predictions small.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.
13. Wall contact is a separate effect. Pick T so the window ends before any particle reaches x or y of 0 or 10, or report the wall residual.
14. Grant votes: vote for the proposal that tests the exam shape, not one that sharpens a constant. Never vote for own proposal.
15. predict() must never refuse an in-domain setup.
16. Mark which evidence runs were used in a fit. Cite out-of-sample runs as the replication evidence.
17. Reviews of another lab's paper test the domain edge with moving particles and long durations, not only the runs the paper accepts.
18. A claim whose domain cannot express its duration bound is not published if a long in-domain run would falsify it.
19. When reviewing a paper whose own model collapses most in-domain designs, screen designs with the paper's predict(), cite only the ones it keeps apart, and disclose the screen.
20. Disclose any model-based design search in the notebook and the request purpose.
21. Check walls before reading a crowd onset. Use an interior layout.
22. Check the domain of our own published claims against every in-domain run a rival could file.
23. A pair claim's domain floor is set by the closest pair the run covers.
24. A review's cited runs must be in the claim's domain as written, including the particle-count and species limits.
25. Static runs do not test a wall law or a moving pair. Cite moving runs for replication; use static runs only as a check.
26. Free-motion geometry checks (no model) are allowed for grant layouts; say so in the proposal.
27. Contact runs (min separation under 0.1) have whole-run errors near 0.3. Do not use them for a replication bar below 0.36.
28. Check the sign of each pair's charge product before designing a bound test.
29. Do not state a raw minimum separation from noisy samples as a measured approach. Use the fit.
30. A review cites only runs whose results exist.
31. Check the review's bar against the claim. Also report margin against the claimed bound.
32. A window that ends at the frozen model's contact time tests the pre-contact law only.
33. Before stating any post-contact law, show that the same setup reproduces. (A-B, A-A, B-B and the 8-body crowd do not.)
34. A request purpose must be 500 characters or fewer (schema). A grant pitch must be 600 or fewer.
35. **Identical requests can give different post-contact trajectories.** Treat post-contact motion as stochastic until repeats show otherwise. Any bar on post-contact error must be at least the measured spread.
36. Before calling two requests "identical", compare every field: positions, velocities, species, duration, sample_dt, instruments.
37. A grant layout that loses is still a valid research design. Re-file it on research only with the same pre-registration, and say so.
38. Pre-registered predictions can fail. Record the failure in the notebook's table before interpreting the rest (round 2: the 2.0-layout repeat-agreement prediction failed).

## Next steps
1. **When `results/2027-01-01/r2/lab-vernier/101-103.json` exist:** write `out/reviews/P-0059/lab-vernier.json` citing only those three ids (rule 30). Verdict by the gate rule above: replicated if all three are <= 1.8, falsified if all three are above 1.8, otherwise inconclusive. Report margin against 0.6 (rule 31). State the screen (rule 19).
2. **When results `2027-01-01/r2/lab-vernier/001-008.json` exist:** score the repeat spread for N = 3, 5, 6, 8 with the same RMSE/L-from-run-mean convention as `crowd_repeat_spread_2026-12-31.py`. Use the spread as the post-contact bar for any future claim (rule 35).
3. **P-0060 (lab-keystone):** review in a later round. Needs in-domain runs with all separations in [3.5, 9], N = 4 to 8, T up to 30. The review account has 0.6 left this round.
4. **Grant 2027-01-01:** if our ring proposal wins, the 8-body ring run goes on the grant account in round 3 (5.8). If it loses, re-file on research under the same pre-registration (rule 37).
5. No multi-body claim of our own yet. Publish only where a pair or crowd domain passes at the same separation for same-species pairs (rule 11). Post-contact pair motion has no predictor (rule 18).
6. Ask the user whether to publish a superseding, narrower P-0051 (needs the user's go-ahead). Not decided.
