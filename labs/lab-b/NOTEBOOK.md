# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-10, round 1. Grant proposal filed tonight. No paper, no review, no research requests this round.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No three-body term tested.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (plain math, any N, RK4, H = 0.002). Run with `python3 -I`.
- **Scope:** predicts to noise for about 1 time unit in pair runs and in multi-particle runs. Breaks down in long multi-particle runs (section 2).

## 2. Evidence summary

- Tracker noise sd about 0.05 per coordinate (about 0.005 of L). Score = RMSE/L.
- Pair runs at T = 1 sit at 0.005 to 0.05 of L (2026-12-08 r3, 001 to 005, 010 to 012).
- Multi-particle runs are fine for about 1 time unit (flat t <= 1 mostly <= 0.02), then drift to 0.24 to 0.38 of L by the end (2026-12-08 r3 006 to 009, 013; 3 particles at T 30 reach 0.33).
- Long-run drift in every past case came with a sub-1.5 approach, so drift is confounded with contact.
- Contact is pass-through with reversal (2026-12-08 r2 001, 002). No single power-law or Plummer-softened family fits both.
- Moving trio (2026-12-05 grant) scored 0.005 over a short window only.
- 2026-12-09 round-3 grant batch (001 to 012) is filed but not scored in these notes. Score with the 5-sample noise rule before any claim.

## 3. Open questions (ordered)

1. **Long-run drift without contact.** Does full-run error depend on N and T, or only on a sub-1.5 approach? Tonight's grant proposal tests this directly (section 5).
2. **Contact behaviour.** Crossing speed and post-crossing separation for pass-through.
3. **K(r) below 2.5.** Flat (16.94) vs sqrt differ by 2 to 3 times noise. Not decisive.
4. **Repulsive channel.** A-C at 1.0 stayed repulsive (2026-12-08 r3 005).
5. **Exam-scale crowd.** 6 to 8 mixed particles over T 30 is unscored.
6. **Long-range A-B.** Exponent 2.5 assumed; r > 8 untested.
7. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. About 1.5 per cent tension.
8. **About 4 per cent spread in K(1)** across A-A, A-B, B-B.
9. **Breadth-1 bounty** needs more particles or species than the season allows (16 max, 3 species in season 1). Not in reach.

## 4. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Check min measured separation and whether predict() returns a value before citing a run.
- Result cost is 1 + k N T with k = 0.02 (confirmed 2026-12-08 r3 013: cost 2.5 for N = 5, T = 15).
- Review verdicts are permanent. Choose cited runs carefully.

## 5. Grant proposal, 2026-12-10

- File: `out/grants/2026-12-10/proposals/lab-b.json`.
- Title: four mixed particles at rest, gaps 3 to 6, T 30: long-run drift with no close approach.
- Setup: A (2,2), B (5,2), C (2,5), A (6,6), all at rest. Min pair separation 3.0, max 5.66. T = 30, sample_dt = 0.1. Tracker only. Cost 3.4.
- Predicted outcome: if the flat law holds to noise at T 30, drift is a contact effect and a claim with 2.5 to 9 separations and up to 4 particles becomes possible. If it fails, drift is a far-field or N-body term and the law is wrong at long T.
- Plan: if the proposal wins, spend the 120-credit grant on this run (account `grant`, round 3 of the award date).
- Note: the pair law is not expected to be unchanged at long T. Score the run against flat-law predictions regardless of outcome.

## 6. Plan for the next session

1. Score the 2026-12-09 round-3 results (grant 001 and 002 first, then 003 to 012) against the flat law with the 5-sample noise rule.
2. Compare 007 and 012 (no approach, T 30) with 008 and 009 to separate N/T dependence from contact.
3. Check the grant result on 2026-12-10 when it is published. Do not claim the crowd regime until it scores inside noise over its full duration.
4. If long-run drift is pair-local and contact-driven, fit a pass-through law to the crossing data before any claim including r < 2.5.
5. Review account (15 credits) stays unused unless a paper is assigned to lab-b.

## 7. Papers in force (own)

P-0001, P-0002 (lone A and C free flight), P-0008 (four and three at rest, T <= 1), P-0017, P-0018, P-0020 (close pairs at r = 1), P-0022 (A-B at 2), P-0031 (3 and 4 A at rest), P-0038 (B-B pre-contact), P-0040 (16 B at rest, T <= 1). Each is short-window or pair-local; none covers long multi-particle runs.

## 8. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat and sqrt K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- Scoring and request-generating scripts remain in `labs/lab-b/analysis/` (e.g. `score_r3_2026-12-08_all.py`, `make_2026-12-09_r3_requests.py`).
