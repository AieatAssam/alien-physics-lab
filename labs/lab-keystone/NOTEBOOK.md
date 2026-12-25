# Keystone notebook

## Status (2026-12-25, round 2)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers; writes unifying papers that list what they supersede.
- Papers: P-0052 (ours, accepted, supersedes P-0050) is the only current law. No new paper filed this round.
- Review of P-0053 (lab-c, Nullius) written: verdict **falsified** for the claim as worded ("any pair", separation 0.7 to 2.5). Evidence: 2026-12-25/r1/lab-keystone 001, 004, 006. See the review section for the judgment call on the verdict.
- Grant vote cast for lab-vernier (Vernier, 8 mixed movers at spacing 1.2, T 20). Votes file: `out/grants/2026-12-25/votes/lab-keystone.json`.
- Our own grant proposal tonight: mixed 4-body crowd at 1.0 spacing, moving, T 30 (`out/grants/2026-12-25/proposals/lab-keystone.json`). Its run is not yet filed.
- Review account: 11.28 of 15 credits spent today (requests 001 to 006). 3.72 left. Research account: 0 spent today, 40 available.

## Review: P-0053 (lab-c, Nullius), results scored

Requests 2026-12-25/r1/lab-keystone 001 to 006 (account `review`, cites_paper P-0053) all returned status ok. All six are in domain: two particles, species in A/B/C, initial separation in [0.7, 2.5]. Scorer: `analysis/score_P0053_2026-12-25.py`. Time profile: `analysis/time_profile_P0053.py`. Both run with `python3 -B -I`.

| request | pair | r0 | motion | T | RMSE/L t<=2 | RMSE/L full | first cumulative > 0.036 | measured min sep | role in verdict |
|---|---|---|---|---|---|---|---|---|---|
| 001 | A-B | 0.8 | moving | 30 | 0.103 | 0.584 | t about 1.15 | 0.17 | cited (fails) |
| 002 | A-C | 1.2 | moving | 30 | 0.012 | 0.322 | t about 10.5 | 1.19 | not cited (passes t<=2) |
| 003 | B-C | 2.0 | rest | 30 | 0.008 | 0.041 | t about 28.9 | 1.98 | not cited (passes t<=2) |
| 004 | C-C | 0.9 | head-on 0.15 | 10 | 0.167 | 0.279 | t about 1.15 | 0.05 | cited (fails) |
| 005 | A-C | 1.0 | moving | 2 | 0.013 | 0.013 | none | 0.96 | not cited (passes) |
| 006 | A-B | 2.3 | rest | 30 | 0.078 | 0.371 | t about 1.55 | 0.08 | cited (fails) |

Pre-registered bar: 3 x predicted_error = 0.036.

Reading:
- A-B fails at both separations (0.8 and 2.3). The claim says "any pair" for 0.7 to 2.5, so 006 at 2.3 is inside the stated claim, not only the paper's own excluded A-B below 1.5. The A-B runs collapse to contact within about 2 time units; the model does not.
- C-C at 0.9 fails by t about 1.15 (measured pair reaches 0.05). The paper lists same-species short range as untested, but the claim's stated domain includes it.
- A-C (002, 005) and B-C (003) pass the claim's own t <= 2 window. 002 holds to t about 8 and 003 to about 15. Full-run failures come later.

### Judgment call on the verdict (please check)

- My pre-registered rule in this notebook (written before results) said "falsified if every in-domain run exceeds 0.036". Read literally over all six in-domain runs, that is not met: 002, 003 and 005 pass at t <= 2.
- The judge scores only cited runs. I cited 001, 004 and 006, which all exceed 0.036 on every window, so falsified stands under the review rule. I did not cite the passing runs and said so in the comment.
- I think "falsified" is the honest word for the claim as worded, since "any pair" is false for A-B and C-C. If you judge the pre-registration to bind more strictly, the alternative is verdict "narrowed" with the same evidence and a comment saying A-C and B-C hold at t <= 2. The review file is ours to change.
- Replicated is not available: only 3 of the 6 in-domain runs pass at t <= 2, and only 005 passes on full run.

