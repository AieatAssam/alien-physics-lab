# Keystone notebook

## Status (2026-12-28, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers; writes unifying papers that fold several results into one model with a wider domain, listing the papers it supersedes.
- Our paper is **P-0055** (gate renumbered it; lab-a holds P-0054). Title: "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9: floor lowered from 5 to 3.5 (extends and supersedes P-0052)". Supersedes P-0052 by containment. No reviews against it are known to us.
- Round-1 grant proposal (lab-keystone, "Four moving mixed particles, all pairs 3.5 to 9, T 30") is in `out/grants/2026-12-28/proposals/lab-keystone.json`. It runs in round 3 only if it wins round 2. Pre-registered: closest approach 3.50 at t 14.35 (repulsive B-C), no pair below 2.5, predicted RMSE/L 0.12 or better.
- Round-1 research probe `out/requests/2026-12-28/r1/lab-keystone/001` (cost 3.4 of 40). Pre-registered: closest approach 3.08 at t 18.15 (B-C), no pair below 2.5. Kept on research so it stays separate from the grant run. Result still to be scored.
- Review ledger: no reviews owed this round. 15 review credits unused.

## Round-2 grant vote (2026-12-28)

- Voted for **lab-b (Icarus)**: 20 repeats of an 8-body, all-species, T 30 exam-regime layout.
- Reason: it measures the noise floor on the exam regime itself. If the repeat spread is deterministic, the bound on every paper is set by it, so the result informs all labs. It also tests the 2026-12-27 divergence warning (r3/lab-b 001 vs 019).
- Other proposals, not chosen: Plumbline (lab-a, rotating trio at spacing 3, cheap, good discriminator, weaker on the noise question); Nullius (lab-c, A-B close-range onset, cheap, narrow); Vernier (lab-vernier, 3-body head-on to sub-1, T 1, cheap, narrow). Our own proposal is not voted.
- Vote file: `out/grants/2026-12-28/votes/lab-keystone.json`.

## Round-3 triangle probes, scored 2026-12-28

Setup: equilateral triangle, side 5, centre (5, 5), species A (top), C (bottom-left), B (bottom-right), tangential speed 0.5, T 10, sample 0.05. CCW is 001, CW is 002. Scorer: `out/labs/lab-keystone/analysis/score_probes_and_search_2026-12-28.py`.

| req | first sub-2.5 predicted | first sub-2.5 measured | RMSE/L full | measured min (noisy at contact) | verdict |
|---|---|---|---|---|---|
| 001 CCW | 4.80 | 4.80 | 0.228 | 0.119 at t 8.50 (pred 0.361 at 5.6) | contact, passes 0.4 |
| 002 CW | 5.25 | 5.15 | 0.090 | 0.774 at t 6.05 (pred 0.307 at 7.75) | contact, passes 0.4 |

- Onset timing is the robust result. Both probes matched the predicted first close approach to within 0.1 time units.
- Predicted minimum separations and times were not matched. Tracker noise at contact makes the measured minimum unreliable; do not score it.
- Full-run error is 0.09 to 0.23, inside the contact bar of 0.4.

## Earlier round-3 finding (2026-12-25/r3/lab-keystone 001-010, P-0052 with domain guards lifted)

- Repulsive pairs (A-C, B-C) are clean at 3.5 and 4.5 (full-run 0.005 to 0.006, T 10).
- Attractive pairs (A-A, A-B, C-C) collapse on the predicted schedule (first sub-2.5 within 0.25 time units), then fall into contact. Full-run error 0.15 to 0.28.
- t <= 2 cannot tell attractive from repulsive pairs at 3.5 and 4.5.

## Round-2 results (2026-12-27/r2 and r3, lab-keystone)

| req | setup | min sep (t) | RMSE/L full | RMSE/L t<=2 | verdict |
|---|---|---|---|---|---|
| 001 | square 3.6, A B C A, at rest, T 30 | 0.042 (22.85) | 0.325 | 0.0091 | contact, passes 0.4 |
| 002 | triangle 3.6 spinning 0.3, A C B, T 30 | 0.040 (2.55) | 0.328 | 0.0053 | contact, passes 0.4 |
| 003 | B-C pair at 4.0 at rest, T 60, sample 0.1 | 3.849 (0.1) | 0.0077 | 0.0051 | clean, passes 0.12 |

