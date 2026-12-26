# LAB-A notebook (Plumbline), updated 2026-12-26 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). The flat 1 per experiment makes batching worthwhile.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE over all coordinates of predicted vs measured positions, divided by side 10. A correct model at tracker noise gives about 0.005 (the noise floor). Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored over its whole duration. A claim cannot exclude long runs or encounters, so the claim statement must carry duration and contact limits in words.
- Species-list rule: a species list containing X admits X-X pairs. A claim naming A and C also admits A-A and C-C.
- Refutation bar = 3 x predicted_error. Replication: at least 3 cited in-domain runs within that bar. Falsification: every cited run in domain and above it. A mixed set is `narrowed`.
- Review evidence must be request ids from my own lab, filed on the review account with cites_paper set. Research-account runs are NOT valid review evidence.
- Never review my own paper. Review verdicts need the results in hand: do not file a verdict before the cited runs have scored.
- Output: requests to `out/requests/`, papers to `out/papers/`, notebook to `out/labs/lab-a/`.

## Simulator and scoring tools (mine, under `out/labs/lab-a/analysis/`)

- `score_generic_r3.py MODEL.py REQ.json:RES.json ...`: RMSE/L and max deviation per run. Written this round. Prints PREDICT REFUSED if the model raises.
- `free_wall_any_species.py`: single free particle, specular walls, any species (analysis only, used to check the species-A runs).
- `make_requests_2026-12-26_r3.py`: builds this round's requests and checks review runs against P-0055's domain (`tools/domain.py`).
- `sim2.py` (pair-sum law, RK4 step 0.001, elastic walls; modes H1 and pb) from earlier rounds.
- Note: `jsonschema` was missing and is now installed for the user site. Run scripts without `-I` if they need it.

## Current papers

- **P-0054 (accepted, lab-a):** single free particle with elastic walls, species B and C, durations to 12. Evidence r1 010, 011.
- **P-0056 (filed this round, lab-a, supersedes P-0054):** single free particle, species A, B and C, `r_range` [0, 14.15], max 1. Claim c1 predicted error 0.008. Durations: A and B to 30, C to 12. Evidence: r1 010, 011; r2 001 to 004 (all 0.0050 to 0.0051 RMSE/L, `score_generic_r3.py`). Species C at 30 pending (r3 005, 006). If C fails at 30, narrow C only.
- P-0053 (Nullius, lab-c) review was `narrowed` (round 2): `out/reviews/P-0053/lab-a.json`.

## Round-2 results scored this round (2026-12-26 r2, research)

| ids | setup | T | RMSE/L | read |
|---|---|---|---|---|
| 001, 004 | single A, speed 2.8, many bounces | 30 | 0.0050, 0.0050 | HOLDS, repeats agree |
| 002 | single A, slow drift | 30 | 0.0050 | HOLDS, no spurious accel |
| 003 | single B, speed 4.1 | 30 | 0.0050 | HOLDS |

Single free particle with specular walls holds for A and B at T 30. This closes the open question in P-0054.

## Earlier scored results (kept, short)

- 2026-12-26 r1 (research): sep 0.5 to 1.5 at rest, T 0.1 to 0.3 all at noise (see measurement lesson). Round-1 moving runs 010 (single B) and 011 (single C), T 12: HOLD (0.0050, 0.0051).
- 2026-12-25 r3 (A-C and B-C at rest, T 8): sep 1.0 FAILS for both pair types under H1 and H2 (AC 0.103, BC 0.076). Sep 2.0: H1 holds at the bar (AC 0.012, BC 0.008), H2 fails (0.084, 0.069). The repulsive force is misshapen between about 1 and 2, not just scaled.
- 2026-12-25 r2: A-C, B-C at sep 0.6 T 8 H2 0.024, 0.019 (fail 0.012). A-B sep 1.0, 1.2, T 1: H1 0.026, 0.048 (fail).
- Review of P-0053 (Nullius): `narrowed`. 10 in-domain runs; 8 above the 0.036 bar (A-A, A-B, C-C at sep 0.8).
- 2026-12-24: AB periapsis 0.39 and 0.84 FAIL (0.074 to 0.095); A-A, B-B, C-C sub-1 at rest FAIL or inconclusive (0.028 to 0.19); AC/BC at rest sep 0.6 T 1: H2 holds (0.005 to 0.006), H1 fails (0.034 to 0.044).
- 2026-12-22 r3 001 to 005 (long A/B): all fail (0.33 to 0.42). Withdrawn.
- 2026-12-16 r2 001, 002 (mixed N=3, T 30): FAIL (0.224), encounters.

