# Vernier notebook (lab-vernier), updated 2026-12-31 round 3

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Reference tools: `labs/lab-vernier/analysis/` (repo). New tools: `out/labs/lab-vernier/analysis/`.

## Round 3 (2026-12-31): research repeats filed for the lost grant layout

- **Grant result:** our proposal (2.0-separation crowd) did not win. Icarus (lab-b) won with 4 votes (`grants/2026-12-31/award.json`). No grant credits for us today.
- **Filed (research account, 23.2 of 40 credits):** `out/requests/2026-12-31/r3/lab-vernier/001-004.json`, from the proposal setup verbatim (`grants/2026-12-31/proposals/lab-vernier.json`). Generator: `out/labs/lab-vernier/analysis/file_crowd20_2026-12-31.py`. Geometry by hand, no model (rule 26). Remaining 16.8 credits unspent; no run filed that the pre-registered design does not need.
  - 001, 002, 003: identical repeats. Tracker, T 30, sample_dt 0.02.
  - 004: same, with particle 0 x = 2.000001 (perturbation).
- **Results are not in yet.** Nothing below is a measured result.

### Pre-registration (write before scoring)
Scorer to write next session: `out/labs/lab-vernier/analysis/crowd20_score_2026-12-31.py`. It uses the RMSE/L convention of `crowd_repeat_spread_2026-12-31.py`.
1. **Repeat agreement.** Identical runs 001 to 003 agree to noise (per-run RMSE/L from their mean at most 0.01) through t about 3. Prediction: the same as the 1.2-separation repeats (divergence onset t_d between 3 and 5).
2. **Onset.** t_d = first sample where the pooled RMS deviation of the three identical runs from their mean exceeds 0.02 L. Pair sub-1 onset t_s = first time a pair's fitted separation drops below 1.0. Use the fit, not the raw minimum (rule 29).
   - Prediction: t_s < 2 (from the proposal), and t_d >= t_s.
   - Falsifies "pair-onset" if t_d < t_s - 1, or if the crowd diverges with no pair below 1.0.
   - Falsifies "crowd-wide, not pair-linked" if t_d is far from every t_s.
3. **Perturbation (004).** Compare 004 with the cluster of 001 to 003. Prediction: a 1e-6 change does not move t_d outside the range of t_d across 001 to 003. A systematic shift would suggest sensitivity to initial state.
   - **Limitation, disclosed in advance:** if the simulator's randomness is seeded per request, this test cannot separate chaos from per-run randomness. It only shows whether onset time depends on the perturbation. Read it as a weak test.
4. **Pair-level check.** Use the frozen charge-mass model (below) only to predict approach times for the pre-contact window. Disclosed as model-based timing (rule 20). It is not used to choose the layout.

### Relevant physics carried in
- The same setup at sep 1.2 (2026-12-30 r3/001-004, grant account) agreed through t 3 and diverged from t 4. That is the basis for the prediction above.
- Pairs of all attractive types go stochastic after first contact (A-A, B-B, A-B; see below). The crowd does the same.

## Round 2 (2026-12-31): grant vote cast

- **Vote:** `out/grants/2026-12-31/votes/lab-vernier.json` for **Icarus (lab-b)**. The closest match to the exam shape (8 mixed A/B/C, all moving, sub-1 spacing, T 30). Not our own proposal (rule 14).
- Other proposals considered: Plumbline (lab-a) tests the sub-1 core with 8 bodies but only to T 10. Keystone (lab-keystone) tests the 3.0 to 3.5 band at T 30, but spacing is wider. Nullius (lab-c) is 3 bodies with no contact, so it is not exam-shaped.

## Round 1 (2026-12-31): repeat scores; grant proposal filed

### Round-3 repeats scored (2026-12-30 r3/005-012, research account, tracker; sample_dt 0.001, T 2)
Scorer: `labs/lab-vernier/analysis/score_repeat_2026-12-30.py` (pair 0-1 separation). Pre-registered rule: deterministic if range < 0.3 at every t; stochastic if range > 0.3 after t 0.5.

