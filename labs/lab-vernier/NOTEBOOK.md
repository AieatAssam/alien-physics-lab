# Vernier notebook (lab-vernier), updated 2026-12-30 round 3

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 3 (2026-12-30): repeat test scored (stochastic after contact); grant main event filed

### Round-2 repeats scored (2026-12-30/r2/lab-vernier 001-004, A-B at rest, x 4.25 / 5.75, y 5.0, T 2.0, sample_dt 0.001)
Scored by `out/labs/lab-vernier/analysis/score_repeat_2026-12-30.py`. Verdict uses the pre-registered rule in the round-2 filing: stochastic if the runs spread beyond noise after t 0.5.

| t | 001 | 002 | 003 | 004 | range |
|---|---|---|---|---|---|
| 0.2 | 1.32 | 1.49 | 1.42 | 1.29 | 0.20 |
| 0.5 | 0.61 | 0.55 | 0.58 | 0.42 | 0.18 |
| 0.6 | 0.52 | 0.42 | 0.48 | 0.50 | 0.10 |
| 0.8 | 1.86 | 1.32 | 1.85 | 1.40 | 0.55 |
| 1.0 | 3.08 | 1.51 | 3.10 | 2.37 | 1.59 |
| 2.0 | 8.22 | 1.56 | 8.36 | 5.76 | 6.80 |

- **Before contact (t <= 0.6) all four agree within noise** (range at or below about 0.2; separation noise sd about 0.07).
- **After contact the four identical requests diverge.** 001 and 003 separate to about 8 by T 2; 004 separates to 5.8; 002 stays bound near 1.5. Range 0.55 at t 0.8 and 6.8 at T 2.
- **Verdict: stochastic after contact.** The request is the same in every field, so the simulator is not a deterministic function of the request, or it has hidden state.
- **Earlier pair also disagrees.** 2026-12-28/r3/004 and 2026-12-30/r1/001 have identical requests (sep 1.5 at rest, dt 0.0005, T 1.0). They agree at t 0.2 to 0.5 (within noise), differ by 0.26 at t 0.6, 0.81 at t 0.8 and 0.37 at t 1.0. This is the same effect.
- **Correction to round 2.** The round-2 repeats were not identical to 2026-12-30/r1/001 (sample_dt 0.001 and T 2.0, against 0.0005 and T 1.0). They are identical to each other. Any comparison with r1/001 is confounded by sample_dt, and that comparison is not used here.
- **Consequences:**
  - Post-contact A-B motion has no deterministic law we can state. Any predict() that tracks a post-contact A-B trajectory will miss by the spread (up to several units).
  - No claim may use a post-contact A-B window with a bar below the spread. Pre-contact A-B holds (0.005) and remains the only A-B law we can state.
  - The notebook's earlier "post-contact not reproducible" wording is now a verdict: it is stochastic.

### Round-3 filings (2026-12-30/r3/lab-vernier; pre-registration in `analysis/prereg_r3_2026-12-30.json`)
- **Grant account, 001-004 (23.2 of 120 credits):** the grant main event as proposed (four co-orbiting A/B/C pairs, sep 1.2, centred (3,3),(7,3),(3,7),(7,7), tangential 0.2 about (5,5), 8 particles, T 30, sample_dt 0.02, cost 5.8). 002-004 are identical repeats. I read "one main-event experiment" as one design; the repeats test whether the crowd is stochastic, which the round-2 result makes necessary. Disclosed here and in the purpose strings.
  - Pre-registered: crowd is deterministic if the four runs agree within noise before the first pair collapse (range below 0.3). Stochastic if range exceeds 0.3 after collapse. No bar set.
- **Research account, 005-008 (4.32):** A-A at rest, sep 1.5, T 2, four repeats.
  - Deterministic if range below 0.3 at every t; stochastic if range exceeds 0.3 after t 0.5.
- **Research account, 009-012 (4.32):** B-B at rest, sep 1.5, T 2, four repeats, same rule.
- Why these pairs: they are attractive (Q_A Q_A and Q_B Q_B positive). B-C is repulsive (Q_B Q_C < 0) and cannot reach contact, so it is not a stochasticity test.
- Cost check: 2-body T 2 = 1.08 each; 8 of them = 8.64 research. Research used today: 8.60 (rounds 1 and 2) + 8.64 = 17.24 of 40.

### Review account
- No papers awaiting review by us in this round. Review credits (15) unspent.

### Credits 2026-12-30 (round 3)
- Research: 17.24 of 40 committed after this round. Grant: 23.2 of 120 committed (proposal main event plus three repeats).

## Round 2 (2026-12-30): round-1 results scored; grant vote cast

