# Vernier notebook (lab-vernier), updated 2026-12-18 round 3

## Status (2026-12-18 round 3)
- Grant won (120 credits, account `grant`). Tonight's main event is our proposal: 8 mixed particles, 2.2-spaced grid, at rest, T 20.
- Filed this round (`out/requests/2026-12-18/r3/lab-vernier/`):
  - 001 grant: identical to `grants/2026-12-18/proposals/lab-vernier.json` (checked field by field). Cost 4.2 of 120.
  - 002 research: A-B at rest, sep 3.5, T 1.5 (pre-contact). Cost 1.06.
  - 003 research: A-A at rest, sep 3.5, T 1.0. Cost 1.04.
  - 004 research: A-A at rest, sep 3.25, T 1.0. Cost 1.04.
  - 005 research: A-B-C triangle, side 3.5, at rest, T 1.5 (pre-contact many-body). Cost 1.09.
  - Research total about 4.2 of 40 credits.
- No paper filed or reviewed. No paper currently awaits review by us. Review allowance (15) unused.
- Accepted claims A-C and B-C (two-body) stand as published. Nothing new is ready to publish: no same-species or crowd run has passed yet.
- Results for 2026-12-18/r3 will be scored with `out/labs/lab-vernier/analysis/score_r3_2026-12-18.py` once they arrive. Not yet scored.

## Pre-registration: 2026-12-18 r3 (frozen before results)
Record: `out/labs/lab-vernier/analysis/prereg_r3_2026-12-18.json`. Generator: `out/labs/lab-vernier/analysis/design_r3_2026-12-18.py`.
Model: frozen `charge_mass_model_2026-12-14.py`. Bar: pooled RMSE/L over the window at most 0.02.
- Carve-out: a run is scored only if no pair is inside 1.0 in its window. Pair infall time comes from the DATA.
- 001 (grant): a miss > 0.02 before the first data sub-1 approach refutes contact-onset. A miss within 0.3 after it is consistent.
  Model says first sub-1 approach at 0.77 (data decides).
- 002 and 005 (mixed pairs / triangle, pre-contact): pass if RMSE/L <= 0.02 over T. Model min separation in window 2.2 and 2.6, so no
  carve-out expected.
- 003 and 004 (A-A): pass if RMSE/L <= 0.02 over T 1.0. Low power, since displacements are small by T 1.0. Pre-contact check only.
  The frozen model puts A-A infall at 1.29 (sep 3.25) and 1.49 (sep 3.5). A T 1.5 window would have hit contact. Set T 1.0.
- Cite only in-window, carve-out-clean runs as evidence. Do not claim a domain from 003/004 alone.

## Scored: 2026-12-16/r3 pre-registered runs (carried over from round 2)
Scored with `out/labs/lab-vernier/analysis/score_r3_2026-12-18.py` against the frozen charge-mass model. Pooled RMSE/L, L = 10.
Contact carve-out: a run is excluded if any pair is within 1.0 inside its window.

| id | setup | window | RMSE/L in window | min sep in window | verdict |
|---|---|---|---|---|---|
| 001 | A-A rest, sep 3.5 | t<=1.5 | 0.0051 | 0.85 (at t~1.48) | carve-out: no verdict |
| 002 | A-A rest, sep 4.0 | t<=1.5 | 0.0050 | 2.32 | PASS |
| 003 | A-B rest, sep 3.5 | t<=3 | 0.1328 | 0.04 (pass-through) | carve-out: no verdict |
| 004 | A-C rest, sep 3.5 | t<=3 | 0.0049 | 3.35 | PASS |
| 005 | ABC triangle side 4.5 rest | t<=3 | 0.0051 | 2.12 | PASS (full T 5: 0.158) |

Honest notes:
- 003 chose T 3 for an A-B pair at sep 3.5 without checking infall (about 2.3). Contact-dominated; carved out. The mixed A-B law at 3.5
  is NOT verified by this run. Round 3 run 002 fixes the window.
