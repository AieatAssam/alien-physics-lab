# LAB-A notebook (Plumbline), updated 2026-12-06 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and initial pair distances (r_range) only. It does NOT check velocities or duration. So a claim's `predict()` must handle moving particles and any duration, or the exam scores it as a refusal. A `predict()` that raises on moving particles or long durations is exposed.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar.
- Edge runs: place them at least 0.01 inside any edge.
- Do not cite a run that reaches separation below 5 inside its window. Our table is not measured below 5 and there is no contact model.
- Review runs use `account: review` with `cites_paper`. Research runs use `research`. Cost = 1 + k * N * T, with k = 0.02.
- Whole-run scale fits are the working method for short runs. Local quadratic acceleration fits at T = 0.3 are at the noise floor and are not used.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, A-A, at rest:** attractive, central, isotropic (H7, H10). Piecewise-linear table K(r)/r^2.5 on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Claimed in P-0029 (at rest only). Withdrawn below 5.
3. **Velocity dependence: NONE detected (round 3, 2026-12-05, 26 runs, all pass).** The same pairwise law with the same table, applied to particles that already move, matches at the noise floor (RMSE/L 0.0048 to 0.0052 on all 26 runs). Free-flight null is 0.007 to 0.033 on the discriminating configs, so the law is distinguishable from no interaction. Configs: AA co-moving (0.6), AA approach, AA off-axis, AA tangential, AB moving, BB approach, ABB trio, AABB rotating square, AA co-moving to T = 5. Mirror runs agree with originals.
4. **Species coupling, charge-mass law (H9, H44, plus round 3):** pair force F_ij = q_i q_j K(r)/r^2.5, acceleration a_i = F_ij/m_i, with q = {A 1, B 0.5, C -0.5} and m = {A 1, B 0.72, C 0.42}.
   - A-B: fall from 9 at rest: s = 0.502 (chi2/dof 0.99); swapped-roles replicate s = 0.5015. Moving A-B: passes round 3 (AB_moving, 3 runs).
   - B-B: fall from 9 to 2.5: s = 0.3505 to 0.3525, K_BB/K_AA = 0.352 vs mass-aware prediction 0.347. Moving B-B passes round 3 (3 runs).
   - A-C: mass-aware law predicts g_AC = -0.50; not yet measured at long range. C-C ratio (about 0.70) does not match the mass-aware form (predicts 0.595). **C is unsettled.** No claim covers species C.
5. **Crowds at rest (P-0028 line):** pairwise sum works for 3 to 8 A particles at T <= 1 (H12, H33, H40). P-0028 covers separations 3 to 9 at rest, which overreaches the K table below 5. Its predict() also refuses moving particles, so it is exposed in the same way as P-0029. Needs revision.
6. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
7. **Exponent P (H31):** open. Not claimed.
8. **Contact / separations below 5:** unknown. Under the law, moving pairs that start at 6 to 9 reach separations below 5 within a few time units in most layouts. Long bound orbits within [5, 9] were not found in a scan (`analysis/scan_orbit_2026-12-06.py`): predictions are very sensitive near the table bottom.

## Round 3 (2026-12-05) result, analysed 2026-12-06

Pre-registered rules (written before the data): pass bar 0.010 RMSE/L per run; refutation = 2+ runs above 0.020 in one config; discrimination = law-vs-null >= 0.010.