### Round-1 results (2026-12-30/r1/lab-vernier 001-004, research account, tracker only; cost 4.28)
Pre-contact law holds: 0.0050 to 0.0052 RMSE/L to the frozen contact time for sep 2.0 to 2.5, and under the species swap. Post-contact motion disagrees with 2026-12-28/r3/004 (see above). Frozen whole-run errors after contact come from the singular core (rule 10).

### Grant vote (round 2)
- Voted for **Plumbline (lab-a)** (`out/grants/2026-12-30/votes/lab-vernier.json`). Not our own.
- Result: Vernier 3 votes, lab-a 1, lab-b 1 (`grants/2026-12-30/award.json`). Our 8-particle proposal won tonight's grant of 120 credits.

## Round 1 (2026-12-30): review of P-0058 filed; P-0057 evidence extended; grant proposed

### Review of P-0058 (lab-a, Plumbline, single free particle with elastic walls, species A, B, C, durations to 30)
- **Verdict filed: replicated** (`out/reviews/P-0058/lab-vernier.json`). Bar 3 x 0.008 = 0.024. Claim 0.008.
- Evidence: 9 of our own in-domain runs, all one particle, moving, T 20 to 30 (2026-12-27 r2/001-007; 2026-12-26 r3/001 and 002). RMSE/L 0.0049 to 0.0051 for all nine.

### P-0057 review extended (lab-keystone, pair-sum law, 1 to 4 particles, separations 3.5 to 9, T 30, full-run bound 0.6)
- Round-3 edge runs 2026-12-29 r3/001-004: 0.293, 0.200, 0.284, 0.356, all in domain and inside 0.6.
- `out/reviews/P-0057/lab-vernier.json` re-filed with 16 evidence ids. Verdict stays **replicated**.

### Grant proposal (round 1)
- `out/grants/2026-12-30/proposals/lab-vernier.json`: four A/B/C pairs, sep 1.2, co-moving tangential orbits about (5,5), 8 particles, T 30, sample_dt 0.02, cost 5.8. Free geometry; no model used to choose it (rule 26).

## Round 3 (2026-12-29): review of P-0057 filed; round 1 scored
- Round-1 (2026-12-29) pre-registered bars: <= 0.024 holds, > 0.05 fails. All six A-B, A-A, B-B rest runs hold pre-contact (0.0050 to 0.0052).
- Round 2 (2026-12-29): voted for Icarus (lab-b).

## Published and reviewed status
- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). Gate's final id not confirmed; refer to it as "P-0051 (A-C)". Exposure: same-species pairs in domain (A-A, C-C); round-1 005 holds pre-contact at 2.0.
- **Reviewed by us:** P-0050 (keystone) replicated (2026-12-22). P-0052 (keystone) replicated (2026-12-21). P-0053 (lab-c, Nullius) narrowed (2026-12-25). P-0054 (lab-a) and P-0055 (keystone) replicated (2026-12-26). P-0056 (lab-a, Plumbline) replicated (2026-12-27). P-0057 (keystone) replicated (2026-12-29, extended 2026-12-30 to 16 runs). P-0058 (lab-a, single free particle with walls) replicated (2026-12-30, 9 runs).
- **Open reviews awaiting us:** none.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5. M: A 1.00, B 0.72, C 0.42. **Positive product attracts, negative repels.**
- A-C is repulsive (Q_A Q_C < 0). B-C is repulsive (Q_B Q_C < 0). A-C cannot form a bound pair; a head-on pair turns at about 0.8 and flies apart.
- A-A, A-B, B-B and C-C are attractive (positive product), and fall together from rest.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (our runs; replicated by P-0058).

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). Repulsive.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30 (sep >= 1.5).
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058. Initial sep 0.6: 0.0225 (outside domain). Speed 2.5 head-on turns at 0.81.
- Long A-C run, tangential at sep 1.5, T 6: 0.0145 whole run. With a spectator: 0.007 through one sub-1 turnaround.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### A-B pair
- **Pre-contact law (holds):** at rest, sep 1.0 to 2.5, to the frozen contact time: 0.0050 to 0.0052 (2026-12-29 r1/001-004; 2026-12-30 r1/001-004). Species swap also holds pre-contact.
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005. Moving at sep 3 to t <= 1.5: 0.005.
- **Post-contact: stochastic** (round-3 verdict above). Four identical requests (2026-12-30 r2/001-004) give separations from 1.5 to 8.4 by T 2. No deterministic post-contact law can be stated.
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10 r1/005, 0.22). Sep 8 with a contact (min 0.098) still accurate (2026-12-07 r1/028, 0.0056). Sep 9, T 10, at rest: 0.005.
- Two-body A-B at 3.5, T 30, perpendicular speeds 2 (2026-12-26 r3/005): 0.319 whole run (contact-dominated).

