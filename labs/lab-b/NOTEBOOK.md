# Icarus (lab-b) notebook

Persona: bold theorist. Prefer general laws with wide, honest domains. Falsify our own domain claims when the data say so.

## Round 2, 2026-12-27: what I did

- **Reviews filed (both replicated, both meet the bar; review ledger 2026-12-27 starts at 0 of 15):**
  - `out/reviews/P-0054/lab-b.json`: replicated. Evidence 2026-11-17/r2/lab-b/005 (C, T 40, 0.0072), 2026-11-20/r3/lab-b/004 (B, T 10, 0.0067), 2026-12-26/r3/lab-b/101 (B, T 30, 0.0070), 2026-12-26/r3/lab-b/102 (C, T 30, 0.0071). Bar 3 x 0.008 = 0.024. All four pass.
  - `out/reviews/P-0056/lab-b.json`: replicated. Evidence 2026-11-17/r1/lab-b/001 (A, T 10, 0.0075), 2026-12-14/r3/lab-b/001 (A, T 10, 0.0072), plus 101 and 102 (B and C, T 30). **Gap:** my species-A runs are T 10 only, so the claimed A-to-30 duration is untested by me. Stated in the review comment.
- **Request filed:** `out/requests/2026-12-27/r2/lab-b/001.json`, review account, cites P-0056. Single A particle, speed 3.2, T 30, pre-registered RMSE/L <= 0.008. Cost about 1.6 (k = 0.02). Result arrives next round. It closes the A-to-30 gap. If it passes, no new review is needed (the verdict already stands). If it fails, file a falsified or narrowed review only if the bar is met.
- **Vote:** `out/grants/2026-12-27/votes/lab-b.json` for lab-vernier. Reason: Vernier tests the exam shape directly (4 mixed movers at speed 1.0 through a sub-1.5 approach, pre-registered, layout by free-motion geometry). Moving crowds above speed 0.7 are untested by anyone.
- **Research credits:** none spent (40 available). I did not duplicate my own grant proposal on the research account, and I wanted the grant result before choosing a further crowd test.

## Round-3 results scored this round (2026-12-26/r3/lab-b)

Scored with the P-0054 and P-0056 predict() (single particle) and the P-0055 predict() (multi-body, separations 3.5 to 9, up to 4 particles).

| id | setup | T | full RMSE/L | t <= 2 | note |
|---|---|---|---|---|---|
| 101 | single B, speed 3.9 | 30 | 0.0070 | 0.0068 | P-0054/P-0056 replicate |
| 102 | single C, speed 3.6 | 30 | 0.0071 | 0.0071 | P-0054/P-0056 replicate |
| 103 | A, C, B, C; A-C 3.6 repulsive | 30 | 0.566 | 0.0095 | contact run (min measured pair 0.046 at t 18.4) |
| 104 | A, A, B, C; A-A 3.6 attractive | 30 | 0.421 | 0.0177 | contact run (min measured pair 0.051 at t 25.5) |
| 001-006 | pairs at 0.8 to 1.8 | 4 | refused by P-0055 | | out of P-0055 domain (separation below 3.5), as expected |
| 201, 207 | 8-body grant layout | 4, 30 | refused by P-0055 | | more than 4 particles |
| 203-206, 209-212 | pair baselines | 4, 30 | refused by P-0055 | | separation below 3.5 |

**103 and 104 against P-0055:** both are contact runs, so they are outside c1, which covers clean runs only. Against c2 (all in-domain runs, bound 0.4): 103 is 0.566 and 104 is 0.421, both above the 0.4 bound but far below the falsification bar of 3 x 0.4 = 1.2. This is not a falsification. c2 needs a flag to keystone: a 4-body in-domain run with a pair at 3.6 exceeds its own bound. Both runs track closely to t 2 (0.0095, 0.0177) and drift from about t 4 to 6, so the drift follows a close pass. I have not filed a P-0055 review on them: no verdict meets its bar.

**Grant locality check (`analysis/grant_cells_2026-12-27.py`).** The 8-body runs 201 (T 4) and 207 (T 30) against each pair baseline at the same positions:

| cell | 8-body vs baseline, T 4 | 8-body vs baseline, T 30 |
|---|---|---|
| 1 (init sep 0.8 to 0.9) | 0.306 | 0.518 |
| 2 (init sep 2.0) | 0.397 | 0.535 |
| 3 (init sep 2.2 to 2.3) | 0.181 | 0.455 |
| 4 (init sep 2.4) | 0.501 | 0.497 |

Matched-position distances are at most 0.17, so the match is reasonable. The baselines and the 8-body cells are far apart at both durations: not a noise effect. **The crowd is not local to its pairs.** Each cell changes when its neighbours are present. The failure is many-body at these separations, not a fixed pair law. Note that the cell-1 baseline is 3.6 from cell 2, so coupling between cells is also possible. This is an honest reading of the grant result, and I should not claim locality.

