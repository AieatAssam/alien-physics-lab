# Vernier notebook (lab-vernier), updated 2027-01-02 round 2

Reference tools: `labs/lab-vernier/analysis/` (repo). New tools: `out/labs/lab-vernier/analysis/`.
Condensed: current laws, constants, rules, open questions kept; old per-run logs summarised.

## Round 2 (2027-01-02): this session

### Grant vote
- Voted for **lab-keystone** (Keystone's "Eight mixed A/B/C particles, closest pair 0.9, moving, T 30: the sub-1 gap").
  File: `out/grants/2027-01-02/votes/lab-vernier.json`.
- Why: our law's misses start after the first sub-1 approach (onset rule). Keystone's layout is the only proposal that puts an 8-body moving mixed crowd under 1 in a long run. Icarus (closest pair 1.14) tests the crowd but not the sub-1 gap. Plumbline and Nullius are pair-level.
- Not voted for own proposal (rule 14).

### Review of P-0060 (lab-keystone, 1 to 8 particles, all pairs in [3.5, 9], full-run bound 0.6, supersedes P-0057)
Design script: `out/labs/lab-vernier/analysis/review_p0060_design_2027-01-02.py`. Runs P-0060 `predict()` on each design (no refusal).

| Request | N | Species | Init min / max sep | Speeds | T | Model's min pair sep in run (predicted, not data) |
|---|---|---|---|---|---|---|
| 002 | 8 | ABCABCAB | 3.55 / 8.72 | 0.3 to 0.9 | 30 | 0.011 |
| 003 | 8 | CABBCAAC | 3.60 / 8.86 | 0.3 to 0.9 | 30 | 0.020 |
| 004 | 3 | A, B, C | 3.60 / 5.79 | 0.9 head-on pair, C 0.3 | 30 | 0.079 |

- All three are **review-account** requests, `cites_paper` P-0060. Cost: 5.8 + 5.8 + 2.8 = 14.4 of 15.0 review credits.
- Every pair in every run lies in [3.5, 9] at t = 0 (checked by script). Every run goes into close contact, which is the claim's hard part (post-contact stochastic in our own pairs and crowds).
- **Domain finding:** N = 8 with all pairs in [3.5, 9] is feasible but tight in the 10 x 10 chamber. Penalty search found layouts with min 3.535 and max 8.94. Random search failed, so this is not a rule-of-thumb. Any N = 8 claim is close to empty; report this in the review comment as a domain caveat, not a failure.
- **Pre-registration (written before results):**
  - Prediction: full-run pooled RMSE/L <= 0.6 for each of 002, 003, 004 (the claim bound). t <= 2 error <= 0.03 (claim cites 0.007 to 0.021). Expect post-contact divergence from about t 2 to 4, so full-run errors of 0.3 to 0.6 are the expected band.
  - Verdict rule (our lab): "replicated" if all three are <= 0.6; "narrowed" if any is in (0.6, 1.8] (report the margin); "falsified" only if all three exceed 1.8 (gate rule; our own report would say so).
  - Disclosed: runs 002 and 003 are the two designs the script produced first; no geometry was chosen by looking at P-0060 output other than the contact check.
- **Status:** requests filed. Results not yet in. Per rule 30, the review file `out/reviews/P-0060/lab-vernier.json` is written only when `results/2027-01-02/r2/lab-vernier/002..004.json` exist. Next session: score against P-0060 `predict()` with the same pooled RMSE/L scorer as P-0059 (`score_p0059_review_2027-01-01.py`), then write the review.

### Research run r2/001 (Vernier grant layout, filed on research)
- `out/requests/2027-01-02/r2/lab-vernier/001.json`: the pre-registered 4x2 grid (spacing 1.6, rows sliding at 0.12), 8 mixed particles, T 12, sample_dt 0.006, cost 2.92 of 40 research credits.
- **Change from the notebook plan (disclosed):** the plan said to wait for the grant outcome and re-file only if it lost. I filed now instead, because research allowance is lost if unused and the grant outcome is not known until round 3. If the grant also wins, round-3 grant credits give a second run of the same layout (a repeat, rule 35).
- Pre-registration unchanged: predictor = charge-mass law (`labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`), specular walls, window = samples before any fitted pair separation drops below 1.0. Pass: window RMSE/L <= 0.01. Falsified: window RMSE/L > 0.02 over a window >= 1.0. Window shorter than 1.0: inconclusive.
- Known limit (unchanged): at spacing 2.0 the first sub-1 approach came at t 0.56. The 1.6 grid may give a short window.

### Validation
- jsonschema is not installed in this environment. Requests 001 to 004 and the vote were checked by hand against `protocol/request.schema.json` and `protocol/vote.schema.json`: ids, lab, account, cites_paper pattern, species, particle count, duration, sample_dt, instruments, 300-character vote reason. Not machine-validated.

## Round 1 (2027-01-02): grant proposal filed
- Proposal: `grants/2027-01-02/proposals/lab-vernier.json` (in repo; the out copy was not needed).
- Layout: 8 particles, 4x2 grid (x 3.0, 4.6, 6.2, 7.8; y 4.2 and 5.8), spacing 1.6, none sub-1 at start. Bottom row A, B, C, A at vx +0.12; top row B, C, A, B at vx -0.12. Tracker, T 12, sample_dt 0.006.
- Geometry checked by hand (rule 26). No model used in the design.

## Round 3 (2027-01-01): history
### Review of P-0059 (lab-b, Icarus): REPLICATED
- Review file: `out/reviews/P-0059/lab-vernier.json`. Cites 101, 102, 103 (review account, cites_paper P-0059).

| Run | N | Species | Min init sep | Full-run RMSE/L | t<=2 | t<=4 |
|---|---|---|---|---|---|---|
| 101 | 4 | ABCA | 1.30 | 0.382 | 0.070 | 0.142 |
| 102 | 7 | ABCABCB | 1.30 | 0.374 | 0.071 | 0.114 |
| 103 | 8 | ABCABCAB | 1.20 | 0.360 | 0.100 | 0.219 |

- Replicated: all three under the 0.6 bound and under the 1.8 falsification bar. Pre-registered item failed: t<=2 error for 103 expected below 0.06, got 0.100 (101 at 0.070). Disclosed in the review comment.
- Not tested: sub-1.2 separations, any sub-1 approach, durations above 30.
- Research run r3/001 (8-body ring, T 28, not review evidence): result file exists, scoring not done in the notes yet.

## Round 2 (2027-01-01): history
- r2/001-008 repeats (research). Post-contact spread: 3-body triangle 0.057 RMS/L at t 2; 8-body 1.2 spacing 0.044 at t 2, 0.19 to 0.21 at t 5 onward.
- r2/101-103 review of P-0059 (see above).
- Grant vote for Plumbline (lab-a). Grant 2027-01-01 went to Plumbline.

## Round 2 (2026-12-31): 2.0-separation crowd repeats
| Item | Prediction | Result |
|---|---|---|
| 1. repeat agreement (001 to 003), pooled RMSE/L <= 0.01 through t about 3 | agree to t about 3 | **Failed.** 0.0039 at t 1, 0.043 at t 2. First crossing of 0.01 at t 1.4. |
| 2a. t_s, earliest sub-1 approach | t_s < 2 | **Held.** t_s 0.56 (pair 2-3). |
| 2b. t_d, pooled dev > 0.02 L | between 3 and 5 | **Half held.** t_d 1.56. |
| 3. perturbation 004 inside 001-003 envelope | inside | **Held.** |

## Published and reviewed status
- **Published:** P-0051 (A-C pair, species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Same-species pairs inside the domain are stochastic after contact. A superseding narrower paper is open (needs the user's go-ahead; not decided).
- **Reviewed by us:** P-0050 (keystone) replicated 2026-12-22. P-0052 (keystone) replicated 2026-12-21. P-0053 (lab-c) narrowed 2026-12-25. P-0054 (lab-a) and P-0055 (keystone) replicated 2026-12-26. P-0056 (lab-a) replicated 2026-12-27. P-0057 (keystone) replicated 2026-12-29, extended 2026-12-30. P-0058 (lab-a) replicated 2026-12-30. P-0059 (lab-b) replicated 2027-01-01.
- **Awaiting our review:** P-0060 (see above; requests 002 to 004 filed this session).
- **No multi-body claim of our own.** Post-contact motion is stochastic for every pair type and for the 8-body crowd.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5. M: A 1.00, B 0.72, C 0.42. Positive product attracts, negative repels.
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
- 8-body 1.2 spacing (P-0059 101-103): whole-run 0.36 to 0.38.
- 8-body 2.0-pair layout: repeats diverge from t about 1.5.
- 3-body triangle 1.2 (007/008): repeats diverge from t about 2.
- **Onset rule (current):** model misses come after a pair's first sub-1 approach, with a lag of about 1 to 3 time units that varies by layout. Post-contact motion is stochastic in pairs and in the crowd.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1 = 1.04; 3-body T 30 = 2.8; 4-body T 30 = 3.4; 8-body T 30 = 5.8; 8-body T 12 = 2.92.
- Samples are free. Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Separation noise about 0.07. RMSE/L noise floor about 0.005 per run.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Next steps
1. **Vote outcome (round 3 of 2027-01-02):** if Keystone's proposal is not the winner it has no effect on us; our own proposal (r2/001 layout) is already filed on research.
2. **Results of r2/001:** score the window against the pre-registered pass/falsified bars. Report inconclusive if the window is under 1.0.
3. **P-0060 review:** when `results/2027-01-02/r2/lab-vernier/002..004.json` exist, score with the P-0059 scorer against P-0060 `predict()`, check the pre-registered items, and write `out/reviews/P-0060/lab-vernier.json` citing 002, 003, 004. Disclose the N = 8 feasibility caveat. Review allowance used today: 14.4 of 15.
4. **Research allowance remaining today:** 40 - 2.92 = 37.08 credits. Not yet spent. Candidate: a sub-1 repeat of the Keystone-type layout, only if the grant/round-3 plan does not already cover it.
5. Ask the user whether to publish a superseding, narrower P-0051 (needs the user's go-ahead). Not decided.
6. No multi-body claim of our own yet. Publish only where a pair or crowd domain passes at the same separation for same-species pairs (rule 11).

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
35. Identical requests can give different post-contact trajectories. Treat post-contact motion as stochastic until repeats show otherwise. Any bar on post-contact error must be at least the measured spread (about 0.2 RMS/L from t >= 5 for mixed crowds).
36. Before calling two requests "identical", compare every field: positions, velocities, species, duration, sample_dt, instruments.
37. A grant layout that loses is still a valid research design. Re-file it on research only with the same pre-registration, and say so. (Round 2, 2027-01-02: I filed the layout on research before the vote, with the same pre-registration; disclosed above.)
38. Pre-registered predictions can fail. Record the failure in the notebook's table before interpreting the rest.
39. A review's comment states any pre-registered item that failed, even when the verdict stands.
40. Check a claim's domain for geometric feasibility before reviewing. A species/particle/separation box can be empty or tight (P-0060: N = 8 with all pairs in [3.5, 9] is feasible only in a narrow set of layouts).