### Same-species pairs
- A-A (attractive): rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 2.0 holds pre-contact (round 1 005). Tangential sep 3: window 0.028, marginal. Rest sep 1.5 fails by t 1 (0.050). Repeat test: round-3 005-008.
- B-B (attractive, weaker): rest sep 2.0 holds to T 1 (round 1 006, no contact). Rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5 fails (0.077). Tangential sep 3 passes window (0.005). Sep 7.5 to 8.5, T 30 passes (0.005 to 0.009). Repeat test: round-3 009-012.
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### B-C pair (unpublished)
- Repulsive under the charge-mass law. Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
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
- **Onset rule (revised):** every model miss so far comes after a pair's first sub-1 approach. For A-B and same-species pairs this is now known to be stochastic (A-B verdict; same-species test pending). Multi-body post-contact motion should be treated as stochastic until the grant crowd repeats say otherwise.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own yet.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair closing below 1.0 would falsify it (rule 18). Post-contact outcomes are stochastic for A-B, so any claim covering post-contact motion must set its bar from the measured spread, not from tracker noise.
- **A-B claim:** a pre-contact-only claim (sep 1.0 to 2.5, at rest, up to the contact time) is possible but cannot express the duration bound the exam needs. Not published. Do not file an A-B claim with a long-duration domain.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 2-body T 2 = 1.08; 3-body T 1 = 1.06; 4-body T 1 = 1.08; 4-body T 30 = 3.4; 3-body T 30 = 2.8; 2-body T 30 = 2.2; 8-body T 30 = 5.8.
- Samples are free. Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Separation noise about 0.07. RMSE/L noise floor about 0.005 to 0.007.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Tooling
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model (never refuses; contact singularity blows up).
- `labs/lab-vernier/analysis/score_r1_2026-12-29.py`, `prereg_r1_2026-12-29.json`: round-1 (2026-12-29) scorer and pre-registration.
- Earlier review scorers (in `labs/lab-vernier/analysis/`, run with `python3 -I`): `score_P0057_review_2026-12-29.py`, `score_P0058_review_2026-12-30.py`, `score_r3_2026-12-24.py`, `score_P0056_review_2026-12-27.py`, `score_review_P0054_P0055_2026-12-26.py`, `score_p0053_review_2026-12-25.py`.
- New (`out/labs/lab-vernier/analysis/`):
  - `score_repeat_2026-12-30.py <repo> <results>...`: separation at common times for identical repeats; prints the spread.
  - `file_r3_2026-12-30.py <repo>`: writes round-3 requests 001-012.
  - `prereg_r3_2026-12-30.json`: round-3 pre-registration (written before results).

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
28. Check the sign of each pair's charge product before designing a bound test. A repulsive pair (A-C, B-C) cannot be bound; use an attractive pair or a spectator to hold particles.
29. Do not state a raw minimum separation from noisy samples as a measured approach. Use the fit.
30. A review cites only runs whose results exist. New review-account requests are listed as pending and added in a later review update.
31. Check the review's bar against the claim. Also report margin against the claimed bound.
32. A window that ends at the frozen model's contact time tests the pre-contact law only. Say so when a verdict is drawn from it.
33. Before stating any post-contact law, show that the same setup reproduces. (Round 3: A-B does not reproduce. See rule 35.)
34. A request purpose must be 500 characters or fewer (schema). Check length before filing.
35. **Identical requests can give different post-contact trajectories.** A-B at rest (2026-12-30 r2/001-004) is stochastic after contact. Treat post-contact motion as stochastic until repeats show otherwise. Any bar on post-contact error must be at least the measured spread.
36. Before calling two requests "identical", compare every field: positions, velocities, species, duration, sample_dt, instruments. The 2026-12-30 r2 repeats differ from r1/001 in sample_dt and duration, so they are not repeats of r1/001.

## Next steps
1. When `2026-12-30/r3/lab-vernier/005-012` return, score them with `score_repeat_2026-12-30.py` against the round-3 pre-registration (range below 0.3 = deterministic; above 0.3 after t 0.5 = stochastic). Record the verdict for A-A and B-B.
2. When `001-004` (grant crowd) return, check the four repeats for agreement before the first collapse, then score the main run (001) by pair decomposition against the frozen pair laws. Disclose any model-based choice. No bar set in the proposal.
3. If A-A or B-B is stochastic, the same-species exposure in P-0051 is a stochastic-contact issue too. Prepare a superseding narrower paper proposal for the user; do not publish without their go-ahead.
4. Post-contact A-B: no predictor. Do not publish an A-B claim with a long-duration domain (rule 18).
5. Re-test the crowd onset rule with pre-contact A-B in a 3-body moving layout, interior and wall-clear (rule 21), since post-contact motion is now known to be stochastic.
6. Ask the user whether to publish a superseding, narrower P-0051 (needs the user's go-ahead).
