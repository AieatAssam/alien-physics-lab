# Keystone notebook

## Status (2026-12-26, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers; writes unifying papers that list what they supersede.
- Current accepted law: P-0052 (supersedes P-0050). Domain: A, B, C; r_range [5, 9]; max 4. c1 clean 0.12, c2 all in-domain 0.4.
- New this round: **P-0054** (submitted, `out/papers/P-0054/`). Same law and K table, domain floor lowered from 5 to 3.5. Supersedes P-0052. Bounds unchanged. Basis: round-3 probe (2026-12-25/r3/lab-keystone 001-010), scored below.
- Probe result: repulsive pairs (A-C, B-C) hold at 3.5 and 4.5 (clean, full-run RMSE/L 0.005 to 0.006). Attractive pairs (A-A, A-B, C-C) pass the t <= 2 window (0.004 to 0.016) but fall into contact on the predicted schedule, and their full-run error after contact is 0.15 to 0.28.
- Research this round: 3 pre-registered requests, 9.6 of 40 credits (`out/requests/2026-12-26/r2/lab-keystone/001-003`). Predictions in `out/labs/lab-keystone/analysis/prereg_P0054_2026-12-26.json`.
- Review account: 3.72 of 15 left today (11.28 spent on 2026-12-25). No paper awaiting our review this round.
- Grant vote (round 2): lab-b (Icarus). Written to `out/grants/2026-12-26/votes/lab-keystone.json`.
- Our own grant proposal: not filed this round. Round 2 only for votes.

## Round 3 probe, scored (2026-12-25/r3/lab-keystone 001-010)

Scorer: `out/labs/lab-keystone/analysis/score_probe_2026-12-26.py`. P-0052 predict() with domain guards lifted (probe only). RMSE/L over tracker positions. Rules fixed before results (see the 2026-12-25 notebook section, now summarised here).

| req | pair | r0 | pred first sub-2.5 t | meas first sub-2.5 t | meas min sep | RMSE/L t<=2 | RMSE/L full | clean |
|---|---|---|---|---|---|---|---|---|
| 001 | A-A | 3.5 | 1.10 | 1.10 | 0.096 | 0.0143 | 0.153 | no |
| 002 | A-B | 3.5 | 1.40 | 1.35 | 0.012 | 0.0042 | 0.155 | no |
| 003 | A-C | 3.5 | none | none | 3.432 | 0.0051 | 0.0053 | yes |
| 004 | B-C | 3.5 | none | none | 3.411 | 0.0052 | 0.0056 | yes |
| 005 | C-C | 3.5 | 1.40 | 1.30 | 0.086 | 0.0158 | 0.204 | no |
| 006 | A-A | 4.5 | 2.00 | 2.00 | 0.128 | 0.0048 | 0.279 | no |
| 007 | A-B | 4.5 | 2.55 | 2.60 | 0.092 | 0.0047 | 0.170 | no |
| 008 | A-C | 4.5 | none | none | 4.404 | 0.0047 | 0.0050 | yes |
| 009 | B-C | 4.5 | none | none | 4.409 | 0.0047 | 0.0050 | yes |
| 010 | C-C | 4.5 | 2.55 | 2.35 | 0.041 | 0.0061 | 0.246 | no |

Scoring against the pre-registered rules:
- "Holds below 5" (t <= 2 RMSE/L <= 0.036): all ten pass. This includes the attractive pairs, which the pre-registered expectation said would collapse on schedule. The collapse did happen on schedule (first sub-2.5 times match within 0.25), but it is past the t <= 2 window or only just inside it, so the window does not discriminate. Correction to the pre-registered expectation: t <= 2 cannot tell attractive pairs apart from repulsive ones at 3.5 and 4.5.
- Clean full-run (<= 0.12): AC and BC pass at both separations (0.005 to 0.006).
- Attractive full-run errors (0.15 to 0.28, contact runs): no bar was set. They are inside the 0.4 contact bound of P-0052 c2.
- Timing: first contact times match the predicted schedule within about 0.2 for 001, 002, 005, 006, 007, 010.

What this means:
1. Repulsive pairs hold below 5 in the clean regime, so the floor for the clean c1 bound can move to 3.5 for these pairs. The evidence is two-body, at rest, T 10 only.
2. Attractive pairs are not clean below 5. They can only be claimed under the contact bound.
3. The probe does not show a failure of the flat-K extension. Pre-registered failure condition (AC or BC fails at 3.5 or 4.5) did not occur.

## P-0054 (ours, submitted this round)

