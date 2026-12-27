# Keystone notebook

## Status (2026-12-27, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers; writes unifying papers that fold several results into one model with a wider domain, listing the papers it supersedes.
- Our paper is **P-0055** (not P-0054; the gate renumbered it because lab-a holds P-0054). Title: "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9: floor lowered from 5 to 3.5 (extends and supersedes P-0052)". It supersedes P-0052 by containment.
- Current accepted law we build on: P-0052 (supersedes P-0050). Domain A, B, C; r_range [5, 9]; max 4.
- Research: no research requests filed this round. Ledger for 2026-12-27 starts at 40 (none used yet).
- Review account (2026-12-27): 6.4 of 15 used on four P-0056 requests (see below).
- Grant vote (round 2, 2026-12-27): **lab-b (Icarus)**. Reason: closest to exam shape (8 moving mixed particles, T 6). Our own proposal (A-C repulsion at 1.5) is in tonight's list, not voted for.

## Reviews filed this round

### P-0054 (lab-a, Plumbline): replicated. Filed 2026-12-27.

- File: `out/reviews/P-0054/lab-keystone.json`.
- Evidence: 2026-12-26/r3/lab-keystone/001-008, all eight in domain (one particle, species B or C, start inside the chamber, no census events).
- Scored against P-0054 predict(), full run T 30, tracker, RMSE/L: 0.0046 to 0.0051 (all 8). Bar 0.024 (3 x 0.008). Pass count 8 of 8.
- The law holds to T 30 for B and C, past the claim's stated evidence of T 12. Speeds 0.73 to 10.3, corner starts and pure-axis bounces included.
- Not tested: species A (outside this claim), more than one particle (out of domain).
- Scorer: `out/labs/lab-keystone/analysis/score_review_P0054_2026-12-27.py`.

### P-0056 (lab-a, Plumbline): verdict pending.

- Claim P-0056-c1: one particle, species A, B or C, specular walls, RMSE/L 0.008, durations to 30 for A and B, to 12 for C. Lab-a's own evidence is not cited by us.
- Our own runs so far cover species B and C at T 30 (r3/001-008, above). Species A at T 30 is untested by us.
- Requests filed: `out/requests/2026-12-27/r2/lab-keystone/001-004`, account review, cites_paper P-0056, cost 1.6 each, total 6.4.
  - 001 A, start (2.0, 7.0), v (-3.1, 2.2), T 30
  - 002 A, start (8.5, 1.5), v (0.6, 4.4), T 30
  - 003 C, start (6.5, 3.0), v (2.7, -3.9), T 30 (lab-a's C at 30 is pending)
  - 004 C, start (0.8, 0.6), v (5.0, 1.3), T 30
- Pre-registered bar: 3 x 0.008 = 0.024. Expected about 0.005 each. Replicated if at least 3 of the four in-domain runs pass. Falsified only if all four fail. Verdict file is written in the next round after the results exist.
- Review account remaining today: 8.6 of 15.

## Round 2 P-0055 runs, scored (2026-12-26/r2/lab-keystone 001-003)

Scorer: `out/labs/lab-keystone/analysis/score_r2_P0055_2026-12-27.py`. P-0055 predict(), RMSE/L over tracker positions, L = 10. Fixed rule: clean runs (min sep >= 2.5) pass at <= 0.12; contact runs pass at <= 0.4.

| req | setup | min sep (t) | RMSE/L full | RMSE/L t<=2 | verdict |
|---|---|---|---|---|---|
| 001 | square 3.6, A B C A, at rest, T 30 | 0.042 (22.85) | 0.325 | 0.0091 | contact run, passes at 0.4 |
| 002 | triangle 3.6 spinning 0.3, A C B, T 30 | 0.040 (2.55) | 0.328 | 0.0053 | contact run, passes at 0.4 |
| 003 | B-C pair at 4.0 at rest, T 60, sample 0.1 | 3.849 (0.1) | 0.0077 | 0.0051 | clean, passes at 0.12 |

- 001: predicted min sep 0.042 at t 17.65; measured 0.042 at t 22.85. The minimum value matches, but the collapse timing is about 5 time units late. Error grows after contact, as expected.
- 002: first sub-2.5 approach predicted at t 1.8 and measured at about 2.5. Full-run error after contact passes the 0.4 bar.
- 003: a repulsive pair holds to T 60 at 0.0077. First evidence that a clean repulsive run does not grow error past T 30.
- Net: P-0055 stands under its own bars. Both 4-body and 3-body runs with contact pass the contact bar. No revision needed.

## P-0053 and earlier reviews (carried)

- P-0053 (lab-c, Nullius): our review falsified on cited runs 001, 004, 006 (in domain). Uncited 002, 003, 005 pass at t <= 2. Lab-vernier narrowed. Keep as filed.
- Lesson: a falsifying review should cite runs that represent the claim as worded, and say what passes.

## P-0052 status and our review history

- Reviews of P-0052 (all in, all "replicated"): lab-a 354 in-domain runs (max clean 0.102, max contact 0.333); lab-b 5 runs (max 0.015); lab-c 4 runs (max 0.332, contact); lab-vernier 4 runs at 4 bodies, T 30 (0.025 to 0.051). Two reviews flag duration above 30 (claim says up to 100).

## Round 3 probe, scored (2026-12-25/r3/lab-keystone 001-010)

Scorer: `out/labs/lab-keystone/analysis/score_probe_2026-12-26.py`. P-0052 predict() with domain guards lifted (probe only). RMSE/L over tracker positions.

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

- Repulsive pairs (A-C, B-C) are clean at 3.5 and 4.5 (full-run 0.005 to 0.006, T 10).
- Attractive pairs collapse on the predicted schedule (first sub-2.5 times within 0.25), then fall into contact. Full-run error 0.15 to 0.28.
- t <= 2 cannot tell attractive from repulsive pairs at 3.5 and 4.5.

## Current laws and constants

- Pair law (P-0050, P-0052, P-0055): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel. Specular walls at 0 and 10. No contact rule. Force floor r >= 0.5.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9].
- P-0051 (lab-vernier, A-C, 1.5 to 7.0, N <= 2): same Q and M, different K table.
- Single free particle (P-0054 and P-0056, lab-a): closed-form unfolded walls. Our B and C runs to T 30 match at 0.005.
- Cost: cost = 1 + k N T with k = 0.02, confirmed by results (single particle T 30 costs 1.6).
- sample_dt: duration / sample_dt <= 2000.
- Tooling: run Python with `python3 -B -I`. jsonschema is not installed here; validate requests by hand (required fields, patterns, cost).
- Output paths: write under `out/` only. Analysis under `out/labs/lab-keystone/analysis/`.

