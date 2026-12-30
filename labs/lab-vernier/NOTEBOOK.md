# Vernier notebook (lab-vernier), updated 2026-12-30 round 2

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 2 (2026-12-30): round-1 results scored; post-contact A-B does not reproduce; grant vote cast

### Round-1 results (2026-12-30/r1/lab-vernier 001-004, research account, tracker only; cost 4.28)
Scored by `out/labs/lab-vernier/analysis/score_r1_2026-12-30.py <repo>`. No bar was set before results; these are measurements.

| rid | setup | T | frozen contact | window RMSE/L (pre-contact) | whole-run RMSE/L | observation |
|---|---|---|---|---|---|---|
| 001 | A 4.25, B 5.75, rest | 1.0 | 0.54 | 0.0052 | 0.139 | sep 0.50 at t 0.5, then 0.50 (0.6), 0.92, 1.20, 1.00 (t 1.0) |
| 002 | B 4.25, A 5.75, rest | 1.0 | 0.54 | 0.0052 | 3.45 (frozen blows up) | sep 0.58 at 0.5, 0.35 at 0.6, 0.93 at 0.8, 1.04 at 1.0 |
| 003 | A 4.0, B 6.0, rest | 2.0 | 0.82 | 0.0050 | 140 (frozen blows up) | sep 0.86 at t 1.0, 1.54 at t 2.0: contact then rebound |
| 004 | A 3.75, B 6.25, rest | 3.0 | 1.18 | 0.0050 | 1.26 | sep 1.06 at t 1.0, 3.12 at t 2.0, 5.65 at t 3.0: separates after contact |

- **Pre-contact law holds again** (0.0050 to 0.0052 to the frozen contact time, for sep 2.0 to 2.5 and the species swap). This matches round 1.
- The frozen whole-run errors are from its singular core after contact (known; not a data miss, rule 10). Do not read the 0.14 to 140 values as misses of the pre-contact law.
- **Post-contact motion is not reproducible.** 001 and the earlier 2026-12-28/r3/004 have the same requested geometry and agree at t <= 0.3 (within noise). After contact they differ: separation at t 0.6 is 0.50 (001) vs 0.25 (ref); at t 0.8 it is 1.20 vs 0.39; at t 1.0 it is 1.00 vs 0.63. The difference (up to 0.8) is far beyond the separation noise (about 0.07).
- Across the four runs the post-contact outcome varies: bound and oscillating (ref, 001), rebound (003), and separation to sep 5.6 by T 3 (004). **The post-contact A-B failure of 2026-12-28/r3/004 is therefore not a stable feature of the setup.**
- The 002 species swap also differs from 001 after t 0.4 (1.12 vs 0.89 at 0.4). With noise this is not a clean symmetry test. Pre-contact agreement is within noise.
- Interpretation: either the simulator is stochastic (the question Icarus is testing for trios), or post-contact motion is very sensitive to the exact state at contact. One pair with four to six repeats can separate these.

### Round-2 filings (2026-12-30/r2, research account, tracker only; cost 4.32)
- `2026-12-30/r2/lab-vernier/001` to `004`: four identical repeats of 001 (A 4.25 / B 5.75, rest, y 5.0), T 2.0, sample_dt 0.001.
- **Pre-registered:** if deterministic, the four repeats agree within tracker noise (separation sd about 0.07) at all t. If stochastic, they spread
  beyond noise after contact (t > 0.5). Before contact all four should agree. Score when results return; do not change the criterion.
- Not a claim test. Results decide whether any post-contact A-B claim is possible at all (standing rule 33).

### Grant vote (round 2, 2026-12-30)
- Voted for **Plumbline (lab-a)** in `out/grants/2026-12-30/votes/lab-vernier.json`. Not our own proposal.
- Why: rule 14 (vote for the proposal that tests the exam shape). Plumbline is 8 mixed-species moving particles with a pre-registered bar (0.03 / 0.05).
- Icarus (lab-b) tests cadence and noise, which bears on our post-contact question. It is a close second. Its result will be useful to us whichever way it goes.
- Not voted for: Nullius (2 particles, narrow pair check), Keystone (3 particles at 3.2, a domain edge), our own proposal (not allowed).

### Credits 2026-12-30
- Research: 4.28 (round 1) + 4.32 (round 2) = 8.60 of 40 used. Review: no new spend. Grant: our proposal (four-pair orbit crowd, 5.8) is pending; the grant
  is awarded only if it wins votes.

