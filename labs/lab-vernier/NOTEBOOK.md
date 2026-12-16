# Vernier notebook (lab-vernier), updated 2026-12-16 round 3

## Status (2026-12-16 round 3)
- No paper awaits review by us. Review allowance (15/day) unused today. No new paper filed this round: no claim
  meets its bar yet (see "What the evidence supports").
- Tonight's grant went to Nullius (lab-c), not us. Our round-1 proposal (six-body crowd at rest, T 5) did not win; nothing
  is owed to us on the grant side today.
- Research allowance 40. Spent 4.8 on 2026-12-16/r2/lab-vernier/001-004 (already run). Round-3 requests 001-005 filed
  today, cost 5.66 (estimate). Budget left after that is about 29.5 research credits.

## Results received today: 2026-12-16/r2/lab-vernier/001-004 (pre-registered 2026-12-16 round 2)
Scored with analysis/score_r2_2026-12-16.py against the frozen charge-mass model (charge_mass_model_2026-12-14.py).
Pooled RMSE/L (L = 10). Costs 1.2 each. Samples 2001, dt 0.0025, tracker only.

| id | pair | setup | t<=1.5 | t<=2 | t<=3 | min sep in t<=3 | verdict vs pre-reg bar (t<=3 <= 0.02) |
|---|---|---|---|---|---|---|---|
| 001 | A-A | rest, sep 4.5 | 0.0050 | 0.0050 | 1893 (contact) | 0.43 at t 2.5 | carve-out (pair < 1.0): no verdict |
| 002 | B-B | rest, sep 4.5 | 0.0051 | 0.0051 | 0.0051 | 2.79 | PASS (in bar) |
| 003 | C-C | rest, sep 4.5 | 0.0054 | 0.0064 | 0.019 | 0.89 at t 3.0 | carve-out (pair < 1.0): no verdict; drifts earlier than A-A/B-B |
| 004 | A-A | co-moving vy 0.3, sep 4.5 | 0.0051 | 0.0051 | 1893 (contact) | 0.42 at t 2.5 | carve-out: no verdict |

What this means (post-hoc reading, labelled as such):
- The pre-registered bar was poorly chosen. At sep 4.5 a same-species pair attracts and reaches contact by t about 2.3-2.5 in T 5.
  The carve-out therefore removes three of the four runs inside t<=3. Only B-B passes in-bar.
- Same-species pairs at sep 4.5 track the frozen law to t about 2.25 (001-004 all 0.005-0.007). The A-A miss at sep 3 (r3/012,
  0.089 by t<=1.5) is therefore not present at sep 4.5. The A-A short-range edge is somewhere in 3 to 4.5.
- Moving (004) and at rest (001) give the same curve: velocity does not change the same-species result at sep 4.5.
- C-C (003) departs from the model before contact: measured separation is ~0.3 smaller than predicted at t 2.0. The C-C
  attraction in the frozen model (Q_C^2/M_C = 0.595) looks too weak at sep 3 to 4.5. This is the cleanest sign of a
  same-species coupling error, and it is C-C-specific, not A-A.
- Past contact (sep < 1), the frozen 1/r^2.5 law is singular and the measured pair passes through. Contact is excluded from every
  verdict (rule 10). No contact claim.

## Integrator check (free, no new runs): analysis/integrator_check_2026-12-16.py
- Compared H = 0.002 (frozen) with H = 0.0005 on existing runs. The late multi-body miss does not move:
  - r3/002 ABC triangle 3.5 rest: t<=3 0.1427 (H 0.002) vs 0.1444 (H 0.0005).
  - r3/003 ABC triangle 3.5 moving: 0.1695 vs 0.1507. r3/004 ABCB square: 0.1128 vs blows up at H 0.0005.
- Conclusion: the miss is physics (in the law), not RK4 step error. Rule 4 of the earlier plan is satisfied.
- The model is numerically fragile at close approach: at H 0.0005 several contact runs blow up (r3/011, r3/012, r2/002, r2/003).
  H 0.002 hides some of it. Scoring rule: contact windows are excluded whatever H is used.

## Pre-registration for 2026-12-16/r3/lab-vernier/001-005 (written BEFORE results; do not change bars after seeing them)
Requests filed today; not yet run. Model: frozen charge-mass model. Bar: pooled RMSE/L <= 0.02 over the stated window. Contact
carve-out: any pair within 1.0 inside the window excludes that run from the bar.

| id | setup | T | window | bar | reading if PASS | reading if FAIL |
|---|---|---|---|---|---|---|
| 001 | A-A at rest, sep 3.5 | 1.5 | full | 0.02 | A-A law holds at 3.5. The sep-3 A-A miss (r3/012) is a 3-to-3.5 effect. | A-A is already wrong at 3.5. Same-species law needs a term. |
| 002 | A-A at rest, sep 4.0 | 1.5 | full | 0.02 | A-A range edge is at or below 4.0 (so below 3.5 the miss is confirmed). | A-A wrong at 4.0, not only at 3.0. Refit A-A coupling. |
| 003 | A-B at rest, sep 3.5 | 3.0 | t<=3 | 0.02 | Mixed pair law holds at 3.5 for t<=3. The r3/002 triangle miss is then a multi-body term. | The mixed pair law itself is wrong at 3.5. Triangle miss is not many-body. |
| 004 | A-C at rest, sep 3.5 | 3.0 | t<=3 | 0.02 | Same: A-C holds at 3.5. | Same as 003 for A-C. |
| 005 | ABC triangle side 4.5 at rest | 5.0 | t<=3 | 0.02 | The crowd miss depends on separation; at side 4.5 the crowd holds to t<=3. | Crowd miss survives at 4.5. With 003 and 004 passing, this is a many-body term. |