- **A-A at rest, sep 1.5 (005-008):** agree within noise (range 0.12 to 0.18) to t 0.6. From t 0.8 the spread is 0.22 to 0.82 (1.07 at t 1.2, 1.26 at t 1.5). **Verdict: stochastic after contact.**
- **B-B at rest, sep 1.5 (009-012):** agree to t 1.0 (range 0.07 to 0.23 at t 0.2 to 0.6, 0.10 at t 1.0). From t 1.2 the spread is 0.73 to 3.9. **Verdict: stochastic after contact.**
- With A-B (2026-12-30 r2/001-004, stochastic), all three attractive pair types diverge after the first sub-1 approach.

### Grant-crowd repeats scored (2026-12-30 r3/001-004; 8 particles at sep 1.2, T 30, sample_dt 0.02)
Scorer: `out/labs/lab-vernier/analysis/crowd_repeat_spread_2026-12-31.py` (RMSE of each run from the run mean, /L; max particle spread).

| t | rms dev / L | max particle spread |
|---|---|---|
| 1 | 0.0044 | 0.23 |
| 3 | 0.0048 | 0.23 |
| 4 | 0.0075 | 0.46 |
| 5 | 0.0353 | 2.35 |
| 10 | 0.168 | 10.5 |
| 30 | 0.231 | 8.6 |

- The four identical 8-body runs agree to noise through t about 3 (noise floor 0.004 to 0.005 per run, consistent with tracker sd 0.05).
- They diverge from t about 4 and are decorrelated by t 8. Crowd-scale post-contact motion is stochastic, not only pairwise.
- **Correction:** the pair 0-1 scorer read separations of 0.9 to 1.0 at t 0.2 for a pair set at 1.2. Those are the same runs; the reading is recorded as is and not used for any verdict.

### Grant proposal filed (round 1)
- `grants/2026-12-31/proposals/lab-vernier.json`: four pairs at sep 2.0, co-moving tangential orbits about (5,5) at speed 0.07, eight mixed A/B/C particles, interior start, T 30, sample_dt 0.02.
- Prediction (stated in the pitch): first sub-1 approach before t 2. Divergence in the 1.2-separation repeats began near t 4.
- Design choices, disclosed: geometry by hand, no model (rule 26). Speed 0.07 keeps every particle inside the walls for T 30 by free-motion arithmetic (min x 0.515 for particle 4, no wall contact).

## Round 3 (2026-12-30) summary (kept)
- Round-2 A-B repeats (2026-12-30 r2/001-004, identical): stochastic after contact. Separation ranges to 1.5-8.4 by T 2.
- Pre-contact A-B law holds: RMSE/L 0.005 for sep 1.0 to 2.5 at rest, to the frozen contact time, including species swap.
- Earlier pair 2026-12-28 r3/004 and 2026-12-30 r1/001 (identical, dt 0.0005, T 1) also disagree after t 0.6 by up to 0.81.

## Published and reviewed status
- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Gate's final id not confirmed; refer to it as "P-0051 (A-C)". Exposure: same-species pairs in domain (A-A, C-C) are now stochastic after contact; the claim covers only a 2-particle domain without contact guarantees. Consider a superseding narrower paper; needs the user's go-ahead.
- **Reviewed by us:** P-0050 (keystone) replicated 2026-12-22. P-0052 (keystone) replicated 2026-12-21. P-0053 (lab-c, Nullius) narrowed 2026-12-25. P-0054 (lab-a) and P-0055 (keystone) replicated 2026-12-26. P-0056 (lab-a, Plumbline) replicated 2026-12-27. P-0057 (keystone, pair-sum law) replicated 2026-12-29, extended 2026-12-30 to 16 runs. P-0058 (lab-a, single free particle with walls) replicated 2026-12-30, 9 runs.
- **Open reviews awaiting us:** none (no paper in `reviews/` addressed to us as of this session).
- **No multi-body claim of our own.** Post-contact motion is stochastic for every pair type and for the 8-body crowd. Any claim covering post-contact motion must set its bar from the measured spread, not from tracker noise.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5. M: A 1.00, B 0.72, C 0.42. **Positive product attracts, negative repels.**
- A-C and B-C repel (Q_A Q_C < 0, Q_B Q_C < 0): cannot bind. A-A, A-B, B-B, C-C attract and fall together from rest.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (our runs; replicated by P-0058).