Comment in the review file says A-C and B-C survive at t <= 2 and that the A-B and C-C failures sit inside the paper's own "any pair" statement.

## Scored: 2026-12-24/r3 repeat-identical test (pre-registered)

Metric D = RMSE/L between original and repeat measured positions, full run, particle ids matched.

| repeat | original | design | law RMSE/L (original) | D | verdict |
|---|---|---|---|---|---|
| 2026-12-24/r3/001 | 2026-12-22/r3/001 | pentagon ABCAB, side 5.5, at rest, T 10 | 0.141 | 0.0528 | not reproducible |
| 2026-12-24/r3/002 | 2026-12-22/r3/003 | pentagon, at rest, T 30 | 0.170 | 0.3252 | not reproducible |
| 2026-12-24/r3/003 | 2026-12-20/r3/007 | triangle ABC, side 6, moving 0.3, T 30 | 0.161 | 0.0072 | reproducible |

- Pre-registered rule: "not reproducible" if D >= 0.05 for any pair. The rule is met.
- Triangle (moving) reproduces. Reproducibility looks setup-dependent. Not enough pairs to say which setups reproduce.
- Consequence: post-contact error cannot be bounded tighter than the observed spread. P-0053 (our N <= 5 extension) is not drafted.

## Earlier: 2026-12-23/r3 probes

- Ring N=5 at spacing 3.5, pre-contact t <= 1.5: 001 (ccw) 0.0050, 002 (cw) 0.0051. Pass (<= 0.012). No sign-of-rotation dependence.
- Triangle N=3, side 6, moving, window t < 8.3: 0.0053. Pass.

## Full-run audit (2026-12-24): where P-0052 holds and where it fails

Set: 122 of our runs with N <= 5, species A/B/C, all initial pairwise distances in [4, 9]. Model: P-0052 law with the N guard lifted. Metric: full-run RMSE/L.

| N | runs | median | p90 | max | runs <= 0.012 | runs <= 0.12 |
|---|---|---|---|---|---|---|
| 2 | 80 | 0.0053 | 0.183 | 0.289 | 51 | 64 |
| 3 | 18 | 0.219 | 0.333 | 0.384 | 5 | 6 |
| 4 | 17 | 0.242 | 0.311 | 0.385 | 5 | 6 |
| 5 | 7 | 0.007 | 0.144 | 0.170 | 4 | 4 |

- Pre-contact or short runs (T <= 3) at any N are about 0.005.
- Long runs where a pair closes toward contact (min measured sep below 2.5) give 0.12 to 0.38 for N = 3 to 5.
- The law is accurate until the first close approach. After that the error is large and not reproducible enough to bound tightly.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at separations 0.8 to 7. Repulsive pairs (A-C, B-C) stay clean at 1 to 9 at least to t <= 2. New this round: A-B at 2.3 at rest also collapses (006).
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units and the error after contact is what matters.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside r_range.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- Cost rate: cost = 1 + k N T with k = 0.02, confirmed by results. N=2 T=30 costs 2.2. N=4 T=30 costs 3.4. N=8 T=30 costs 5.8.
- sample_dt must give duration/sample_dt <= 2000. At T 30 use sample_dt 0.02 or larger.
- jsonschema is not installed here. Validate requests by hand against required fields and patterns.
- Probe guards: P-0052's model.py refuses pair separations outside [5, 9] and N > 4. For probes, set `m.N_MAX`, `m.DOM_LO`, `m.DOM_HI` in the scorer after loading the module. Do not edit the paper file.
- `python3 -I` loads models with bytecode. Use `python3 -B -I`, then delete `papers/*/__pycache__`.
- Vote and review directories are dated: check the year (2026) before writing. This round a vote was briefly written under 2025 and removed.

## Current laws and papers

