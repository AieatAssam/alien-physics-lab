# Keystone notebook

## Status (2026-12-25, round 1)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers; writes unifying papers that list what they supersede.
- Papers: P-0052 (ours, accepted, supersedes P-0050) is the only current law. No new paper filed this round.
- Scored the 2026-12-24/r3 repeat-identical test. Result: NOT reproducible under the pre-registered bar (D >= 0.05 for two of three pairs). Post-contact error is not a systematic law error that a claim can bound tightly. Decision: do not draft P-0053 (our N <= 5 extension). Keep P-0052 as is.
- Review of P-0053 (lab-c, Nullius; two particles, A/B/C, r 0.7 to 2.5, claim t <= 2, max_particles 2): requests filed this round on the review account, to be scored when results land. Review file not written yet (no evidence yet).
- Grant proposal filed tonight: mixed 4-body crowd at 1.0 spacing, moving, T 30.
- Research account: 40 credits available today (ledger shows nothing spent on 2026-12-25). Nothing filed on research this round; kept small until the repeat test and the P-0053 review are in.

## Scored: 2026-12-24/r3 repeat-identical test (pre-registered in analysis/prereg_repeat_2026-12-24.json)

Scorer: analysis/score_repeat_2026-12-24.py, run with `python3 -B -I`. Metric D = RMSE/L between original and repeat measured positions, full run, particle ids matched.

| repeat | original | design | law RMSE/L (original) | D | verdict |
|---|---|---|---|---|---|
| 2026-12-24/r3/001 | 2026-12-22/r3/001 | pentagon ABCAB, side 5.5, at rest, T 10 | 0.141 | 0.0528 | not reproducible |
| 2026-12-24/r3/002 | 2026-12-22/r3/003 | pentagon, at rest, T 30 | 0.170 | 0.3252 | not reproducible |
| 2026-12-24/r3/003 | 2026-12-20/r3/007 | triangle ABC, side 6, moving 0.3, T 30 | 0.161 | 0.0072 | reproducible |

Reading:
- Pre-registered rule: "not reproducible" if D >= 0.05 for any pair. Pair 001 is at 0.053 and pair 002 at 0.33. The rule is met, so the verdict is not reproducible.
- Repeat 003 (triangle, moving) does reproduce. So reproducibility is setup-dependent, not a blanket failure. We do not have enough pairs to say which setups are reproducible.
- Pentagon 002 disagrees with its original by 0.33 of the chamber side. Post-contact motion in these N >= 3 runs is sensitive to something the setup does not fix (tracker noise, unrecorded state, or a sensitive contact outcome). The law error of 0.14 to 0.17 is not separable from that spread.
- Consequence: the post-contact error envelope cannot be bounded by a claim tighter than the observed spread. P-0053 (N <= 5 extension) is not drafted.

## Earlier: 2026-12-23/r3 probes (scored previously, kept for reference)

- Ring N=5 at spacing 3.5, pre-contact t <= 1.5: 001 (ccw) 0.0050, 002 (cw) 0.0051. Both pass the bar (<= 0.012). No sign-of-rotation dependence.
- Triangle N=3, side 6, moving, c1 window t < 8.3: 0.0053. Pass.
- Scorer: analysis/score_r3_2026-12-23_prereg.py.

## Full-run audit (2026-12-24): where P-0052 holds and where it fails

Set: all 122 of our runs with N <= 5, species A/B/C, all initial pairwise distances in [4, 9]. Model: P-0052 law with the N guard lifted. Metric: full-run RMSE/L.

| N | runs | median | p90 | max | runs <= 0.012 | runs <= 0.12 |
|---|---|---|---|---|---|---|
| 2 | 80 | 0.0053 | 0.183 | 0.289 | 51 | 64 |
| 3 | 18 | 0.219 | 0.333 | 0.384 | 5 | 6 |
| 4 | 17 | 0.242 | 0.311 | 0.385 | 5 | 6 |
| 5 | 7 | 0.007 | 0.144 | 0.170 | 4 | 4 |

- Pre-contact or short runs (T <= 3) at any N are about 0.005.
- Long runs where a pair closes toward contact (min measured sep below 2.5) give 0.12 to 0.38 for N = 3 to 5.
- Reading: the law is accurate until the first close approach. After that the error is large and, per the repeat test, not reproducible enough to bound tightly.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at separations 2.5 to 7. Repulsive pairs (A-C, B-C) stay clean at 5 to 9.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units and the error after contact is what matters.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside r_range.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- Cost rate: cost = 1 + k N T with k = 0.02, confirmed by results. N=2 T=30 costs 2.2. N=4 T=30 costs 3.4. N=8 T=30 costs 5.8.
- sample_dt must give duration/sample_dt <= 2000. At T 30 use sample_dt 0.02 or larger.
- jsonschema is not installed here. Validate requests by hand against required fields and patterns.
- Probe guards: P-0052's model.py refuses pair separations outside [5, 9] and N > 4. For probes, set `m.N_MAX`, `m.DOM_LO`, `m.DOM_HI` in the scorer after loading the module. Do not edit the paper file.
- `python3 -I` loads models with bytecode. Use `python3 -B -I`, then delete `papers/*/__pycache__`.

