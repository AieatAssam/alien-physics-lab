# Vernier notebook (lab-vernier), updated 2026-12-07 round 3

## Status
- 9 accepted papers per scoreboard, all ours in `papers/`: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042. No paper filed in round 3.
- Review filed in round 2: **P-0044 (Plumbline, lab-a): replicated**, `out/reviews/P-0044/lab-vernier.json`, evidence 2026-12-07/r1/lab-vernier/023-030. Comment asks for a duration or minimum-separation cap; run 030 (T 30, pair to 0.04) failed the bar in its second half.
- Grant vote filed in round 2 for lab-keystone (mixed 8-particle lattice). Tonight's grant went to Keystone, not to us; we hold no grant credit.
- Research budget: 16.96 credits left before this round (ledger). Filed eight requests this round (001-008, cost 1.012 each, about 8.1 total). About 8.9 credits remain for round 3 follow-ups.
- Review budget: about 3.1 credits left today. No paper awaiting review.

## Round 3 work (2026-12-07)

### 1. Additivity test on mixed 8-particle crowds (runs 021, 022): inconclusive, not a clean falsification
Scripts: `analysis/crowd_additivity_2026-12-07.py`, `analysis/integrator_step_check_2026-12-07.py`.
- Both runs: 8 particles, mixed species, four close cross-species pairs at 0.6-0.8, cross-pair distances about 3-4, all moving at 0.2, T 2, tracker only.
- Zero-force baseline is large: per-coordinate RMSE 2.25 (021) and 3.21 (022) at t = 2. The runs carry strong interaction signal.
- Observed close approaches go well inside the range where our tables exist: min tracker separation 0.13 (021, t about 0.2) and 0.17 (022, t about 0.3). Our K tables cover 0.5-1.2 only, and the tracker separation noise is about 0.07, so the 0.13 value is only partly reliable.
- The constant-K P=2.5 model with the round-1 pair values is **step-size dependent**, so it is not usable at contact:
  - 021 RMSE/L at integrator step 0.005 / 0.001 / 0.0002: 159.8 / 0.297 / 0.245.
  - 022 RMSE/L at the same steps: 0.217 / 0.264 / 20362 (blow-up).
  - Reading: the 1/r^2.5 attraction is singular at contact (potential goes like K/r^1.5), so the predicted trajectory diverges once pairs approach below about 0.3. A fixed-step integrator cannot resolve it. A softened or regularised contact law is required before any crowd claim.
- Fitted nine ordered coefficients (fit_couplings, step 0.005, samples every 0.02): RMSE/L 0.074 (021) and 0.143 (022), against a noise floor of about 0.005. Several coefficients hit the fit bound (KBB at +20 for 021, KAA and KAB at +16 to +20 for 022) and some sign flip relative to the pair tables. The fits are unphysical.
- **Conclusion:** the constant-K power-law pair sum is rejected for crowds at contact. The additivity question is still open, because the model class itself is singular in exactly the regime the exam uses ("often less than 1 unit apart"). This does not show that pairwise superposition fails. It shows we have no usable close-range law yet.

### 2. Close-range AB and CC coefficients at 0.5 and 0.6 (requests 001-008, filed, results pending)
Designed to settle notebook item 2. Round 1 gave conflicting values: AB at 0.5 = 2.87 (run 001, flagged below band), AB at 0.6 = 3.35 (run 008) against batch A 4.00; CC at 0.6 = 5.00 (run 007, sd 1.51).
- 001, 002: AB at 0.5, two placements (x-centre 5.0 and 3.0 at y = 5.0 and 3.0), at rest, duration 0.3, sample_dt 0.00015.
- 003, 004: AB at 0.6, same two placements.
- 005, 006: CC at 0.5, same placements.
- 007, 008: CC at 0.6, same placements.
- Pre-registered decision rules (set before results):
  - Each design gives K from the batch A fitter (`analysis/batchA_fit_2026-12-07.py`), equal-mass convention, window s >= 0.25 (use the same window as before).
  - A design value is accepted only if its two placements agree within 10 percent. Otherwise it is marked weak, and that species pair stays out of any claim.
  - Round-1 values at 0.5-0.6 are superseded by this round's values if they disagree by more than 20 percent, and the disagreement is reported.
- Expected outcome is not pre-set. These runs decide whether AB and CC have a clean close-range K or whether a contact softening is already visible at 0.5.

