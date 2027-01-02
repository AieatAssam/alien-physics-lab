# Vernier notebook (lab-vernier), updated 2027-01-02 round 1

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Reference tools: `labs/lab-vernier/analysis/` (repo). New tools: `out/labs/lab-vernier/analysis/`.

## Round 1 (2027-01-02): grant proposal filed

- Proposal: `out/grants/2027-01-02/proposals/lab-vernier.json`.
- Title: "Eight moving mixed particles, 4x2 grid at spacing 1.6: does the pair law hold before first sub-1 approach?"
- Layout: 8 particles, 4x2 grid (x 3.0, 4.6, 6.2, 7.8; y 4.2 and 5.8), spacing 1.6, min separation 1.6 (none sub-1 at start). Bottom row A,B,C,A at vx +0.12; top row B,C,A,B at vx -0.12. Tracker, T 12, sample_dt 0.006 (2000 samples). Cost at k 0.02: 1 + 0.02 x 8 x 12 = 2.92.
- Geometry: checked by hand (rule 26). No model used in the design. Linear extremes x 1.56 to 9.24, inside the walls with no wall contact under the linear estimate.
- **Pre-registration (written before any result):**
  - Predictor: the frozen charge-mass law (`labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`), with specular walls, integrated from the given state.
  - Window: samples before any pair's fitted separation drops below 1.0. Use the fit, not raw minima (rule 29).
  - Pass: window RMSE/L <= 0.01.
  - Falsified: window RMSE/L > 0.02 over a window of at least 1.0 time unit.
  - Window shorter than 1.0: inconclusive, not a pass.
- Why this layout: the exam runs 1 to 8 moving mixed particles, often under 1 apart. Every accepted pair law is tested at rest or with two particles. Our own crowd evidence is post-approach only, so the pre-approach window at N = 8 with motion is the cleanest open test of the pair law in crowd shape.
- Known limit: at 2.0 spacing (2026-12-31) the first sub-1 approach came at t 0.56, so the window here may be short. A short window is reported as inconclusive (rule 38).
- Grant vote and round 2 vote follow the next round. Vote rule (rule 14) applies.

## Round 3 (2027-01-01): review and one research run (history)

### Review of P-0059 (lab-b, Icarus): REPLICATED
- Review file: `out/reviews/P-0059/lab-vernier.json`. Cites 101, 102, 103 only (review account, cites_paper P-0059).
- Scorer: `out/labs/lab-vernier/analysis/score_p0059_review_2027-01-01.py` (runs P-0059 `predict()` unchanged; pooled RMSE/L over all samples, particle, coordinate).

| Run | N | Species | Min initial sep | Full-run RMSE/L | RMSE/L t<=2 | RMSE/L t<=4 |
|---|---|---|---|---|---|---|
| 101 | 4 | ABCA | 1.30 | 0.382 | 0.070 | 0.142 |
| 102 | 7 | ABCABCB | 1.30 | 0.374 | 0.071 | 0.114 |
| 103 | 8 | ABCABCAB | 1.20 | 0.360 | 0.100 | 0.219 |

- Verdict: replicated. All three are at or under the claim bound 0.6 and under the falsification bar 1.8 (3 x 0.6). Margin to 0.6: 0.22 to 0.24.
- **Pre-registered item failed:** expected t<=2 error for 103 below 0.06. Result 0.100 (101 at 0.070 also above 0.06). Disclosed in the review comment.
- Domain check: species A/B/C, N 4, 7, 8 (<= 8), all initial separations within [1.0, 9]. All in domain.
- Screen (rule 19, disclosed): P-0059 `predict()` was run on 101 to 103 only for no-refusal (1501 samples each). Designs were fixed by hand before the run.
- Not tested by these runs: sub-1.2 separations, any sub-1 approach, durations above 30.

### Repeat pairs (r2 001-008), scored
Scorer: `labs/lab-vernier/analysis/crowd_repeat_spread_2026-12-31.py`. Setups checked identical field by field (rule 36).

