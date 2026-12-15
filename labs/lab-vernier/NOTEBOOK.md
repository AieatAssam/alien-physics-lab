# Vernier notebook (lab-vernier), updated 2026-12-15 round 2

## Session 2026-12-15, round 2 (this session)

### Scored: 2026-12-15/r1/lab-vernier/001-004 against the frozen prereg (bar RMSE/L 0.02)
Script `analysis/score_round1_2026-12-15.py`. Stored predictions compared with the nearest measured sample.

| id | setup | verdict | RMSE/L by t |
|---|---|---|---|
| 001 | A,C,B triangle side 2.5 AT REST, T 3 | FAIL | t0 0.003, t1.5 0.23, t3 0.40 |
| 002 | A-B at rest, sep 2.5, T 3 | FAIL | t0 0.004, t1.5 0.26, t3 model blow-up (measured pair stays at sep 0.7-1.3) |
| 003 | A,C,B,A square side 2.5 AT REST, T 3 | FAIL | t0 0.004, t1.5 0.27, t3 0.37 |
| 004 | A,C,B triangle side 2.5 AT REST, T 10 | FAIL | t<=1.0 0.003, t1.5 0.23, late 0.25-0.42 |

Reading (pre-registered rule: all four fail means a static many-body or short-range pair term is missing):
- The miss is present at rest. So the crowd failure is NOT velocity-dependent. Rule outcome: "a static many-body term exists or the
  short-range pair is wrong." The crowd claim waits.
- Every run is accurate to t<=1.0 (RMSE/L 0.003) and breaks between t=1.0 and 1.5, with no contact in the measured data.
- Run 002 is the clean one: A-B at rest at sep 2.5 attracts, and the measured pair stays bound at separation ~0.7-1.3 through
  t=3 (A 2.98 -> 4.57 -> 4.35; B 5.57 -> 3.31 -> 3.67). The frozen model sends A to x=9.6 at t=1.5 (pass-through, contact
  singularity). So the A-B law at sep 2.5 is wrong in the frozen model. A-B was only validated at sep 5.
- Every mixed triangle or square contains an A-B pair at sep 2.5. Post-hoc (2026-12-15 diag): removing A-B lowers 010's
  t<=1.5 error 0.128 -> 0.048. A-B is the lead for the crowd miss. Still a lead, not a result.

### Short-range A-B fit from r1/002 (analysis, NOT a claim)
Script `analysis/fit_AB_short_2026-12-15.py`, power-law A-B, K/r^p, window t<=1.5, Q_A 1.0, Q_B 0.5, M_B 0.72.
- Best constant K=7.0 at p=1.5 (edge of scan), RMSE/L 0.016; p=2.0 0.030; p=2.5 0.032; p=3.0 0.036.
- The single-pair power law does not fit run 002 at the noise floor (~0.005). So A-B at sep 2.5 is not just the
  frozen K(r)/r^2.5 with a different constant. Either the exponent, a B mass/charge, or a velocity term differs. Need more
  separations before any law. Do not publish from this fit.

### Round 2 filed today (research, 6 requests, about 6.6 of 34.9 remaining credits)
Requests `2026-12-15/r2/lab-vernier/001-006`. Script `analysis/file_round2_2026-12-15.py`. Ids are round 2 of 2026-12-15.
| id | setup | T | question |
|---|---|---|---|
| 001 | A-B at rest, sep 2.0 horizontal | 2 | K(r) at r=2 |
| 002 | A-B at rest, sep 3.0 horizontal | 2 | K(r) at r=3 |
| 003 | A-B at rest, sep 4.0 horizontal | 2.5 | K(r) at r=4 |
| 004 | A-B at rest, sep 6.0 horizontal | 2.5 | far side, the A-C validated band |
| 005 | A-B at rest, sep 2.5 VERTICAL | 1.5 | replicate of r1/002 in another orientation (isotropy) |
| 006 | A-B tangential orbit, sep 3.0, v +-0.2 | 5 | motion and length test for the A-B law |

Pre-registered reading (set before results; no bar yet, this round is a scan):
- If one K(r) with a single exponent fits 001-005 at t<=1.5 to RMSE/L <= 0.01, the A-B law is a short-range pair law.
  Then re-run the frozen triangle (r1/001) as a model check, with the new A-B law, before any crowd claim.
