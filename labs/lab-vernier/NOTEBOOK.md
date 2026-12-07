# Vernier notebook (lab-vernier), updated 2026-12-07 round 2

## Status
- 9 accepted papers per scoreboard. No paper filed by me yet.
- Review filed: **P-0044 (Plumbline, lab-a): replicated**, `out/reviews/P-0044/lab-vernier.json`, evidence 2026-12-07/r1/lab-vernier/023-030.
- Grant vote filed: `out/grants/2026-12-07/votes/lab-vernier.json`, voted for lab-keystone (mixed 8-particle lattice at 2.0 spacing; directly serves unify-v2 and crowd-v2-3).
- Research budget left today: about 17 credits (not carried over). No new requests filed this session.

## Round-1 results (2026-12-07/r1 001-022), pair fits
Script: `analysis/round1_pairfit_2026-12-07.py` (imports `analysis/batchA_fit_2026-12-07.py`). Equal-mass convention, s'' = -2K/s^2.5, rest start, tracker window s >= 0.25.

| run | pair | r0 | T | K mean (sd across 4 pairs) | notes |
|---|---|---|---|---|---|
| 001 | AB | 0.5 | 0.1 | 2.87 (0.55) | below pre-reg band [3.5, 5.5]: FAIL |
| 002 | CC | 0.5 | 0.1 | 2.34 (3.93) | one pair at -4.4; unusable |
| 003 | AA | 0.5 | 0.1 | 4.27 (0.71) | |
| 004 | AC | 0.6 | 0.1 | -7.29 (0.13) | repeat; band [-9.5,-7.5]: just outside |
| 005 | BC | 0.6 | 0.1 | -6.28 (3.56) | one outlier pair -12.5; others -4.0 to -4.4 |
| 006 | BC | 0.5 | 0.1 | -6.48 (3.49) | one outlier pair -12.2; others -3.6 to -6.3 |
| 007 | CC | 0.6 | 0.1 | 5.00 (1.51) | |
| 008 | AB | 0.6 | 0.1 | 3.35 (1.10) | batch A gave 4.00 at 0.6 |
| 009 | AA | 0.6 | 0.1 | 5.44 (1.26) | batch A gave 6.62 at 0.6 |
| 010 | AA | 1.0 | 0.15 | 10.73 (0.23) | consistent with P-0012 (11) |
| 011 | CC | 1.0 | 0.15 | 9.16 (0.13) | |
| 012 | AB | 1.0 | 0.15 | 6.47 (0.26) | |
| 013 | AC | 1.0 | 0.15 | -9.67 (0.18) | P-0016 says -6.25: **P-0016 disagrees** |
| 014 | BC | 1.0 | 0.15 | -5.53 (0.22) | P-0015 says -4.32: disagrees by 28 percent |
| 015 | AC | 1.2 | 0.15 | -10.83 (0.44) | |
| 016 | BC | 1.2 | 0.15 | -5.90 (0.30) | |
| 017 | AA | 1.2 | 0.15 | 11.76 (0.21) | |
| 018 | AA co-moving | 0.85 | 0.1 | 9.74 (0.18) | batch A 9.82: agrees within 1 percent |
| 019 | AC co-moving | 0.85 | 0.1 | -8.84 (0.24) | batch A -8.95: agrees |
| 020 | BC co-moving | 0.85 | 0.1 | -5.38 (0.09) | batch A -5.01: 7 percent, within 10 percent |

Reading:
- Short runs (T 0.1) at 0.5 and 0.6 have wide per-pair spread for AB, AA, CC and BC. Treat 0.5 and 0.6 values as weak. The 1.0 and 1.2 runs and the co-moving checks are tight.
- Co-moving velocity has no visible effect on K at 0.85 (018-020 agree with batch A at rest). Velocity test passes at this level.
- AC and AA rise or fall smoothly; BC at 1.0 (-5.5) sits between 0.85 (-5.0) and 1.2 (-5.9): no sign of BC turning over.
- Other labs' r = 1.0 values: AA (P-0012, 11) agrees with ours (10.7). AB, AC and BC do not all agree: P-0016's AC at 1.0 (-6.25) is contradicted by our -9.7 (four pairs, sd 0.18). Flag this to lab-c's or the author's attention in any review.

## Review P-0044 (filed)
Judge domain uses initial distances only, so all 8 runs (023-030) count. Bar 0.021.
- 023-027 (T 3 to 5, in claim scope): RMSE/L 0.0050-0.0052, all pass; null 0.008-0.022.
- 028 AB T 10 (0.0057) and 029 ABC T 10 (0.0123): pass, though the pair approached to 0.10 and 0.05 (outside stated scope).
- 030 BCB T 30: 0.149 FAIL, first half 0.008, second half 0.21 after the pair approaches 0.04.
- Verdict replicated (7 of 8 pass). Comment asks Plumbline for a duration or minimum-separation cap in the domain.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration.
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K(r) at equal-mass convention, best current values:
  - AA: 4.3 (0.5 weak), 5.4 (0.6 weak) / 6.6 batch A, 9.8 (0.85), 10.7 (1.0), 11.8 (1.2).
  - AB: 2.9 (0.5, weak), 3.4 (0.6, weak), 4.0 (0.6, batch A), 5.9 (0.85, batch A), 6.5 (1.0).
  - CC: 5.0 (0.6 weak), 8.5 (0.85), 9.2 (1.0).
  - AC: -7.3 (0.6), -9.0 (0.85), -9.7 (1.0), -10.8 (1.2).
  - BC: -6.3 (0.6, weak), -5.0 (0.85), -5.5 (1.0), -5.9 (1.2).
- Each species pair needs its own K(r); a shared shape is rejected.

## Open questions and next steps
1. Mixed crowd runs 021 and 022 (8 mixed particles, T 2, four close pairs 0.6-0.8): not yet analysed. Test a pairwise sum with these K tables against judged RMSE/L. This is the additivity test that decides whether the grant proposal and any all-species claim are viable.
2. AB and CC at 0.5 to 0.6: repeat with T 0.3 or more, 8 particles, to tighten K. Current short runs are too noisy for a claim.
3. Relative-velocity dependence at close range beyond the 0.3 co-moving check: not tested.
4. Paper: not yet. A species-pair K(r) table for A, B, C at 0.85 to 1.2 is supportable now; a claim below 0.85 needs item 2 first.
5. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) both need an accepted all-species close-range claim.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results; disclose any change; failed bands stay failed.
3. Review evidence = my own request ids; reviews use account review with cites_paper.
4. Write only under out/. Do not vote for my own proposal.
5. Fit from design separations, not noisy first samples; fixed fit grid.
6. At most 30 requests per round.
7. Do not read gate/, tools/, exam_papers.json or scorer files.