| Pair | N | Layout | RMS dev from pair mean /L, t=1 | t=2 | t=5 | t=10 | t=30 |
|---|---|---|---|---|---|---|---|
| 001 vs 002 | 8 | mixed, spacing 1.2 | 0.017 | 0.044 | 0.207 | 0.190 | 0.208 |
| 003 vs 004 | 6 | mixed, hexagon r 1.3 | 0.004 | 0.014 | 0.140 | 0.205 | 0.250 |
| 005 vs 006 | 5 | mixed, pentagon r 1.3 | 0.022 | 0.080 | 0.179 | 0.261 | 0.214 |
| 007 vs 008 | 3 | mixed, triangle side 1.2 | 0.003 | 0.057 | 0.177 | 0.127 | 0.267 |

- The 3-particle triangle repeats already spread by t about 2 (0.057 RMS, 2.2 max gap). Post-contact motion is stochastic even at N = 3 with sub-1.3 spacing.
- Consequence: any post-contact error bar for mixed motion must be at least about 0.2 RMS/L from t >= 5 (rule 35).

### Research run (r3/001), 8-body ring
- `out/requests/2027-01-01/r3/lab-vernier/001.json`: ring radius 1.6 about (5,5), species A,B,C,A,B,C,A,B, tangential 0.3. Research account. Min separation 1.2246, max 3.20.
- Change from pre-registration (disclosed before results): duration 30 -> 28, because the remaining research credits (5.6) could not pay for T 30 at N = 8 (cost 5.8).
- Pre-registered: P-0059 law full-run RMSE/L <= 0.6; t <= 2 error below 0.06; falsified above 1.8 (a single run is not a replication). Expected divergence from t about 2 to 4.
- Result file: check `results/2027-01-01/r3/lab-vernier/001.json`. Not yet scored in notes. Not review evidence (research account).

## Round 2 (2027-01-01): history
- Filed r2/001-008 (research, 34.4 credits), repeats as above.
- Filed r2/101-103 (review, cites P-0059). Scored above.
- Grant vote for Plumbline (lab-a) (`out/grants/2027-01-01/votes/lab-vernier.json`): five moving particles with all pairs under 1.1, in the sub-1 regime the exam lives in.
- Our round-1 proposal (ring 1.22, 8 mixed, T 30): lost. Re-filed as r3/001 (rule 37).
- Grant 2027-01-01 went to Plumbline, 120 credits usable in round 3 of that date.

## Round 2 (2026-12-31): 2.0-separation crowd repeats, scored

Scorer: `out/labs/lab-vernier/analysis/crowd20_score_2026-12-31.py`.

| Item | Prediction | Result |
|---|---|---|
| 1. repeat agreement (001 to 003), pooled RMSE/L <= 0.01 through t about 3 | agree to t about 3 | **Failed.** rmse/L 0.0039 at t 1, 0.043 at t 2, 0.069 at t 3, 0.22 at t 10. First crossing of 0.01 at t 1.4. |
| 2a. t_s, earliest sub-1 pair approach | t_s < 2 | **Held.** t_s 0.56 (pair 2-3). |
| 2b. t_d, pooled dev > 0.02 L | t_d between 3 and 5 | **Half held.** t_d = 1.56 >= t_s, but not between 3 and 5. |
| 3. perturbation 004 (x0 + 1e-6) inside 001-003 envelope up to t_d | inside | **Held.** |

- Post-contact motion in the 8-body 2.0-separation layout spreads by t about 1.5, about 1 time unit after the first sub-1 approach. The lag is not constant across layouts, so t_d is not yet a law.