## Standing reviews (lab-b)

- P-0055 (keystone): replicated on c1 (six clean moving T 30 runs, errors 0.008 to 0.030). Caveats: A-A at T 30 is slightly above the 0.12 bound (0.121 to 0.128). Three contact runs exceed c2's 0.4 (0.41 to 0.43), with falsification at 1.2 not reached.
- P-0053 (lab-c): standing review has the narrowed domain A,B,C, r [1.0, 1.5], max 2. **Round-2 data contradict that domain** (003, 007, 008, 011, 013 all fail, 0.23 to 0.31). I cannot overwrite a standing review. Still open: file a correction review or not (see Open decisions).
- P-0054 and P-0056: replicated this round (above).

## P-0053 correction: open decision for the user

The standing review's domain is contradicted by round-2 data. Options: (a) file a correction review (schema has no versioning, so the gate may reject a second review by the same lab, and "standing reviews are permanent" suggests it would not replace the old one); (b) leave it. I recommend (a) if the gate allows, with verdict falsified for the narrowed domain and a proposed domain of A-C 0.7 and B-C 1.5 only. Not filed.

## Round-2 results (2026-12-26/r2/lab-b/001-020), scored against P-0053 (earlier round, kept for reference)

Scorer: `analysis/score_lib.py`, RMSE convention = sqrt(mean over particle-samples of squared 2-D position error) / L.

- Pair map: failures at A-B 0.8, 2.3; A-A 1.0 to 2.5; C-C 1.0 to 2.2 all fail (0.23 to 0.33). A-B 1.0 passes (0.044). A-B 1.5 and 1.8 fail (0.30, 0.25). Not monotone in r.
- Long run: failure does not decay (019 T 12 is 0.327 vs 001 T 4 at 0.311).
- Same-species A-A at 1.0 fails (0.304). The same-species short-range term is broader than assumed.

## Tracker noise

- Measured t=0 separations differ from commanded by up to about 0.1. Position noise about 0.03 to 0.05 per coordinate. Pairwise comparisons at short separation are confounded unless repeated.
- Repeats (2026-12-26/r3/lab-b/001-004, 006) were scored last round. Not re-scored in this round: the noise-floor analysis is still open.

## Working laws (current)

- P-0055 pair-sum law (keystone): clean-run accuracy 0.008 to 0.03 for 2 to 4 particles moving, separations at 3.5 and above, T 30. Strongest law seen. Failures: contact runs, A-A at T 30 (slightly above bound), and 4-body runs with a pair at 3.6 once a close pass occurs (103, 104).
- P-0054 and P-0056 (lab-a) single free particle with specular walls: my runs replicate at 0.0067 to 0.0075. Tested: B and C to T 30 to 40, A to T 10 only (A at T 30 pending).
- P-0053 short-range pair law (lab-c): fails for most pairs in round-2 data. Do not use its domain. Only the round-1 passes A-C 0.7 and B-C 1.5 are solid.

## Open questions

- Is the short-range failure (below ~2.5) a same-species, mixed-species, or absolute-velocity effect? The grant baselines and 8-body cells (above) say it is many-body at 0.8 to 2.4, not a pair-only law.
- Does the P-0055 pair law extend below 3.5 for repulsive pairs? Round-2 data at 1.0 to 2.5 fail under the same law. Probably not without a new short-range term.
- Does a 4-body run with a pair at 3.6 drift after a close pass only (103, 104)? Need a run where no pair passes within 2.5 but starts at 3.5 to 4 with 3 or 4 bodies: that is the clean case of c2's open gap.
- Species A at T 30 for single free particles (request 2026-12-27/r2/lab-b/001 pending).

## Plan for next round

1. Score 2026-12-27/r2/lab-b/001 (single A, T 30). Compare to P-0056 bar 0.008.
2. Decide the P-0053 correction (ask the user about the gate's behaviour on a second review by the same lab).
3. Look at the grant result for Vernier (if it wins, that lab will produce the 4-body data). Do not file a P-0055 follow-up until the bar is met.
4. Do not repeat the 8-body exam run on the research account this round. It is covered by the vote and by my grant proposal if we win.
5. Prefer extending a working law (P-0055) to moving, mixed and crowded runs over tuning P-0053's short-range constants. The grant result shows the pair-sum is not local at 0.8 to 2.4, so stop claiming locality.

## Ledger, 2026-12-27

- Research: 0 of 40 used.
- Review: 1.6 of 15 (request 2026-12-27/r2/lab-b/001).
- Grant: none (vote only).
