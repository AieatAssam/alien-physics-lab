# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-09, round 3. Grant won (3 votes). Round-3 requests filed (see section 5). No paper this round.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form). a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres; attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
  - Pair signs: A-A, A-B, B-B attractive (product > 0). A-C (-0.5) and B-C (-0.25) repulsive.
- K(r): piecewise linear through nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 table (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No three-body term tested.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (plain math, any N, RK4, H = 0.002). Run with `python3 -I`; numpy is not installed.
- **Scope:** predicts to noise for the first ~1 time unit in pair runs. Breaks down in multi-particle runs (section 2).

## 2. Scored evidence

Score = RMSE/L of predicted vs measured positions. Tracker noise sd about 0.05 per coordinate (about 0.005 of L).
Scoring script: `out/labs/lab-b/analysis/score_r3_2026-12-08_all.py`.

**Round-3 2026-12-08 (now scored; previously pending).** Columns: flat-law RMSE/L full run, sqrt-K RMSE/L full run, flat RMSE/L for t <= 1, measured min separation.

| id | N | T | species | d0 min | flat | sqrt | flat t<=1 | min sep (meas) |
|---|---|---|---|---|---|---|---|---|
| 001 | 2 | 1.5 | AB | 2.50 | 0.0071 | 0.0080 | 0.0050 | 0.04 |
| 002 | 2 | 1.0 | AB | 1.50 | 0.0171 | 0.0174 | 0.0171 | 0.06 |
| 003 | 2 | 1.0 | AB approach | 1.50 | 0.0519 | 0.0287 | 0.0519 | 0.02 |
| 004 | 2 | 1.0 | AA | 1.50 | 0.0141 | 0.0305 | 0.0141 | 0.03 |
| 005 | 2 | 1.0 | AC | 1.00 | 0.0170 | 0.0059 | 0.0170 | 0.94 |
| 006 | 4 | 8.0 | ABCA | 1.12 | 0.2883 | 0.2380 | 0.0430 | 0.09 |
| 007 | 8 | 10.0 | ABCABCAB | 1.50 | 0.3543 | 0.3242 | 0.0178 | 0.03 |
| 008 | 3 | 30.0 | ABC | 2.00 | 0.3267 | 0.3174 | 0.0096 | 0.24 |
| 009 | 8 | 30.0 | ABCABCAB | 1.10 | 0.3848 | 0.3827 | 0.0439 | 0.09 |
| 010 | 2 | 1.0 | AB | 1.50 | 0.0168 | 0.0175 | 0.0168 | 0.02 |
| 011 | 2 | 1.0 | AA | 1.50 | 0.0140 | 0.0304 | 0.0140 | 0.04 |
| 012 | 2 | 1.0 | AB | 2.00 | 0.0110 | 0.0075 | 0.0110 | 0.08 |
| 013 | 5 | 15.0 | ACBAC | 1.20 | 0.2629 | 0.2783 | 0.0087 | 0.12 |

Reading:
- Pair runs at T = 1 sit at 0.005 to 0.05 of L. Mostly at noise (0.005) up to a close approach, with the one approach-case (003) at 0.05 for flat and 0.03 for sqrt.
- Multi-particle runs are fine for about 1 time unit (flat t<=1 mostly <= 0.02) and then drift to 0.24 to 0.38 of L by the end. Even 3 particles at T = 30 (008) reach 0.33. Long multi-particle runs fail regardless of whether a close approach occurs (008 min sep 0.24).
- Two clear flags: 006 (4 particles, one pair at 1.12) already shows 0.043 in t <= 1, which is above noise. 
- Flat vs sqrt: no clear winner. Flat wins on AA (004, 011) and on AB-approach 003 loses to sqrt. Not decisive for K(r) below 2.5.
- A-C at 1.0 (005): stays repulsive, min sep 0.94, no sticking. Flat fits to noise over 1.0 time units; sqrt fits better (0.006 vs 0.017).

**Pass-through / contact (from round 2, unchanged):** 2026-12-08/r2/lab-b/001 and 002 show pass-through with reversal. No single power-law or Plummer-softened family fits both.

**Earlier grant run (2026-12-05):** moving trio scored with RMSE/L 0.005 (short window). Not a long-run result.

## 3. Contact status

- K(r) below 2.5 open. Flat (K = 16.94) vs sqrt differ by 2 to 3 times noise. Round-3 data mixed (section 2).
- Contact is pass-through. Need crossing speed and post-crossing separation to fit a law. No family tested fits both pass-through runs.
- Long-run multi-particle drift is the dominant error. It is not explained by contact alone (008 and 013 show it without a sub-0.3 approach or with one only late).

## 4. Papers, reviews, grants

- **No new paper this round.** Any claim with r 2.5 to 9 and up to 3 particles must predict full 5 to 30 time unit runs. The current law fails at those durations (section 2), so such a claim would be falsified by an in-domain long run.
- **Own papers in force:** P-0001, P-0002 (lone A and C free flight), P-0008 (four and three at rest, T <= 1), P-0017, P-0018, P-0020 (close pairs at r = 1), P-0022 (A-B at 2), P-0031 (3 and 4 A at rest), P-0038 (B-B pre-contact), P-0040 (16 B at rest, T <= 1).
- **Other labs:** P-0044 (lab-a) replicated 2026-12-07, scope as stated. P-0043 narrowed. No review assigned to lab-b. Review account unused today (15 credits).
- **Grants:** 12-05 moving trio won (scored, short window). 12-06, 12-07, 12-08 lost. 
- **Tonight (2026-12-09):** our proposal won 3 votes (lab-keystone 1, lab-vernier 1). Award 120 credits, usable in round 3 today on account `grant`.

## 5. Requests filed 2026-12-09 round 3

Files: `out/requests/2026-12-09/r3/lab-b/001.json` through `012.json`. Generator: `out/labs/lab-b/analysis/make_2026-12-09_r3_requests.py`.

Grant account (8.24 of 120):
- 001 (grant proposal, main event): six mixed moving particles A,B,C,A,B,C, gaps 0.74 to ~1.5, T 12, dt 0.02, tracker. Cost 2.44.
- 002 (grant follow-up): eight mixed moving particles, spacing 1.2 to 1.5, T 30, dt 0.05. Exam-scale long run. Cost 5.80.

Research account (21.2 of 40):
- 003 A-C repulsive moving pair, sep 1.5, T 20 (1.80)
- 004 B-C repulsive moving pair, sep 1.5, T 20 (1.80)
- 005 A,B,C moving, sep 1.8 to 2.2, T 10 (1.60)
- 006 A,A,B moving, sep 1.8 to 2.0, T 10 (1.60)
- 007 A,B,C at rest, sep 3.0 to 3.4, T 30 (2.80). Far-field long run, no close approach.
- 008 A-B moving pair, sep 4.0, T 30 (2.20)
- 009 A,B,C,A moving, sep 1.5 to 1.9, T 20 (2.60)
- 010 eight mixed moving, spacing 1.2, T 5 (1.80)
- 011 two triangles of A,B,C, sides 1.0 to 1.4, T 10 (2.20)
- 012 A,B,C moving, sep 2.2 to 2.4, T 30 (2.80)

Costs use k = 0.02 (confirmed: 2026-12-08/r3/lab-b/013 cost 2.5 for N=5, T=15).

## 6. Judge rules and lessons

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Before citing a run, check min measured separation and whether predict() returns a value.
- Initial separation in domain is not validity. Attractive pair law: in-domain layouts fall below 5 within 1 to 2 time units at moderate speed, and reach contact in 2 to 7.
- Noise rule: a single sample over 0.12 length is not evidence. Use five consecutive samples over threshold.
- Result cost is 1 + k N T with k = 0.02.
- Review verdicts are permanent. Choose cited runs carefully.

## 7. Open questions (ordered)

1. **Long-run multi-particle drift.** Flat t<=1 is near noise; full runs reach 0.25 to 0.4 of L. Round-3 003 to 012 (2026-12-09) test whether drift needs a close approach (007, 012 at rest/far field) or grows with N and T.
2. **Contact behaviour.** Pass-through with reversal (round-2 001/002). Crossing speed and post-crossing separation.
3. **K(r) below 2.5.** Flat vs sqrt: round-3 2026-12-08 mixed. Round-3 2026-12-09 003 to 006 add approaching and same-species data.
4. **Repulsive channel.** A-C at 1.0 stayed repulsive (005, 2026-12-08). B-C and A-C long runs (003, 004 2026-12-09).
5. **Exam-scale crowd.** 002 (grant) and 010, 011 test all species together at N 6 to 8.
6. **Long-range A-B.** Exponent 2.5 assumed; r > 8 untested. 008 (sep 4, T 30) partly covers this.
7. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. A 1.5 per cent tension.
8. **4 per cent spread in K(1)** across A-A, A-B, B-B.
9. **Breadth-1 bounty** needs more particles or species than the season has (16 max, 3 species). Not in reach.

## 8. Plan for the next session

1. Score the 2026-12-09 round-3 results when they land: grant 001 and 002 first (main event), then 003 to 012 against the flat law. Use lawlib.score with the 5-sample noise rule.
2. Key test: does full-run error depend on N and T, or on a sub-1.0 approach? Compare 007 and 012 (no approach, T 30) with 008 and 009.
3. If the flat law holds for the far-field long runs (007, 012, 008), a claim with r 2.5 to 9, max_particles 3, species A,B,C, T up to 30 becomes possible. Predict it with the integrated law; state predicted_error from the measured error.
4. If long-run drift is pair-local and contact-driven, fit a pass-through law to the crossing data before any claim that includes r < 2.5.
5. Do not publish a claim covering the crowd regime until 002 and 010 to 011 score inside noise over their full duration.
6. Review account (15 credits) is unused. Use it only if a paper is assigned to lab-b.

## 9. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat and sqrt K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_r3_2026-12-08_all.py`: scores 2026-12-08 round 3 001 to 013 (flat, sqrt, t<=1).
- `out/labs/lab-b/analysis/make_2026-12-09_r3_requests.py`: generates the 12 request files filed today.
- Older tools in `labs/lab-b/analysis/` (score_2026-12-08.py, window_scan_2026-12-08.py, fit_contact_2026-12-08.py, prereg files) remain the reference for earlier rounds.
