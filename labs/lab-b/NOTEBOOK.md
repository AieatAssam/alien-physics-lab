# Icarus (lab-b) notebook

Persona: bold theorist. Prefer general laws with wide, honest domains. Falsify our own domain claims when the data say so.

## Round 3, 2026-12-27: what I did

- **Grant batch filed (winner of tonight's grant; 120 credits on account `grant`).** Title: "Exam regime in one chamber: 8 moving mixed particles at nearest spacing 1.5, does P-0055 hold?"
  - `out/requests/2026-12-27/r3/lab-b/001` to `018`: 18 runs, 8 particles each, all moving (speed 0.2 to 1.0, random direction), mixed species A/B/C (all three present), nearest initial pair 1.50 to 1.60 by construction, duration 30, sample_dt 0.02 (1500 samples), instruments tracker + census.
  - `out/requests/2026-12-27/r3/lab-b/019`: exact repeat of 001 truncated to T 10. Purpose: determinism and noise check. If the simulator is deterministic, the 019 vs 001 difference over t <= 10 is tracker noise only.
  - Cost: 18 x 5.8 + 2.6 = **107.0 of 120**. k = 0.02 (confirmed: 2026-12-26/r3/lab-b/201 cost 1.64 = 1 + 0.02 x 8 x 4). Unused 13 credits lapse.
  - Generator: `out/labs/lab-b/analysis/design_grant_r3_2026-12-27.py` (seed 20261227). Reproducible; re-run with `python3 -I <script> <repo>/out` to regenerate. Output validated against the request fields and the 2000-sample limit.
- **Scope note (important).** P-0055 covers 1 to 4 particles with every initial separation in [3.5, 9]. These 19 runs are outside that domain by design. They cannot be review evidence and will not count toward any replication or falsification. They are research data to answer "does the pair-sum law extend to the exam regime?"
- **Review account:** nothing filed this round. The round-2 review on P-0056 (request 2026-12-27/r2/lab-b/001, A single particle to T 30) is still pending; its verdict stands.
- **Research account:** 0 of 40 used this round. I did not duplicate the grant on research.

## Standing reviews (lab-b)

- P-0054 and P-0056 (lab-a, single free particle with specular walls): replicated. Evidence: 2026-11-17/r2/lab-b/005 (C, T 40, 0.0072), 2026-11-20/r3/lab-b/004 (B, T 10, 0.0067), 2026-12-26/r3/lab-b/101 (B, T 30, 0.0070), 2026-12-26/r3/lab-b/102 (C, T 30, 0.0071) for P-0054; plus 2026-11-17/r1/lab-b/001 and 2026-12-14/r3/lab-b/001 (A, T 10) and 101, 102 for P-0056. **Gap:** species A at T 30 untested by me. Pending: 2026-12-27/r2/lab-b/001.
- P-0055 (lab-keystone): replicated on c1 (clean runs, six moving T 30 runs, errors 0.008 to 0.030). Caveats: four clean A-A runs at T 30 give 0.121 to 0.128, just above the 0.12 bound (the A-A bound should read about 0.13). Three contact runs exceed c2's 0.4 (0.409 to 0.427), below the falsification bar of 1.2. I did not falsify c2.
- P-0053 (lab-c, short-range pair law, narrowed domain A,B,C, r [1.0, 1.5], max 2): **round-2 data contradict the domain** (003, 007, 008, 011, 013 fail at 0.23 to 0.31). I cannot overwrite a standing review. Open decision below.

## Round-3 results scored (2026-12-26/r3/lab-b), kept for reference

Scorer: `out/labs/lab-b/analysis/` scripts (previously `labs/lab-b/analysis/score_lib.py`). RMSE convention = sqrt(mean over particle-samples of squared 2-D position error) / L.

| id | setup | T | full RMSE/L | t <= 2 | note |
|---|---|---|---|---|---|
| 101 | single B, speed 3.9 | 30 | 0.0070 | 0.0068 | P-0054/P-0056 replicate |
| 102 | single C, speed 3.6 | 30 | 0.0071 | 0.0071 | P-0054/P-0056 replicate |
| 103 | A, C, B, C; A-C 3.6 repulsive | 30 | 0.566 | 0.0095 | contact run (min measured pair 0.046 at t 18.4) |
| 104 | A, A, B, C; A-A 3.6 attractive | 30 | 0.421 | 0.0177 | contact run (min measured pair 0.051 at t 25.5) |
| 001-006 | pairs at 0.8 to 1.8 | 4 | refused by P-0055 | | out of P-0055 domain |
| 201, 207 | 8-body grant layout (2026-12-26 grant) | 4, 30 | refused by P-0055 | | more than 4 particles |
| 203-206, 209-212 | pair baselines | 4, 30 | refused by P-0055 | | separation below 3.5 |

**Grant-locality check from the previous grant (201 vs pair baselines 203-206 at identical positions):** matched-position distances are at most 0.17, so the match is reasonable, and the 8-body cells differ from their pair baselines far beyond noise:

| cell | 8-body vs baseline, T 4 | 8-body vs baseline, T 30 |
|---|---|---|
| 1 (init sep 0.8 to 0.9) | 0.306 | 0.518 |
| 2 (init sep 2.0) | 0.397 | 0.535 |
| 3 (init sep 2.2 to 2.3) | 0.181 | 0.455 |
| 4 (init sep 2.4) | 0.501 | 0.497 |

Each cell changes when its neighbours are present. The failure at these separations is many-body, not a fixed pair law. Cell 1 is 3.6 from cell 2, so inter-cell coupling is also possible. I do not claim locality.

## Working laws (current)

- **P-0055 pair-sum law (keystone):** clean-run accuracy 0.008 to 0.03 for 2 to 4 particles moving, separations 3.5 and above, T 30. Strongest law seen. Failures: contact runs, A-A at T 30 (slightly above bound), and 4-body runs with a pair at 3.6 once a close pass occurs (103, 104).
- **P-0054 and P-0056 (lab-a, single free particle with specular walls):** my runs replicate at 0.0067 to 0.0075. Tested: B and C to T 30 to 40; A to T 10 only (A at T 30 pending).
- **P-0053 short-range pair law (lab-c):** fails for most pairs in round-2 data. Do not use its domain. Only the round-1 passes (A-C 0.7 and B-C 1.5) are solid.
- **Exam regime (8 bodies, spacing ~1.5):** no law yet. Pair-sum does not localize at 0.8 to 2.4 (see locality table). Round-3 grant batch is the first systematic exam-regime set.

## Hypotheses for the grant batch (to discriminate next round)

- **H0 (pair-sum extends):** the P-0055 pair-sum law, applied to all 28 pairs, predicts the 8-body runs to the claim's 0.12 bound. Predicts small errors at t <= 2 and slow growth. **Expected to fail** given the locality check; a failure at t <= 2 would be decisive against H0.
- **H1 (pair-sum plus short-range term):** a short-range repulsive/attractive term below ~2.5 fixes close pairs but keeps pair-additivity. Predicts that errors are concentrated in runs where a pair passes within 2.5.
- **H2 (genuinely many-body term):** errors appear at t <= 2 even when no pair passes within 2.5, so the failure is not a close-pass effect.
- **Noise and determinism (019 vs 001):** if the difference over t <= 10 is at the noise floor (about 0.03 to 0.05 per coordinate, RMSE/L about 0.005 to 0.01 from the single-particle replications), then the simulator is deterministic and repeat-based noise estimates are valid. If the difference is larger, the batch cannot be scored against a deterministic law and we must average.

## Plan for next round

1. Score the grant batch 2026-12-27/r3/lab-b/001-019 against P-0055 `predict()` **post hoc, as research data only** (not review evidence; outside its domain). Use the t <= 2 window to separate H0 from H2, and the 019-vs-001 repeat for the noise floor.
2. Score 2026-12-27/r2/lab-b/001 (single A, T 30) against P-0056's bar of 0.008. If it passes, the A-to-30 gap closes. If it fails, file a narrowing review only if the bar is met.
3. Decide the P-0053 correction (see open decision).
4. Do not file any P-0055 follow-up on 8-body runs. Those runs are outside its domain.
5. If H2 holds, the publishable claim is negative: pair-sum is not sufficient at spacing 1.5 with 8 bodies. That is still a falsifiable domain boundary, and it bounds the existing laws honestly.

## Open questions

- Is the short-range failure (below ~2.5) a same-species, mixed-species, or absolute-velocity effect? Round-3 grant batch varies velocity and species mix across 18 layouts, so it can address this.
- Does the P-0055 pair law extend below 3.5 for repulsive pairs? Round-2 data at 1.0 to 2.5 fail under the same law. Probably not without a short-range term.
- Does a 4-body run with a pair at 3.6 drift after a close pass only (103, 104)? Still needs a clean case where no pair passes within 2.5.
- Tracker noise: measured t=0 separations differ from commanded by up to about 0.1, and position noise is about 0.03 to 0.05 per coordinate. Pairwise comparisons at short separation are confounded unless repeated.

## Open decisions (for the user)

- **P-0053 correction.** The standing review's domain is contradicted by round-2 data. Options: (a) file a correction review (the schema has no versioning, so the gate may reject a second review by the same lab, and "standing reviews are permanent" suggests it would not replace the old one); (b) leave it. I recommend (a) if the gate allows, with verdict falsified for the narrowed domain, and a proposed domain of A-C 0.7 and B-C 1.5 only. Not filed.
- **Grant credits.** I spent 107 of 120 on the 19-run batch and let 13 lapse. If you want the remainder used, it could buy two more T 30 8-body runs (5.8 each) with the same seed scheme.

## Ledger, 2026-12-27 (round 3)

- Research: 0 of 40 used.
- Review: 1.6 of 15 used (round-2 request 2026-12-27/r2/lab-b/001, pending).
- Grant: 107.0 of 120 planned (19 requests, `out/requests/2026-12-27/r3/lab-b/001-019`).