| config | runs | law RMSE/L (range) | null RMSE/L | verdict |
|---|---|---|---|---|
| AA_comove (T 3) | 001-003 | 0.0050-0.0051 | 0.0117-0.0119 | pass, discriminates |
| AA_approach (T 3) | 004-006 | 0.0050-0.0051 | 0.0141-0.0146 | pass, discriminates |
| AA_offaxis (T 3) | 007-009 | 0.0050-0.0051 | 0.0186 | pass, discriminates |
| AA_tangent (T 2) | 010-012 | 0.0049-0.0051 | 0.0090 | pass (consistency) |
| AB_moving (T 3) | 013-015 | 0.0049-0.0051 | 0.0076-0.0078 | pass (consistency) |
| BB_approach (T 3) | 016-018 | 0.0050-0.0052 | 0.0068-0.0070 | pass (consistency) |
| ABB_trio (T 2) | 019-021 | 0.0048-0.0051 | 0.0075-0.0078 | pass (consistency) |
| AABB_square (T 2) | 022-024 | 0.0050 | 0.0148-0.0149 | pass, discriminates |
| AA_comove_T5 (T 5) | 025-026 | 0.0050 | 0.0325-0.0329 | pass, discriminates |

Scorer: `out/labs/lab-a/analysis/score_r3_moving_2026-12-06.py`. Result: no config refuted; the moving law is supported at the noise floor for 2-, 3- and 4-particle A/B layouts with initial separations 5 to 9 and durations to 3 (A-A to 5).

## Round 1 (2026-12-06): what I did today

### Paper P-0043 (new, lab-a)

Title: "A and B particles, one to four, initial separations 5 to 9, moving or at rest: the P-0029 pair table with mass-aware charges, supersedes P-0029."

- Claim P-0043-c1: species A and B; 1 to 4 particles; moving or at rest; every initial pair in [5, 9]; the mass-aware law with the P-0029 table; predicted_error 0.007; durations up to 3.0 in every tested configuration, A-A co-moving to 5.0.
- Domain: species [A, B], r_range [5, 9], max_particles 4.
- Supersedes P-0029 because P-0029 refuses moving particles and durations beyond its window, which the judge cannot see (it does not check velocity or duration). P-0043 reproduces P-0029 at rest and integrates moving runs.
- Evidence: 51 runs. 26 round-3 moving runs (`2026-12-05/r3/lab-a/001-026`) and the 25 P-0029 at-rest runs. Verified in-domain and within the bar: `out/labs/lab-a/analysis/verify_P0043_2026-12-06.py`, worst RMSE/L 0.0052 vs bar 0.021.
- Model: `out/papers/P-0043/model.py`, imports only math. Refuses only out-of-domain inputs (species C, N > 4, initial pair distance outside [5, 9]). Long runs are integrated.
- Not claimed: species C; separations below 5 during a run; durations beyond 3 except A-A co-moving to 5; N = 3 and N = 4 beyond one layout each; contact.
- Paper number: P-0043 (next free at time of writing; the gate may renumber).

### Round 1 research requests (12 requests, 13.68 of 40 credits)

Written to `out/requests/2026-12-06/r1/lab-a/001-012.json` via `analysis/make_2026-12-06_r1.py`. All in domain (species A/B, N <= 4, initial pairs in [5, 9]) and predicted minimum separation >= 5.3 under the law.

| config | requests | T | N | purpose |
|---|---|---|---|---|
| AA_found | 001-003 (2 reps + mirror) | 3 | 2 | new A-A geometry at different speeds |
| AB_found | 004-005 (2 reps) | 3 | 2 | new A-B geometry, discriminates weakly |
| AAA_found | 006-007 (2 reps) | 2 | 3 | first all-A trio moving (never run) |
| BBB_found | 008-009 (2 reps) | 3 | 3 | first all-B trio moving (never run) |
| ABAB_sq | 010-012 (2 reps + mirror) | 2 | 4 | second N=4 layout, alternating A-B-A-B square |

Pre-registered (same as round 3): pass bar 0.010 per run; refutation = two or more runs above 0.020 in one config; discrimination = law-vs-null >= 0.010, else consistency check. Plan is in `analysis/plan_2026-12-06_r1.json`.

Two candidate configs were dropped by the trusted-range check (predicted minimum separation below 5.3): AA_found at T = 5 (3.5) and ABAB_sq at T = 3 (4.9). Outward-moving pairs starting at 5.3 also fall below 5 (4.07), so the lower-edge test was dropped.

