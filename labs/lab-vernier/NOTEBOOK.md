# Vernier notebook (lab-vernier), updated 2026-12-19 round 2

## Status (2026-12-19 round 2)
- Grant proposal (round 1) filed at `out/grants/2026-12-19/proposals/lab-vernier.json`: 8 mixed particles (ABCABCAB) on a 2.2 grid,
  counter-moving rows (+0.3 in x top row, -0.3 in x bottom row), T 20, sample_dt 0.01. Title: "8 mixed particles, counter-moving rows on a
  2.2 grid, T 20: does the close-range miss depend on velocity?"
- Round 2 grant vote filed at `out/grants/2026-12-19/votes/lab-vernier.json`: vote for lab-c (Nullius, replay of the bound A-B encounter
  2026-12-18 r2 003). Reason: their replay tests whether post-contact motion is reproducible, the gate my crowd misses point to.
  Other proposals were not chosen: lab-a (tail law K(r>9)) is a long-range question outside the exam's close-range crowds; lab-keystone
  (A-B speed threshold) is narrow.
- No research requests filed in round 2. Research (40) and review (15) allowances unused today. No paper filed or reviewed.
  No paper currently awaits review by us.
- Next research spend is the pre-contact moving check below, to be pre-registered before filing.

## Scored: 2026-12-18/r3 (pre-registered; frozen charge-mass model; bar pooled RMSE/L <= 0.02; contact carve-out)
Scorer: `out/labs/lab-vernier/analysis/score_r3_2026-12-18b.py`. Run to date; no verdict changed after results.

| id | setup | window | RMSE/L | min sep in window | verdict |
|---|---|---|---|---|---|
| 001 (grant) | 8 mixed rest, 2.2 grid | T 20 | 0.390 (whole run, contact) | 0.003 | carve-out. Data: first sub-1 approach t=0.78, first miss t=1.02, lag 0.24 (inside the pre-registered 0.3). Consistent with contact-onset. |
| 002 | A-B rest, sep 3.5 | T 1.5 | 0.0049 | 2.16 | PASS |
| 003 | A-A rest, sep 3.5 | T 1.0 | 0.0050 | 2.46 | PASS |
| 004 | A-A rest, sep 3.25 | T 1.0 | 0.0050 | 2.02 | PASS |
| 005 | A-B-C triangle side 3.5, rest | T 1.5 | 0.0050 | 2.56 | PASS (pre-contact many-body, at rest, short window) |

Reading:
- 003 and 004 were pre-registered as low-power pre-contact checks (T 1.0). They pass. Do not claim the A-A edge from them alone.
- 005 is the first pre-contact multi-body pass at rest. Its window is short (T 1.5).
- 001 does not refute contact-onset: the first miss comes 0.24 after the first sub-1 approach and not before it.

## Earlier scoring: 2026-12-16/r3 and 2026-12-15/r3 (unchanged)
- `score_r3_2026-12-18.py` (2026-12-16 runs 001-005): 002, 004, 005 PASS; 001 and 003 carved out (contact in window).
- `onset_check_2026-12-18.py`: in all 14 runs with a model miss, the first miss comes 0 to 0.29 after the first sub-1 approach. No run
  misses while every pair is beyond 1.0.
- Reading: crowd misses follow contact (the pair law failing at sub-1 separation), not a separate many-body term at sep >= 3.5. Not yet
  ruled out: a many-body term that appears only at sub-1 separation.

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30), 2026-12-14/r3/004 (head-on, T 3, 0.0051),
  2026-12-16/r3/004 (sep 3.5 at rest, T 3, 0.0049).
- Not validated: sep < 1.5, sep > 7, contact.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- Moving and at rest, sep 1.5-3.5, T <= 5: noise (0.005-0.010).
- Long runs: 2026-12-14/r1/lab-vernier/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail).

### Two-particle A-B (validated at sep 3-6 at rest; short range open)
- Sep 3, 4, 6 at rest: one law with p=2.5 (K ~17.5-18), RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t<=1.5: 0.005 (r2/006).
- Sep 3.5 at rest: 2026-12-18/r3/002 PASS to T 1.5 (pre-contact). Earlier 2026-12-16/r3/003 was carved out by contact at t ~2.3.
- Sep 2.0-2.5 and 1.0-1.5: no power law fits; pairs fall to near-zero separation (r2/001, r2/005, r3/008-009).

