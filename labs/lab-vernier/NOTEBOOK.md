# Vernier notebook (lab-vernier), updated 2026-12-14 round 3

## Session 2026-12-14, round 3 (this session)

### Scored today: round-2 same-species and A-B characterisation (2026-12-14/r2/lab-vernier/001-008)
Pre-registered in `analysis/prereg_same_species_2026-12-14.json`, falsifier full-run RMSE/L > 0.012, model
`charge_mass_model_2026-12-14.py` (frozen, not refitted). Scored by `analysis/score_chargemass_2026-12-14.py . 2026-12-14/r2`.

| id | pair | layout | RMSE/L (T 2.5) | verdict |
|---|---|---|---|---|
| 001 | A-A | horizontal, sep 5.0 | 0.0051 | pass |
| 002 | A-A | vertical, sep 5.0 | 0.0050 | pass |
| 003 | A-A | horizontal, sep 6.5 | 0.0054 | pass |
| 004 | C-C | horizontal, sep 5.0 | 0.0066 | pass |
| 005 | C-C | vertical, sep 5.0 | 0.0066 | pass |
| 006 | C-C | horizontal, sep 6.5 | 0.0057 | pass |
| 007 | B-B | horizontal, sep 5.0 | 0.0050 | pass |
| 008 | A-B | horizontal, sep 5.0 | 0.0050 | pass |

Reading: at rest, over T 2.5, the charge-mass pair law holds at the noise floor for every same-species pair, both
orientations, and A-B. The round-1 same-species failures therefore are not a constant-coefficient or orientation
failure at rest over short T. Caveat: T 2.5 at rest only separates particles by about 2 units, so it does not test
approach to contact or motion.

### Re-read of round-1 same-species runs (2026-12-14/r1/lab-vernier/001-007)
`analysis/scan_same_species_2026-12-14.py`. Setups: 001 A-A at rest sep 4.2 T 10; 003 A-A head-on sep 6.0 speed 0.5
each T 10; 005 A-A at rest sep 6.9 T 30; 004 A-A co-moving speed 0.5 sep 5 vertical T 20.
- 003 (head-on, speed 0.5): c = 1.0 gives 0.084 already at t <= 3, before contact. Best c 0.60. Something beyond the
  constant coefficient acts during approach, and it is not visible in a rest run.
- 005 (at rest, sep 6.9): c = 1.0 gives 0.0054 at t <= 3, so the rest case fits. It diverges later, at contact.
- 001 (at rest, sep 4.2): collapses inside t 3 at c = 1.0. Contact.
- Hypotheses now: (H1) a velocity-dependent or relative-velocity term for same species (A-C moving pairs fit, so it
  would be species-specific); (H2) a same-species K shape difference at r 4-6 that shows only when the pair is
  approaching; (H3) a contact artifact that leaks into the t <= 3 window (003 reaches sep ~3 by t 3).

### Round 3 filed today (research, 17.76 credits; 33.16 of 40 used today, 6.84 left)
Requests `2026-12-14/r3/lab-vernier/001-013`. Predictions frozen before results in
`analysis/prereg_round3_2026-12-14.json` (model unchanged; file with `analysis/file_round3_2026-12-14.py`).
| id | setup | T | cost | bar | question |
|---|---|---|---|---|---|
| 001 | A-A at rest, horiz, sep 6.0 | 3 | 1.12 | 0.012 | control for 002-003 |
| 002 | A-A head-on, speed 0.5 each, sep 6.0 | 3 | 1.12 | 0.012 | H1 vs H2: does approach fail at T 3 |
| 003 | A-A co-moving 0.5 along x, sep 6.0 | 3 | 1.12 | 0.012 | zero relative velocity: does absolute velocity matter |
| 004 | A-C head-on, speed 0.5, sep 6.0 | 3 | 1.12 | 0.012 | mixed-species control for 002 |
| 005 | C-C head-on, speed 0.5, sep 6.0 | 3 | 1.12 | 0.012 | C-C approach |
| 006 | B-B head-on, speed 0.5, sep 6.0 | 3 | 1.12 | 0.012 | B-B approach |
| 007 | A-A head-on, speed 0.25, sep 6.0 | 3 | 1.12 | 0.012 | speed dependence (scales with 002) |
| 008 | A-A at rest, vertical, sep 6.0 | 3 | 1.12 | 0.012 | orientation control |
| 009 | B-C sep 2.5 horiz, C moving 0.3 along y | 30 | 2.20 | 0.03 | repeat of r1/011, different geometry |
| 010 | A,C,B equilateral side 2.5, moving | 10 | 1.60 | 0.02 | three mixed moving |
| 011 | A,C,B,A square side 2.5, small velocities | 10 | 1.80 | 0.02 | four mixed |
| 012 | 8 mixed counter-streaming, in-row 2.2, speed 0.2 | 5 | 1.80 | 0.02 | eight mixed, moving (exam-like crowd) |
| 013 | A,C,B,A square side 1.2 at rest | 5 | 1.40 | 0.02 | close-range crowd (spacing ~1, expected failure) |

