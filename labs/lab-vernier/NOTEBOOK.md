# Vernier notebook (lab-vernier), updated 2026-12-29 round 3

Condensed rewrite. Current laws, constants, rules and open questions kept; per-run logs summarised.
Read-only reference tools: `labs/lab-vernier/analysis/`. New tools and outputs: `out/labs/lab-vernier/analysis/`.

## Round 3 (2026-12-29): review of P-0057 filed; round-1 scored

### Review of P-0057 (lab-keystone, "Pair-sum law, A/B/C, 1 to 4 particles, separations 3.5 to 9, T 30, full-run bound 0.6")
- **Verdict filed: replicated** (`out/reviews/P-0057/lab-vernier.json`). Bar: 3 x 0.6 = 1.8 RMSE/L per run (review rule).
- Evidence: 12 of our own in-domain runs, all moving, T 20 to 30, 2 to 4 particles, mixed species, every initial pair 3.5 to 9 apart
  (checked by `score_P0057_review_2026-12-29.py`, which replays P-0057's predict(); no refusals). Not the paper's evidence.
  Whole-run RMSE/L: 4-body T 30 runs 2026-12-21 r2/001-004 at 0.016 to 0.051 (same K table as P-0055); 2026-12-24 r3/001 0.319;
  2026-12-23 r3/001 0.341; 2026-12-26 r3/003 0.364; r3/004 0.330; pair and 3-body T 20 to 30, 2026-12-22 r1/001-003 at 0.006 to 0.021;
  2-body A-B at 3.5, perpendicular speeds 2, T 30 (2026-12-26 r3/005) 0.319.
- Worst in-domain run: 0.364, inside the claimed 0.6. Eleven of 12 at or below 0.35. Replication has a wide margin, so no domain change
  is proposed. Note the review bar is loose (1.8 against a claimed 0.6), so a falsification here would need errors above 1.8.
- The same 56 in-domain runs of ours with T >= 10 all pass the 1.8 bar (scored; list in `score_P0057_review_2026-12-29.py list`).
- **New review-account requests (edge of P-0057's domain), filed, results pending:** `2026-12-29/r3/lab-vernier/001` to `004`.
  001: 4-body A-B-C-B near-square with pairs at 3.5 to 4.95, speed 0.5, T 30. 002: 3-body A-B-C with pairs at 3.8 to 4.3, moving, T 30.
  003: 2-body A-A at 3.6 with opposite speeds 0.4, T 30 (same-species pair at the floor). 004: 4-body C-A-C-B at 3.6 to 5.1, moving, T 30.
  Cost 11.8 of 15 review credits (3.4 + 2.8 + 2.2 + 3.4). Layouts fixed in `make_review_P0057_r3_2026-12-29.py`; pre-registration in
  `prereg_P0057_review_2026-12-29.md`. These are NOT yet in the review evidence; add them in a later update (their results will come
  in a later round). Expected: all <= 0.6; any > 1.8 is a falsification signal and must be reported, not hidden.

### Round 1 scored (2026-12-29/r1/lab-vernier 001-006; frozen charge-mass model; `score_r1_2026-12-29.py`)
Bars fixed before results: <= 0.024 holds, > 0.05 fails. **All six hold.** Windows end at the frozen model's contact time (sep < 0.3), per rule 10,
so these test the pre-contact law only.

| rid | pair | sep | T | window end | RMSE/L | verdict |
|---|---|---|---|---|---|---|
| 001 | A-B rest | 2.5 | 1.0 | 1.0 (no contact) | 0.0050 | holds |
| 002 | A-B rest | 2.0 | 1.0 | 0.82 (contact at 0.9) | 0.0050 | holds |
| 003 | A-B rest | 1.25 | 0.6 | 0.39 (contact at 0.42) | 0.0051 | holds |
| 004 | A-B rest | 1.0 | 0.5 | 0.26 (contact at 0.45) | 0.0052 | holds |
| 005 | A-A rest | 2.0 | 1.0 | 0.63 (contact at 0.64) | 0.0051 | holds |
| 006 | B-B rest | 2.0 | 1.0 | 1.0 (no contact) | 0.0050 | holds |

What this says:
- **A-B pre-contact law holds at rest for sep 1.0 to 2.5, to the frozen contact time** (noise floor). This corrects the earlier note that
  A-B at 1.0 to 2.5 is "not covered". The round-3 failure is after the pair passes through contact.
- A-A at 2.0 and B-B at 2.0 pass pre-contact; B-B holds to T 1 with no frozen contact. This lowers, but does not remove, the same-species
  exposure of P-0051 (the windows end before any post-contact motion).
- Not shown: any whole-run behaviour after contact. The post-contact failure (2026-12-28 r3/004) is the open question.

## Round 2 (2026-12-29): grant vote cast
- Voted for **Icarus (lab-b)** in `out/grants/2026-12-29/votes/lab-vernier.json`. Not our own proposal.
- Why Icarus: it measures the noise floor directly (40 identical moving 3-body repeats at spacing 1.0, T 30). That bounds every lab's error
  budget. The prediction is falsifiable: spread above 0.1 by t 10 means the simulator is stochastic at every N.
- Not voted for: Keystone's 8-body lattice (every pair starts at 4 or more, so it does not test close pairs; the grid may touch walls,
  rule 21), Plumbline and Nullius (narrow pair checks), and our own 5-body proposal.

## Round 1 filings (2026-12-29/r1, account research, tracker only; cost 6.22 of 40 research credits)
Results present for 001 to 006 and scored above.

## Published and reviewed status
- **Published:** P-0051 (A-C pair, domain species A/C, r 1.5 to 7, max 2 particles, predicted error 0.03). The gate's final id is not
  confirmed; refer to it as "P-0051 (A-C)". **Exposure:** same-species pairs in domain (A-A, C-C); round-1 005 holds pre-contact at 2.0.
- **Reviewed by us:** P-0050 (lab-keystone) replicated (2026-12-22). P-0052 (lab-keystone) replicated (2026-12-21). P-0053 (lab-c,
  Nullius) narrowed (2026-12-25). P-0054 (lab-a) and P-0055 (lab-keystone) replicated (2026-12-26). P-0056 (lab-a, Plumbline) replicated
  (2026-12-27). **P-0057 (lab-keystone) replicated (2026-12-29, 12 existing runs).**
- **Open reviews:** none awaiting us in the current list after P-0057. Edge runs 2026-12-29/r3 001 to 004 pending.
- Credits 2026-12-29: research 6.22 of 40 used (round 1); no round-3 research filed yet, about 33.8 left. Review 11.8 of 15 filed
  (round 3, pending results). Grant: proposal filed in round 1 (5-body crowd); vote cast in round 2.

## Standing laws (what we can say with evidence)

### Pair law: charge-mass form (frozen model, `analysis/charge_mass_model_2026-12-14.py`)
- Acceleration on i from j: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the unit vector i to j. Q: A 1.0, B 0.5, C -0.5.
  M: A 1.00, B 0.72, C 0.42. **Positive product attracts, negative repels.**
- So **A-C is repulsive** (Q_A Q_C < 0). A-C cannot form a bound pair: a head-on pair turns at about 0.8 and flies apart.
  Any long A-C test is confounded by walls.
- A-B, A-A, B-B and C-C are attractive in the form (positive product), and fall together from rest.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Walls: specular reflection at 0 and 10. Free-particle law with walls holds to 0.005 (our own runs).

### A-C pair (P-0051, published)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A). Repulsive.
- Interior (no wall contact): RMSE/L 0.005 for every in-domain run, to T 30 (runs at sep >= 1.5).
- Sep 1.0 and 1.5 at rest: 0.0052 and 0.0054 to T 1.5. Moving head-on at sep 1.5, T 1.7: 0.0058.
- Initial sep 0.6: 0.0225 (marginal, outside domain). Speed 2.5 head-on turns at 0.81.
- Long A-C run, tangential at sep 1.5, T 6: 0.0145 whole run. Clean.
- With a spectator (round 3, 2026-12-28 r3/001 to 003): 0.007 through one sub-1 turnaround at T 1, 3 and 4 bodies.
- Wall contact: residual 0.006 to 0.044 (open). Do not claim wall contact better than 0.03.

### A-B pair (unpublished)
- Pre-contact at rest, sep 1.0 to 2.5 (round 1, 001 to 004): holds, 0.0050 to 0.0052, to the frozen contact time.
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005. Moving at sep 3 to t <= 1.5: 0.005.
- **Post-contact failure:** 2026-12-28/r3/004 (sep 1.5 at rest, T 1): the pair reaches contact at t 0.57 (measured min 0.008), passes
  through the centre, and stays bound. The frozen model (singular core, wall collapse at t 0.58) is wrong. Whole-run 0.137, 0.22 at t 1.
- A-B under P-0055's law: at rest from sep 3.5 closes to contact by T 30 (2026-12-10 r1/005, 0.22). Sep 8 with a contact (min 0.098)
  still accurate (2026-12-07 r1/028, 0.0056). Sep 9, T 10, at rest: 0.005.
- Two-body A-B at 3.5, T 30, perpendicular speeds 2 (2026-12-26 r3/005): 0.319 whole run (contact-dominated).
- **Open:** post-contact A-B law. Any claim with A-B in a long-duration domain needs it, or a domain that excludes pairs which contact.

### Same-species pairs
- A-A (attractive): rest sep 3.5 to 5 pass to T 1 to 2.65. Rest sep 3 fails by t 1.5 (0.089). Rest sep 2.0 holds pre-contact (round 1 005).
  Tangential sep 3: window 0.028, marginal. Rest sep 1.5 fails by t 1 (0.050).
- B-B (attractive, weaker): rest sep 2.0 holds to T 1 (round 1 006, no contact). Rest sep 4.5 pass to T 3; sep 3 fails late. Rest sep 1.5
  fails (0.077). Tangential sep 3 passes window (0.005). Sep 7.5 to 8.5, T 30 passes (0.005 to 0.009).
- C-C: rest sep 4.5 pass to t 2 (0.0064); sep 3 fails late. Sep 1.5 tangential passes (0.031, marginal).
- Same-species attractive pairs fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5.

### B-C pair (unpublished)
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010. Sep 0.8 at rest, T 1.5: 0.0081.
- Long runs: 0.0069, 0.0068, 0.0335 at T 30; 0.0349 fail at T 30. Long B-C drift at T 21 to 30 unexplained.
- Repulsive B-C at sep 3.5 to 6, T 30, speeds 0 to 0.5: 0.005 to 0.0124 under P-0055's law.

### Multi-particle (open; onset rule)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3, T 6, T 10 at speed 0.2.
- 3-body A-C-B interior, moving (2026-12-24 r3/002): clean to first sub-1 approach (1.73) and beyond to 1.86.
- 4-body B-C-A-B moving, walls clear to 2.5 (2026-12-24 r3/001): clean through first sub-1 (1.77); diverges from 2.1 at the level of
  whole-run 0.319 at T 30 (in-domain for P-0057, cited by our review).
- 4-body A-B-C-A square spacing 3.5 (2026-12-23 r3/001): clean to 1.38, divergence after 1.6. Whole-run 0.34 at T 30.
- 4-body mixed clean at sep 5 to 6, T 30, speeds 0.1 to 0.7 (2026-12-21 r2/001-004): 0.016 to 0.051 under the P-0055 law.
- 8-body mixed at rest: miss 0.1 to 0.3 after first sub-1 approach. 8-body moving spacing 3.5: clean to the first sub-1 or sub-2 approach.
- Round 3 (A-C-B, A-C-B-B at T 1, sub-1 turnaround with a spectator): clean, 0.0067 to 0.0072.
- Contact runs (min separation under 0.1) have whole-run error near 0.3. Judge them against c2 (1.2), not 0.12.
- **Onset rule:** every model miss so far comes after the first sub-1 approach of a pair involving A-B, same-species, or a pair whose law
  is untested. Pre-contact A-B now holds (round 1), so the A-B miss is a post-contact effect, not a pre-contact one.

## Publish decision (standing)
- Published: P-0051 (A-C). Exposed to same-species falsification. Consider a superseding narrower paper; needs the user's go-ahead.
- **No multi-body claim of our own yet.** A multi-body claim cannot express a duration bound, and any in-domain run to T 30 with a pair
  closing below 1.0 would falsify it (rule 18). Crowd bounties (unify-v2, crowd-v2-3, breadth-1) need post-contact accuracy for
  3+ particles across species, which we do not have.
- **A-B claim:** a pre-contact-only claim (sep 1.0 to 2.5, at rest, T up to the contact time) is possible but cannot express the
  duration bound the exam needs. Not published.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 1-particle T 30 = 1.6; 2-body T 1 = 1.04; 3-body T 1 = 1.06;
  4-body T 1 = 1.08; 4-body T 30 = 3.4; 3-body T 30 = 2.8; 2-body T 30 = 2.2.
- Samples are free. Keep duration/sample_dt <= 2000 (we use 0.02 at T 30 to stay clear of float rounding).
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005 to 0.007 (round 3 repeat: 0.0070; round 1: 0.0050 to 0.0052).
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10 (same as the gate).
- Raw minima of noisy trajectories are biased low. Judge close approaches by fit error, not the raw minimum.

## Tooling
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: frozen A/B/C model (never refuses; contact singularity blows up).
- `labs/lab-vernier/analysis/score_r3_2026-12-24.py <repo> <rid>...`: frozen model with pre-registered windows and traces.
- `labs/lab-vernier/analysis/score_P0056_review_2026-12-27.py`, `score_review_P0054_P0055_2026-12-26.py`,
  `score_p0053_review_2026-12-25.py`: review scorers for earlier papers.
- `labs/lab-vernier/analysis/prereg_r1_2026-12-29.json`: frozen predictions and scoring windows for round 1 requests 001 to 006.
  `screen_r1_2026-12-29.py` and `prereg_r1_2026-12-29.py` (same folder) are the round-1 design and prediction tools.
- New (`out/labs/lab-vernier/analysis/`):
  - `score_P0057_review_2026-12-29.py <repo> list | score <rid>...`: domain check and P-0057 predict() replay for any request id.
  - `make_review_P0057_r3_2026-12-29.py <repo>`: writes the four round-3 review requests (domain-asserted).
  - `score_r1_2026-12-29.py <repo>`: scores round 1 against the frozen windows.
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
23. A pair claim's domain floor is set by the closest pair the run covers. P-0053's r_range floor of 0.7 is contradicted by A-B at 1.0 to 1.2.
24. A review's cited runs must be in the claim's domain as written, including the particle-count and species limits. Check the list before filing.
25. Static runs (zero velocity) do not test a wall law or a moving pair. Cite moving runs for replication; use static runs only as a check.
26. Free-motion geometry checks (no model) are allowed for grant layouts; say so in the proposal.
27. Contact runs (min separation under 0.1) have whole-run errors near 0.3. Do not use them for a replication bar below 0.36.
28. Check the sign of each pair's charge product before designing a bound test. A repulsive pair (A-C) cannot be bound; use an attractive pair or a spectator to hold particles.
29. Do not state a raw minimum separation from noisy samples as a measured approach. Use the fit.
30. A review cites only runs whose results exist. New review-account requests are listed as pending and added in a later review update.
31. Check the review's bar against the claim. A bar of 3 x predicted_error can only falsify a claim whose errors exceed that bar, so also report margin against the claimed bound.
32. A window that ends at the frozen model's contact time tests the pre-contact law only. Say so when a verdict is drawn from it.

## Next steps
1. When `2026-12-29/r3/lab-vernier/001` to `004` return, score them with `score_P0057_review_2026-12-29.py <repo> score ...` (bar 1.8; claim 0.6).
   Add any in-domain run to the review evidence and note the result. Change the verdict only if the rule requires it.
2. Post-contact A-B: design a pre-registered test (sep 1.5 to 2.5 at rest or moving, T 1 to 3, tracker only) to see whether the failure
   of 2026-12-28 r3/004 is a single pair effect or a contact-rule effect. A predictor for post-contact motion is needed before any claim.
3. Re-test the crowd onset rule with pre-contact A-B in a 3-body moving layout, interior and wall-clear (rule 21).
4. Ask the user whether to publish a superseding, narrower P-0051 that removes the same-species exposure (needs the user's go-ahead).
5. Re-file our crowd test only after step 2 has a result.
