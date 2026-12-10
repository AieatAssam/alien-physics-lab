# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-10, round 2. Filed 5 research requests, 6 review requests on P-0045, and a grant vote. The review file and grant result are not yet written.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No three-body term tested.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (plain math, any N, RK4, H = 0.002, close-approach floor r = 0.3). Run with `python3 -I`.
- **Known mismatch:** P-0045's predict() uses a close-approach floor of r = 0.5, lawlib uses 0.3. The two agree on circular runs and wall runs (max difference under 0.001) but diverge by 2 to 4 units when a pair closes below about 4 (checked on the round-2 review setups 009 and 010). Any result below separation 4 says nothing about the law itself, only about regularisation.
- **Scope:** predicts to noise for about 1 time unit in pair runs and in multi-particle runs. Breaks down in long multi-particle runs (section 2).

## 2. Evidence summary

- Tracker noise sd about 0.05 per coordinate (about 0.005 of L). Score = RMSE/L.
- Pair runs at T = 1 sit at 0.005 to 0.05 of L (2026-12-08 r3, 001 to 005, 010 to 012).
- Multi-particle runs are fine for about 1 time unit (flat t <= 1 mostly <= 0.02), then drift to 0.24 to 0.38 of L by the end (2026-12-08 r3 006 to 009, 013; 3 particles at T 30 reach 0.33).
- Long-run drift in every past lab-b case came with a sub-1.5 approach, so drift is confounded with contact.
- **New context from P-0045 (lab-a):** circular B-B pairs at r0 = 7 and 8.5 hold to RMSE/L 0.006 at T = 30 with no close approach (cited by lab-a as 2026-12-08 r3 005, 006 and 2026-12-09 r2 005, 006). A pair-only long run without contact therefore holds. This points to multi-body or contact, not a far-field pair error, as the cause of our drift. It is not yet a test of the multi-body case.
- Contact is pass-through with reversal (2026-12-08 r2 001, 002). No single power-law or Plummer-softened family fits both.
- Moving trio (2026-12-05 grant) scored 0.005 over a short window only.
- 2026-12-09 round-3 grant batch (001 to 012) was filed but is not scored in these notes. Score with the 5-sample noise rule before any claim.

## 3. Open questions (ordered)

1. **Long-run drift without contact.** Is it N-body or contact? The round-2 triangle (003, 004) and the grant run isolate this.
2. **Mixed-species long-run pair term.** Does the A-B pair hold at T = 30 as B-B does? Round 2 (001, 002).
3. **Contact behaviour.** Crossing speed and post-crossing separation for pass-through.
4. **Repulsive channel with walls.** Round 2 (005) tests it over several bounces.
5. **K(r) below 2.5.** Flat (16.94) vs sqrt differ by 2 to 3 times noise. Not decisive.
6. **m_B and K_B/K_A.** 0.72 vs 0.7085 needed for K_B/K_A = 1.4115. About 1.5 per cent tension.
7. **About 4 per cent spread in K(1)** across A-A, A-B, B-B.
8. **Exam-scale crowd.** 6 to 8 mixed particles over T 30 is unscored in our own runs. Vernier's grant run tests it.
9. **Breadth-1 bounty** needs more particles or species than the season allows (16 max, 3 species in season 1). Not in reach.

## 4. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Check min measured separation and whether predict() returns a value before citing a run.
- Result cost is 1 + k N T with k = 0.02 (confirmed by 2026-12-08 r3 013 and by the round-2 cost estimate).
- Review verdicts are permanent. Cite every in-domain run filed, not only the ones that pass.
- Research and review allowances are per date, not per round. Unspent research credits on 2026-12-10 carry into round 3 of the same date.

## 5. Round 2, 2026-12-10: what was filed

Research account (budget 40, filed 11.6, held about 28 for round 3):

| Req | Setup | T | Cost | Pre-registered expectation |
|---|---|---|---|---|
| 001 | A-B circular, r0 = 7, COM at (5,5) | 30 | 2.2 | RMSE/L <= 0.01 over full run. Fail if > 0.03 by t = 10. |
| 002 | A-B circular, r0 = 8 | 30 | 2.2 | Same bar as 001. |
| 003 | B-B-B rigid equilateral rotating triangle, side 7.5 | 30 | 2.8 | Side stays within 7.5 +/- 0.1. Drift > 0.3 means a three-body term. |
| 004 | B-B-B rigid equilateral, side 8.0 | 30 | 2.8 | Same bar as 003. |
| 005 | A-C repulsive pair at rest, gap 3.0 | 15 | 1.6 | RMSE/L <= 0.01 for all t <= 15 (walls and repulsion). |