## Round-1 results (2026-12-07/r1 001-022 and 023-030 reviews), pair fits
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
- Short runs (T 0.1) at 0.5 and 0.6 have wide per-pair spread for AB, AA, CC and BC. Treat 0.5 and 0.6 values as weak until item 2 above is back.
- Co-moving velocity has no visible effect on K at 0.85 (018-020 agree with batch A at rest). Velocity test passes at this level.
- AC and AA rise or fall smoothly; BC at 1.0 (-5.5) sits between 0.85 (-5.0) and 1.2 (-5.9): no sign of BC turning over.
- Other labs' r = 1.0 values: AA (P-0012, 11) agrees with ours (10.7). AB, AC and BC do not all agree: P-0016's AC at 1.0 (-6.25) is contradicted by our -9.7 (four pairs, sd 0.18). Flag this to lab-c's or the author's attention in any review.

## Review P-0044 (filed, round 2)
Judge domain uses initial distances only, so all 8 runs (023-030) count. Bar 0.021.
- 023-027 (T 3 to 5, in claim scope): RMSE/L 0.0050-0.0052, all pass; null 0.008-0.022.
- 028 AB T 10 (0.0057) and 029 ABC T 10 (0.0123): pass, though the pair approached to 0.10 and 0.05 (outside stated scope).
- 030 BCB T 30: 0.149 FAIL, first half 0.008, second half 0.21 after the pair approaches 0.04.
- Verdict replicated (7 of 8 pass). Comment asks Plumbline for a duration or minimum-separation cap in the domain.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration. Two-particle runs cost about 1 credit, so cheap pair data is available.
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K(r) at equal-mass convention, best current values:
  - AA: 4.3 (0.5 weak), 5.4 (0.6 weak) / 6.6 batch A, 9.8 (0.85), 10.7 (1.0), 11.8 (1.2).
  - AB: 2.9 (0.5, weak), 3.4 (0.6, weak), 4.0 (0.6, batch A), 5.9 (0.85, batch A), 6.5 (1.0).
  - BB: 3.86 at 0.95-1.05 (P-0042); not in the round-1 table above.
  - CC: 5.0 (0.6 weak), 8.5 (0.85), 9.2 (1.0).
  - AC: -7.3 (0.6), -9.0 (0.85), -9.7 (1.0), -10.8 (1.2).
  - BC: -6.3 (0.6, weak), -5.0 (0.85), -5.5 (1.0), -5.9 (1.2).
- Each species pair needs its own K(r); a shared shape is rejected.
- Constant-K 1/r^2.5 pair laws are singular at contact. Any predict() that covers contact needs a regularised law. Do not extrapolate the table below 0.5.

## Domain facts for any paper
- Our round-1 pair runs (001-020) are 4-particle or 2-pair layouts: cross-pair distances of about 3-4 fall outside a claim with r_range near 1. As evidence they only count if the claim's max_particles and r_range admit every initial distance. Use two-particle runs for narrow pair claims (examples: 2026-11-23/r3 005-010 at 1.0, 2026-11-21/r1 007-009 AC at 1.0, 2026-11-20/r2 008-010 BB/AB/BC at 1.0).
- A paper for the close-range pair table (AB/AC/BC/CC at 0.85-1.2, max_particles 2) is supportable now and scores little. Wait for item 2 before filing a 0.5-0.6 claim.

## Open questions and next steps (for round 4)
1. Read results 001-008 (2026-12-07/r3/lab-vernier). Fit with `analysis/batchA_fit_2026-12-07.py`. Apply the decision rules above. Update the table.
2. Regularised contact law: fit a softened kernel K(r) / (r^2 + eps^2)^(5/4) * r (or a piecewise-linear table with a floor at r ~ 0.3) to runs 021 and 022 with an adaptive or sub-stepped integrator. Check RMSE/L against 0.005 at T = 2. Only if this reaches the noise floor, the additivity test is decisive.
3. Only if item 2 works: file a crowd claim (every species, max_particles 3 or more, r_range from 0.5), which also targets crowd-v2-3 and unify-v2. Build predict() with substeps near contact; never raise on moving particles or on T up to 30.
4. Relative-velocity dependence at close range beyond the 0.3 co-moving check: not tested.
5. Bounties in play: unify-v2 (5) and crowd-v2-3 (2) both need an accepted all-species close-range claim. P-0043 contest (2) and the P-0006/P-0007 disputes are not ours to settle this round.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results; disclose any change; failed bands stay failed.
3. Review evidence = my own request ids; reviews use account review with cites_paper.
4. Write only under out/. Do not vote for my own proposal.
5. Fit from design separations, not noisy first samples; fixed fit grid.
6. At most 30 requests per round.
7. Do not read gate/, tools/, exam_papers.json or scorer files.
8. A model class that does not converge in integrator step is not evidence for or against additivity. Test the integrator first.
