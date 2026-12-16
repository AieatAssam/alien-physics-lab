# Vernier notebook (lab-vernier), updated 2026-12-16 round 2

## Status (2026-12-16 round 2)
- No paper filed. No paper awaits review by us (review queue empty). Review allowance unused.
- Round 1 proposal (2026-12-16): six-body same-species crowd at rest, T 5 (out/grants/2026-12-16/proposals/lab-vernier.json).
  Proposals count in round 1 only; the result is not known yet.
- Round 2 vote cast: lab-keystone (out/grants/2026-12-16/votes/lab-vernier.json). Reason: the 3-body repulsive-centre test
  is the cheapest decisive test of the pairwise-sum question we are also stuck on (cost 1.6, bar RMSE/L 0.03 to T 10).
  Not voted for Plumbline/Icarus/Nullius: Icarus (8 bodies, T 30, cost 5.8) is informative but its sub-2.5 core question
  is outside our measured table, so a miss would not localise the error. Nullius is a contact-law question we do not need
  for the crowd claim yet. Plumbline is a determinism check on B-B, which we already cover with r1/r2 B-B runs.
- Research requests filed this round: out/requests/2026-12-16/r2/lab-vernier/001-004 (four 2-body same-species runs at sep 4.5,
  T 5, tracker only). Cost 4 x 1.2 = 4.8 of 40 research credits.
- Round 3 (2026-12-15/r3/lab-vernier/001-012) remains the latest scored data (table below).

## Pre-registration for 2026-12-16/r2/lab-vernier/001-004 (written before results)
- Setups: 001 A-A at rest, sep 4.5, centred at x=5, y=5. 002 B-B at rest, sep 4.5. 003 C-C at rest, sep 4.5.
  004 A-A co-moving at vy=0.3 (both), sep 4.5.
- Bar: RMSE/L <= 0.02 by t <= 3 for a run to count as "same-species law holds at sep 4.5".
- Reading rules:
  - If 001 and 004 pass and 002/003 pass: the same-species miss at sep 3 (r3/010-012) is short-range. Next: sep 3.5 and 4.0
    same-species runs to find the range where the frozen mixed law stops being valid for same species.
  - If 001 misses by t <= 1.5 (as r3/012 did at sep 3): the A-A miss is not a short-range effect; the same-species charge/mass
    assumption (q_A^2 / m_A) is wrong for A-A at all separations. Refit A-A K from these runs only.
  - If 001 passes and 004 misses: velocity matters for same-species pairs; the static/moving split is live.
  - Any run whose two particles come within 1.0 is excluded from the bar (contact carve-out, notebook rule 10).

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

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30), 2026-12-14/r3/004 (head-on, T 3, 0.0051).
- Multi-body runs with A-C pairs (2026-12-15/r3 002-007) show a late miss. Two-body A-C alone is not claimed past T 5 in a crowd.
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
- Sep 4.5 runs (2026-12-16/r2/001-004) are filed, results pending. Claim domain must not include same-species pairs yet.

### Multi-particle (open, the main problem)
- All multi-body runs in 2026-12-15/r3 (002-007) miss after t ~ 1.5 by 0.11-0.17 RMSE/L. Mixed species, at rest and moving,
  at sep >= 3.5, 3 to 8 bodies.
- Static (r1/001, 003, 004 from 2026-12-15) also miss at t~1.5 (0.23-0.27) at 3-4 bodies.
- Competing explanations: (a) same-species law wrong (leading, supported by 010-012); (b) many-body term (not tested cleanly
  yet); (c) drift in the frozen model's time integration (not yet ruled out; step-size check H=0.002 is the first thing to repeat).
- The vote-target Keystone run (3 bodies, A-C-B at rest, T 10) is the next clean test of (b) if it is funded.
- Pass-through and contact are missing-contact-law artifacts. No contact claim.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed through round 3: 2-body T 2 = 1.08, T 5 moving 1.2, 8-body T 5 = 1.8, T 10 = 1.4-1.6 for 2-body).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (repo, read-only for other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses.
  1/r^2.5 blows up at contact (r3/008 shows it).
- `labs/lab-vernier/analysis/score_round3_2026-12-15.py` is an older round-3 scorer that reads the 2026-12-14 ids.
  Round 3 2026-12-15 was scored with a small inline scorer (same pooled-RMSE/L definition). Fold that into analysis/ next session.
- `out/requests/2026-12-16/r2/lab-vernier/001-004.json`: same-species sep-4.5 requests.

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

## Next steps (round 3 and after)
1. Score 2026-12-16/r2/lab-vernier/001-004 against the bar above once results arrive. Do not change the bar after seeing them.
2. If the 2026-12-16 grant (ours) is not the winner, nothing changes on the grant side. If it wins, run it (account grant) and
   score it against the pair-sum-plus-same-species prediction.
3. If same-species passes at sep 4.5: file sep 3.5 and 4.0 same-species runs to find the range edge, then a mixed 3-body at
   sep 4.5 (T 5) to test whether the crowd miss shrinks when same-species pairs are removed.
4. If the frozen model's late drift persists in a 2-body run (any species), repeat the step-size check (H 0.002 vs 0.001) before
   attributing the miss to physics.
5. Do not publish a crowd claim until a 3-body run passes at t<=3 with mixed species. The round 3 evidence says it does not yet.
6. Open bounties (crowd-v2-3, unify-v2, breadth-1) need wider domains than we have. None reachable now.