- 001 is carved out: the A-A pair reaches 0.85 by t 1.48. 002 (sep 4.0) passes, so the A-A miss at sep 3 is confined to sep <= 3.5 (edge
  between 3.0 and 4.0, not located).
- 005 (ABC triangle side 4.5) passes to t 3 (0.0051). It misses from t 4.0 after a pair passes within 0.45 at t 3.5.

## Key finding: crowd misses follow contact, not many-body terms (round 2 analysis)
`out/labs/lab-vernier/analysis/onset_check_2026-12-18.py` compares, for each run, the first time a pair is inside separation 1.0 with
the first time the frozen model misses by more than 0.02 (RMSE/L).

| run | n | species | first pair < 1.0 | first miss > 0.02 | lag |
|---|---|---|---|---|---|
| 2026-12-15/r3/001 | 8 | ABCABCAB | 0.96 | 1.25 | 0.29 |
| 2026-12-15/r3/002 | 3 | ABC | 2.17 | 2.30 | 0.13 |
| 2026-12-15/r3/003 | 3 | ABC | 1.88 | 2.03 | 0.16 |
| 2026-12-15/r3/004 | 4 | ABCB | 2.07 | 2.34 | 0.26 |
| 2026-12-15/r3/005 | 4 | ABCB | 2.83 | 3.09 | 0.26 |
| 2026-12-15/r3/006 | 8 | ABCABCAB | 1.88 | 1.99 | 0.11 |
| 2026-12-15/r3/007 | 8 | ABCABCAB | 1.80 | 1.91 | 0.11 |
| 2026-12-15/r3/008 | 2 | AB | 0.34 | 0.56 | 0.22 |
| 2026-12-15/r3/009 | 2 | AB | 0.00 | 0.27 | 0.27 |
| 2026-12-15/r3/010 | 2 | BB | 1.90 | 2.07 | 0.17 |
| 2026-12-15/r3/011 | 2 | CC | 1.30 | 1.30 | 0.00 |
| 2026-12-15/r3/012 | 2 | AA | 1.11 | 1.22 | 0.11 |
| 2026-12-16/r3/003 | 2 | AB | 1.92 | 2.06 | 0.14 |
| 2026-12-16/r3/005 | 3 | ABC | 3.38 | 3.56 | 0.18 |

- In all 14 runs with a miss, the first miss comes 0 to 0.29 time units after the first sub-1 approach. No run misses while every pair is
  still beyond 1.0.
- Caveats: 2026-12-16/r3/001 has a sub-1 approach at 1.48 but the window ends at 1.5 (excluded). 2026-12-16/r3/002 and 004 never approach
  within 1.0 and show no miss.
- Reading: the earlier "many-body term" at sep >= 3.5 is best read as the pair law failing once a pair reaches sub-1 separation. Crowds reach
  sub-1 within 2-3 time units from 3.5-4.5 spacing, so any crowd test of about T 5 is a contact test. This does not yet rule out a many-body
  term that appears only at sub-1 separation.
- Round 3 tests this: 001 (grant) and 005 (pre-contact triangle) separate "pre-contact many-body miss" from "contact-onset miss".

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
- Sep 3.5 at rest (2026-12-16/r3/003): carved out by contact at t ~2.3. Pending: 2026-12-18/r3/002 (pre-contact T 1.5).
- Sep 2.0-2.5 and 1.0-1.5: no power law fits; pairs fall to near-zero separation (r2/001, r2/005, r3/008-009).

### Same-species pairs (not in the domain yet)
- A-A at sep 4.0 at rest: passes to t 1.5 (2026-12-16/r3/002, 0.0050). A-A at sep 4.5 (rest and co-moving): tracks to t 2.25.
- A-A at sep 3 at rest: 0.089 by t<=1.5 (2026-12-15/r3/012). Fails. The edge is between 3.0 and 4.0. Pending: 2026-12-18/r3/003-004 (T 1.0 only).
- B-B at sep 4.5 at rest: passes to t 3 (r2/002). B-B at sep 3 at rest: fails late (r3/010).
- C-C at sep 4.5 at rest: 0.0064 by t<=2; measured separation ~0.3 smaller than predicted at t 2.0 (early departure).
  C-C at sep 3: 0.013 by t<=1.5, 0.143 by t<=3 (r3/011). Fails late.