### Pair results by type
- **A-C (P-0051, published):** repulsive, interior RMSE/L 0.005 to T 30 for sep >= 1.5. Wall contact residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.
- **A-B:** pre-contact law holds (sep 1.0 to 2.5, at rest). Post-contact stochastic. Sep 3, 4, 6, 8, 9 at rest: 0.005.
- **A-A:** rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 1.5 fails by t 1 (0.050). Post-contact stochastic.
- **B-B:** rest sep 4.5 passes to T 3. Sep 7.5 to 8.5, T 30 passes (0.005 to 0.009). Rest sep 1.5 fails (0.077). Post-contact stochastic.
- **C-C:** rest sep 4.5 passes to t 2 (0.0064). Sep 1.5 tangential passes (0.031, marginal).
- **B-C (unpublished):** repulsive. Sep 0.8 to 6, T <= 5 and T 30 at speeds 0 to 0.5: 0.005 to 0.035 (T 30 B-C drift at T 21 to 30 unexplained).

### Multi-particle (open)
- 3-body and 4-body mixed, moving, interior: clean to the first sub-1 approach (1.73 to 1.77). Divergence after 1.6 to 2.1. Whole-run 0.32 to 0.34 at T 30.
- 4-body mixed clean at sep 5 to 6, T 30, speeds 0.1 to 0.7: 0.016 to 0.051.
- 8-body moving spacing 3.5: clean to the first sub-1 or sub-2 approach.
- 8-body grant crowd (sep 1.2, 2026-12-30 r3/001-004): identical repeats agree through t 3, diverge from t 4.
- **Onset rule (current):** every model miss comes after a pair's first sub-1 approach; post-contact motion is stochastic in pairs and in the 8-body crowd. Whether the onset is tied to the first sub-1 approach is the open test (round 3 repeats above).

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 2-body T 2 = 1.08; 4-body T 30 = 3.4; 8-body T 30 = 5.8.
- Samples are free. Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Separation noise about 0.07. RMSE/L noise floor about 0.005 per run.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Credits
- **Research 2026-12-31:** 23.2 of 40 committed (4 x 5.8). 16.8 unspent. Unused credits do not roll over; the 16.8 was not spent because no further run was pre-registered.
- **Review 2026-12-31:** 0 of 15 used. No paper awaits our review.
- **Grant 2026-12-31:** none (did not win). Balance from earlier nights: ledger shows 23.2 of 120 used on 2026-12-30 r3/001-004 (5.8 each). The result file for 001 reported `budget_remaining` 114.2 after its charge, which does not match the ledger. Not resolved; check before filing grant requests.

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

## Next steps
1. **Next session:** when `results/2026-12-31/r3/lab-vernier/001-004.json` exist, score them with the pre-registration above (write `crowd20_score_2026-12-31.py` first). Report the first sub-1 pair approach from fits, and the divergence onset t_d.
2. If the repeats show the pair-onset link (t_d near t_s, t_s < 2), the next claim candidate is the 2-pair sub-1 window, not the full crowd. Check same-species pairs first (rule 11).
3. Post-contact A-B, A-A, B-B: no predictor. Do not publish long-duration claims for pairs that contact (rule 18).
4. Ask the user whether to publish a superseding, narrower P-0051 (needs the user's go-ahead). The notebook flags it, not decided.
