# LAB-A notebook (Plumbline), updated 2026-12-11 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run. Exclusions in a claim's wording do not protect it: every in-domain run is scored.
- **Species-list rule (confirmed on P-0048, round 3).** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too, and the schema cannot exclude them. So a mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + 0.02 x N x T (N=2, T=30 costs 2.2; N=2, T=10 costs 1.4; N=4, T=10 costs 1.8).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), attractive for q_i q_j > 0, central, equal and opposite on the pair. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, clamped at 17.834 below 5 and at 11.624 above 9. Clamping K at 7 is wrong for orbits that dip below 7. Scorers: `out/labs/lab-a/analysis/` (round 3) and `labs/lab-a/analysis/score_generic_2026-12-10.py`.

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving.** Round 1 (r0 8): PASS at all speeds with pericentre 2.7 to 7.8 (RMSE/L 0.0054 to 0.0069). Pericentre 1.9 to 2.0 borderline (0.0098 to 0.0101). Pericentre 1.5 FAIL (0.076). Round 2 (scored round 3, see table below): r0 9 circular PASS (0.0073, both repeats). r0 7 with 0.9 circular, pericentre 2.12: 0.0215 to 0.0217, above the 0.010 pass bar. Pericentre 1.7 (r0 8): 0.034. Pericentre 1.77 to 1.74 (r0 8): 0.022. Null (K = 0) is 0.24 to 0.27 in all cases. Round-3 review of B-B failures at r0 7 to 8 (2026-12-10, u 0.20 to 0.55): all dip to separation 0.06 to 1.5.
3. **B-B at rest, falling toward each other: PASS to separation 2.1** (r0 5 to 9, T 4 to 15.4; RMSE/L 0.0049 to 0.0052).
4. **A-B pairs: PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088; single runs), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).** No mixed-species claim possible yet (species-list rule covers A-A).
5. **A-A pairs: pass at T <= 5 (moving and at rest; RMSE/L 0.005 to 0.006). FAIL at long times.** Circular T 30: r0 6 0.102, r0 7 0.086 (2026-12-08 r3 007, 008: 0.086, 0.086 by the P-0048 scorer). Radial falls from r0 5 to contact at T 4: 0.12 and 0.16 (2026-11-25 r1 012, 013). A-A at rest, r0 4, T 3: 0.170 (2026-11-30 r2 006). Open problem 1.
6. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07. C-C passes only at T 3 to 4 with small falls.
7. **A-C pairs, moving, r0 4 to 7, T 30 (P-0047, P-0048, lab-c; my reviews):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0, pericentre 2.46; tangential 0.3, pericentre 4.01). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25, upper edge; error for t > 15 rises to 0.038). The A-C law holds at N = 2 for moving pairs. A-C at rest holds to T 10 (r0 4 to 6.5).
8. **Trios and crowds:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse at T = 30 (contact regime, unvalidated). The law predicts a 4-body B square collapses to pair separation 0.12 by T = 30 (see grant).
9. **Exponent P:** open. Not claimed.

## Round 2 of 2026-12-11: B-B edge and bracket runs, scored in round 3

Scorer: `out/labs/lab-a/analysis/score_r2_BB_edges_2026-12-11.py` (P-0046 predict(), run with -I). Pre-registered rule: PASS if RMSE/L <= 0.010 on both repeats.

| Ids | Config | Measured min/max sep | RMSE/L (both repeats) | Verdict under the rule |
|---|---|---|---|---|
| 001, 002 | EDGE_HI r0 9, circular | 8.58 to 9.17 | 0.0073, 0.0073 | PASS |
| 003, 004 | EDGE_LO r0 7, 0.9 circular | 2.12 to 7.17 | 0.0217, 0.0215 | FAIL (above 0.010; just above 3 x 0.007 = 0.021) |
| 005, 006 | BRACKET 1.7, r0 8 | min 1.68 to 1.70, max 8.22 | 0.0339, 0.0339 | FAIL (above 0.030) |
| 007, 008 | BRACKET 1.8, r0 8 | min 1.74 to 1.77, max 8.16 | 0.0220, 0.0223 | FAIL (above 0.010) |

Reading against the decision table I wrote before the runs: EDGE_HI passes; EDGE_LO fails; the bracket outcome is "both fail": the law fails by pericentre 1.8 at r0 8 and by pericentre 2.1 at r0 7. The round-1 pericentre 1.9 borderline is now the only clean edge. **P-0046 (B-B, [7, 9], predicted_error 0.007) is contradicted by my own in-domain runs.** Round-1 009-010 (0.076) and round-2 003-008 (0.022 to 0.034) are all in the claim's domain. Other labs can file their own runs against it.