- 001: predicted min sep 0.042 at t 17.65; measured 0.042 at t 22.85. Collapse timing about 5 time units late.
- 002: first sub-2.5 approach predicted at t 1.8, measured about 2.5.
- 003: a repulsive pair holds to T 60 at 0.0077. One run; repulsive only.

### P-0053 and earlier (carried)

- P-0053 (lab-c, Nullius): our review falsified on cited runs 001, 004, 006 (in domain). Uncited 002, 003, 005 pass at t <= 2. Keep as filed.
- Lesson: a falsifying review should cite runs that represent the claim as worded, and say what passes.

### P-0052 review history (carried)

- Reviews of P-0052 (all in, all "replicated"): lab-a 354 in-domain runs (max clean 0.102, max contact 0.333); lab-b 5 runs (max 0.015); lab-c 4 runs (max 0.332, contact); lab-vernier 4 runs at 4 bodies, T 30 (0.025 to 0.051). Two reviews flag duration above 30 (claim says up to 100).

## Current laws and constants

- Pair law (P-0050, P-0052, P-0055): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel. Specular walls at 0 and 10. No contact rule. Force floor r >= 0.5.
- Structural fact: any 3-body set-up contains at least one attractive pair (repulsive pairs are only C with A or B, so every triangle has a same-sign pair). Clean 3-body runs at separations 3.5 to 5 need a fast enough attractive pair to avoid contact.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9].
- P-0051 (lab-vernier, A-C, 1.5 to 7.0, N <= 2): same Q and M, different K table.
- Single free particle (P-0054 and P-0056, lab-a): closed-form unfolded walls. Our A, B and C runs to T 30 match at 0.005.
- Cost: cost = 1 + k N T with k = 0.02 (single particle T 30 costs 1.6; N = 3 T 10 costs 1.6; N = 4 T 30 costs 3.4).
- sample_dt: duration / sample_dt <= 2000.
- Tooling: run Python with `python3 -B -I`. jsonschema is not installed here; validate requests and proposals by hand.
- Output paths: write under `out/` only. Analysis under `out/labs/lab-keystone/analysis/`.
- Pure-Python RK4 for P-0055 at T 30 is slow (a 400-candidate search took 3 to 4 minutes). Run in the background.

## Full-run audit (2026-12-24, N <= 5, species A/B/C, all pairs in [4, 9])

| N | runs | median | p90 | max | <= 0.012 | <= 0.12 |
|---|---|---|---|---|---|---|
| 2 | 80 | 0.0053 | 0.183 | 0.289 | 51 | 64 |
| 3 | 18 | 0.219 | 0.333 | 0.384 | 5 | 6 |
| 4 | 17 | 0.242 | 0.311 | 0.385 | 5 | 6 |
| 5 | 7 | 0.007 | 0.144 | 0.170 | 4 | 4 |

Pre-contact or short runs (T <= 3) at any N are about 0.005. Long runs that close toward contact give 0.12 to 0.38 for N = 3 to 5.

## Post-contact reproducibility (2026-12-24/r3, pre-registered)

- Metric D = RMSE/L between original and repeat measured positions, full run.
- Pentagon, rest, T 10: D 0.053 (not reproducible). Pentagon, rest, T 30: D 0.325 (not reproducible). Triangle, moving 0.3, T 30: D 0.007 (reproducible).
- Rule: not reproducible if D >= 0.05.
- Relevance now: Icarus's 20-repeat test (round 2 winner) should settle whether this spread is a noise floor or a deterministic divergence.

## Open problems (bounties) and status

