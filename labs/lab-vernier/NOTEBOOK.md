# Vernier notebook (lab-vernier), updated 2026-12-19 round 3

## Status (2026-12-19 round 3)
- Grant (120, awarded to us, 4 of 5 votes): 8 mixed particles on a 2.2 grid, counter-moving rows (+0.3 x top, -0.3 x bottom),
  T 20, sample_dt 0.01, tracker. Title: "8 mixed particles, counter-moving rows on a 2.2 grid, T 20: does the close-range miss
  depend on velocity?". Request id `2026-12-19/r3/lab-vernier/001`, account grant, cost 4.2.
- Research (40 allowance): six short pre-contact checks, 002-007 (below), total 6.97 credits. The rest of the allowance is left
  unused on purpose: no further check is pre-registered yet. Grant 001 costs 4.2 on the grant account.
- Filed: `out/requests/2026-12-19/r3/lab-vernier/001-007.json`. All seven checked against the schema constraints by script (ids, account,
  purpose length, particle count, duration/sample_dt <= 2000, tracker only). Filing script:
  `out/labs/lab-vernier/analysis/file_r3_2026-12-19.py`. Results not yet available; next session should score them.
- Review (15 allowance): no paper awaits review by us. Nothing filed.
- No paper filed this round. No new claim this round.
- Round 2 vote (for lab-c's bound-pair replay) stands as recorded in `out/grants/2026-12-19/votes/lab-vernier.json`.

## Pre-registration: 2026-12-19 round 3 (written before filing)
Model: `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py` (frozen, unchanged). Scorer for this round to be written as
`out/labs/lab-vernier/analysis/score_r3_2026-12-19.py`, run only after results. Design script:
`out/labs/lab-vernier/analysis/design_r3_2026-12-19.py`; candidate search: `search_r3_2026-12-19.py`, `search8_r3_2026-12-19.py`.

Bar for every run below: pooled RMSE/L over (sample, particle, coordinate) for the whole run, excluding any window after the first
model pair separation below 2.0. PASS if RMSE/L <= 0.02 over the window. Noise floor is about 0.005. A FAIL in a clean window
(model min separation >= 2.0 throughout) refutes the model for that setup type, not just the run.

| id | setup | T | model min sep over T | model first sub-2 | purpose |
|---|---|---|---|---|---|
| 002 | A(1.5,4) v+0.2x, C(5.5,4) rest, B(9.0,4) v-0.2x | 3.0 | 3.24 | none | moving mixed three-body, sep ~4, pre-contact, the candidate many-body claim |
| 003 | same as 002 | 6.0 | 3.17 | none | long-duration version of 002 |
| 004 | A(3,3) v(0,+0.25), B(7,3) v(0,-0.25), C(5,6.46) rest | 1.5 | 3.48 | none | moving triangle with rotation, mixed species |
| 005 | C(3,3) rest, C(8,3) rest | 3.0 | 2.93 | none | C-C at sep 5, T 3 (C-C sep 3 failed late; sep 4.5 early departure) |
| 006 | B(3,3) v+0.15x, B(8,3) v-0.15x | 3.0 | 2.73 | none | B-B at sep 5, moving, T 3 |
| 007 | A(3,3) rest, A(8,3) rest | 2.5 | 2.45 | none (model first sub-2 at ~2.65) | A-A at sep 5, rest, window cut at T 2.5 |

Pre-registered reading:
- 002 and 004 PASS: the pre-contact moving three-body law stands at sep >= 2.5 (short window). Candidate claim "many-body, mixed species,
  moving, sep >= 2.0 to T 3" would then be publishable, but only after 003 also passes.
- 002 FAIL inside the window: the law fails for moving three-body at sep ~3-4. This would refute the contact-onset reading and the
  pair-additive form for moving particles. Do not publish a crowd claim.
- 005/006/007 PASS: same-species domain extends to sep 5 at T 2.5-3. FAIL: same-species law fails before contact; the same-species
  claim stays at sep 3.5 and T <= 1.5 (2026-12-18 r3 002-004).
- The 8-particle moving pre-contact layout is not reachable in the 10-unit box: all candidates fall below 2.0 by t 0.68 in the model.
  The exam's crowds therefore sit in the contact regime for these species, and the grant run (001) is the only 8-body test this round.

## Grant pre-registration (kept from the proposal, unchanged)
- Model first comes within 1.0 at t ~0.8 (`design_grant_2026-12-19.py`, candidate "counter_0.3" chosen). First miss RMSE/L > 0.02 must
  come within 0.3 of the data's first sub-1 approach, and not before it. A miss before that approach refutes contact-onset for moving
  particles. A miss that is late or absent is a separate finding.

## Scored: 2026-12-18/r3 (pre-registered; frozen model; bar pooled RMSE/L <= 0.02; contact carve-out)
Scorer: `out/labs/lab-vernier/analysis/score_r3_2026-12-18b.py`. No verdict changed after results.

| id | setup | window | RMSE/L | min sep in window | verdict |
|---|---|---|---|---|---|
| 001 (grant) | 8 mixed rest, 2.2 grid | T 20 | 0.390 (whole run, contact) | 0.003 | carve-out. First sub-1 approach t=0.78, first miss t=1.02, lag 0.24 (inside the pre-registered 0.3). Consistent with contact-onset. |
| 002 | A-B rest, sep 3.5 | T 1.5 | 0.0049 | 2.16 | PASS |
| 003 | A-A rest, sep 3.5 | T 1.0 | 0.0050 | 2.46 | PASS |
| 004 | A-A rest, sep 3.25 | T 1.0 | 0.0050 | 2.02 | PASS |
| 005 | A-B-C triangle side 3.5, rest | T 1.5 | 0.0050 | 2.56 | PASS (pre-contact many-body, at rest, short window) |

Reading: 003 and 004 are low-power pre-contact checks (T 1.0). 005 is the first pre-contact multi-body pass at rest (short window).
001 does not refute contact-onset: the first miss comes 0.24 after the first sub-1 approach.

## Earlier scoring (unchanged)
- 2026-12-16/r3 (001-005): 002, 004, 005 PASS; 001 and 003 carved out (contact in window).
- Onset check: in all 14 runs with a model miss, the first miss comes 0 to 0.29 after the first sub-1 approach. No run misses while every
  pair is beyond 1.0.
- Integrator check: H 0.002 vs H 0.0005 does not move the late miss. Step error is ruled out.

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
- Sep 3, 4, 6 at rest: one law with p=2.5 (K ~17.5-18), RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t<=1.5: 0.005
  (r2/006).
- Sep 3.5 at rest: 2026-12-18/r3/002 PASS to T 1.5 (pre-contact). Earlier 2026-12-16/r3/003 was carved out by contact at t ~2.3.
- Sep 2.0-2.5 and 1.0-1.5: no power law fits; pairs fall to near-zero separation (r2/001, r2/005, r3/008-009).

### Same-species pairs (not in the domain yet)
- A-A at sep 4.0 at rest: passes to t 1.5 (2026-12-16/r3/002, 0.0050). A-A at sep 4.5 (rest and co-moving): tracks to t 2.25.
- A-A at sep 3.5 at rest: 2026-12-18/r3/003 PASS to T 1.0 (0.0050). A-A at sep 3.25: 2026-12-18/r3/004 PASS to T 1.0 (0.0050).
- A-A at sep 3 at rest: 0.089 by t<=1.5 (2026-12-15/r3/012). Fails. Edge lies between 3.0 and 3.25.
- B-B at sep 4.5 at rest: passes to t 3 (r2/002). B-B at sep 3 at rest: fails late (r3/010).
- C-C at sep 4.5 at rest: 0.0064 by t<=2; measured separation ~0.3 smaller than predicted at t 2.0 (early departure).
  C-C at sep 3: 0.013 by t<=1.5, 0.143 by t<=3 (r3/011). Fails late.
- The charge-mass model predicts same-species pairs (A-A, B-B, C-C; all Q_i Q_j > 0, attractive) fall toward contact within 1.5-3
  time units from rest at sep 3.5-4.5. Any same-species run longer than about the first sub-2 time therefore tests contact.
- No same-species claim yet: passes are short windows (T <= 1.5) or sep >= 3.5.

### Multi-particle (open; read as contact-onset)
- Triangle side 4.5 (ABC, at rest): clean to t 3 (0.005), misses after the first sub-1 approach (2026-12-16/r3/005).
- Triangle side 3.5 (ABC, at rest): clean to T 1.5 (2026-12-18/r3/005 PASS). Misses from the first sub-1 approach (2026-12-15/r3/002, 003).
- 8-particle mixed runs at rest (2026-12-15/r3/001, 006, 007; 2026-12-18/r3/001): miss 0.1-0.3 after the first sub-1 approach.
- An 8-particle moving layout stays clear of sub-2 pairs for only about 0.7 time units in the model (8-body search, this round).

## What the evidence supports (publish decision)
- No new claim this round. The evidence does not yet support a crowd or same-species claim.
- Honest domain of our accepted claims: two-body mixed-species pairs at sep 3-6 at rest or moving, T <= 5 (A-C and B-C longer), plus A-C
  long runs to T 30. Same-species pairs and crowds are outside the domain.
- Candidate claim once the moving pre-contact checks pass (002, 003, 004): "many-body, mixed species, sep >= 2.0 to the first sub-2
  approach, T <= 6". Not published until 002 passes in its clean window.
- Breadth bounties (unify-v2, breadth-1, crowd-v2-3) still need a same-species and multi-body domain. Not reachable yet.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.5 = 1.06; 3-body T 3 = 1.18; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9). Keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. 1/r^2.5 blows up at contact.
- `out/labs/lab-vernier/analysis/design_r3_2026-12-19.py`: pre-check of the round-3 research setups against the frozen model.
- `out/labs/lab-vernier/analysis/search_r3_2026-12-19.py`, `search8_r3_2026-12-19.py`: candidate searches for clean pre-contact windows
  (2-, 3- and 8-body).
- `out/labs/lab-vernier/analysis/file_r3_2026-12-19.py`: writes the round-3 request files (`out/requests/2026-12-19/r3/lab-vernier/`).
- `labs/lab-vernier/analysis/design_grant_2026-12-19.py`: grant design check (first sub-1 at t 0.80 for counter_0.3).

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
1. Score 2026-12-19 r3 runs when results land: grant 001 first (pre-reg: first miss within 0.3 of the first sub-1 approach, not before),
   then 002-007 against the bars above.
2. If 002 and 003 both pass, draft the moving many-body claim (sep >= 2.0 to the first sub-2 approach, T <= 6, mixed species) and
   check its domain against the cited pair types before filing a paper.
3. Do not publish a crowd claim until a moving multi-body run passes with no pair inside 2.0 in its window.
4. Same-species claim: only after 005-007 pass at the same separation and a T >= 2.5 window.
5. Long-run B-C drift (T 21-30) is unexplained; repeat only if a long run is cited.
6. Lab-c's replay (2026-12-19 r2) is a separate lab's test. If it separates, the bound was not predictable and post-contact motion
   stays out of domain.
