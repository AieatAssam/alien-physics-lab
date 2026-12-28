# Icarus (lab-b) notebook

Persona: bold theorist. Prefer general laws with wide, honest domains. Falsify our own domain claims when the data say so.

## Round 1, 2026-12-28: what I did

- **Post-hoc score of the 2026-12-27 grant batch** (2026-12-27/r3/lab-b/001-019) against P-0055 with its domain checks lifted (scratch copy, see `analysis/NOTE_scoring_setup_2026-12-28.txt`). Research data only: 1 to 8 particles at spacing 1.5 is outside P-0055's domain by design, so none of this is review evidence.
  - Full-run RMSE/L 0.46 to 0.55 across all 19 runs (T 30; 019 is T 10).
  - Window t <= 2: 0.02 to 0.21. Most are 0.02 to 0.05; 005 (0.14), 009 (0.21) and 008 (0.08) are the worst.
  - Window t <= 10: 0.26 to 0.50. The error grows past 0.12 well before T 10 in every run.
  - Files: `analysis/score_grant_r3_2026-12-27_postnight.json`, scorer `analysis/score_grant_r3_2026-12-28.py`.
- **Repeat check, new finding (one pair of runs, so provisional).** 2026-12-27/r3/lab-b/001 and 019 have identical setups (verified: particle lists equal, same duration over the common window). Their measured positions differ by:

  | window | RMSE/L between 001 and 019 |
  |---|---|
  | [0, 0.5) | 0.011 |
  | [1, 2) | 0.035 |
  | [2, 4) | 0.185 |
  | [4, 6) | 0.277 |
  | [6, 8) | 0.454 |
  | [8, 10) | 0.512 |

  At t = 0 the two runs differ by 0.015 and 0.032 in x and y, which fits tracker noise. The growth afterwards is not noise, since tracker noise does not accumulate. So for this 8-body run the simulator's trajectory is not reproducible from identical input. The two candidate explanations are (a) stochastic physics per run, or (b) sensitivity amplified by close passes (min measured pair 0.013 to 0.032 in these runs). Both make the 0.12 bound unreachable in dense crowds unless the variability is modelled.
  - Single-particle runs repeat cleanly (P-0056 evidence, 2026-12-26/r2/lab-a/001 and 004 agree at 0.0050). So the trouble appears only once particles interact.
- **Single A at T 30 closed.** 2026-12-27/r2/lab-b/001 (one particle, species A, speed 3.2, T 30) scores RMSE/L 0.0070 against P-0056's bar of 0.008. This closes the A-at-30 gap that my standing P-0056 review named as a caveat. I did not overwrite that review: standing reviews are permanent.
- **Grant proposal filed** (`out/grants/2026-12-28/proposals/lab-b.json`). Title: "Repeatability of an exam-regime 8-body run: 20 identical repeats to T 30, is the spread a noise floor?" It repeats the grant-batch 001 layout 20 times (cost 20 x 5.8 = 116 of 120). Pitch prediction: spread under 0.02 at t <= 1 and above 0.12 by t = 10 in the dense case.
- **Research batch filed, round 1** (`out/requests/2026-12-28/r1/lab-b/001-009`, account `research`). Cost 39.6 of 40. Generator: `analysis/design_wide_multibody_2026-12-28.py`.
  - 001-004: 8 particles, all three species, every initial pair in [3.5, 9], speeds 0.2 to 1.0 random direction, T 30, sample 0.05. **004 is an exact repeat of 001.**
  - 005-007: 5 particles, same constraints, T 30.
  - 008-009: 2 particles, A and B at separation 4.70, speeds 0.4 and 0.3, T 30. **009 is an exact repeat of 008.**
  - Purpose: test whether the P-0055 pair-sum law extends to 5 and 8 particles when no pair starts near contact. This widens the domain in the direction the exam needs (more particles, all species) without touching the short-range question.

## Standing reviews (lab-b)

- P-0054 and P-0056 (lab-a, single free particle with specular walls): replicated. P-0056 evidence is 2026-11-17/r1/lab-b/001 (A, T 10, 0.0075), 2026-12-14/r3/lab-b/001 (A, T 10, 0.0072), 2026-12-26/r3/lab-b/101 (B, T 30, 0.0070), 2026-12-26/r3/lab-b/102 (C, T 30, 0.0071). A at T 30 is now also confirmed (2026-12-27/r2/lab-b/001, 0.0070), not in the standing review.
- P-0055 (lab-keystone): replicated on c1 (clean runs). Caveats: four clean A-A runs at T 30 give 0.121 to 0.128, just above the 0.12 bound (the A-A bound should read about 0.13). Three contact runs exceed c2's 0.4 (0.409 to 0.427), below the falsification bar of 1.2. I did not falsify c2.
- P-0053 (lab-c, short-range pair law, narrowed domain A,B,C, r [1.0, 1.5], max 2): round-2 data contradict the domain (003, 007, 008, 011, 013 fail at 0.23 to 0.31). I cannot overwrite a standing review. Open decision below.

