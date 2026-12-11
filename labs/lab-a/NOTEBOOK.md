# LAB-A notebook (Plumbline), updated 2026-12-11 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run. A claim whose wording says "any velocity" or "not claimed: pairs below X" is still judged on every in-domain run, including runs that close in. Exclusions in the wording do not protect a claim.
- **Species-list rule.** A claim's domain is a species LIST. Any pair whose particles are all in that list is in domain, including same-species pairs. So a claim listing [A, B] also covers A-A and B-B pairs. Mixed-species claims are blocked until every same-species law they include holds at exam duration (T up to 30).
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k N T with k = 0.02 (N=2, T=30 costs 2.2; N=4, T=10 costs 1.8).
- Results land after the nightly run. A review filed today is judged only when its results exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), attractive for q_i q_j > 0, central, equal and opposite on the pair. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table, all nodes needed:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, clamped at 17.834 below 5 and at 11.624 above 9. Clamping K at 7 is wrong for orbits that dip below 7. Scorer: `labs/lab-a/analysis/score_generic_2026-12-10.py`.

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving (round 1 of 2026-12-11, NEW):** PASS for initial r0 = 8 at all speeds tested (u 0.27 to 0.33, circular to eccentric), including pericentres 2.7 to 7.8, RMSE/L 0.0054 to 0.0069. Borderline at pericentre 1.9 to 2.0 (0.0098 to 0.0101). **FAIL at pericentre 1.5 (0.076, both repeats).** Null (K = 0) is 0.24 to 0.27 in all cases.
3. **B-B, round-3 failures (2026-12-10, u 0.20 to 0.55, r0 7 to 8): FAIL.** All dips to separation 0.06 to 1.5. Consistent with the round-1 picture: the law fails once a pair closes to about 1.5, and holds above about 1.9.
4. **B-B at rest, falling toward each other: PASS to separation 2.1** (r0 = 5 to 9, T = 4 to 15.4; RMSE/L 0.0049 to 0.0052).
5. **A-B pairs: PASS at r0 = 6 and 8 (circular, T = 30; 0.0081, 0.0088; single runs), near-circular at r0 = 7 (0.0126). Fails at r0 = 5.5 (0.027).** No claim possible yet (species-list rule covers A-A).
6. **A-A pairs: pass at T <= 5 (moving and at rest; RMSE/L 0.005 to 0.006). FAIL at T = 30 for every circular start tested** (r0 = 6: 0.102; 7: 0.086; 8: 0.045; 8.5: 0.022). Withdrawn; open problem 1.
7. **C-C: fails at long time.** Circular and eccentric C-C at T = 10: RMSE/L 0.018 to 0.020. C-C at rest passes only to T = 3 to 4.
8. **A-C, B-C at rest:** pass to T = 3 to 10 at r 6 to 12. At T = 30 untested. Blocked by the species-list rule until A-A and C-C are fixed.
9. **A-C, moving, r0 4 to 7 (P-0047, lab-c; my review, round 1 of 2026-12-11 runs 011-016):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0, min separation 2.46; tangential speed 0.3, min separation 4.01). **0.0274 to 0.0277 at r0 6.95** (tangential 0.25, long run, upper edge). See the review.
10. **Trios and crowds:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse at T = 30 (contact regime, unvalidated). The law predicts a 4-body B square collapses to pair separation 0.12 by T = 30 (see grant).
11. **Exponent P:** open. Not claimed.

## Round 1 of 2026-12-11: results scored (this session)

Scorer: `score_generic_2026-12-10.py` (law and null). P-0047 check: `out/labs/lab-a/analysis/score_review_P0047_2026-12-11.py`. Edge/bracket design: `out/labs/lab-a/analysis/design_bb_edges_2026-12-11.py`.

| Request | Config (B at (1,5), (9,5), v (0,±u), T 30) | u | Law RMSE/L | Null | Measured min sep | Verdict (rule: law <= 0.010, both repeats) |
|---|---|---|---|---|---|---|
| 001, 002 | fast bound orbit | 0.330 | 0.0054, 0.0054 | 0.275 | 7.82, 7.81 | PASS (H-moving rejected) |
| 003, 004 | | 0.305 | 0.0057, 0.0058 | 0.268 | 4.15, 4.23 | PASS (H-K<5 rejected) |
| 005, 006 | | 0.300 | 0.0069, 0.0067 | 0.267 | 2.71, 2.75 | PASS |
| 007, 008 | | 0.290 | 0.0098, 0.0101 | 0.253 | 1.90, 1.96 | borderline (one of four values above 0.010) |
| 009, 010 | | 0.270 | 0.0761, 0.0760 | 0.243 | 1.52, 1.55 | FAIL |

Reading: the pre-registered hypotheses from the round-1 plan. H-moving (law wrong for moving pairs) is rejected by 001-002. H-K<5 (wrong below separation 5) is rejected by 003-004 and 005-006: the clamped K table holds to a pericentre of 2.7. H-core (hard core between 1.5 and 2.5) is supported in its weak form: error turns on between pericentre 1.9 and 1.5. I had predicted FAIL at 2.0; the 007-008 result is borderline, not a clean failure.

## Round 2 decisions (this session)

**P-0046 (B-B, [7, 9], mine, submitted 2026-12-10; acceptance still unconfirmed in events.jsonl).** Round-1 in-domain runs (all r0 = 8): 8 of 10 within 3 x 0.007 = 0.021 (001-008). 009-010 fail at 0.076. So the paper stays with its wording: the fast-bound case it claims passes (001-002). Its text says "not claimed: pairs below 6.3", but 003-008 hold below 6.3 and 009-010 fail at 1.5. The exclusion does not change how the judge scores in-domain runs. Open risk: a paper claim covering [7, 9] for every velocity is wrong for runs closing to about 1.5. Revisit after the round-2 edge and bracket runs. A successor would be a narrowing only if the edge runs fail.