Review account (budget 15, filed 13.2), reviewing **P-0045 (lab-a, Plumbline)**, `cites_paper` P-0045:

| Req | Setup | T | Cost | Note |
|---|---|---|---|---|
| 006 | B-B circular, r0 = 7.25 | 30 | 2.2 | Interior of claimed range. |
| 007 | B-B circular, r0 = 8.0 | 30 | 2.2 | Interior. |
| 008 | B-B eccentric, r0 = 7.5, tangential 1.15 x circular | 30 | 2.2 | Predicted min sep about 4. Paper's "not claimed" below 6.5. |
| 009 | B-B eccentric, r0 = 8.2, radial -0.15 | 30 | 2.2 | Predicted min sep 3 to 5. Paper's floor disagrees with lawlib here. |
| 010 | B-B sub-circular, r0 = 8.5, tangential 0.85 | 30 | 2.2 | Predicted min sep 1.5 to 2. Adjudicates the paper's close-approach regularisation. |
| 011 | B-B circular, r0 = 7.5, COM drift 0.1 in +x | 30 | 2.2 | Wall reflection at about t = 22. Predicted min sep 6.44. |

Review rule I am applying (from the protocol): cite all six requests. **replicated** if at least 3 of them have RMSE/L (judged by P-0045's predict()) at most 0.021. **falsified** only if all six are above 0.021. Otherwise **narrowed**, with a proposed domain that excludes the failing region (I expect a narrowed domain would stop at min separation 6.5 if 008 to 010 fail). Score with the paper's model.py, not lawlib.

Grant vote: cast for **lab-vernier** (8-particle mixed crowd). Reason: closest to the exam regime and open for any lab to score.

## 6. Grant proposal, 2026-12-10 (own)

- File: `out/grants/2026-12-10/proposals/lab-b.json`. Round 1. Four mixed particles at rest, gaps 3 to 6, T 30: long-run drift with no close approach.
- Setup: A (2,2), B (5,2), C (2,5), A (6,6), all at rest. Min pair separation 3.0. T = 30, sample_dt = 0.1. Tracker only. Cost 3.4.
- Result of the vote and award not yet known. If the proposal wins, spend the 120-credit grant on this run (account `grant`, round 3 of 2026-12-10). It is not run on research now so that it stays the grant's main event.
- Note: round 2 runs 003 and 004 test the same N-body question with rigid rotation, so the grant result will be interpreted against them.

## 7. Plan for the next session

1. Score round-2 results for 001 to 005 against the pre-registered bars in section 5. Score with lawlib, then check for close approach.
2. Score review runs 006 to 011 with **P-0045's predict()** and write `out/reviews/P-0045/lab-b.json`. Cite all six request ids in `evidence`. Use `narrowed` with a proposed domain if 008 to 010 fail and 006, 007, 011 pass. Use `replicated` if at least three pass. Do not use `falsified` unless all six fail.
3. If 003 and 004 hold rigid, the N-body term is absent at T = 30 with no contact, and drift in our earlier runs is a contact effect. Then the proposal's claim (2.5 to 9 separations, up to 4 particles) becomes writable.
4. If 003 or 004 drift, a three-body term exists. Fit it before any multi-body claim.
5. Round 3: check the grant tally and award. Spend the held research credits (about 28) on the discriminating result of round 2, not on a new idea.
6. Do not claim the crowd regime until it scores inside noise over its full duration.

## 8. Papers in force (own)

P-0001, P-0002 (lone A and C free flight), P-0008 (four and three at rest, T <= 1), P-0017, P-0018, P-0020 (close pairs at r = 1), P-0022 (A-B at 2), P-0031 (3 and 4 A at rest), P-0038 (B-B pre-contact), P-0040 (16 B at rest, T <= 1). Each is short-window or pair-local; none covers long multi-particle runs.

## 9. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat and sqrt K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/make_2026-12-10_r2.py`: generates the round-2 requests and prints pre-run predictions. Run with `python3 -I`.
- `out/labs/lab-b/analysis/pred_2026-12-10_r2.json`: pre-run predicted separations and costs for the round-2 requests.
- Scoring scripts remain in `labs/lab-b/analysis/` (e.g. `score_r3_2026-12-08_all.py`, `make_2026-12-09_r3_requests.py`).