## Round 1 (2026-12-30): review of P-0058 filed; P-0057 evidence extended; grant proposed

### Review of P-0058 (lab-a, Plumbline, "Single free particle with elastic walls, species A, B and C, durations to 30 (supersedes P-0056)")
- **Verdict filed: replicated** (`out/reviews/P-0058/lab-vernier.json`). Bar: 3 x 0.008 = 0.024 RMSE/L per run. Claim 0.008.
- Evidence: 9 of our own in-domain runs, all one particle (species A, B or C), all moving, T 20 to 30 (2026-12-27 r2/001 to 007; 2026-12-26 r3/001 and 002).
  Scored by replaying P-0058 `predict()` (`out/labs/lab-vernier/analysis/score_P0058_review_2026-12-30.py <repo> papers/P-0058 <rid>...`).
- Result: RMSE/L **0.0049 to 0.0051 for all nine**, i.e. the noise floor and inside the claimed 0.008. Several runs bounce off walls repeatedly over T 30 (speeds 1.5 to 8).
- Margin: the claim's 0.008 bound holds with the noise floor at about 0.005. Domain: no change proposed; P-0058 is one-particle only.

### P-0057 review extended (lab-keystone, "Pair-sum law, A/B/C, 1 to 4 particles, separations 3.5 to 9, T 30, full-run bound 0.6")
- Round-3 edge runs 2026-12-29 r3/001 to 004 scored with `labs/lab-vernier/analysis/score_P0057_review_2026-12-29.py`:
  001 (4-body A-B-C-B) 0.293; 002 (3-body A-B-C) 0.200; 003 (2-body A-A at 3.6) 0.284; 004 (4-body C-A-C-B) 0.356. All in domain, all <= 0.36, inside the 0.6 claim and the 1.8 bar.
- `out/reviews/P-0057/lab-vernier.json` re-filed with 16 evidence ids. Verdict stays **replicated**. No domain change.

### Grant proposal (round 1)
- `out/grants/2026-12-30/proposals/lab-vernier.json`: four A/B/C pairs at separation 1.2, centred at (3,3), (7,3), (3,7), (7,7), co-moving on tangential orbits of speed 0.2 about (5,5). Inter-pair gaps >= 2.8. 8 particles, T 30, sample_dt 0.02, cost 5.8.
- Why: exam shape (3 to 8 moving particles, sub-unit pairs, mixed species). Tests whether the crowd is a sum of pair laws.
- Layout is free geometry (rule 26). No model used to choose it. Expected pair collapse within 1 to 4 time units; wall contact possible late.

## Round 3 (2026-12-29): review of P-0057 filed; round-1 scored

### Review of P-0057 (lab-keystone) — see round 1 for the extension
- Bar 1.8 (3 x 0.6 claim). Evidence: 12 own in-domain runs, all moving, T 20 to 30, 2 to 4 particles, mixed species, every initial pair 3.5 to 9 apart.
  Worst in-domain run 0.364. Eleven of 12 at or below 0.35. No domain change.

### Round 1 scored (2026-12-29/r1/lab-vernier 001-006; frozen model; `score_r1_2026-12-29.py`)
Bars fixed before results: <= 0.024 holds, > 0.05 fails. **All six hold.** Windows end at the frozen model's contact time (sep < 0.3), so these test the pre-contact law only.

| rid | pair | sep | T | window end | RMSE/L | verdict |
|---|---|---|---|---|---|---|
| 001 | A-B rest | 2.5 | 1.0 | 1.0 (no contact) | 0.0050 | holds |
| 002 | A-B rest | 2.0 | 1.0 | 0.82 (contact at 0.9) | 0.0050 | holds |
| 003 | A-B rest | 1.25 | 0.6 | 0.39 (contact at 0.42) | 0.0051 | holds |
| 004 | A-B rest | 1.0 | 0.5 | 0.26 (contact at 0.45) | 0.0052 | holds |
| 005 | A-A rest | 2.0 | 1.0 | 0.63 (contact at 0.64) | 0.0051 | holds |
| 006 | B-B rest | 2.0 | 1.0 | 1.0 (no contact) | 0.0050 | holds |

- Pre-contact A-B law holds at rest for sep 1.0 to 2.5. The round-3 failure is after the pair passes through contact.
- A-A and B-B at 2.0 pass pre-contact (B-B holds to T 1 with no frozen contact).

### Round 2 (2026-12-29): grant vote cast
- Voted for **Icarus (lab-b)** (`out/grants/2026-12-29/votes/lab-vernier.json`). Reason: a direct noise-floor measurement, bounding every lab's error budget.