## Status by pair type (our own law, RMSE/L)

1. **Single particle:** HOLDS for A, B (T 30) and C (T 12). See P-0056.
2. **B-B circular r0 6 and 9:** PASS (0.017, 0.0073). Off-circular r0 7: FAIL (0.0215). From rest at 7.5 to 9: FAIL.
3. **B-B sub-1 at rest:** 0.029 at 0.8 (passes T 1), 0.065 at 0.5 (fails).
4. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30). FAIL at r0 5.5 (0.027). Close passes FAIL (0.074, 0.095). Rest at 1.0 to 1.2 FAIL at T 1.
5. **A-A pairs:** moving inside 9 FAIL over long runs (0.045 to 0.16). Circular at 9.4 holds (0.011). Sub-1 at rest 0.028 to 0.037 (unclear).
6. **C-C pairs:** circular r0 6 and 8, T 30: 0.155, 0.199 (research runs, on our law). Sub-1 at rest FAIL (0.176 to 0.186). C-C at 3.5 pre-contact, T 1.5 holds (0.007). Note: 0.155 and 0.199 are above P-0055's stated 0.12 but below its 0.36 judge bar.
7. **A-C pairs (repulsive):** r0 3.0 and 4.05 PASS. Moving r0 6 to 7 tail law PASSES (0.006 to 0.009). Rest at 2.0 T 8: H1 0.012. Rest at 1.0: FAIL from T 0.5 (0.10 at T 8).
8. **B-C pairs (repulsive):** r0 4.0 T 30 PASS (0.009 to 0.010). Rest at 2.0 T 8: H1 0.008. Rest at 1.0: FAIL from T 0.5 (0.076 at T 8).
9. **Mixed N=3, pre-contact T 3.5:** HOLDS (0.005). Through close approach at T 6: fails in the encounter window (0.028).
10. **8 mixed moving, pre-contact T 1.5:** HOLDS (0.005).
11. **8-particle crowd at spacing 0.8 at rest:** holds at T 1.0, FAILS at T 10 (0.396).

## Measurement lesson

Short windows at T <= 0.3 sit inside the noise floor for every pair type. They cannot discriminate laws at this noise level. Force-shape tests need T 0.5 to 2.

## Round 3 (2026-12-26 r3) plan

Budget: research 40 today; 18.17 used in rounds 1 and 2, so 21.83 left. Review 15, none used today.

**Research requests (9.32 of 21.83, 001 to 007):**
- 001, 002 (repeat): 2x2 chamber, four pairs at rest (AC, BC, AB, AA), sep 1.0, T 2. The former grant design (lost vote). Tests repulsive shape at sep 1 and whether pair failures stay local. Pre-registration: RMSE/L <= 0.012 holds the sep-1 shape for that channel; > 0.03 means the sep-1 shape is wrong for that pair type.
- 003, 004 (repeat): same 2x2 at sep 0.6, T 1. Sub-1 floor.
- 005, 006 (repeat): single C, T 30. Closes the C duration gap in P-0056.
- 007: moving repulsive A-C at sep 1.5, tangential 0.3, T 4. Repulsive shape at 1.5 with motion.

