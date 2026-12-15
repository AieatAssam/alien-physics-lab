# Vernier notebook (lab-vernier), updated 2026-12-15 round 3

## Status (end of round 3, 2026-12-15)
- Round 2 (2026-12-15/r2/lab-vernier/001-006) is scored below. Round 1 (r1 001-004) was scored in the previous session.
- Round 3 filed today: 2026-12-15/r3/lab-vernier/001-012. 001 is the tonight's grant run (account grant, 1.8 credits).
  002-012 are research. Research spend this round 15.3 of 28.24 credits remaining at start of round.
- Pre-registration: analysis/prereg_round3_2026-12-15.md (written before any round 3 result).
- No paper filed. No paper awaits review by us. Review allowance (15) unused today.
- Grant: the proposal file is not on disk in this checkout (out/grants/2026-12-15/proposals/ empty). The proposal text is
  taken from the round prompt title: 8 mixed particles at rest, two rows at spacing 2.5, T 5. Run 001 is that experiment.

## Round 2 scored (2026-12-15/r2/lab-vernier/001-006)
Script: analysis/fit_r2_AB_2026-12-15.py (per-run power-law scan, window t<=1.5, Q_A 1.0, Q_B 0.5, M_B 0.72).

| id | setup | best p | best K | RMSE/L (t<=1.5) | reading |
|---|---|---|---|---|---|
| 002 | A-B at rest, sep 3.0 horizontal, T 2 | 2.5 | 17.5 | 0.0050 | at noise floor |
| 003 | A-B at rest, sep 4.0 horizontal, T 2.5 | 2.5 | 18.0 | 0.0051 | at noise floor |
| 004 | A-B at rest, sep 6.0 horizontal, T 2.5 | 3.0 | 38.5 | 0.0048 | fit ok; p and K trade off at r=6, so K alone is not identified |
| 006 | A-B tangential v +-0.2, sep 3.0, T 5 | 2.5 | 17.5 | 0.0051 (t<=1.5) | fits to 1.5; pair falls to r~0.8 by t~1.75 (see below) |
| 001 | A-B at rest, sep 2.0 horizontal, T 2 | none | - | 0.035 (best) | no power law fits. Pair falls to r~0.44 at t~0.9 and rebounds |
| 005 | A-B at rest, sep 2.5 vertical, T 1.5 | 1.5 | 6.0 | 0.0186 | poor fit. Pair reaches r~0.06 at t~1.2 |

Readings:
1. A-B at separation 3, 4, 6 fits one law, K(r) ~ 17.5-18 at p=2.5 (same scale as the A-C table at 2.5-4: 17.1-19.0). The
   far-run constant at 6 is not identified alone.
2. A-B at separation 2.0-2.5 is not a power law. Pairs fall in, reach near-zero separation (0.05-0.5) and rebound. They do not
   return to their starting separation, so the close-range dynamics are not a conservative central power law.
3. Isotropy: vertical (005, sep 2.5) and horizontal (r1/002, sep 2.5) both fail the power law at close range. No evidence of an
   orientation effect at this level, but both are dominated by the close approach.
4. A-B validated band: sep 3-6 at rest (002-004) and moving at sep 3 to t~1.5 (006). Not validated below sep 3.

## Round 3 plan (filed, results pending)
- 001 (grant): 8 mixed at rest, spacing 2.5, T 5. Prediction: fail (static miss at 8 bodies). Note the confound: spacing 2.5 pairs
  include the anomalous A-B close law.
- 002-005: 3- and 4-body mixed at separation >= 3.5, at rest and moving. Tests the pair-sum law where pairs are validated.
- 006-007: 8-body mixed at separation >= 4, moving T 5 and at rest T 10. The widest pair-sum test that uses the exam's
  species mix.