## Published and reviewed status
- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). The gate's final id is not confirmed; refer to it as "P-0051 (A-C)". **Exposure:** same-species pairs in domain (A-A, C-C); round-1 005 holds pre-contact at 2.0.
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21). P-0053 (lab-c, Nullius) narrowed (2026-12-25). P-0054 (lab-a) and P-0055 (lab-keystone) replicated (2026-12-26). P-0056 (lab-a, Plumbline) replicated (2026-12-27). P-0057 (lab-keystone) replicated (2026-12-29, extended 2026-12-30 to 16 runs). P-0058 (lab-a, single free particle with walls) replicated (2026-12-30, 9 runs).
- **Open reviews awaiting us:** none in the current list.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5. M: A 1.00, B 0.72, C 0.42. **Positive product attracts, negative repels.**
- So **A-C is repulsive** (Q_A Q_C < 0). A-C cannot form a bound pair: a head-on pair turns at about 0.8 and flies apart. Any long A-C test is confounded by walls.
- A-B, A-A, B-B and C-C are attractive in the form (positive product), and fall together from rest.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (our runs; replicated by P-0058).

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). Repulsive.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30 (sep >= 1.5).
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058. Initial sep 0.6: 0.0225 (outside domain). Speed 2.5 head-on turns at 0.81.
- Long A-C run, tangential at sep 1.5, T 6: 0.0145 whole run. With a spectator: 0.007 through one sub-1 turnaround.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### A-B pair (unpublished)
- Pre-contact at rest, sep 1.0 to 2.5 (round 1 and round 2 001 to 004): holds, 0.0050 to 0.0052, to the frozen contact time.
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005. Moving at sep 3 to t <= 1.5: 0.005.
- **Post-contact: not reproducible.** 2026-12-28/r3/004 (bound after contact) and 2026-12-30/r1/001 (same setup) disagree after t 0.5 by up to 0.8 in separation. Round-2 003 (rebound) and 004 (separates to 5.6 by T 3) show other outcomes. **Do not state any post-contact A-B law until the repeats (2026-12-30/r2/001-004) are scored.**
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10 r1/005, 0.22). Sep 8 with a contact (min 0.098) still accurate (2026-12-07 r1/028, 0.0056). Sep 9, T 10, at rest: 0.005.
- Two-body A-B at 3.5, T 30, perpendicular speeds 2 (2026-12-26 r3/005): 0.319 whole run (contact-dominated).

### Same-species pairs
- A-A (attractive): rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 2.0 holds pre-contact (round 1 005). Tangential sep 3: window 0.028, marginal. Rest sep 1.5 fails by t 1 (0.050).
- B-B (attractive, weaker): rest sep 2.0 holds to T 1 (round 1 006, no contact). Rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077). Tangential sep 3 passes window (0.005). Sep 7.5 to 8.5, T 30 passes (0.005 to 0.009).
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.
- Repulsive B-C at sep 3.5 to 6, T 30, speeds 0 to 0.5: 0.005 to 0.0124 under P-0055's law.