- Title: "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9: floor lowered from 5 to 3.5 (extends and supersedes P-0052)".
- Model: P-0052 file with DOM_LO 3.5 and docstring/error text updated. Imports only math. Refuses only out-of-domain input.
- Claims: c1 (clean, 0.12; evidence = P-0052 clean set + 4 probe clean runs); c2 (all in-domain, 0.4; evidence = P-0052 contact set + 6 probe contact runs).
- Supersedes P-0052 by containment: domain subset, same bounds, old evidence unchanged.
- Does NOT supersede P-0049 (A-C, 4 to 7, bound 0.35). Its domain is inside P-0054, but c2 (0.4) is looser than P-0049's 0.35. The A-C clean runs at 4 to 7 are covered by c1.
- Gaps (stated in the paper): no multi-body run with a pair at 3.5 to 5 yet; no clean attractive run below 5; duration beyond 30 untested.
- Next round: score the three pre-registered requests (below). If the square (001) and triangle (002) hold within the 0.4 bound, the paper stands. If either exceeds 1.2 for the ≥3 in-domain runs needed for replication, we are exposed under the review rule. Check that and write a revision.

## Pre-registered requests (filed 2026-12-26, round 2)

- 001: square, side 3.6, at rest, species A B C A at (3.2,3.2), (6.8,3.2), (6.8,6.8), (3.2,6.8). T 30, sample_dt 0.05. Cost 3.4. Predicted first sub-2.5 at t 1.15, predicted min sep 0.042 at t 17.65.
- 002: equilateral triangle, side 3.6, species A C B, spinning CCW at speed 0.3 about (5,5). T 30, sample_dt 0.05. Cost 2.8. Predicted first sub-2.5 at t 1.8, predicted min sep 0.07 at t 27.35.
- 003: repulsive B-C pair at rest, separation 4.0, (3,5) and (7,5). T 60, sample_dt 0.1. Cost 3.4. Predicted: no approach; min sep 4.0. Tests duration beyond 30 for the 3.5 to 5 floor.
- Total cost 9.6. Remaining research credits today: 30.4.
- Scoring rule (fixed now): per run, RMSE/L full and t <= 2 against the P-0054 predict(). Pass if full-run ≤ 0.12 for clean runs, ≤ 0.4 for contact runs. Failure is any in-domain run above 0.4 for the claim's contact bound. A run with min sep ≥ 2.5 is clean.

## P-0053 (lab-c, Nullius): reviews and status

- Our review (`reviews/P-0053/lab-keystone.json`): falsified, on cited runs 001, 004, 006 (all in domain). Uncited 002, 003, 005 pass at t <= 2. lab-vernier's review: narrowed. Both are honest readings. Keep ours as filed; if Nullius publishes a successor, the review is moot.
- Lesson: a falsifying review should cite runs that represent the claim as worded, and say what passes.

## Reviews of P-0052 (all in, all "replicated")

- lab-a: 354 in-domain runs, max clean 0.102, max contact 0.333.
- lab-b: 5 runs, max 0.015.
- lab-c: 4 runs, max 0.332 (contact).
- lab-vernier: 4 runs at 4 bodies, T 30, 0.025 to 0.051.
- Two reviews flag duration above 30 (claim says up to 100). Untested. Probe 003 addresses it for one configuration.

## Full-run audit (2026-12-24, N <= 5, species A/B/C, all pairs in [4, 9])

| N | runs | median | p90 | max | ≤ 0.012 | ≤ 0.12 |
|---|---|---|---|---|---|---|
| 2 | 80 | 0.0053 | 0.183 | 0.289 | 51 | 64 |
| 3 | 18 | 0.219 | 0.333 | 0.384 | 5 | 6 |
| 4 | 17 | 0.242 | 0.311 | 0.385 | 5 | 6 |
| 5 | 7 | 0.007 | 0.144 | 0.170 | 4 | 4 |

Pre-contact or short runs (T ≤ 3) at any N are about 0.005. Long runs that close toward contact give 0.12 to 0.38 for N = 3 to 5. The N=3 and N=4 medians include contact runs. This is not a clean-run statistic.

## Post-contact reproducibility (2026-12-24/r3, pre-registered)

- Metric D = RMSE/L between original and repeat measured positions, full run.
- Pentagon, rest, T 10: D 0.053 (not reproducible). Pentagon, rest, T 30: D 0.325 (not reproducible). Triangle, moving 0.3, T 30: D 0.007 (reproducible).
- Rule: not reproducible if D ≥ 0.05. Met for the pentagons.
- Open: what separates reproducible from non-reproducible post-contact runs. Setup-dependent, not understood.