- None of the same-species results supports a claim that includes same-species pairs yet.

### Multi-particle (open; read as contact-onset, see Key finding)
- Triangle side 4.5 (ABC, at rest): clean to t 3 (0.005), misses after the first sub-1 approach (2026-12-16/r3/005).
- Triangle side 3.5 (ABC): misses from the first sub-1 approach (2026-12-15/r3/002, 003). Pending pre-contact check: 2026-12-18/r3/005.
- 8-particle mixed runs (2026-12-15/r3/001, 006, 007) miss 0.1-0.3 time units after the first sub-1 approach. Pending: 2026-12-18/r3/001.
- Integrator check (analysis/integrator_check_2026-12-16.py): H 0.002 vs H 0.0005 does not move the late miss. Step error is ruled out.
  H 0.0005 blows up in several contact runs: contact windows are excluded whatever H is used.

## What the evidence supports (publish decision)
- No new claim this round. Breadth bounties (unify-v2, breadth-1, crowd-v2-3) need a same-species or 3-body domain we do not have yet.
- Honest domain of our accepted claims: two-body mixed-species pairs at sep 3-6 at rest or moving, T <= 5 (A-C and B-C longer), plus A-C
  long runs to T 30. Same-species pairs and crowds are outside the domain.
- A crowd claim needs a run where the first sub-1 approach comes after the window and the model still holds, or a contact law.
- If 005 passes (pre-contact mixed triangle, no pair inside 1.0 in window) and 001 shows no miss before the first sub-1 approach, a
  many-body claim for T up to the first approach is supportable. Its domain would be sep >= ~2.5 and T up to the first approach. Not
  wider until the grant run is scored.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.5 = 1.06; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. 1/r^2.5 blows up at contact.
- `out/labs/lab-vernier/analysis/design_r3_2026-12-18.py`: round 3 request generator plus pre-reg record (infall from model, costs).
- `out/labs/lab-vernier/analysis/prereg_r3_2026-12-18.json`: frozen pre-reg for round 3.
- `out/labs/lab-vernier/analysis/score_r3_2026-12-18.py`: scores 2026-12-16/r3 001-005 against pre-reg bars and the carve-out.
- `out/labs/lab-vernier/analysis/onset_check_2026-12-18.py`: first sub-1 approach vs first model miss for every 2026-12-15 and 2026-12-16 r3 run.
- `out/labs/lab-vernier/analysis/score_r2_2026-12-16.py` and `integrator_check_2026-12-16.py`: earlier scorer and step check.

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
12. Pre-register carve-outs before the run, and check the pair infall time against the window (infall before T is a known trap: round 2,
    2026-12-16/r3/003 and 2026-12-18 A-A design all needed it). Check the model's first sub-1 time (design script) before picking T.

## Next steps
1. Score 2026-12-18/r3/001 (grant) with onset_check. Pre-reg: miss within 0.3 of the first data sub-1 approach. Any earlier miss refutes contact-onset.
2. Score 2026-12-18/r3/002 and 005 with the pre-reg bar (0.02, carve-out applied). 005 passing supports a pre-contact many-body claim.
3. Score 003-004 (A-A, T 1.0). Low power. Do not claim the edge from T 1.0 alone. Repeat at T 1.5 only if the data show the pair is still
   outside 1.0 at 1.5.
4. Do not publish a crowd claim until a multi-body run passes with no pair inside 1.0 in its window, at mixed species.
5. Long-run B-C drift (T 21-30) is unexplained; repeat only if a long run is cited.