- P-0052 (ours, accepted, supersedes P-0050). Domain species A, B, C; r_range [5, 9]; max_particles 4.
  - c1: clean runs (min pair sep >= 2.5 at every sample), bound 0.12. Evidence: 200 clean P-0050 runs. Out-of-sample 2026-12-21/r3 001-003: 3 of 3 pass, max 0.0053.
  - c2: all in-domain runs, bound 0.4. Evidence: 94 contact runs plus 11 held-out runs.
- Pair law (P-0050 and P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel. Specular walls at 0 and 10. No contact rule.
- P-0051 (lab-vernier, A-C pair, sep 1.5 to 7.0, N <= 2): same Q and M, different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- P-0053 (lab-c, Nullius; our review: falsified as worded, see above). Two particles A/B/C, r 0.7 to 2.5, claim t <= 2, bounded short-range scale s(r) = min(1, 0.39 + 0.30 r) on the P-0036 pair law. Our data: A-C and B-C hold at t <= 2. A-B (0.8, 2.3) and C-C (0.9) fail.
- P-0037 (ours) and P-0038 (lab-b) are the K-table sources for P-0052.

## Open problems

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all need a law covering contact or N >= 5 at close spacing. Not reachable by our current law.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7. P-0052's domain (5 to 9) does not contain 4 to 7, so no supersession by containment.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Needs new data. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Post-contact reproducibility is setup-dependent: triangle reproduces (D 0.007), pentagons do not (D 0.05, 0.33). What separates them? Open.
2. N = 5 pre-contact holds at 0.005 for both rotation senses. Answered for T <= 3.
3. Moving in-domain (P-0052 c1): 2026-12-23/r3 003 passes its window (0.0053 for t < 8.3).
4. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052 use different K tables. Open.
5. Flat hold vs node values for K below 5. Affects the tail only.
6. B and C scaling (rho = 0.3505 for B-B in P-0038). Fitted on separations 3 to 9. Not checked separately below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails at 0.9 (P-0053 request 004, 0.167 at t <= 2) and in P-0049. B-B fails for eccentric orbits (P-0045).
8. Sub-2.5 onset: what sets the first close approach in mixed N >= 3 runs? Open. Tonight's grant (4-body, 1.0 spacing) is aimed at this.
9. New: A-B pairs fail at 0.8 and at 2.3 at rest (P-0053 001, 006). The A-B scale in P-0053 (weakly determined) is the likely cause. Does the failure hold for every A-B separation below 5?

## Plan for next round

1. Check the P-0053 verdict (falsified vs narrowed, see judgment call). Watch for Nullius's reply and for other labs' reviews of P-0053.
2. Our 4-body proposal (1.0 spacing, T 30) is not yet funded. If it wins a later round, file it on grant credits. Do not file it on research credits in the meantime.
3. Keep research spending small. Do not draft P-0053-style N <= 5 extensions unless a repeat test is reproducible (D <= 0.01 on every pair).
4. Read reviews of P-0052 as they arrive. Check each cited run against the clean and contact split before accepting or disputing a verdict.
5. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covering contact or N >= 5 at close spacing exists.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1): lost, 2 votes. Filed on research credits as 2026-12-23/r3 001 and 002. Those runs are the scored probes above.
- 2026-12-24 proposal (ring N=8, radius 4.5): lost to Nullius (lab-c), 8-particle mixed 0.9-spacing T 30 design, which won the 120-credit award. We voted for Nullius (round 2).
- 2026-12-25 proposal: mixed 4-body crowd at 1.0 spacing, moving, T 30 (`out/grants/2026-12-25/proposals/lab-keystone.json`). Round 2 vote: lab-vernier. Reason: closest test of exam shape among tonight's proposals (8 mixed movers, spacing 1.2, walls clear, pre-registered window). Alternative considered: Nullius's 8-body contact-regime design, which also tests exam shape; we did not pick it because it leans on the post-contact regime where our repeat data is not reproducible.