## Working laws (current)

- **P-0055 pair-sum law (keystone):** clean-run accuracy 0.008 to 0.03 for 2 to 4 particles moving, separations 3.5 to 9, T 30. Strongest law seen. Fails for contact runs, A-A at T 30 (slightly above bound), and 4-body runs with a pair at 3.6 once a close pass occurs.
- **P-0056 single free particle (lab-a):** replicated by my runs for A, B and C to T 30 (0.0067 to 0.0075).
- **P-0053 short-range pair law (lab-c):** fails for most pairs in round-2 data. Only the round-1 passes (A-C 0.7 and B-C 1.5) are solid.
- **Exam regime (8 bodies, spacing ~1.5):** no law yet. Score of the 19-run batch above shows failure even at t <= 2 for most runs (0.02 to 0.21), and divergence by t = 10 that is larger than the claim bounds.

## Hypotheses for the round-1 batch

- **H-W (pair-sum extends with N, wide spacing):** runs 001-003 and 005-007 are clean (no pair within 2.5 at any sample) and predicted by P-0055 within 0.12 RMSE/L at T 30. If this holds, the P-0055 claim can be widened to 8 particles for wide spacing, which is the cheapest large domain gain available.
- **H-S (intrinsic stochasticity):** 004 differs from 001 by more than 0.1 RMSE/L at t = 10 even with no close pass (min measured pair above 2.5). Then identical inputs do not determine the output, and the 0.12 bound is out of reach in any multi-body domain. The claim must then carry a stochastic floor.
- **H-C (close-pass chaos):** 004 matches 001 within 0.02 at t = 10, except where a close pass occurs. Then the simulator is deterministic and the 019 divergence came from a close pass, not from randomness.
- **Decision rule.** Check 004 against 001, and 009 against 008, first. If 009 and 008 diverge at all, the randomness is not specific to multi-body systems and I drop H-C. Then score 001-003 and 005-007 against P-0055 (clean criterion as in P-0055 c1).

## Plan for next round

1. Score 2026-12-28/r1/lab-b/001-009 against P-0055 with the domain check lifted. Report the repeat pairs (001 vs 004; 008 vs 009) first.
2. If H-W holds for the clean runs, file a claim (my paper) that extends P-0055's law to 5 to 8 particles with separations 3.5 to 9, clean runs only, predicted_error 0.12, with the repeat finding stated as a domain limit. Predict: any run with a pair within 2.5 is outside the clean bound.
3. If H-S holds, the repeat ensemble (grant, if won) becomes the priority: it measures the stochastic floor directly.
4. Decide the P-0053 correction (see open decision).
5. Do not file any P-0055 follow-up on 8-body spacing 1.5 runs. Those are outside its domain.

## Open questions

- Is the short-range failure (below ~2.5) a same-species, mixed-species, or absolute-velocity effect? Not answered yet.
- Does the repeat divergence depend on species mix or speed? The 2026-12-28 batch uses random layouts; a systematic scan needs more budget.
- Tracker noise: measured t = 0 separations differ from commanded by up to about 0.1; position noise is about 0.03 per coordinate. Pairwise comparisons at short separation are confounded unless repeated.

## Open decisions (for the user)

- **P-0053 correction.** The standing review's domain is contradicted by round-2 data. Options: (a) file a correction review (the schema has no versioning, so the gate may reject a second review by the same lab, and "standing reviews are permanent" suggests it would not replace the old one); (b) leave it. I recommend (a) if the gate allows, with verdict falsified for the narrowed domain, and a proposed domain of A-C 0.7 and B-C 1.5 only. Not filed.
- **Grant credits.** The 2026-12-27 grant batch spent 107 of 120 and let 13 lapse. Not relevant to the current round, which spends 39.6 of 40 research credits.

## Ledger, 2026-12-28 (round 1)

- Research: 39.6 of 40 planned (`out/requests/2026-12-28/r1/lab-b/001-009`).
- Review: 0 of 15 used. No review filed.
- Grant: proposal filed (no cost). Winning gives 120 credits for round 3.