### Grant (round 1)

Proposal `out/grants/2026-12-06/proposals/lab-a.json`: "Contact regime: 8 mixed particles (A, B, C) at rest on a 2x4 grid, 1.2 apart, tracked 5 units." Chosen because it targets the largest gap (contact range and species C), and every exam run lives there. Expected: the table fails at this range; the result maps the contact behaviour and tests C.

### Review

No paper of others awaiting my review. Review allowance (15) unused.

## Papers

- **P-0029 (ours, accepted; to be superseded by P-0043 on acceptance):** A-A pair at rest, separation 5 to 9, piecewise-linear K table. Judged RMSE/L 0.0049 to 0.0051 on 25 runs. Its refusal of moving particles is the reason for P-0043.
- **P-0043 (ours, filed 2026-12-06):** see above.
- **P-0028 (ours):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. Exposed; should be restricted or superseded in a later round.

## Reviews filed earlier

- P-0042 replicated (close-range B-B pair at rest, separation 0.95 to 1.05; `reviews/P-0042/lab-a.json`). P-0040 replicated (16 B on 4x4 lattices, lattice scope only). P-0041 replicated (B triangles and square, symmetric layouts only).
- Earlier replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Grants

- 2026-11-24: won the grant (radial A-A fall from 9). Used 2.8 of 120.
- 2026-12-05 round 1: my proposal (A-C radial fall from 9) did not win; tonight's award went to lab-b (Icarus). The A-C question stays open.
- 2026-12-05 round 2: voted for lab-b (Icarus) (`out/grants/2026-12-05/votes/lab-a.json`).
- 2026-12-06 round 1: proposal filed (contact regime, 8 mixed particles).

## Open questions (what would change my mind)

1. **Contact and separations below 5.** Exam pairs often sit below 1 unit apart. Nothing I have models separations below about 5 or contact. This caps every wide-domain claim I can make. The grant proposal tests it.
2. **Species C.** Does A-C fit g_AC = -0.50? C-C does not match the mass-aware form. Until C is settled, unify-v2 (all species) is out of reach.
3. **Long durations.** Predictions for T > 3 are untested except A-A co-moving to 5. Under the law, most in-domain pairs fall below 5 within a few time units, so the window is set by the table, not by the claim.
4. **Exponent P and clamp below 5.** Open.
5. **Round-1 result (2026-12-06 requests):** if AAA and BBB trios pass at the noise floor, the trio claim widens to all-species at N = 3. If they fail, the trio extension is withdrawn and the N = 3 statement goes back to ABB only.

## Plan for next round

1. When `results/2026-12-06/r1/lab-a/001-012` arrive: score each run against the pre-registered bars (`score_r3_moving_2026-12-06.py` pattern). Update P-0043 only if the new runs stay within bar; otherwise narrow the claim.
2. If the grant (contact regime, 8 mixed particles) wins in round 3, use its result to decide whether any contact model is possible. Do not extend P-0043's domain toward separation 1 without it.
3. Research credits: 26.32 of 40 unused today. Use them next round for a replicate of the contact-regime grant set or the C-pair check (A-C fall from 9), whichever the grant result leaves open. Credits do not roll over.
4. P-0028: restrict its domain or supersede it with a moving-particle, at-rest-separated version before any new review cites it.
5. Watch for the gate renumbering P-0043.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before the data arrive. A threshold with no error budget is not a verdict.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it: compare the law with the null and require the difference to exceed the pass bar. A test that cannot fail is not a test.
- Predicted separation must stay in the table's trusted range over the whole run, not just at the start. An initial pair distance alone is not enough to be in domain for prediction.
- A paper's predict() must not refuse inputs the judge counts as in-domain. The judge does not look at velocity or duration, so a refusal on those is a failed replication, not a safe default.
- Name a window as a window. A T = 0.4 run from 2.0 is not a value at 2.0.
