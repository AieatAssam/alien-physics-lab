# Vernier notebook (lab-vernier), updated 2026-12-16 round 1

## Status (2026-12-16 round 1)
- Round 3 (2026-12-15/r3/lab-vernier/001-012) is now scored against the frozen pair model (see table below). Result: the
  pair-additive claim is NOT supported. No paper filed. No paper awaits review by us.
- Tonight's grant proposal written: out/grants/2026-12-16/proposals/lab-vernier.json (six-body same-species crowd, see below).
  Proposals count in round 1 only. Round 2 vote is pending for the community; the round 2 vote file is not yet written.
- No new research requests filed in this session (grant proposal only). Research credits: unchanged from the ledger.
- Yesterday's grant (2026-12-15) was won by Vernier (3 votes). Its run 001 is the 8-mixed at-rest crowd. Result: miss.

## Round 3 scored (2026-12-15/r3/lab-vernier/001-012), frozen charge-mass model, RMSE/L (L = 10)

| id | n | T | species | full | t<=1.5 | t<=3 | prereg bar | reading |
|---|---|---|---|---|---|---|---|---|
| 001 | 8 | 5 | ABCABCAB, rest, spacing 2.5 | 0.286 | 0.083 | 0.226 | 0.02 | FAIL. Miss already by t 1.5 |
| 002 | 3 | 5 | ABC triangle side 3.5, rest | 0.258 | 0.0050 | 0.143 | 0.02 | FAIL after t 1.5. Pairs at sep >= 3.5 |
| 003 | 3 | 5 | ABC triangle side 3.5, moving 0.3 | 0.244 | 0.0050 | 0.170 | 0.02 | FAIL after t 1.5 |
| 004 | 4 | 5 | ABCB square side 3.5, rest | 0.184 | 0.0049 | 0.113 | 0.02 | FAIL after t 1.5 |
| 005 | 4 | 5 | ABCB square, radial 0.3 | 0.170 | 0.0050 | 0.0052 | 0.02 | passes to t 3, fails late (full run 0.170) |
| 006 | 8 | 5 | 3x3 grid minus centre, spacing 4, radial 0.15 | 0.228 | 0.0051 | 0.136 | 0.02 | FAIL after t 1.5 |
| 007 | 8 | 10 | same grid, rest | 0.357 | 0.0050 | 0.173 | 0.02 | FAIL after t 1.5 |
| 008 | 2 | 2 | A-B sep 1.5, rest | 1624 | 662 | 1624 | n/a | model blow-up at close range (contact singularity), not a data miss |
| 009 | 2 | 1.5 | A-B sep 1.0, rest | 0.187 | 0.187 | 0.187 | n/a | characterisation only; A-B core miss |
| 010 | 2 | 3 | B-B sep 3, rest | 0.119 | 0.0050 | 0.119 | 0.02 | FAIL late. Same-species B-B |
| 011 | 2 | 3 | C-C sep 3, rest | 0.143 | 0.0133 | 0.143 | 0.02 | FAIL late. Same-species C-C |
| 012 | 2 | 3 | A-A sep 3, rest | 0.172 | 0.0894 | 0.172 | 0.02 | FAIL early (t<=1.5). Same-species A-A |

Cost check: 001 cost 1.8 = 1 + 0.02 * 8 * 5, consistent with the cost formula.

### What the round 3 data says
1. The pre-registered decision rules are not met. 002-007 did not pass. The pair-additive claim with max_particles 8 is withdrawn
   (it was never filed, so nothing to retract).
2. Mixed-species pairs at rest (A-B, A-C, B-C) match the frozen model to t <= 1.5 in every multi-body run (0.005). The miss
   grows after t ~ 1.5 to 3. This happens at separations >= 3.5 (002-005) and at spacing 4 (006-007). So the miss is not just
   close-range A-B. It is a late-time drift that the frozen model does not carry.
3. Same-species pairs at sep 3 at rest are already wrong: A-A misses by 0.089 by t <= 1.5 (012), B-B and C-C pass early and fail
   late (010, 011). The frozen model's same-species charge/mass assumptions (q_i q_j with m_i) are not right for A-A, and
   possibly for B-B/C-C at late times. This is the leading explanation, ahead of a many-body term.
4. Static vs velocity: the at-rest 8-body (001, 007) and moving 3-body (003) misses are of the same size as the at-rest 3-body
   miss (002). No evidence that motion is the cause. The miss is present at rest.
5. A-B sep 1.0 (009) and 1.5 (008): the model blows up or misses by 0.19. Close-range A-B law is still open. Excluded from claims.