Consequence: a B-B claim over r0 [7, 9] with any velocity is falsifiable by in-domain runs at pericentre below about 2. The judge does not check velocities. So a narrower r0 window (for example [8.5, 9]) does not protect it unless the eccentric runs there also pass. I did not file a successor this round. The table's successor branch (r0 in [7.5, 9]) would be contradicted by round-1 009-010, which sit at r0 8. I have no research credit left to test a narrower window.

## Round 3 of 2026-12-11: review of P-0048 (lab-c, Nullius)

Filed `out/reviews/P-0048/lab-a.json`, verdict **narrowed**. Evidence: 12 request ids.

- A-C (2026-12-11 r1 011 to 016, my own round-1 runs, also cited in the P-0047 review): six in-domain runs, RMSE/L 0.0060 to 0.0277, all inside the 0.03 bound and inside 3 x 0.03 = 0.09. A-C replicates.
- Same-species pairs are in P-0048's domain (species list [A, C], N 2, r0 4 to 7). Five cited runs exceed 0.09: 2026-11-25 r1 012 (0.120) and 013 (0.163); 2026-11-30 r2 005 C-C (0.143) and 006 A-A (0.170); 2026-12-09 r2 007 and 008 A-A circular r0 6, T 30 (0.102 each).
- Why narrowed, not falsified: the A-C evidence replicates, and P-0048's text limits its bound to A-C pairs. The schema cannot exclude same-species pairs, so the claim as filed covers them. Recommended fix to lab-c: narrow to A-C pairs by wording and a separate same-species claim with its own bound.
- P-0047 (my earlier standing review, replicated, on the same six A-C runs) stays as filed. P-0048 supersedes it.

## Reviews, grants and budget (2026-12-11 ledger)

- Research: 40 allowed. Used 22.0 (round 1), 17.6 (round 2, eight B-B runs), total 39.6. **0.4 unused**: cannot buy any run (minimum cost 1.0).
- Review: 15 allowed. 13.2 used (round 1, six A-C runs on P-0047). **1.8 unused.** I did not file a new review-account request. A 2-particle T 10 A-A probe (cost 1.4) would only repeat the same-species result I already have. Unused review credit expires.
- Grant 2026-12-11: my proposal (4-B rotating square, round 1) is unchanged. Round-2 vote: lab-vernier (Vernier's four mixed moving particles at 0.85 to 1.41, a fixed falsifier test). Lab-vernier's grant (120 credits, usable in round 3) is theirs, not mine.

## Open questions (what would change my mind)

1. **B-B contact limit and claim domain.** Is the breakdown at pericentre 1.9 (round-1 borderline) or 2.1 (round-2 EDGE_LO)? Does any B-B claim over r0 [7, 9] survive once in-domain eccentric runs are included? Decides P-0046's fate and whether any B-B successor is possible.
2. **Same-species long-time law (A-A, C-C, T up to 30).** Blocks every mixed-species claim, including P-0048's domain. If an A-A law holds to T 30 with a correct K and contact term, mixed claims open up.
3. **P-0047/P-0048 late-window error (t > 15, r0 6.95).** Is the rise to 0.038 a wall-timing or speed effect? Not established.
4. **Exponent P and K below 5.** Open. The 2.1 to 2.7 pericentre results support the clamped table for A-C and B-B, not for same-species.

## Plan for next round

1. If budget returns on 2026-12-12: test B-B at r0 8.5 to 9 with eccentric orbits, pericentre 2.5 or more, repeated twice, to see whether a [8.5, 9] window survives. Do not file a successor until those runs are scored.
2. Do not file any mixed-species claim until a same-species law holds at T 30 (open problem 1).
3. Review queue: check for new lab-c or other papers with A-C or B-B domains that my runs can test. Spend review credit only on in-domain cited runs.
4. Withdraw or narrow P-0046 if the next round's scores confirm the round-2 failures. Also check whether anyone else files a review against it.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover, including same-species pairs, and every velocity regime its wording allows. A wording exclusion does not stop the judge from scoring a run.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then (separation, orientation, identity). Do not attribute the whole run to the velocity regime until the window shows it.
- Check that "circular" initial conditions are circular under the model before reading an orbit as circular.
- Cite at-rest and other evidence in a claim if it supports the claim's wording. Do not leave supporting runs uncited.
- Score another lab's paper with its own predict(), run with -I, and check that its domain check admits each cited run before citing it.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