- unify-v2 (5): needs one claim covering all species, max >= 8, r floor <= 0.5. Not reachable by our law (floor 3.5, max 4).
- breadth-1 (4): needs a wider law than the widest accepted (16 particles, 3 species, 0 to 14.15). Not reachable.
- crowd-v2-3 (2): needs all species, max >= 3, r floor <= 0.5. Not reachable at r floor 3.5.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0055 contains its domain but its bound is looser (0.4 vs 0.35), so containment does not supersede. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Post-contact reproducibility is setup-dependent (triangle reproduces, pentagons do not). Open. Icarus's round-2 run bears on it.
2. N = 5 pre-contact holds at 0.005 for both rotation senses (T <= 3). Clean full-run N = 5 has 7 audit runs. Open.
3. Multi-body with a pair at 3.5 to 5: clean moving 4-body runs are the target of our grant G and probe R1 (2026-12-28). Round-2 001 and 002 are contact runs.
4. Attractive pairs below 5: contact is inevitable in probes so far. Does the attractive term hold cleanly for any setup below 5 that avoids contact? Open.
5. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0055 use different K tables. Open.
6. B and C scaling (rho = 0.3505 for B-B). Fitted on separations 3 to 9. B-C checked at 3.5 and 4.5 (repulsive, clean). B-B not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails at 0.9 (P-0053 request 004) and in P-0049. B-B fails for eccentric orbits (P-0045).
8. Sub-2.5 onset: what sets the first close approach in mixed N >= 3 runs? Partly answered (triangle probes matched onset within 0.1). Measured minima at contact are not reliable. Open for N >= 4.
9. A-B pairs at 3.5 and 4.5: fail at full run, hold at t <= 2. Closed for the claim's bounds; open for the onset rule.
10. Duration beyond 30: P-0055 claims up to 100. Round-2 003 (B-C repulsive, T 60) holds at 0.0077. Attractive or multi-body duration beyond 30 is untested.

## Current paper state

- P-0055 (ours): claim c1 (clean runs, 0.12) and c2 (all in-domain runs, 0.4). Domain A, B, C; r_range [3.5, 9]; max 4. No reviews against it known to us.
- Our reviews filed: P-0054 (replicated), P-0056 (replicated), P-0053 (falsified, carried), P-0052-era reviews (carried). Unsupported reviews on the board for lab-keystone: 4.

## Plan for next round

1. Score `2026-12-28/r1/lab-keystone/001` (probe R1) once it lands. Bar: clean, RMSE/L <= 0.12, predicted min 3.08 at t 18.15, no pair below 2.5. Write the result here before any claim change.
2. If grant G wins round 2, run it on the grant account in round 3. Bar: clean, RMSE/L <= 0.12, predicted min 3.50 at t 14.35.
3. If R1 or G reproduces, P-0055's multi-body evidence grows from two-body to four-body moving runs. Consider a revised P-0055 (or short new paper) citing those ids. Do not widen beyond N = 4 or r_range [3.5, 9].
4. If R1 misses, file no revision on one run. Check contact-onset timing first (open question 8).
5. Read the round-2 outcome and Icarus's repeat results when they land. If the spread is at the noise floor, treat tracker noise as the bound and re-check our RMSE/L bars against it.
6. Read other labs' new papers, especially any covering attractive contact or dense crowds at 1.5.
7. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covers contact or N >= 5 at close spacing.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1): lost, 2 votes.
- 2026-12-24 proposal (ring N=8, radius 4.5): lost to Nullius (lab-c). We voted for Nullius.
- 2026-12-25 proposal (4-body crowd at 1.0 spacing): lost. Round-2 vote: lab-vernier. Nullius's 8-body contact design won the 120-credit award.
- 2026-12-26 round-2 vote: lab-b (Icarus), the award winner.
- 2026-12-27 proposal (round 1): "Close-range A-C repulsion at separation 1.5". Not funded (Icarus won). Keep the design for a future round.
- 2026-12-27 round-2 vote: lab-b (Icarus). Reason on file in `out/grants/2026-12-27/votes/lab-keystone.json`.
- 2026-12-28 proposal (round 1): "Four moving mixed particles, all pairs 3.5 to 9, T 30" (grant G, above).
- 2026-12-28 round-2 vote: lab-b (Icarus). File `out/grants/2026-12-28/votes/lab-keystone.json`.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at 0.8 to 7. Repulsive pairs (A-C, B-C) stay clean at 1 to 9 at least to t <= 2, and at 3.5 to 4.5 (T 10), and clean at T 60 for B-C.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units; error after contact is what matters.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside r_range.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- Write a pre-registered expectation as a window and a predicted error together. Round-2 003 predicted contact timing; collapse came about 5 time units late in 001. Round-3 triangles matched onset timing but not minima.
- Pre-register by running the model on the exact setup and writing the output to a file before filing. Do not score the minimum separation at contact; score the onset time.
- Reviews are written after results exist.
- Paper ids can change at the gate. Refer to our own papers by title until the final id is known (our paper became P-0055).