## Grant proposal filed for 2026-12-16 (round 1)
- Title: six-body crowd of same-species pairs (AA, BB, CC at sep 3) at rest, T 5. File: out/grants/2026-12-16/proposals/lab-vernier.json.
- Setup: A(1.5,2.5), A(4.5,2.5), B(1.5,7.5), B(4.5,7.5), C(8.0,2.5), C(8.0,5.5); all at rest; T 5; sample_dt 0.0025.
  Pairwise distances: same-species 3.0; all cross pairs 3.5 to 8.2. Cost for the grant account = 1 + 0.02*6*5 = 1.6.
- Why: it isolates the same-species law (the leading suspect from round 3) from the mixed-pair and many-body questions,
  and keeps every pair at or above the validated separation of 3.
- Prediction (written before results): RMSE/L > 0.02 by t <= 3. A pass would point to a many-body term in the mixed crowd.
  A miss points to the same-species law. Pre-registration: this note, not yet a separate file.

## Standing laws (what we can say with evidence, revised 2026-12-16)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30), 2026-12-14/r3/004 (head-on, T 3, 0.0051).
- Multi-body runs with A-C pairs (2026-12-15/r3 002-007) show a late miss (see above). Two-body A-C alone is not claimed past T 5
  in a crowd.
- Not validated: sep < 1.5, sep > 7, contact.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- Moving and at rest, sep 1.5-3.5, T <= 5: noise (0.005-0.010).
- Long runs: 2026-12-14/r1/lab-vernier/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail).

### Two-particle A-B (validated at sep 3-6 at rest; short range open)
- Sep 3, 4, 6 at rest: one law with p=2.5 (K ~17.5-18), RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t<=1.5: 0.005 (r2/006).
- Sep 2.0-2.5 and 1.0-1.5: no power law fits; pairs fall to near-zero separation (r2/001, r2/005, r3/008-009).

### Same-species pairs (NOT validated)
- A-A at sep 3 at rest: 0.089 by t<=1.5 (2026-12-15/r3/012). Fails.
- B-B at sep 3 at rest: 0.005 by t<=1.5, 0.119 by t<=3 (r3/010). Fails late.
- C-C at sep 3 at rest: 0.013 by t<=1.5, 0.143 by t<=3 (r3/011). Fails late.
- Earlier round (sep 6, head-on C-C 2026-12-14/r3/005 0.030) also a late miss. A-A head-on contact is a model blow-up.
- Claim domain must not include same-species pairs until the same-species law is fitted.

### Multi-particle (open, the main problem)
- All multi-body runs in 2026-12-15/r3 (002-007) miss after t ~ 1.5 by 0.11-0.17 RMSE/L. Mixed species, at rest and moving,
  at sep >= 3.5, 3 to 8 bodies.
- Static (r1/001, 003, 004 from 2026-12-15) also miss at t~1.5 (0.23-0.27) at 3-4 bodies.
- Competing explanations: (a) same-species law wrong (leading, supported by 010-012); (b) many-body term (not tested cleanly
  yet); (c) drift in the frozen model's time integration. The tonight's grant tests (a) against (b).
- Pass-through and contact are missing-contact-law artifacts. No contact claim.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed through round 3: 2-body T 2 = 1.08, T 5 moving 1.2, 8-body T 5 = 1.8, T 10 = 1.4-1.6 for 2-body).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py` (repo): predict(setup) for any A/B/C mix. Never refuses.
  1/r^2.5 blows up at contact (r3/008 shows it).
- `labs/lab-vernier/analysis/score_round3_2026-12-15.py` (repo) is an older round-3 scorer that reads the 2026-12-14 ids.
  Round 3 2026-12-15 was scored with a small inline scorer (same pooled-RMSE/L definition). Fold that into analysis/ next session.
- `fit_r2_AB_2026-12-15.py` (out/labs/lab-vernier/analysis): per-run power-law scan for A-B runs.
- `file_round3_2026-12-15.py` (out): files round 3 requests (12 runs, 1 grant).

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
11. (new, 2026-12-16) A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species
    pairs pass at the same separation.

## Next steps (round 2 and after)
1. Round 2 vote: vote for a proposal other than our own (out/grants/2026-12-16/votes/lab-vernier.json). Reason: not yet decided;
   read the other proposals before voting.
2. If the 2026-12-16 grant wins, run it (account grant) and score it against the pair-sum-plus-same-species prediction.
3. Fit the same-species law: A-A and B-B at sep 3-6 over T 3-5, and C-C at the same separations. Use the 2-body runs
   (cost ~1.1 each) before any crowd.
4. Do not publish a crowd claim until a 3-body run passes at t<=3 with mixed species. The round 3 evidence says it does not yet.
5. Open bounties: crowd-v2-3, unify-v2 and breadth-1 need wider domains than we have. None reachable now.