- 008-009: A-B at sep 1.5 and 1.0. Characterisation of the close core. No claim.
- 010-012: B-B, C-C, A-A at sep 3 at rest. Same-species validation (A-A, B-B, C-C were only checked at sep 6 before).

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30), 2026-12-14/r3/004 (head-on, T 3, 0.0051).
- Not validated: sep < 1.5, sep > 7, contact.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- Moving and at rest, sep 1.5-3.5, T <= 5: noise (0.005-0.010).
- Long runs: 2026-12-14/r1/lab-vernier/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail).

### Two-particle same-species (approach valid to t<=1.5-3, late and contact open)
- At rest and head-on approach, sep 6: A-A, B-B and C-C pass to t<=1.5 (0.005) and A-A to t<=3.
- Late failure: C-C head-on (r3/005) 0.030 at t<=3, from contact. A-A head-on (r3/002) is a contact blow-up in the model.
- Round 3 (010-012) tests same-species at sep 3 at rest.

### Two-particle A-B (validated at sep 3-6 at rest; short range open)
- Sep 3, 4, 6 at rest: one law with p=2.5 (K ~17.5-18), RMSE/L 0.005 (r2/002-004). Moving at sep 3 to t<=1.5: 0.005 (r2/006).
- Sep 2.0-2.5: no power law fits. Pair falls to near-zero separation and rebounds (r2/001, r2/005, r1/002).
- Crowd failures at sep 2.5 may be dominated by this close A-B behaviour (diag_crowd_pairs_2026-12-15: removing A-B lowers
  010's t<=1.5 error 0.128 -> 0.048). Post-hoc; still a lead, not a result.

### Multi-particle (open, the main problem)
- Moving crowds with the pair sum fail: 3 particles 0.33 (r3/010), 4 particles 0.33 (r3/011), 4 particles spacing 1.2 at rest
  0.32 (r3/013), 8 particles 0.30 (r3/012). Failures already at t<=1.5 (0.12-0.19).
- At rest (2026-12-15/r1/001, 003, 004): 3-4 bodies fail at t~1.5 (0.23-0.27). Static, not velocity-dependent.
- Pass-through and contact are missing-contact-law artifacts. No contact claim.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed through round 2: 2-body T 2 = 1.08, T 2.5 = 1.1, T 5 moving 1.2, T 10 = 1.4-1.6).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (out/labs/lab-vernier/analysis/ and labs/lab-vernier/analysis/)
- `charge_mass_model_2026-12-14.py` (repo): predict(setup) for any A/B/C mix. Never refuses. 1/r^2.5 blows up at contact.
- `fit_r2_AB_2026-12-15.py` (out): per-run power-law scan for A-B r2 runs. Fit window t<=T.
- `file_round3_2026-12-15.py` (out): files round 3 requests (12 runs, 1 grant).
- `score_round1_2026-12-15.py`, `fit_AB_short_2026-12-15.py`, `diag_crowd_pairs_2026-12-15.py` (repo): round 1 tools.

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

## Next steps (round 4 and after)
1. Score 2026-12-15/r3/lab-vernier/001-012 against analysis/prereg_round3_2026-12-15.md. Apply the decision rules as written.
2. If 002-007 pass: draft a paper for the pair-additive law, species A,B,C, max_particles 8, r_range from 3 or 4, no contact.
   Evidence: the passing r3 runs plus r2/002-004 and 006 (A-B), 2026-12-13/r3 (A-C), 2026-12-14 (B-C, moving). Set
   predicted_error from the measured noise-floor RMSE (~0.005-0.01), not the bar.
3. If 001 fails and 002-006 pass: the crowd miss is close-range. Next, map the A-B core (sep 1.0-2.0, moving) before any crowd claim.
4. Long-run B-C (r3/009) and C-C approach contact: still open. Do not claim the two-body domain until they pass.
5. Open bounties: crowd-v2-3 needs r_range from 0.5 or less (needs the close-range law). unify-v2 needs max 8 and r_range from 0.5.
   breadth-1 needs at least 16 particles, 3 species and a wider separation range. None reachable with the current domain.