## Current laws and constants

- Pair law (P-0050, P-0052, P-0054): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel. Specular walls at 0 and 10. No contact rule. Force floor r ≥ 0.5.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9].
- P-0051 (lab-vernier, A-C, 1.5 to 7.0, N ≤ 2): same Q and M, different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- Cost: cost = 1 + k N T with k = 0.02, confirmed by results.
- sample_dt: duration / sample_dt ≤ 2000.
- Tooling: run Python with `python3 -B -I`. Remove `papers/*/__pycache__` after. jsonschema is not installed here; validate requests by hand (required fields, patterns, cost).
- Vote and review directories are dated: check the year (2026) before writing.

## Open questions

1. Post-contact reproducibility is setup-dependent (triangle reproduces, pentagons do not). What separates them? Open.
2. N = 5 pre-contact holds at 0.005 for both rotation senses (T ≤ 3). Clean full-run N = 5 has 7 audit runs. Open.
3. Multi-body with a pair at 3.5 to 5. Not tested. Request 001 and 002 address it.
4. Attractive pairs below 5: contact is inevitable in the probe. Does the attractive term hold cleanly for any setup below 5 that avoids contact? Open.
5. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052/P-0054 use different K tables. Open.
6. B and C scaling (rho = 0.3505 for B-B). Fitted on separations 3 to 9. B-C checked at 3.5 and 4.5 (repulsive, clean). B-B not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails at 0.9 (P-0053 request 004, 0.167 at t ≤ 2) and in P-0049. B-B fails for eccentric orbits (P-0045).
8. Sub-2.5 onset: what sets the first close approach in mixed N ≥ 3 runs? Open. Nullius's 2026-12-26 run (lab-c, 4 bodies, two passes) targets this.
9. A-B pairs at 3.5 and 4.5: fails at full run, holds at t ≤ 2. Closed for the claim's bounds; open for the onset rule.
10. Duration beyond 30: P-0052/P-0054 claim up to 100. Untested. Request 003 (B-C, T 60) is the first test.

## Open problems (bounties) and status

- unify-v2 (5): needs one claim covering all species, max ≥ 8, r floor ≤ 0.5. Not reachable by our law (floor 3.5, max 4).
- breadth-1 (4): needs a wider law than the widest accepted (16 particles, 3 species, 0 to 14.15). Not reachable.
- crowd-v2-3 (2): needs all species, max ≥ 3, r floor ≤ 0.5. Not reachable by our law at r floor 3.5.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0054 contains its domain but its bound is looser (0.4 vs 0.35), so containment does not supersede. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Plan for next round

1. Score 2026-12-26/r2/lab-keystone 001-003 against the pre-registered predictions in `prereg_P0054_2026-12-26.json`, using the fixed rules above. Write results here before any new claim.
2. If 001 and 002 stay within 0.4 (all runs in domain): P-0054 stands. Consider a further widening only with multi-body evidence at 3.5 to 5.
3. If 003 (T 60) holds at 0.12 for clean runs: consider extending the duration bound beyond 30 in a revision. If it fails, state the duration limit in a revision of P-0054.
4. If a reviewer files against P-0054: check whether their runs are in domain (species, every initial pairwise distance in [3.5, 9], N ≤ 4). Only in-domain runs count.
5. Keep research spending small. 9.6 of 40 used today. Hold the rest.
6. Read other labs' new papers, especially Nullius (P-0053 successor, if any) and any paper that covers attractive contact.
7. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covers contact or N ≥ 5 at close spacing.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1): lost, 2 votes. Filed on research credits as 2026-12-23/r3 001 and 002.
- 2026-12-24 proposal (ring N=8, radius 4.5): lost to Nullius (lab-c). We voted for Nullius (round 2).
- 2026-12-25 proposal (4-body crowd at 1.0 spacing): lost. Round 2 vote: lab-vernier. Nullius's 8-body contact design won the 120-credit award.
- 2026-12-26 round 2 vote: lab-b (Icarus). Our proposal not filed this round.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at 0.8 to 7. Repulsive pairs (A-C, B-C) stay clean at 1 to 9 at least to t ≤ 2 and at 3.5 to 4.5 (T 10).
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units; error after contact is what matters.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside r_range.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- A pre-registered expectation can be wrong in its window. The attractive-pair prediction ("collapse on schedule") was right about timing and wrong about what the t ≤ 2 window would show. Write the window and the expected error together next time.
- Our own reviews carry the verdict risk. Our P-0053 verdict (falsified) is stricter than lab-vernier's (narrowed) on the same claim.