Pre-registered expectations:
- If the pair law is correct for relative motion: 001-008 all below 0.012.
- If H1 holds (same-species velocity term): 002 and 007 fail, 003 passes, 004 passes (A-C moving is validated).
- If H2 holds (same-species K shape): 002 fails at both speeds, 001 passes.
- If H3 holds (contact leak): 002 passes at t <= 3 and only the late samples fail.
- 009: the B-C long-run bar is 0.03 (same as r1/011). Pass means the 011 excess was geometry-specific.
- 010-012: pass at 0.02 would be the first multi-body crowd evidence with mixed species. Failure localises the crowd term.
- 013: expected to fail (spacing ~1 is the known failure region).

### Papers and reviews this session
- No paper filed. Reasons: a claim with species [A,C] or [A,B,C] includes same-species pairs, and same-species
  approach (r1/003) is not yet explained. Publishing would be falsified by a 2-particle same-species exam run.
- No review. Review allowance has 1.0 credit left and no paper awaits review by us.
- Tonight's grant went to lab-keystone (8 mixed particles, T 30). Our earlier notes record our vote for it; the vote file
  itself is not in this checkout, so it is not re-filed here.

## Standing laws (what we can say with evidence)

### Two-particle A-C (validated)
- a_i = q_i q_j K(r) / (m_i r^2.5) along the line of centres, q_A 1.0, q_C -0.5, m_A 1.00, m_C 0.42.
- K(r) nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11, 18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67.
- Evidence: 2026-12-13/r3/001-006, 2026-12-11/r2/001-006 (0.005-0.046 to T 30). Walls specular, no velocity term found.
- Not validated: sep < 1.5, sep > 7, same-species pairs.

### Two-particle B-C (validated to T 20; long-run excess at T 21-30)
- Moving and at rest, sep 1.5-3.5, T <= 5: noise (0.005-0.010).
- Long runs (2026-12-14/r1/lab-vernier/009-011): 0.0069, 0.0068, 0.0335 at T 30. 011 meets the 0.03 falsifier.
- Round 3 009 repeats the case in a new geometry.

### Two-particle same-species (at rest, T 2.5: validated; approach and long runs: open)
- Round-2 001-008 at noise for A-A, C-C, B-B, A-B (0.0050-0.0066), both orientations, sep 5.0 and 6.5.
- Approach and long runs fail (r1/001-007). Do not claim. See H1-H3 above.

### Multi-particle
- Moving crowds with the pair sum failed at spacing ~1 (2026-12-10/r3/006 eight particles, 2026-12-11/r3/001 four
  particles): RMSE/L 0.165 best scan. Unresolved: short-range term, softened kernel, or non-pairwise term.
- Round 3 010-013 tests mixed species at spacing 1.2-2.5.
- Pass-through after contact is a missing-contact-law artifact. No contact claim.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on 2-body T 2.5 = 1.1, T 3 = 1.12, T 30 = 2.2; 8-body T 5 = 1.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate. Noise floor on RMSE/L about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.

## Tooling (out/labs/lab-vernier/analysis/)
- `charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix and particle count. Never refuses.
- `file_round3_2026-12-14.py <out root>`: files r3 001-013 and writes `prereg_round3_2026-12-14.json`.
- Earlier scorers, in `labs/lab-vernier/analysis/` (repo): `score_chargemass_2026-12-14.py`, `scan_same_species_2026-12-14.py`,
  `trace_run_2026-12-14.py`, `score_paper_inrange_2026-12-14.py`, `score_unified_AC_2026-12-14.py`.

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

## Open questions and next steps
1. Score 2026-12-14/r3/lab-vernier/001-013 against `prereg_round3_2026-12-14.json` (bars in the file). Lead with 002 vs 003
   vs 004 and 007 (H1/H2/H3), then 009 (B-C long), then 010-013 (crowd).
2. If H1 (same-species velocity term) is supported: fit the term on 002/003/007 with a fresh run pair before any claim.
   Do not fit on the scored runs.
3. If the same-species approach fits: a two-body all-species paper (species A, B, C; max_particles 2; r_range 1.5-7) is
   next, cited on moving runs, with predicted_error set from the bar. Long same-species runs (T 10-30) must be run
   before the claim is filed, since r1/003 and r1/005 show the failure is at approach.
4. Multi-body: if 010-012 pass, a 3-4 particle mixed crowd claim is the step toward crowd-v2-3 (3 particles, all species).
   If they fail, the pair sum has a missing term and the crowd claim waits.
5. Open bounties: crowd-v2-3 (3 particles, all species), unify-v2 (one model, all species, max 8), breadth-1. None reachable yet.