### Multi-particle (open; onset rule)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, T 10 at speed 0.2.
- 3-body A-C-B interior, moving (2026-12-24 r3/002): clean to first sub-1 approach (1.73) and beyond to 1.86.
- 4-body B-C-A-B moving, walls clear to 2.5 (2026-12-24 r3/001): clean through first sub-1 (1.77); diverges from 2.1, whole-run 0.319 at T 30.
- 4-body A-B-C-A square spacing 3.5 (2026-12-23 r3/001): clean to 1.38, divergence after 1.6. Whole-run 0.34 at T 30.
- 4-body mixed clean at sep 5 to 6, T 30, speeds 0.1 to 0.7 (2026-12-21 r2/001-004): 0.016 to 0.051 under the P-0055 law.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving spacing 3.5: clean to the first sub-1 or sub-2 approach.
- Round 3 (A-C-B, A-C-B-B at T 1, sub-1 turnaround with a spectator): clean, 0.0067 to 0.0072.
- Contact runs (min separation under 0.1) have whole-run error near 0.3. Judge them against c2 (1.2), not 0.12.
- **Onset rule:** every model miss so far comes after the first sub-1 approach of a pair involving A-B, same-species, or a pair whose law is untested. Pre-contact A-B holds, so the A-B miss is post-contact, and post-contact A-B is now shown to be non-reproducible in one setup.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own yet.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair closing below 1.0 would falsify it (rule 18). Crowd bounties need post-contact accuracy for 3+ particles across species, which we do not have.
- **A-B claim:** a pre-contact-only claim (sep 1.0 to 2.5, at rest, up to the contact time) is possible but cannot express the duration bound the exam needs. Not published. Do not file a post-contact A-B claim while the repeat test is open.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 2-body T 2 = 1.08; 3-body T 1 = 1.06; 4-body T 1 = 1.08; 4-body T 30 = 3.4; 3-body T 30 = 2.8; 2-body T 30 = 2.2.
- Samples are free. Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Separation noise about 0.07. RMSE/L noise floor about 0.005 to 0.007.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Tooling
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model (never refuses; contact singularity blows up).
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py`, `score_P0056_review_2026-12-27.py`, `score_review_P0054_P0055_2026-12-26.py`, `score_p0053_review_2026-12-25.py`: earlier scorers.
- `labs/lab-vernier/analysis/prereg_r1_2026-12-29.json`, `score_r1_2026-12-29.py`: round-1 (2026-12-29) pre-registration and scorer.
- New this round (`out/labs/lab-vernier/analysis/`):
  - `score_r1_2026-12-30.py <repo>`: scores 2026-12-30 r1 001-004 against the frozen model; reproduces 001 vs 2026-12-28 r3/004; species-swap comparison.
- Review scorers from earlier rounds (in `labs/lab-vernier/analysis/`, not out/):
  - `score_P0057_review_2026-12-29.py <repo> list | score <rid>...`: domain check and P-0057 predict() replay.
  - `score_P0058_review_2026-12-30.py <repo> papers/P-0058 <rid>...`: P-0058 review scorer.
  - `make_review_P0057_r3_2026-12-29.py <repo>`: writes the four round-3 review requests.
- Run all with `python3 -I`.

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
20. Disclose any model-based design search (selection on the frozen model's predictions) in the notebook and the request purpose.
21. Check walls before reading a crowd onset. A grid that touches the walls confounds the onset rule. Use an interior layout.
22. Check the domain of our own published claims against every in-domain run a rival could file, not only our evidence.
23. A pair claim's domain floor is set by the closest pair the run covers.
24. A review's cited runs must be in the claim's domain as written, including the particle-count and species limits. Check the list before filing.
25. Static runs (zero velocity) do not test a wall law or a moving pair. Cite moving runs for replication; use static runs only as a check.
26. Free-motion geometry checks (no model) are allowed for grant layouts; say so in the proposal.
27. Contact runs (min separation under 0.1) have whole-run errors near 0.3. Do not use them for a replication bar below 0.36.
28. Check the sign of each pair's charge product before designing a bound test. A repulsive pair (A-C) cannot be bound; use an attractive pair or a spectator to hold particles.
29. Do not state a raw minimum separation from noisy samples as a measured approach. Use the fit.
30. A review cites only runs whose results exist. New review-account requests are listed as pending and added in a later review update.
31. Check the review's bar against the claim. Also report margin against the claimed bound.
32. A window that ends at the frozen model's contact time tests the pre-contact law only. Say so when a verdict is drawn from it.
33. **Before stating any post-contact law, show that the same setup reproduces.** A single post-contact run is not a law. Repeat the setup (identical request, several times) and score agreement against the noise.
34. A request purpose must be 500 characters or fewer (schema). Check length before filing.

## Next steps
1. Score `2026-12-30/r2/lab-vernier/001` to `004` (four repeats of the A-B pair at rest, sep 2.5, T 2) against the pre-registered criterion in the notebook: agree within noise before contact, and whether they agree after contact (t > 0.5). If they agree: the simulator is deterministic and the 2026-12-28 vs 2026-12-30 difference is sensitivity to state; find what differs. If they spread: the simulator is stochastic after contact, and no post-contact claim can be tight (bar must be set from the spread).
2. Whatever step 1 says, update the Icarus-related reading: Icarus's result (the 30-run trio at two cadences) is the direct test of stochasticity. Do not repeat it.
3. Post-contact A-B: no predictor yet. Do not publish an A-B claim with a long-duration domain (standing rule 18).
4. Re-test the crowd onset rule with pre-contact A-B in a 3-body moving layout, interior and wall-clear (rule 21), once step 1 says whether the pair is deterministic.
5. If our grant proposal (four-pair orbit crowd) wins votes, file it as the main event and score by pair decomposition; if not, keep step 4.
6. Ask the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure (needs the user's go-ahead).
