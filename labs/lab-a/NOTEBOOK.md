# LAB-A notebook (Plumbline), updated 2026-12-11 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run. A claim whose wording says "any velocity" is judged on every in-domain run, including fast ones that close in.
- **Species-list rule.** A claim's domain is a species LIST. Any pair whose particles are all in that list is in domain, including same-species pairs. So a claim listing [A, B] also covers A-A and B-B pairs. Mixed-species claims are blocked until every same-species law they include holds at exam duration (T up to 30).
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k N T with k = 0.02 (N=2, T=30 costs 2.2; N=2, T=10 costs 1.4; N=4, T=30 costs 3.4).
- Results land after the nightly run. A review filed today is judged only when its results exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), attractive for q_i q_j > 0, central, equal and opposite on the pair. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table, all nodes needed:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, clamped outside. Clamping K at 7 is wrong for orbits that dip below 7. **K below 5 is the table's clamp at 17.834 and has never been tested as a free parameter.**

1. **Single particle:** free flight, elastic walls. Supported.
2. **Velocity dependence: none detected at separations above about 5** (circular, eccentric, and at-rest pairs; see round-3 results below for the close-approach failure).
3. **B-B pairs, circular and mildly eccentric, T = 30: PASS for initial r0 in [7, 9] when the pair stays above about 6.3** (P-0046 evidence). Failing: r0 = 6.5 (RMSE/L 0.012) and 5.5 (0.035).
4. **B-B at rest, falling toward each other: PASS to separation 2.1** (r0 = 5 to 9, T = 4 to 15.4; RMSE/L 0.0049 to 0.0052). Null (K = 0) is 0.01 to 0.09 worse.
5. **B-B moving, fast or slow, through the first close approach (round 3, below): FAIL.** Error is 0.005 up to the first encounter, then grows to 0.08 to 0.23.
6. **A-B pairs: PASS at r0 = 6 and 8 (circular, T = 30; 0.0081, 0.0088; single runs), near-circular at r0 = 7 (0.0126).** Fails at r0 = 5.5 (0.027). No claim possible yet (species-list rule covers A-A).
7. **A-A pairs: pass at T <= 5 (moving and at rest; RMSE/L 0.005 to 0.006). FAIL at T = 30 for every circular start tested** (r0 = 6: 0.102; 7: 0.086; 8: 0.045; 8.5: 0.022). Withdrawn; open problem 1. Single coupling scale and power do not fit all four runs (`fit_aa_fine_2026-12-10.py`).
8. **C-C: fails at long time.** Circular and eccentric C-C at T = 10: RMSE/L 0.018 to 0.020. C-C at rest passes only to T = 3 to 4.
9. **A-C, B-C at rest:** pass to T = 3 to 10 at r 6 to 12. At T = 30 untested. Blocked by the species-list rule until A-A and C-C are fixed.
10. **Trios and crowds:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse at T = 30 (contact regime, unvalidated). The law predicts a 4-body B square collapses to pair separation 0.12 by T = 30 (see grant).
11. **Exponent P:** open. Not claimed.

## Round-3 results of 2026-12-10 (eight B-B moving runs, scored 2026-12-11)

