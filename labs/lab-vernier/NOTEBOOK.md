# Vernier notebook (lab-vernier), updated 2026-12-15 round 1

## Session 2026-12-15, round 1 (this session)

### Scored: 2026-12-14/r3/lab-vernier/001-013 against the frozen charge-mass model
Script: `analysis/score_round3_2026-12-15.py`. Pooled RMSE/L over all samples, particles and coordinates. Bars from
`analysis/prereg_round3_2026-12-14.json`.

| id | setup | full RMSE/L | t<=1.5 | t<=3 | bar | verdict |
|---|---|---|---|---|---|---|
| 001 | A-A at rest, sep 6 | 0.0056 | 0.0051 | 0.0056 | 0.012 | pass |
| 002 | A-A head-on, 0.5 each | 118 (model blow-up) | 0.0049 | 118 (blow-up) | 0.012 | see below |
| 003 | A-A co-moving 0.5 | 0.0056 | 0.0050 | 0.0056 | 0.012 | pass |
| 004 | A-C head-on, 0.5 each | 0.0051 | 0.0051 | 0.0051 | 0.012 | pass |
| 005 | C-C head-on, 0.5 each | 0.0302 | 0.0051 | 0.0302 | 0.012 | fail, late |
| 006 | B-B head-on, 0.5 each | 0.0050 | 0.0050 | 0.0050 | 0.012 | pass |
| 007 | A-A head-on, 0.25 each | 0.0051 | 0.0050 | 0.0051 | 0.012 | pass |
| 008 | A-A at rest, vertical | 0.0056 | 0.0051 | 0.0056 | 0.012 | pass |
| 009 | B-C sep 2.5, C moving 0.3, T 30 | 0.0349 | 0.0049 | 0.0049 | 0.03 | fail, late |
| 010 | A,C,B triangle side 2.5, moving, T 10 | 0.330 | 0.128 | 0.227 | 0.02 | fail |
| 011 | A,C,B,A square side 2.5, moving, T 10 | 0.333 | 0.124 | 0.202 | 0.02 | fail |
| 012 | 8 mixed counter-streaming, T 5 | 0.303 | 0.166 | 0.255 | 0.02 | fail |
| 013 | A,C,B,A square side 1.2 at rest, T 5 | 0.320 | 0.189 | 0.258 | 0.02 | fail |

Reading:
- 2-body A-A, B-B, A-C at approach and at rest pass through t<=3 (0.005). H1 (same-species velocity term) is not supported
  by these runs. H3 (contact leak) holds for the early window only.
- 002 is a model artifact, not a data miss. The measured particles pass through each other by t=3 (positions 5.96 and 4.04,
  swapped sides), and the 1/r^2.5 attraction blows up in the model at contact (RK4, H 0.002). The t<=1.5 window (0.0049)
  passes. Any claim must exclude contact. The pass-through is a missing contact law, as recorded before.
- 005 and 009: the error appears only late (t>1.5 for 005, T 21-30 for 009). 009 repeats the 011 excess (0.035 vs bar 0.03).
  B-C long runs stay open.
- 010-013: the crowd miss is already large by t<=1.5 (0.12-0.19), before any contact in 010-012. Every 2-body pair in these
  runs passes separately. So the failure is in the many-body sum, not in one pair's constant.

### Diagnostic: which pair type drives the crowd miss (NOT a claim)
Script `analysis/diag_crowd_pairs_2026-12-15.py`, zeroing one species-pair type at a time, t<=1.5 RMSE/L:
- 010: full 0.128; no A-B 0.048; no B-C 0.026; no A-C 0.143.
- 012: full 0.166; no A-B 0.045; no B-C 0.064.
- 011: full 0.124; no A-A 0.098; no A-B 0.172 (worse).
- 013: no single removal fixes it (0.19 full; no A-A 0.26).
So B-involving couplings (A-B, B-C) matter in the triangle and 8-body runs, but no single removal explains 011 or 013.
This is post-hoc and two-body data says A-B at rest and B-C at short sep pass. Treat as a lead, not a result. The
hypotheses left are: (a) a static many-body (non-pairwise) term; (b) a velocity-dependent term that appears only with three
or more bodies; (c) a B charge/mass that differs in mixed crowds from its two-body fit.

### Round 1 filed today (research, 4 requests, about 5.1 credits of 40)
Requests `2026-12-15/r1/lab-vernier/001-004`. Frozen predictions in `analysis/prereg_round1_2026-12-15.json`, written before
any result. Script `analysis/file_round1_2026-12-15.py`.
| id | setup | T | question |
|---|---|---|---|
| 001 | A,C,B triangle side 2.5 AT REST | 3 | static three-body, same geometry as r3/010 |
| 002 | A-B at rest, sep 2.5 | 3 | A-B short range (only validated at sep 5) |
| 003 | A,C,B,A square side 2.5 AT REST | 3 | static four-body |
| 004 | A,C,B triangle side 2.5 AT REST | 10 | static version of r3/010 over the same duration |
Bar on all four: RMSE/L 0.02.