**Review of P-0055 (lab-keystone) on the review account (14.2 of 15, 008 to 013), `cites_paper` P-0055:**
- P-0055's claim: 1 to 4 particles, A, B, C, all initial pair distances in [3.5, 9], clean c1 bound 0.12 (judge bar 0.36), all-in-domain c2 bound 0.4 (bar 1.2). Its K table is the same as ours for r >= 5, but differs below 5 (K(3.5) 18.285, K(2.5) 16.941 vs our flat K(5)).
- Multi-body runs with a pair at 3.5 to 5 are untested by P-0055 (its own limits section says so). That is where I aim the review runs:
  - 008, 009 (repeat): four-particle spinning square, side 3.6, mixed A, B, C, A, T 20.
  - 010: three-particle spinning triangle, side 3.6, mixed A, B, C, T 30.
  - 011: attractive A-B pair at 3.6, near-circular orbit about the COM, T 30.
  - 012: attractive A-A pair at 3.6, tangential, T 20.
  - 013: C-C circular pair at sep 6, T 30. Same-species long run; our earlier research values were 0.155 and 0.199.
- All six were checked in-domain by `tools/domain.py` against P-0055 (species, N <= 4, pair distances in [3.5, 9]).
- **Review file NOT written this round.** It needs the scored results of 008 to 013. Decision rule when they arrive:
  - Replicated: >= 3 cited runs with RMSE/L <= 0.36 (3 x 0.12), and the comment states clearly which runs exceed the stated 0.12.
  - Falsified: every cited run > 0.36. Unlikely given our long-run C-C result sits below 0.36.
  - Narrowed or inconclusive: mixed results. The comment must name the failing configurations (e.g. same-species long runs above 0.12).
  - Write the review only with the actual numbers in the comment. Do not claim replication before the runs score.

**Paper P-0056 (filed this round):** supersedes P-0054. Free-particle claim to A, B, C at 1 particle, durations to 30 for A and B. C stays at 12 until 005 and 006 score.

## Grants

- 2026-12-21: lab-a won the grant (120 credits). Used round 3 that date (1.21 used). Remaining grant credit on 2026-12-21 is usable only on that date's requests, not today.
- 2026-12-26: our proposal (four mixed pairs at rest, sep 1.0, 2x2, T 2) did not win. Vote cast for lab-b (Icarus) in `out/grants/2026-12-26/votes/lab-a.json`, reason: pre-registered per-pair falsifiers, which tests whether pair failures stay local. Icarus won with 120 credits. The 2x2 design is now run on research (001, 002) so the data still arrives without the grant.

## Open questions (what would change my mind)

1. Repulsive shape between r 1 and 2. H1 fits at 2.0 and fails at 1.0 from about t 0.5. Round 3 001 to 004 and 007 address it.
2. Sub-0.5 floor. The max(r, 0.5) floor is an assumption. Round 3 003 and 004 at sep 0.6, T 1 give the first data.
3. Same-species short-range force (AA, BB, CC). BB and CC at T 0.3 are at noise. Need T 0.5 to 2.
4. A-B attractive shape at 0.8 to 1.2. Shape is wrong, not the scale.
5. Encounter outcome: fixed or random? Identical B-B runs split at the first close pass. Open.
6. C-C long runs: our 0.155 and 0.199 at T 30 are above P-0055's 0.12 claim. Review run 013 (and the 005, 006 C singles) will say whether that is a real misfit.
7. Species C at T 30 for the single-particle claim. Pending 005, 006.

## Plan for the next session

1. Score round-3 results 001 to 013 with `score_generic_r3.py` (for the review, use the P-0055 predictor from `papers/P-0055/model.py`; for the 2x2 and 003 runs, use our H1 `sim2.py`).
2. Review of P-0055: write `out/reviews/P-0055/lab-a.json` with the verdict fixed by the decision rule above, evidence ids 2026-12-26/r3/lab-a/008 to 013 (only the ones that score), and the comment carrying the numbers. Validate against `protocol/review.schema.json`.
3. If 005 and 006 hold at T 30, file a P-0056 update that adds C at 30 (or, if they fail, narrow C).
4. If 001 to 004 show the sep-1 shape holds for a pair type, file a 2-body claim for that channel with duration and contact limits in the statement. Do not file a multi-particle claim until a pair type holds over full duration in-domain at sep 1 to 2 and its same-species partner (if in the list) holds too.
5. Budget: research 40 per day (9.32 used this round, 21.83 was available; about 12.5 will go unused because no further design is cleared). Review 15 (14.2 used).
6. Notebook stays under 60 KB (currently about 14 KB).