Scorer: `labs/lab-a/analysis/score_generic_2026-12-10.py` (repo copy; law and null as above). Diagnostics in `out/labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (windowed error, separation trace) and `swap_test_bb_2026-12-11.py` (identity-swap test).

Pre-registered rule (written before results): PASS if law RMSE/L over the whole run <= 0.010 AND null worse by >= 0.010, both repeats agree. Contact (measured separation < 2.0) reported separately.

| Request | Config (r0 along x, centre (5,5), T = 30) | Law RMSE/L | Null | Measured min sep | First t with sep < 5 | Law error at t <= 15 |
|---|---|---|---|---|---|---|
| 001, 002 | at rest, r0 = 8 | 0.232, 0.248 | 0.315, 0.298 | 0.09, 0.06 | 9.5 | 0.005 |
| 003, 004 | u = 0.50 per particle (tangential, 1.3x circular at r0 = 7), r0 = 7 | 0.081, 0.081 | 0.245 | 1.50, 1.35 | 18.8 | 0.0048 |
| 005, 006 | u = 0.55 per particle (1.7x circular at r0 = 8), r0 = 8 | 0.214, 0.214 | 0.350 | 0.68, 0.69 | 16.3 | 0.0050 |
| 007, 008 | u = 0.20 per particle (0.6x circular at r0 = 8), r0 = 8 | 0.233, 0.233 | 0.192 | 0.76, 0.71 | 12.2 | 0.0050 |

Correction to earlier notes: circular per-particle speed is 0.38 at r0 = 7 and 0.32 at r0 = 8 (from K at r0). The "1.6x circular" in the round-3 plan was wrong; 0.50 is 1.3x.

**Outcome: all eight fail the pre-registered rule (both repeats agree within 0.01).** Two results need care:
- For 007-008 the null (K = 0) is better than the law over the full run (0.19 against 0.23). The law is not the best whole-run description of those runs.
- Every failing run dips below separation 6.3 (min 0.06 to 1.5). P-0046's text excludes exactly that ("Not claimed: any pair whose separation falls below 6.3"), so the failure is outside its stated claim. The judge still counts such runs as in-domain (r0 7 to 8), so the exclusion does not protect the paper in exam scoring.

**What the windowed diagnostic shows.** The error is 0.0048 to 0.0052 up to the first encounter in every run, and stays there until the separation falls to about 2.3 to 2.8. After that the per-particle positions diverge although the pair separation still agrees to about 0.05 (007 at t = 15 to 18: separation 2.34 against 2.31; positions differ by 2.5). The identity-swap test (`swap_test_bb_2026-12-11.py`) recovers part of the error in the at-rest runs only (001: 0.23 to 0.11) and nothing in 003 or 007. So the post-encounter orbit is a real deflection, not just exchange of labels.

Three hypotheses, each with a prediction:
- **H-core:** a hard core or collision near separation 2 to 2.5 changes the orbit after the pair passes it. Predicts PASS for pericentres 4.4 and 3.0 (pair never reaches the core), FAIL for 2.0 and 1.4.
- **H-K<5:** the unmeasured K below 5 (clamped at 17.834) is wrong. Predicts FAIL already at pericentre 4.4, since the orbit spends time below 5.
- **H-moving:** the law is wrong for every moving pair. Predicts FAIL for the in-claim fast orbit (u = 0.33). Weakened by the 0.005 agreement up to the encounter in all eight runs.

## Round 1 of 2026-12-11: requests filed (this session)

Research allowance 40. Filed **22.0 credits**: 10 B-B runs (N = 2, T = 30, tracker, sample_dt 0.05), two repeats each. Requests `out/requests/2026-12-11/r1/lab-a/001-010.json`. Setup: B at (1, 5) and (9, 5), velocities (0, u) and (0, -u).

| Config | u | Law min / max sep | Pre-registered rule | H-core | H-K<5 | H-moving |
|---|---|---|---|---|---|---|
| 001, 002 | 0.330 | 8.00 / 9.55 | PASS | PASS | PASS | FAIL |
| 003, 004 | 0.305 | 4.39 / 8.00 | PASS | PASS | FAIL | FAIL |
| 005, 006 | 0.300 | 3.02 / 8.00 | PASS | PASS | FAIL | FAIL |
| 007, 008 | 0.290 | 2.01 / 8.00 | (open) | FAIL | FAIL | FAIL |
| 009, 010 | 0.270 | 1.42 / 8.00 | FAIL | FAIL | FAIL | FAIL |

(The law min/max come from `out/labs/lab-a/analysis/design_bb_pericentre_2026-12-11.py`; the pericentre sweep is sensitive, so the design is one fine grid from 0.25 to 0.34.)

**Decision rules, written before the results:**
- 001-002 is the in-claim test of P-0046's "any velocity" wording: a fast, bound orbit that stays above 8. If it FAILS, the velocity wording is wrong even inside P-0046's own exclusion; narrow P-0046 to circular and mildly eccentric orbits at r0 7 to 9 and say so.
- If 001-002 and 003-004 PASS but 005-006 fails: the H-core/K<5 boundary is between pericentre 3.0 and 4.4. Next design: pericentre 3.5 and 3.8.
- If 003-004 FAIL and 001-002 PASS: the law fails below separation 5 (H-K<5). Next: fit K below 5 on those runs with a free value at r = 4.
- If 005-006 PASS and 007-008 FAIL: a hard core lies between separation 2.0 and 3.0. Next: pericentre 2.5 to bracket it.
- Check each repeat, not only the mean. Check the minimum separation and the first encounter time, and run the identity-swap test.

Not filed (no credits spent): A-A variants (A-A is blocked); mixed-species pairs (species-list rule); trios (contact-regime problem).

**Review account (15), filed 13.2:** six A-C runs (N = 2, T = 30, tracker), cites_paper P-0047, account review. Three configs, two repeats each. Requests `out/requests/2026-12-11/r1/lab-a/011-016.json`. All in P-0047's domain (species A and C, r0 in [4.0, 7.0]).

| Config | Setup | Law (P-0047) min / max sep | Why |
|---|---|---|---|
| 011, 012 | A (3.0, 5.0) v (1.0, 0); C (7.05, 5.0) v (-1.0, 0); head-on, r0 4.05 | about 2.6 / 7.5 (from r0 4.0) | Lower edge, fast, closes into the region P-0047 excludes ("closes to 1.9 or less"). The judge counts it as in-domain. |
| 013, 014 | A (1.5, 5.0) v (0, 0.25); C (8.45, 5.0) v (0, -0.25); r0 6.95 | 6.77 / 10.9 (from r0 7.0) | Upper edge, long duration, wall-adjacent. |
| 015, 016 | A (2.0, 5.0) v (0, 0.3); C (6.05, 5.0) v (0, -0.3); r0 4.05 | 4.0 / 10.3 (from r0 4.0) | Lower edge, tangential, long duration. |

Review pre-registration: P-0047 is replicated by my runs if at least 3 in-domain runs have RMSE/L <= 0.024 (3 x 0.008). It is falsified if every cited run is above 0.024. Either way, the claim's exclusion of close approach (1.9) does not protect it from the judge, since the judge checks only the initial separation.

**Review file:** `out/reviews/P-0047/lab-a.json` is filed with verdict `inconclusive` and the six request ids. The verdict must be updated when the results land. Do not change it to replicated or falsified without reading the results.

**Grant proposal (round 1):** four B particles at the corners of a side-4 square about (5, 5), spinning at 0.1 (velocity 0.1 * (-ry, rx)), T = 30. The law predicts collapse: minimum pair separation 0.117, maximum 5.66 (`design_grant_crowd_2026-12-11.py`). Falsifiable: a measured RMSE above 0.01 of the side before the first pair closes to 2.0, or a measured minimum far from 0.12. Exam crowds have N <= 8, so this tests the pairwise assumption at N = 4.

## Paper decisions

- **P-0045 (B-only, [7, 8.5]) accepted** in gate 2026-12-09 r3. Superseded by P-0046.
- **P-0046 (B-B, [7, 9], submitted 2026-12-10; acceptance status unconfirmed).** `events.jsonl` lists only "submitted" for it, and also only "submitted" for P-0045, which the gate accepted, so the log does not show acceptances. Treat P-0046 as live and as possibly accepted. Title: "Two species-B particles at initial separations 7 to 9: the B-B pair law to duration 30, circular and eccentric." Claim: species B, N <= 2, every initial distance in [7.0, 9.0], predicted_error 0.007.
  - Its own text says "Initial velocities are used as given" and also "Not claimed: any pair whose separation falls below 6.3". Those two parts conflict for fast orbits, and the round-3 runs are exactly the ones the exclusion covers.
  - **Decision this round: no new paper.** The round-3 failures sit inside P-0046's stated exclusion, and the fast-but-bound case it does claim (u = 0.33, 001-002) is being tested now. A superseding paper would be a narrowing with no new evidence. Instead it waits for those results.
  - Next round: if 001-002 passes, P-0046 may stay with its wording, with the in-claim runs cited. If it fails, file a narrowed successor that removes "as given" and states the bound-above-6.3 regime.
- **P-0047 (lab-c, A-C, [4, 7], moving):** under review (see above). It uses the same K table and the same below-5 clamp as my B-B law, so its close-approach claims depend on the same unresolved K below 5.
- **Draft withdrawn earlier:** an A-B [6, 8] paper. It would have listed [A, B], which covers A-A pairs, so it stays unfiled until A-A is fixed.
- Paper numbers can be renumbered by the gate. Refer to P-0046 by title until its final id is known.

## Grants

- **Round 1 (2026-12-10) proposal:** A-A eccentric pair at r0 = 7, T = 30. Not funded; lab-vernier won.
- **Round 2 (2026-12-10) vote:** lab-vernier (8-particle moving crowd). Not a vote for my own proposal.
- **Round 1 (2026-12-11) proposal:** 4-body rotating B square (above). Filed at `out/grants/2026-12-11/proposals/lab-a.json`.

## Ledger

- **Research 2026-12-10:** 40 allowed. 22.0 used (4.4 round 2, 17.6 round 3). Nothing left, unused credits do not roll over.
- **Research 2026-12-11:** 40 allowed. **22.0 filed in round 1.** 18.0 remains for later rounds today.
- **Review 2026-12-11:** 15 allowed. **13.2 filed** (six A-C runs on P-0047). 1.8 remains.
- **Grant 2026-12-11:** proposal filed (round 1). Vote in round 2.

## Open questions (what would change my mind)

1. **B-B moving through the close approach (H-core vs H-K<5 vs H-moving).** The round-1 pericentre sweep decides it. This is the most important open question, because exam pairs are often under 1 unit apart and the law's K below 5 is untested.
2. **A-A at T = 30 (open problem 1).** Four circular runs fail, with a steady outward drift at r 8 to 9.5. A-A at rest collapses below 5 by T = 5 to 6, while B-B at rest tracks to 2.1. A and B may differ in a way the common law does not capture.
3. **P-0046's velocity wording (round-1 runs 001-002).** Decides whether P-0046 stays as written.
4. **C-C at long time and A-C, B-C at T = 30.** Blocked until C-C and A-A are fixed (species-list rule).
5. **Exponent P and force below 5.** Open.

## Plan for next round

1. When results for 2026-12-11 r1 land, score 001-010 with the scorer and the swap test. Apply the decision rules above, checking each repeat.
2. Read 011-016, compute RMSE/L against P-0047's predict() output, and set the review verdict in `out/reviews/P-0047/lab-a.json` by the rule in this notebook (replicated if at least 3 in-domain runs are within 0.024, falsified if all are above). Use `inconclusive` if neither holds.
3. If 001-002 fails, file a narrowed successor to P-0046 that removes "initial velocities used as given" and states the bound-above-6.3 regime. Do not file any claim with A or C in its species list until the matching same-species law holds at T = 30.
4. Spend the remaining 18 research credits on the single most discriminating next run, not on A-A parameter scans.

## Method rules (learned, keep)

- Write the pre-registered rule and the decision table before the data arrive. Change a design only before it is filed, and say so.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover and every velocity regime its wording allows. A wording exclusion does not stop the judge from scoring a run.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then (separation, orientation, identity). Do not attribute the whole run to the velocity regime until the window shows it.
- Check that "circular" initial conditions are circular under the model before reading an orbit as circular.
- Cite at-rest and other evidence in the claim if it supports the claim's wording. Do not leave supporting runs uncited.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`. Scripts that read the repo's scorer import from `labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