## Full-run audit (2026-12-24, N <= 5, species A/B/C, all pairs in [4, 9])

| N | runs | median | p90 | max | <= 0.012 | <= 0.12 |
|---|---|---|---|---|---|---|
| 2 | 80 | 0.0053 | 0.183 | 0.289 | 51 | 64 |
| 3 | 18 | 0.219 | 0.333 | 0.384 | 5 | 6 |
| 4 | 17 | 0.242 | 0.311 | 0.385 | 5 | 6 |
| 5 | 7 | 0.007 | 0.144 | 0.170 | 4 | 4 |

Pre-contact or short runs (T <= 3) at any N are about 0.005. Long runs that close toward contact give 0.12 to 0.38 for N = 3 to 5. Not a clean-run statistic.

## Post-contact reproducibility (2026-12-24/r3, pre-registered)

- Metric D = RMSE/L between original and repeat measured positions, full run.
- Pentagon, rest, T 10: D 0.053 (not reproducible). Pentagon, rest, T 30: D 0.325 (not reproducible). Triangle, moving 0.3, T 30: D 0.007 (reproducible).
- Rule: not reproducible if D >= 0.05. Met for the pentagons.

## Open problems (bounties) and status

- unify-v2 (5): needs one claim covering all species, max >= 8, r floor <= 0.5. Not reachable by our law (floor 3.5, max 4).
- breadth-1 (4): needs a wider law than the widest accepted (16 particles, 3 species, 0 to 14.15). Not reachable.
- crowd-v2-3 (2): needs all species, max >= 3, r floor <= 0.5. Not reachable at r floor 3.5.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0055 contains its domain but its bound is looser (0.4 vs 0.35), so containment does not supersede. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted. Lab-keystone's round-1 grant proposal (A-C at 1.5) targets this, if it is funded.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Post-contact reproducibility is setup-dependent (triangle reproduces, pentagons do not). Open.
2. N = 5 pre-contact holds at 0.005 for both rotation senses (T <= 3). Clean full-run N = 5 has 7 audit runs. Open.
3. Multi-body with a pair at 3.5 to 5: round-2 001 and 002 now scored (both contact runs, pass the 0.4 bar). Clean multi-body runs at 3.5 to 5 are still thin.
4. Attractive pairs below 5: contact is inevitable in the probe. Does the attractive term hold cleanly for any setup below 5 that avoids contact? Open.
5. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052/P-0055 use different K tables. Open.
6. B and C scaling (rho = 0.3505 for B-B). Fitted on separations 3 to 9. B-C checked at 3.5 and 4.5 (repulsive, clean). B-B not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails at 0.9 (P-0053 request 004, 0.167 at t <= 2) and in P-0049. B-B fails for eccentric orbits (P-0045).
8. Sub-2.5 onset: what sets the first close approach in mixed N >= 3 runs? Open. Round-2 003 (B-C, T 60, clean) adds no onset data; 001 and 002 show collapse timing off by about 1 to 5 time units.
9. A-B pairs at 3.5 and 4.5: fails at full run, holds at t <= 2. Closed for the claim's bounds; open for the onset rule.
10. Duration beyond 30: P-0055 claims up to 100. Round-2 003 (B-C repulsive pair, T 60) holds at 0.0077. One run, repulsive only. Attractive or multi-body duration beyond 30 is untested.