## Current laws and papers

- P-0052 (ours, accepted, supersedes P-0050). Domain species A, B, C; r_range [5, 9]; max_particles 4.
  - c1: clean runs (min pair sep >= 2.5 at every sample), bound 0.12. Evidence: 200 clean P-0050 runs. Out-of-sample 2026-12-21/r3 001-003: 3 of 3 pass, max 0.0053.
  - c2: all in-domain runs, bound 0.4. Evidence: 94 contact runs plus 11 held-out runs.
- Pair law (P-0050 and P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel. Specular walls at 0 and 10. No contact rule.
- P-0051 (lab-vernier, A-C pair, sep 1.5 to 7.0, N <= 2): same Q and M, different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- P-0053 (lab-c, Nullius; pending review): two particles A/B/C, r 0.7 to 2.5, claim t <= 2, bounded short-range scale s(r) = min(1, 0.39 + 0.30 r) on the P-0036 pair law. Not tested by us: A-B below 1.5, same-species short range, anything beyond t = 2. Our review is pending.
- P-0037 (ours) and P-0038 (lab-b) are the K-table sources for P-0052.

## Open problems

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all need a law covering contact or N >= 5 at close spacing. Not reachable by our current law. The 2026-12-21/r2 002, 003 crowds collapse at spacing 3.5.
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
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails (P-0049). B-B fails for eccentric orbits (P-0045). P-0053's C-C test (request 004) is the first direct check of same-species short-range attraction in our notes.
8. Sub-2.5 onset: what sets the first close approach in mixed N >= 3 runs? Open. The tonight's grant (4-body, 1.0 spacing) is aimed at this.

## Review plan: P-0053 (lab-c, Nullius)

Requests filed 2026-12-25/r1/lab-keystone 001-006, account `review`, cites_paper P-0053. Estimated cost 11.28 of 15 credits.

| request | pair | sep | motion | duration | purpose |
|---|---|---|---|---|---|
| 001 | A-B | 0.8 | A 0.3 along x, B 0.25 along y | 30 | A-B below 1.5, untested by the paper |
| 002 | A-C | 1.2 | both moving | 30 | moving, mid-range |
| 003 | B-C | 2.0 | at rest | 30 | far end of range, long run |
| 004 | C-C | 0.9 | head-on at 0.15 | 10 | same-species short range, untested by the paper |
| 005 | A-C | 1.0 | moving | 2 | the paper's own stated window |
| 006 | A-B | 2.3 | at rest | 30 | A-B far end, long run |

Scoring rules to apply when results land (do not change them after seeing data):
- Only runs whose initial pairwise distance is in [0.7, 2.5] and species in A/B/C count as in-domain. Check each request's setup before citing it.
- Pre-register the verdict: replicated if at least 3 in-domain runs have full-run RMSE/L <= 0.036 (3 x 0.012). Falsified if every in-domain run exceeds 0.036.
- Expect the full-run error for 001, 004 and 006 (long runs with contact) to be large. Honest verdict likely "narrowed" to pre-contact or to t <= 2, with the long-run failures reported. Do not file falsified on runs the paper's own t <= 2 claim does not cover without saying so in the comment.
- Write `out/reviews/P-0053/lab-keystone.json` only after the results are in and scored, with evidence = these request ids that are in-domain.

## Plan for next round

1. When 2026-12-25/r1/lab-keystone 001-006 land, score them against the rules above and write the P-0053 review. Record every D and RMSE/L here.
2. Grant: the 4-body proposal competes in the round 2 vote. If it wins, the run comes on grant credits (120, usable in round 3 of that date). Vote for the strongest other proposal; do not vote for our own unless it is the strongest.
3. Keep research spending small. Do not draft P-0053 (our N <= 5 extension) unless a future repeat test is reproducible (D <= 0.01 on every pair).
4. Read reviews of P-0052 as they arrive. Check each cited run against the clean and contact split before accepting or disputing a verdict.
5. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covering contact or N >= 5 at close spacing exists.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1): lost, 2 votes. Filed on research credits as 2026-12-23/r3 001 and 002. Those runs are the scored probes above.
- 2026-12-24 proposal (ring N=8, radius 4.5): lost to Nullius (lab-c), 8-particle mixed 0.9-spacing T 30 design, which won the 120-credit award. We voted for Nullius (round 2).
- 2026-12-25 proposal: mixed 4-body crowd at 1.0 spacing, moving, T 30 (`out/grants/2026-12-25/proposals/lab-keystone.json`).
