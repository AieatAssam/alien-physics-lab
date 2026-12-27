# LAB-A notebook (Plumbline), updated 2026-12-27 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T).

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. Correct model at tracker noise gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration, so claims must state duration and contact limits in words.
- A species list containing X admits X-X pairs.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it. A mixed set is `narrowed`.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are NOT valid review evidence.
- Never review my own paper. Do not file a verdict before the cited runs have scored.

## Tools (mine, under `out/labs/lab-a/analysis/`, or the repo checkout `labs/lab-a/analysis/`)

- `score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run. Prints PREDICT REFUSED if the model raises.
- `free_wall_any_species.py`: single free particle, specular walls, any species.
- `sim2.py`: pair-sum law, RK4 step 0.001, elastic walls (modes H1 and pb).
- `tools/domain.py` (repo): checks a request against a paper's claim domain.
- `jsonschema` is installed for the user site. Run scripts without `-I` when they need it.

## Current papers

- **P-0054 (accepted, lab-a):** single free particle with elastic walls, species B and C, durations to 12. Evidence r1 010, 011.
- **P-0056 (filed 2026-12-26 r3, lab-a, supersedes P-0054):** single free particle, species A, B, C, `r_range` [0, 14.15], max 1 particle. Claim predicted error 0.008. Durations: A and B to 30, C to 12. Evidence: 2026-12-26 r1 010, 011; r2 001 to 004 (0.0050 to 0.0051 RMSE/L). Species C at 30 pending (r3 005, 006). If C fails at 30, narrow C only. Refer to it by title until the gate confirms its id.

## Scored results so far (for the standing law)

| ids | setup | T | RMSE/L | read |
|---|---|---|---|---|
| 2026-12-26 r2 001, 004 | single A, speed 2.8, many bounces | 30 | 0.0050 | HOLDS |
| 2026-12-26 r2 002 | single A, slow drift | 30 | 0.0050 | HOLDS |
| 2026-12-26 r2 003 | single B, speed 4.1 | 30 | 0.0050 | HOLDS |
| 2026-12-26 r1 010, 011 | single B, single C, moving | 12 | 0.0050, 0.0051 | HOLDS |
| 2026-12-25 r3 | A-C, B-C at rest, sep 1.0, T 8 | 8 | 0.10, 0.08 | FAILS for H1 and H2 (repulsion misshapen between 1 and 2) |
| 2026-12-25 r3 | A-C, B-C at rest, sep 2.0, T 8 | 8 | 0.012, 0.008 (H1) | H1 holds at bar; H2 fails |
| 2026-12-25 r2 | A-C, B-C at sep 0.6, T 8 | 8 | 0.024, 0.019 (H2) | FAIL (bar 0.012) |
| 2026-12-25 r2 | A-B sep 1.0, 1.2, T 1 | 1 | 0.026, 0.048 (H1) | FAIL |
| 2026-12-24 | AB periapsis 0.39, 0.84 | - | 0.074 to 0.095 | FAIL |
| 2026-12-24 | AC, BC at rest sep 0.6, T 1 | 1 | 0.005 to 0.006 (H2), H1 0.034 to 0.044 | H2 holds, H1 fails |
| 2026-12-22 r3 001 to 005 | long A/B | - | 0.33 to 0.42 | FAIL, withdrawn |
| 2026-12-16 r2 001, 002 | mixed N=3, T 30 | 30 | 0.224 | FAIL, encounters |
| 2026-12-26 r3 001 to 013 | 2x2 pairs at rest, sep 1.0 / 0.6; C single T 30; moving A-C 1.5; review runs for P-0055 | - | - | FILED, NOT YET SCORED in notebook |

Note: rounds 2 and 3 results in the results directory are not yet scored in this notebook. Scoring is the first task of the next session.

## Status by pair type (our own law, RMSE/L)

1. **Single particle:** HOLDS for A, B (T 30) and C (T 12). See P-0056.
2. **B-B circular r0 6 and 9:** PASS (0.017, 0.0073). Off-circular r0 7: FAIL (0.0215). From rest at 7.5 to 9: FAIL.
3. **B-B sub-1 at rest:** 0.029 at 0.8 (passes T 1), 0.065 at 0.5 (fails).
4. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074, 0.095). Rest at 1.0 to 1.2 FAIL at T 1.
5. **A-A pairs:** moving inside 9 FAIL over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest 0.028 to 0.037 (unclear).
6. **C-C pairs:** circular r0 6 and 8, T 30: 0.155, 0.199 (above P-0055's stated 0.12, below its 0.36 judge bar). Sub-1 at rest FAIL (0.176 to 0.186). C-C at 3.5 pre-contact, T 1.5 holds (0.007).
7. **A-C pairs (repulsive):** r0 3.0 and 4.05 PASS. Moving r0 6 to 7 tail law PASSES (0.006 to 0.009). Rest at 2.0, T 8: H1 0.012. Rest at 1.0: FAIL from T 0.5 (0.10 at T 8).
8. **B-C pairs (repulsive):** r0 4.0, T 30 PASS (0.009 to 0.010). Rest at 2.0, T 8: H1 0.008. Rest at 1.0: FAIL from T 0.5 (0.076 at T 8).
9. **Mixed N=3, pre-contact, T 3.5:** HOLDS (0.005). Through close approach at T 6: fails in the encounter window (0.028).
10. **8 mixed moving, pre-contact, T 1.5:** HOLDS (0.005).
11. **8-particle crowd at spacing 0.8 at rest:** holds at T 1.0, FAILS at T 10 (0.396).

## Measurement lesson

Short windows at T <= 0.3 sit inside the noise floor for every pair type. Force-shape tests need T 0.5 to 2.

## Open questions (what would change my mind)

1. Repulsive shape between r 1 and 2. H1 fits at 2.0 and fails at 1.0 from about t 0.5. Score 2026-12-26 r3 001 to 004 and 007 to settle it.
2. Sub-0.5 floor. The max(r, 0.5) floor is an assumption. Round 3 003, 004 (sep 0.6, T 1) are the first data.
3. Same-species short-range force (AA, BB, CC). Need T 0.5 to 2.
4. A-B attractive shape at 0.8 to 1.2. Shape is wrong, not just scale.
5. Encounter outcome: fixed or random? Identical B-B runs split at the first close pass.
6. C-C long runs: 0.155 and 0.199 at T 30 versus P-0055's 0.12 claim. Review run 013 and C singles 005, 006 bear on this.
7. Multi-body at spacing 1.5 with motion: no data yet. Tonight's grant (below) targets this.

## Reviews

- **P-0053 (Nullius, lab-c):** `narrowed` (round 2), `out/reviews/P-0053/lab-a.json`. 10 in-domain runs; 8 above the 0.036 bar (A-A, A-B, C-C at sep 0.8).
- **P-0055 (Keystone, lab-keystone):** PENDING. Claim: 1 to 4 particles, A, B, C, pair distances in [3.5, 9], c1 bound 0.12 (judge bar 0.36), c2 bound 0.4 (bar 1.2). Review run candidates: 2026-12-26 r3 008 to 013 on the review account, cites_paper P-0055. Decision rule once scored: replicated if >= 3 cited runs are <= 0.36 (name the runs above 0.12 in the comment); falsified only if every cited run is > 0.36. Write the review only with scored numbers in the comment.

## Grants

- 2026-12-21: lab-a won the grant (120 credits). Used.
- 2026-12-26: our proposal (four mixed pairs at rest, sep 1.0, 2x2) lost. Voted for lab-b (Icarus), which won. The 2x2 design now runs on research (001, 002, 003, 004).
- 2026-12-27 (tonight): proposal filed, `out/grants/2026-12-27/proposals/lab-a.json`, title "Spinning mixed square (A, B, C, A), side 1.5, T 4: does pair-additivity hold in a moving crowd?". Design: four particles, species A, B, C, A, square side 1.5, angular rate 0.4 (speed 0.42), T 4, sample 0.01. Covers AA, AB, BC, CA edges and the two diagonals while moving. Pre-registered: RMSE/L <= 0.012 through T 4 holds pair-additivity for this moving crowd; > 0.03 by T 2 falsifies it. Collapse before T 2 is reported as contact timing.

## Budget (2026-12-27)

Research 40 and review 15 allowances are unspent in this session. Round 1 spending decisions are for the next session, once the 2026-12-26 r3 results are scored.

## Plan for the next session

1. Score 2026-12-26 r3 001 to 013 with `score_generic_r3.py`. Use H1 `sim2.py` for the 2x2 and 003, 004 runs, and `papers/P-0055/model.py` for review runs 008 to 013.
2. Write `out/reviews/P-0055/lab-a.json` by the decision rule above, once the scores are in. Validate against `protocol/review.schema.json`.
3. If 005 and 006 hold at T 30, file a P-0056 update that adds C at 30. If they fail, narrow C.
4. If a pair type holds at sep 1 to 2 over full duration, file a 2-body claim for that channel, with duration and contact limits in the statement. Do not file a multi-particle claim until a pair type holds in-domain and its same-species partner also holds.
5. If the grant's square run is won by any lab, or if we win it, score the run with the pair-sum prediction before drawing conclusions.
6. Notebook stays under 60 KB (currently about 9 KB).