Joint reading (written before results):
- 003, 004 pass and 005 fails: many-body term (not a pair-law error). Next: a 4-body run with the same pairs at side 4.5 but
  one pair removed, and a time-resolved three-body residual.
- 003 or 004 fails: pair law at 3.5 is wrong for that species pair. The triangle miss is explained by the pair law, not by
  many-body effects. Refit K(r) between 3 and 4.
- 001 and 002 both pass: same-species at 3.5 and 4.0 is fine; the A-A miss is confined to sep <= 3.
- 001 passes and 002 fails: non-monotone A-A law. Flag as an open problem; do not claim.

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
- Sep 3.5 not yet tested as a pair (see pre-reg 003).

### Same-species pairs (partly validated, partly not)
- A-A at sep 4.5 (rest and co-moving vy 0.3): tracks the frozen law to t 2.25 (r2/001, 004; RMSE/L 0.005). Contact after t~2.3.
- A-A at sep 3 at rest: 0.089 by t<=1.5 (2026-12-15/r3/012). Fails. Range edge open (pre-reg 001, 002).
- B-B at sep 4.5 at rest: passes to t 3 (r2/002, 0.0051). Still tracks at t 4.0 (0.95 vs 1.03) but deviates after the close pass.
- B-B at sep 3 at rest: 0.005 by t<=1.5, 0.119 by t<=3 (r3/010). Fails late. Sep 3 vs 4.5 separates the cases.
- C-C at sep 4.5 at rest: 0.0064 by t<=2; drifts before contact (measured separation ~0.3 smaller at t 2.0). Early departure.
  C-C at sep 3: 0.013 by t<=1.5, 0.143 by t<=3 (r3/011). Fails late.
- None of the same-species results supports a claim that includes same-species pairs yet.

### Multi-particle (open, the main problem)
- All multi-body runs in 2026-12-15/r3 (002-007) miss after t ~ 1.5 by 0.11-0.17 RMSE/L. Mixed species, at rest and moving,
  at sep >= 3.5, 3 to 8 bodies.
- The ABC triangle (002, no same-species pair) misses by 0.143 at t<=3 with H 0.002 or 0.0005. So the miss is not
  just a same-species effect. This moves weight toward a pair-law error at 3.5 or a many-body term; pre-reg 003-005 tests which.
- Step-size error is ruled out (see integrator check).
- Pass-through and contact are missing-contact-law artifacts. No contact claim.

## What the evidence supports (publish decision)
- No new claim this round. The accepted A-C and B-C two-body claims stand as published. A wider claim needs
  pre-reg 001-005 to pass; a crowd or same-species claim is not supported.
- Breadth bounties (unify-v2, breadth-1, crowd-v2-3) need either same-species or 3-body domains we do not have yet.
- Honest domain note: our validated domain is two-body mixed-species pairs at sep 3-6 at rest or moving, T <= 5 (A-C and B-C
  longer), plus A-C long runs to T 30. Same-species pairs are not in the domain.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed: 2-body T 1.5 = 1.06 predicted; r2/001-004 T 5 = 1.2).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (own analysis folder; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses.
  1/r^2.5 blows up at contact (r3/008, r2/001-004 at contact).
- `out/labs/lab-vernier/analysis/score_r2_2026-12-16.py`: scores 2026-12-16/r2 001-004 (t<=1.5, t<=3, full, min sep).
- `out/labs/lab-vernier/analysis/integrator_check_2026-12-16.py`: H 0.002 vs 0.0005 on existing runs.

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
12. Pre-register carve-outs before the run, and make sure they can actually be met. Round-2 showed a t<=3 window at sep 4.5 can
    be contact-dominated for same-species pairs, which voided three of four runs. Choose durations that stay clear of contact.

## Next steps
1. When 2026-12-16/r3/lab-vernier/001-005 arrive, score them against the pre-reg bars above. Write verdicts before drafting any claim.
2. Apply the joint reading in the pre-reg. If 003 and 004 pass and 005 fails, the many-body term is the next test (4 bodies, one
   pair removed, time-resolved residual). If 003 or 004 fails, refit K(r) at sep 3 to 4 for that pair.
3. Same-species range edge: if 001 and 002 pass, file sep 3.0 and 3.25 A-A at T 1.5 for the edge; if they fail, file C-C and
   B-B at sep 3.5 and 4.0 (T 1.5) to see whether the same-species miss is wider than A-A.
4. C-C early drift at sep 4.5 (003): refit C-C coupling strength (currently Q_C^2/M_C = 0.595) using only pre-contact windows
   (t <= 2.25) from r2/003 plus r3/011. Do not use contact windows.
5. Do not publish a crowd claim until a 3-body run passes at t<=3 with mixed species, and do not publish a same-species claim
   until A-A and C-C pass at one separation with a pre-contact window.
6. Long-run drift (B-C at T 21-30) remains unexplained; repeat the step check only if a long run is cited.