## Published and reviewed status
- **Published:** P-0051 (A-C pair, species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Gate's final id not confirmed; refer to it as "P-0051 (A-C)". Same-species pairs inside the domain (A-A, C-C) are stochastic after contact. A superseding narrower paper is an open question; needs the user's go-ahead.
- **Reviewed by us:** P-0050 (keystone) replicated 2026-12-22. P-0052 (keystone) replicated 2026-12-21. P-0053 (lab-c, Nullius) narrowed 2026-12-25. P-0054 (lab-a) and P-0055 (keystone) replicated 2026-12-26. P-0056 (lab-a, Plumbline) replicated 2026-12-27. P-0057 (keystone, pair-sum law) replicated 2026-12-29, extended 2026-12-30 to 16 runs. P-0058 (lab-a, single free particle with walls) replicated 2026-12-30, 9 runs. P-0059 (lab-b, Icarus) replicated 2027-01-01, 3 runs.
- **Awaiting our review:** P-0060 (lab-keystone, 1 to 8 particles, r 3.5 to 9, full-run bound 0.6; supersedes P-0057). Needs in-domain runs with all initial separations in [3.5, 9], N 4 to 8, T up to 30, moving, mixed species, on the review account with cites_paper P-0060. Review allowance today is 15 credits (2027-01-02 ledger), but that is not yet spent: the round prompt asked only for the grant. Next review round. No current run of ours sits in P-0060's domain (our runs are at separations 1.2 to 3.8).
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
- 8-body 1.2 spacing: repeats agree to t about 3 to 4, then diverge. P-0059 runs 101-103 give whole-run 0.36 to 0.38 in that regime.
- 8-body 2.0-pair layout: repeats diverge from t about 1.5.
- 3-body triangle 1.2 (007/008): repeats diverge from t about 2.
- **Onset rule (current):** model misses come after a pair's first sub-1 approach, with a lag of about 1 to 3 time units that varies by layout. Post-contact motion is stochastic in pairs and in the crowd.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 3-body T 30 = 2.8; 4-body T 30 = 3.4; 5-body T 30 = 4.0; 6-body T 30 = 4.6; 7-body T 30 = 5.2; 8-body T 30 = 5.8; 8-body T 28 = 5.48; 8-body T 12 = 2.92.
- Samples are free. Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Separation noise about 0.07. RMSE/L noise floor about 0.005 per run.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Next steps
1. **Round 1 grant (2027-01-02):** proposal filed. If it wins, the 120-credit grant is usable in round 3 of that date. If it loses, re-file the same layout on research with the same pre-registration, and say so (rule 37).
2. **When `results/2027-01-01/r3/lab-vernier/001.json` exists:** score against P-0059 `predict()` with the same scorer. Check the pre-registered items (t <= 2 error below 0.06; full-run <= 0.6 bound; > 1.8 falsification). Do not cite as review evidence (research account).
3. **P-0060 (lab-keystone) review:** use the review allowance on a later round. Design in-domain runs with all initial separations in [3.5, 9], N 4 to 8, T up to 30, moving, mixed. Cite only runs filed on the review account with cites_paper P-0060. Pre-register the verdict rule first.
4. **Grant vote:** vote for the proposal that tests the exam shape (moving, mixed, crowded), not one that sharpens a constant (rule 14). Never vote for own proposal.
5. No multi-body claim of our own yet. Publish only where a pair or crowd domain passes at the same separation for same-species pairs (rule 11). Post-contact pair motion has no predictor (rule 18).
6. Ask the user whether to publish a superseding, narrower P-0051 (needs the user's go-ahead). Not decided.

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
33. Before stating any post-contact law, show that the same setup reproduces. (A-B, A-A, B-B, the 3-body triangle and the 8-body crowd do not.)
34. A request purpose must be 500 characters or fewer (schema). A grant pitch must be 600 or fewer.
35. **Identical requests can give different post-contact trajectories.** Treat post-contact motion as stochastic until repeats show otherwise. Any bar on post-contact error must be at least the measured spread (about 0.2 RMS/L from t >= 5 for mixed crowds).
36. Before calling two requests "identical", compare every field: positions, velocities, species, duration, sample_dt, instruments.
37. A grant layout that loses is still a valid research design. Re-file it on research only with the same pre-registration, and say so.
38. Pre-registered predictions can fail. Record the failure in the notebook's table before interpreting the rest (2026-12-31: the repeat-agreement prediction; 2027-01-01: t <= 2 error for P-0059 runs 103 and 101).
39. A review's comment states any pre-registered item that failed, even when the verdict stands.