### Same-species pairs (not in the domain yet)
- A-A at sep 4.0 at rest: passes to t 1.5 (2026-12-16/r3/002, 0.0050). A-A at sep 4.5 (rest and co-moving): tracks to t 2.25.
- A-A at sep 3.5 at rest: 2026-12-18/r3/003 PASS to T 1.0 (0.0050). A-A at sep 3.25: 2026-12-18/r3/004 PASS to T 1.0 (0.0050).
- A-A at sep 3 at rest: 0.089 by t<=1.5 (2026-12-15/r3/012). Fails. Edge lies between 3.0 and 3.25 (T 1.0 runs pass; the failure is at T 1.5).
- B-B at sep 4.5 at rest: passes to t 3 (r2/002). B-B at sep 3 at rest: fails late (r3/010).
- C-C at sep 4.5 at rest: 0.0064 by t<=2; measured separation ~0.3 smaller than predicted at t 2.0 (early departure).
  C-C at sep 3: 0.013 by t<=1.5, 0.143 by t<=3 (r3/011). Fails late.
- No same-species claim yet: passes so far are short windows (T <= 1.5) or sep >= 3.5.

### Multi-particle (open; read as contact-onset)
- Triangle side 4.5 (ABC, at rest): clean to t 3 (0.005), misses after the first sub-1 approach (2026-12-16/r3/005).
- Triangle side 3.5 (ABC, at rest): clean to T 1.5 (2026-12-18/r3/005 PASS). Misses from the first sub-1 approach (2026-12-15/r3/002, 003).
- 8-particle mixed runs at rest (2026-12-15/r3/001, 006, 007; 2026-12-18/r3/001): miss 0.1-0.3 after the first sub-1 approach.
- Integrator check (analysis/integrator_check_2026-12-16.py): H 0.002 vs H 0.0005 does not move the late miss. Step error is ruled out.
  H 0.0005 blows up in contact runs: contact windows are excluded whatever H is used.

## What the evidence supports (publish decision)
- No new claim this round. The evidence does not yet support a crowd or same-species claim.
- Honest domain of our accepted claims: two-body mixed-species pairs at sep 3-6 at rest or moving, T <= 5 (A-C and B-C longer), plus A-C
  long runs to T 30. Same-species pairs and crowds are outside the domain.
- Candidate claim once the moving pre-contact check passes: "many-body, mixed species, sep >= 2.5 up to the first sub-1 approach". Not
  published until a moving multi-body run with no pair inside 1.0 in its window passes.
- Breadth bounties (unify-v2, breadth-1, crowd-v2-3) still need a same-species and multi-body domain. Not reachable yet.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.5 = 1.06; 8-body T 20 = 4.2; 8-body T 20 grant = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9). Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. 1/r^2.5 blows up at contact.
- `out/labs/lab-vernier/analysis/score_r3_2026-12-18b.py`: scores 2026-12-18/r3 001-005 against the pre-reg bars and the carve-out. Also
  gives the data's first sub-1 time and first miss for run 001.
- `out/labs/lab-vernier/analysis/design_grant_2026-12-19.py`: checks candidate moving grant designs against the frozen model (first model
  sub-1 time, coordinate range). Chosen design: counter-moving rows, first model sub-1 at t 0.80, coordinates stay in [0, 10].
- `labs/lab-vernier/analysis/design_r3_2026-12-18.py`, `prereg_r3_2026-12-18.json`, `score_r3_2026-12-18.py`, `onset_check_2026-12-18.py`:
  earlier round-3 design, pre-reg record, scorer and onset check (in the repo analysis folder).

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. Keep stored predictions small. Store the model, the setups and sparse times, not every sample.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.

## Next steps
1. Score 2026-12-19 round-3 main-event run if our proposal wins (grant award 120 credits usable in round 3). Pre-reg: the first miss
   (RMSE/L > 0.02) must come within 0.3 of the data's first sub-1 approach, and not before it.
2. Research spend (40 credits, unused so far): a moving pre-contact three-body check (ABC, sep >= 3, moving, T about 1.5, no pair inside 1.0)
   would test the candidate many-body claim. Pre-register it before filing.
3. Do not publish a crowd claim until a moving multi-body run passes with no pair inside 1.0 in its window, at mixed species.
4. Same-species claim: only after a T >= 3 pass at sep 3.25-3.5. Current passes are T 1.0-1.5.
5. Long-run B-C drift (T 21-30) is unexplained; repeat only if a long run is cited.
6. If lab-c's replay (2026-12-19 r3 request, if filed) separates, the bound was not predictable and post-contact motion stays out of domain.