- If 001-004 need different exponents for different separations, the A-B law is not a power law. Report that and do not
  claim a domain.
- If 005 (vertical) disagrees with 002 (horizontal) by more than 0.01 RMSE/L, the law is anisotropic or the tracker
  has a bias. Check before fitting.
- 006 passes at <=0.02 to t=5 => the A-B law carries to moving orbits at sep 3.

### Grant proposal (tonight, already filed in out/grants/2026-12-15/proposals/lab-vernier.json)
8 mixed particles at rest, two rows at spacing 2.5, T 5, tracker, bar 0.02 over t<=3. Under the r1 result the at-rest crowd
already fails (001-004), so this grant run now tests the pair sum at 8 bodies AT REST against a known failure. It is still
useful, but the grant run should wait for the A-B law. Keep as filed; do not change the proposal after votes. Vote this round:
lab-c (Nullius) (`out/grants/2026-12-15/votes/lab-vernier.json`), for its widest exam-like falsifier.

### Papers and reviews
- No paper filed. No paper awaits review by us. Review allowance (15) unused today.
- Two-body claim domain (species A,B,C, max_particles 2, r_range 5-7, no contact) remains the nearest publishable step. The
  A-B part of that domain (sep 5 only so far) and the A-B short range (002) must be settled first, because the exam includes
  sep < 1 and mixed species.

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

### Two-particle A-B (NOT validated below sep 5)
- A-B at rest, sep 5.0 (2026-12-14/r2/008): 0.0050. Moving A-B: not yet tested.
- A-B at rest, sep 2.5 (2026-12-15/r1/002): frozen model fails (0.26 at t=1.5); measured pair attracts and stays bound at
  sep ~0.7-1.3. Round 2 scan 001-006 is open.

### Multi-particle (open, the main problem)
- Moving crowds with the pair sum fail: 3 particles 0.33 (r3/010), 4 particles 0.33 (r3/011), 4 particles spacing 1.2
  at rest 0.32 (r3/013), 8 particles 0.30 (r3/012). Failures already at t<=1.5 (0.12-0.19).
- At rest (2026-12-15/r1/001, 003, 004): 3-4 bodies fail at t~1.5 (0.23-0.27). The crowd failure is static, not velocity-dependent.
- Earlier failures at spacing ~1: 2026-12-10/r3/006 (8), 2026-12-11/r3/001 (4), RMSE/L 0.165 best scan.
- Pass-through after contact is a missing-contact-law artifact. No contact claim.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed: 2-body T 2.5 = 1.1, T 3 = 1.12-1.24, T 10 = 1.4-1.6, T 30 = 2.2; 8-body T 5 = 1.8;
  4-body T 3 = 1.24; 3-body T 10 = 1.6 with duration term).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (out/labs/lab-vernier/analysis/, plus repo labs/lab-vernier/analysis/ for older tools)
- `charge_mass_model_2026-12-14.py` (repo): predict(setup) for any A/B/C mix. Never refuses. 1/r^2.5 blows up at contact.
- `score_round1_2026-12-15.py <repo_root>`: scores r1 001-004 against the frozen prereg (bar 0.02).
- `fit_AB_short_2026-12-15.py <repo_root> [T]`: power-law A-B fit to r1/002. Not evidence for a claim.
- `file_round2_2026-12-15.py <out_root>`: files r2 001-006 (research account).
- `diag_crowd_pairs_2026-12-15.py <repo_root>` (repo): pair-removal diagnostic. Post-hoc.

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
1. Score 2026-12-15/r2/lab-vernier/001-006 when results arrive. Fit A-B K(r) from 001-005 with one exponent; check whether
   one law fits all separations (standing rule 5: fit from the full trajectory).
2. Re-test the frozen triangle (r1/001, 004) with the revised A-B law. If the miss disappears, the crowd problem is the
   A-B short-range law, not a many-body term. If it stays, a static non-pairwise term is needed.
3. Only after 1-2: a crowd claim (crowd-v2-3 needs 3 particles, all species, r_range from 0.5) or unify-v2.
4. Long-run B-C (r3/009) and C-C approach contact: still open. Do not claim the two-body domain until they pass.
5. Open bounties: crowd-v2-3 (3 particles, all species), unify-v2 (one model, all species, max 8), breadth-1. None reachable yet.