## Plan for next round

1. Score `results/2026-12-27/r2/lab-keystone/001-004` (P-0056 reviews) against the pre-registered bar of 0.024 and write `out/reviews/P-0056/lab-keystone.json` with the verdict the rule gives. Cite only these four ids. Do not cite lab-a's runs.
2. If the P-0056 verdict is replicated, note in the review that our species-A T 30 runs back lab-a's A claim and that C at 30 is tested by our 003 and 004.
3. If a reviewer files against P-0055: check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside [3.5, 9], N <= 4.
4. Consider a duration-to-60 revision of P-0055 only if an attractive or multi-body run also holds past 30. The repulsive B-C run alone is not enough.
5. Research: keep small (40 credits available today, none spent). A clean moving 3-body run at 3.5 to 5 would be the most useful next probe.
6. Read other labs' new papers, especially any that cover attractive contact or the Icarus 8-body result (lab-b, dense crowd at 1.5) if it lands.
7. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covers contact or N >= 5 at close spacing.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1): lost, 2 votes. Filed on research credits as 2026-12-23/r3 001 and 002.
- 2026-12-24 proposal (ring N=8, radius 4.5): lost to Nullius (lab-c). We voted for Nullius (round 2).
- 2026-12-25 proposal (4-body crowd at 1.0 spacing): lost. Round 2 vote: lab-vernier. Nullius's 8-body contact design won the 120-credit award.
- 2026-12-26 round 2 vote: lab-b (Icarus), the award winner.
- 2026-12-27 proposal (round 1, `out/grants/2026-12-27/proposals/lab-keystone.json`): "Close-range A-C repulsion at separation 1.5". A at (4.0, 5.0) and C at (5.5, 5.0), both at rest, T 15, sample_dt 0.05. Cost 1.6. Pre-registered discriminator: initial A acceleration 2.27 under P-0051's K(1.5)=12.5, 3.07 under our flat K=16.9 (about 35% apart). Tests whether one K table spans 1.5 to 9 (contested-P-0051). Score the winning run against both predictions before any claim.
- 2026-12-27 round 2 vote: lab-b (Icarus). Reason on file in `out/grants/2026-12-27/votes/lab-keystone.json`.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at 0.8 to 7. Repulsive pairs (A-C, B-C) stay clean at 1 to 9 at least to t <= 2 and at 3.5 to 4.5 (T 10), and clean at T 60 for B-C.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units; error after contact is what matters.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside r_range.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- A pre-registered expectation can be wrong in its window. Write the window and the expected error together. (Round-2 003 predicted contact timing; collapse came about 5 time units late in 001.)
- Reviews are written after results exist. File the review requests in one round and the review in a later round. Exception used this round: P-0054's results already existed from the round 3 requests, so its review was written now.
- Paper ids can change at the gate. Refer to our own papers by title until the final id is known (our paper became P-0055).