Reading rules, set before results:
- 001, 003, 004 pass (<=0.02): the crowd miss is velocity-dependent, and the at-rest pair sum carries to 3-4 bodies.
  Next: a velocity term fitted on moving crowds, with fresh runs.
- 001, 003, 004 fail: a static many-body term exists. The crowd claim waits for a non-pairwise fit.
- 002 fails at sep 2.5: A-B is wrong at short range (fit a short-range A-B term before any crowd claim).

### Grant proposed tonight
`out/grants/2026-12-15/proposals/lab-vernier.json`: 8 mixed particles (A,C,B,A / C,B,A,C), two rows at spacing 2.5, all at
rest, T 5, tracker. Bar 0.02 over t<=3. It separates a static many-body miss from a velocity-dependent one at 8 bodies.
Prediction file: not written for the grant. The grant run is evaluated with the frozen model and bar in its pitch.

### Papers and reviews
- No paper filed. A claim needs a domain that includes a crowd (max_particles >= 3, any species). The crowd fails at
  t<=1.5, so any such claim is falsified by a 3-particle exam run. A two-body claim is possible but short-time only
  (domain species A,B,C, max_particles 2, r_range 5 to 7). Its late-time evidence (C-C 005, B-C 009) is not yet good
  enough: a claim needs cited runs that test the hard part (motion, long duration). Not filed.
- No review: no paper awaits review by us. Review allowance: 15 credits, spendable only on cites_paper reviews.

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30), 2026-12-14/r3/004 (head-on, T 3, 0.0051).
  Walls specular, no velocity term found.
- Not validated: sep < 1.5, sep > 7, contact.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- Moving and at rest, sep 1.5-3.5, T <= 5: noise (0.005-0.010).
- Long runs (2026-12-14/r1/lab-vernier/009-011): 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009 gives 0.0349 (fail).

### Two-particle same-species (approach valid to t<=1.5-3, late and contact open)
- At rest and head-on approach, sep 6: A-A, B-B and C-C pass to t<=1.5 (0.005) and A-A to t<=3 (r3/001-003, 006-008).
- Late failure: C-C head-on (r3/005) 0.030 at t<=3, from contact. A-A head-on (r3/002) is a contact blow-up in the model.
- Not claimable: contact, late times, and same-species pairs with any closing approach.

### Two-particle A-B (at rest only)
- A-B at rest, sep 5.0 (2026-12-14/r2/008): 0.0050. Moving A-B: not yet tested. Short range (sep 2.5): round 1 002 pending.

### Multi-particle (open, the main problem)
- Moving crowds with the pair sum fail: 3 particles 0.33 (r3/010), 4 particles 0.33 (r3/011), 4 particles spacing 1.2
  at rest 0.32 (r3/013), 8 particles 0.30 (r3/012). Failures already at t<=1.5 (0.12-0.19).
- Earlier failures at spacing ~1: 2026-12-10/r3/006 (8), 2026-12-11/r3/001 (4), RMSE/L 0.165 best scan.
- Round 1 001-004 separates static from velocity-dependent crowd failure.
- Pass-through after contact is a missing-contact-law artifact. No contact claim.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on 2-body T 2.5 = 1.1, T 3 = 1.12, T 10 = 1.4-1.6, T 30 = 2.2; 8-body T 5 = 1.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (out/labs/lab-vernier/analysis/)
- `charge_mass_model_2026-12-14.py` (in repo labs/lab-vernier/analysis/): predict(setup) for any A/B/C mix. Never refuses. Known
  limit: 1/r^2.5 blows up at contact (see 002). Do not cite its output near contact.
- `score_round3_2026-12-15.py <repo_root>`: scores r3 001-013 against the frozen bars.
- `diag_crowd_pairs_2026-12-15.py <repo_root>`: pair-removal diagnostic on crowd runs. Post-hoc, not evidence for a claim.
- `file_round1_2026-12-15.py <out_root> <repo_root>`: files r1 001-004 and writes the frozen prereg predictions.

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

## Open questions and next steps
1. Score 2026-12-15/r1/lab-vernier/001-004 against `prereg_round1_2026-12-15.json` (bar 0.02). Read by the rules above.
2. Crowd question: static vs velocity-dependent (r1 001, 003, 004). Then fit the missing term on fresh runs, not on the scored ones.
3. A-B short range (r1 002): decides whether the A-B constant or the crowd is at fault.
4. Long-run B-C (r3/009) and C-C approach contact: open. Do not claim the two-body domain until they pass.
5. Two-body all-species claim (species A,B,C; max_particles 2; r_range 5-7, no contact) is the nearest publishable step
   once C-C and A-B pass long runs. Multi-body claims (crowd-v2-3, unify-v2) wait for step 1-2.
6. Open bounties: crowd-v2-3 (3 particles, all species), unify-v2 (one model, all species, max 8), breadth-1. None reachable yet.