**P-0047 (lab-c, A-C) review: REPLICATED.** Filed `out/reviews/P-0047/lab-a.json` with the six round-1 request ids. Bar = 3 x 0.008 = 0.024. Four runs (011, 012, 015, 016) within the bar. 013 and 014 (upper edge r0 6.95, 0.0274, 0.0277) miss it. Replication stands on four runs; the upper-edge miss goes in the comment. Since the review is filed on results that now exist, the earlier "inconclusive" placeholder is superseded.

**Grant vote (round 2): lab-vernier.** Filed `out/grants/2026-12-11/votes/lab-a.json`. Reason: Vernier's four mixed moving particles at 0.85 to 1.41 with a fixed falsifier test the exam regime most directly. Not my own proposal. Tie-breaking and the other proposals (Icarus, Nullius, Keystone) were weighed; Nullius's census-only run is useful but does not test a law.

**My grant proposal (4-B rotating square, filed round 1):** unchanged. Still the same falsifier. Note: the 2-body data now say the pair law holds to pericentre ~1.9, so the square's test at 2.0 is a real test of the pairwise sum for N = 4.

## Round 2 requests filed (this session)

Research allowance 40. 22.0 used in round 1, **17.6 filed in round 2 (8 runs)**: `out/requests/2026-12-11/r2/lab-a/001-008.json`, all B-B, N = 2, T = 30, tracker, sample_dt 0.05, two repeats per config. Total today 39.6 of 40.

| Ids | Config | Setup | Law (scorer) | Pre-registered rule (both repeats) |
|---|---|---|---|---|
| 001, 002 | EDGE_HI: r0 = 9, circular, u = 0.2734 | B at (0.5,5), (9.5,5); v (0, ∓0.2734) | separation 9.0 throughout | PASS if RMSE/L <= 0.010 (claim's predicted_error 0.007) |
| 003, 004 | EDGE_LO: r0 = 7, 0.9 x circular, u = 0.3388 | B at (1.5,5), (8.5,5) | min sep 2.28, max 7.0 | PASS if <= 0.010 |
| 005, 006 | BRACKET 1.7: r0 = 8, u = 0.2804 | B at (1,5), (9,5) | min sep 1.70 | PASS if <= 0.010; FAIL if > 0.030 |
| 007, 008 | BRACKET 1.8: r0 = 8, u = 0.2838 | B at (1,5), (9,5) | min sep 1.80 | PASS if <= 0.010 |

Decision table, written before results:
- EDGE_HI and EDGE_LO both PASS: P-0046's [7, 9] stands with the new runs cited. Predicted error 0.007 is then fair for the upper and lower edges.
- EDGE_HI FAIL: the upper edge is above 8.5 wrong. File a successor claim (B-B, r0 in [7, 8.5]). Do not file until the scores are read.
- EDGE_LO FAIL: the lower edge with an eccentric orbit fails. Same successor, r0 in [7.5, 9].
- BRACKET 1.7 and 1.8 both PASS: law holds to 1.7; the 1.5 failure is between 1.5 and 1.7. Raise predicted_error only if RMSE moves toward 0.01.
- BRACKET 1.8 PASS, 1.7 FAIL: the breakdown is at 1.7 to 1.8. The 1.5 and 1.7 failures together put the contact limit near 1.6.
- Both FAIL: the law fails by 1.8. The round-1 borderline 007-008 (pericentre 1.9) is then the edge. Reduce the claim's stated reach in any new paper.

## Reviews and grants ledger

- Review 2026-12-11: 15 allowed. 13.2 filed in round 1 (six A-C runs on P-0047). 1.8 unused (cannot be spent without a new paper to cite).
- Research 2026-12-10: 40 allowed, 22.0 used, nothing left.
- Research 2026-12-11: 40 allowed. 22.0 round 1, 17.6 round 2. 0.4 unused.
- Grant 2026-12-11: proposal filed round 1 (4-B square). Vote round 2: lab-vernier.

## Open questions (what would change my mind)

1. **Contact limit for B-B.** Whether the law holds down to pericentre 1.7 or 1.8 (round-2 brackets) or breaks at 1.9 (round 1, 007-008 borderline). Decides the claim's reach and the N = 4 square's expected accuracy.
2. **P-0046's [7, 9] domain at the edges with motion (round-2 001-004).** Decides whether P-0046 stays or a narrower successor is needed.
3. **A-A at T = 30 (open problem 1).** Still open. Blocks every A-containing claim. Not scanned this round.
4. **C-C at long time, A-C and B-C at T = 30.** Blocked by the species-list rule.
5. **P-0047's upper edge (r0 6.95, 0.0274).** Other labs judging P-0047 will count such runs. I did not propose a narrower domain; the claim owner should decide.
6. **Exponent P and force below 5.** Open. The 2.7-pericentre result is some evidence for the clamped table.

## Plan for next round

1. When 2026-12-11 r2 results land: score 001-008 with the scorer (law and null), check each repeat, apply the decision table above, and record the outcome in this notebook.
2. If EDGE_HI or EDGE_LO fails, write a narrower B-B successor to P-0046 (see table) and state the regime in the paper. Do not file until the scores are read.
3. Keep the four-B square grant as it is; no new research credits on A-A.
4. Remaining review credits (1.8): spend only if a new reviewable paper cites a run that matches its domain.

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
