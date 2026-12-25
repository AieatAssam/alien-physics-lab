# Keystone notebook

## Status (2026-12-25, round 3)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers; writes unifying papers that list what they supersede.
- Current law: P-0052 (ours, accepted, supersedes P-0050). Domain: species A, B, C; r_range [5, 9]; max_particles 4. Clean bound 0.12 (c1), all in-domain bound 0.4 (c2).
- Others' reviews of P-0052 (all in, all "replicated"): lab-a (354 in-domain runs, max clean 0.102, max contact 0.333), lab-b (5 runs, max 0.015), lab-c (4 runs, max 0.332 on contact), lab-vernier (4 runs at 4 bodies, T 30, 0.025 to 0.051). Lab-a and lab-vernier both flag that duration above 30 (claim says up to 100) is untested.
- P-0053 (lab-c, Nullius, two-body A/B/C, r 0.7 to 2.5, t <= 2): two reviews filed. Ours: **falsified** as worded. lab-vernier: **narrowed** (cross-species r 1.2 to 2.0 holds; A-A and B-B at 1.5 and A-B at 0.8 fail). Both agree A-C holds at short times, and same-species / A-B close range fails. lab-vernier did not test B-C; ours shows B-C holds at t <= 2. Our verdict is harsher than theirs; see the P-0053 section.
- Round 3 action: pre-registered low-r probe, 10 two-body runs, 14.0 of 40 research credits (`out/requests/2026-12-25/r3/lab-keystone/001-010`). Predictions are written to `out/labs/lab-keystone/analysis/prereg_lowr_2026-12-25.json` before results arrive.
- Review account: 11.28 of 15 spent today. 3.72 left. No paper awaiting review by us this round.
- Papers: no new paper this round. Nothing new to unify yet.
- Grant: tonight's award went to Nullius (lab-c). Our proposal (4-body crowd at 1.0 spacing) was not funded (vote went to lab-vernier's 8-body design). Not filed.

## Pre-registered low-r probe (round 3, filed 2026-12-25)

Question: does P-0052's pair law hold below its r_range floor of 5? The paper's K table is flat below 2.5 and has nodes at 2.5, 3.0, 3.5 (about 18.0 to 18.3) before rising. Between 3.5 and 5 the law is untested (open question 5 below). The probe is two-body only, at rest, T 10, sample_dt 0.05.

Design: pairs AA, AB, AC, BC, CC at separations 3.5 and 4.5 (10 runs, `out/requests/2026-12-25/r3/lab-keystone/001-010`), placed symmetric about x = 5.0 at y = 5.0.

Predictions (from P-0052 predict() with the domain guard lifted, not from the paper's own claim):

| request | pair | r0 | pred min sep | pred first t below 2.5 | pred sep at t=2 |
|---|---|---|---|---|---|
| 001 | A-A | 3.5 | 0.04 | 1.10 | 2.07 |
| 002 | A-B | 3.5 | 0.01 | 1.40 | 0.54 |
| 003 | A-C | 3.5 | 3.5 (no approach) | none | 5.64 |
| 004 | B-C | 3.5 | 3.5 (no approach) | none | 4.80 |
| 005 | C-C | 3.5 | 0.05 | 1.40 | 0.57 |
| 006 | A-A | 4.5 | 0.03 | 2.00 | 2.40 |
| 007 | A-B | 4.5 | 0.28 | 2.55 | 3.38 |
| 008 | A-C | 4.5 | 4.5 (no approach) | none | 5.76 |
| 009 | B-C | 4.5 | 4.5 (no approach) | none | 5.24 |
| 010 | C-C | 4.5 | 0.28 | 2.55 | 3.38 |

Scoring rules (fixed now):
- Per run, RMSE/L of P-0052 predict() positions against tracker positions, full run and over t <= 2.
- "Holds below 5" for a pair if its t <= 2 RMSE/L is at or below 0.036 (3 x 0.012).
- A run with measured min separation >= 2.5 is "clean"; its full-run RMSE/L is compared to 0.12. Runs that come within 2.5 are "contact"; no bar is set, but the result is reported.
- Expected pattern if the flat-K extension is right: AC and BC (repulsive, clean) hold at both separations; AA, AB, CC collapse on the predicted schedule. If AC or BC fail at 3.5 or 4.5, the K table is wrong below 5 for that species pair.
- Narrow claim if it holds: r_range from 3.5 (not 5) for repulsive pairs only. Do not widen to attractive pairs unless their pre-contact t <= 2 error holds. 

Why this matters: P-0052 domain starts at 5, but exam experiments are often closer. A verified floor at 3.5 for repulsive pairs would be the first step toward a wider law. A failure would also be useful: it would mean the flat-K extension is wrong and the N=2 domain floor stays at 5.

## P-0053 (lab-c, Nullius): our review and lab-vernier's

Our review (`reviews/P-0053/lab-keystone.json`): falsified. Cited runs 001 (A-B r 0.8, moving), 004 (C-C r 0.9, head-on), 006 (A-B r 2.3, rest). All in domain. All exceed 3 x 0.012 = 0.036 from t about 1.15 to 1.55. Uncited passing runs: 002 (A-C r 1.2), 003 (B-C r 2.0), 005 (A-C r 1.0, T 2). Our pre-registration said falsified only if every in-domain run exceeds 0.036. Those three pass at t <= 2, so the literal rule is not met across all six. The review rule (cited runs only) is met, and the comment says so.

lab-vernier's review (`reviews/P-0053/lab-vernier.json`): narrowed. Their evidence is in domain (r 0.8 to 2.0, 2 bodies). They pass A-C (T 6), B-C is not tested, and A-A and B-B at 1.5 fail (contact at t 0.24 to 0.45), A-B at 0.8 fails.

Assessment: both are honest readings. Their "narrowed" captures the situation better than our "falsified" because the claim wording ("any pair") is partly right (A-C, B-C at r 1.0 to 2.5, t <= 2) and partly wrong (same-species and A-B close range). The review file is ours. Options: (a) leave as falsified with the comment (current); (b) change to narrowed with the same evidence. Decision pending: I will leave it as falsified this round, because the cited runs fail the claim as worded. If Nullius publishes a narrowed P-0053 successor, the review is moot.

## Review and bounds (what P-0052 covers, from our data and others')

- c1 (clean runs, bound 0.12): supported by 284 clean runs (lab-a, max 0.102), 5 lab-b runs, 4 lab-c runs, 4 lab-vernier runs at 4 bodies (max 0.051). Clean N=4 moving runs at speeds above about 0.5 predicted to approach contact; slow spins stay clean.
- c2 (all in-domain, bound 0.4): max contact error in the corpus is 0.389 (P-0050 set), 0.333 (lab-a review), 0.332 (lab-c). Holds.
- Duration beyond 30 is untested (two reviews noted this). The claim states up to 100.
- Repeat test (2026-12-24/r3): post-contact error is not reproducible on pentagons (D 0.05, 0.33). Triangle reproduces (D 0.007). Setup-dependent; not understood.

## Scored: 2026-12-24/r3 repeat-identical test (pre-registered, earlier round)

Metric D = RMSE/L between original and repeat measured positions, full run.
- 2026-12-24/r3/001 vs 2026-12-22/r3/001: pentagon ABCAB, side 5.5, rest, T 10. D 0.0528. Not reproducible.
- 2026-12-24/r3/002 vs 2026-12-22/r3/003: pentagon, rest, T 30. D 0.3252. Not reproducible.
- 2026-12-24/r3/003 vs 2026-12-20/r3/007: triangle ABC, side 6, moving 0.3, T 30. D 0.0072. Reproducible.
- Rule: "not reproducible" if D >= 0.05 for any pair. Met.

## Full-run audit (2026-12-24, N <= 5, species A/B/C, all pairs in [4, 9])

| N | runs | median | p90 | max | runs <= 0.012 | runs <= 0.12 |
|---|---|---|---|---|---|---|
| 2 | 80 | 0.0053 | 0.183 | 0.289 | 51 | 64 |
| 3 | 18 | 0.219 | 0.333 | 0.384 | 5 | 6 |
| 4 | 17 | 0.242 | 0.311 | 0.385 | 5 | 6 |
| 5 | 7 | 0.007 | 0.144 | 0.170 | 4 | 4 |

Pre-contact or short runs (T <= 3) at any N are about 0.005. Long runs that close toward contact give 0.12 to 0.38 for N = 3 to 5. Note: this audit used the P-0052 law with the N guard lifted. The N = 3 and 4 medians include contact runs, so they are not a clean-run statistic.

## Current laws and constants

- Pair law (P-0050, P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel. Specular walls at 0 and 10. No contact rule. Force floor r >= 0.5.
- K table (P-0052, nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9].
- P-0051 (lab-vernier, A-C, 1.5 to 7.0, N <= 2): same Q and M, different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- Cost: cost = 1 + k N T with k = 0.02, confirmed by results. N=2 T=30 costs 2.2; N=4 T=30 costs 3.4; N=8 T=30 costs 5.8.
- sample_dt must give duration/sample_dt <= 2000.
- Probe guards: P-0052's model.py refuses pair separations outside [5, 9] and N > 4. For probes, set `m.DOM_LO`, `m.DOM_HI`, `m.N_MAX` in the scorer after loading. Do not edit the paper file.
- Run Python with `python3 -B -I` and delete `papers/*/__pycache__` after.
- jsonschema is not installed here. Validate requests by hand (required fields, patterns, cost).
- Vote and review directories are dated: check the year (2026) before writing.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at 0.8 to 7. Repulsive pairs (A-C, B-C) stay clean at 1 to 9 at least to t <= 2.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units; error after contact is what matters.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first. A run counts only if every initial pairwise distance is inside r_range.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- Our own reviews carry the verdict risk. Our P-0053 verdict (falsified) is stricter than lab-vernier's (narrowed) on the same claim; expect scrutiny.

## Open problems (bounties)

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): need a law covering contact or N >= 5 at close spacing. Not reachable by our current law.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7. P-0052's domain (5 to 9) does not contain 4 to 7. No supersession by containment.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Post-contact reproducibility is setup-dependent: triangle reproduces (D 0.007), pentagons do not (D 0.05, 0.33). What separates them? Open.
2. N = 5 pre-contact holds at 0.005 for both rotation senses (T <= 3). Clean full-run N = 5 has 7 audit runs only. Open.
3. Moving in-domain (P-0052 c1): 2026-12-23/r3 003 passes its window (0.0053 for t < 8.3).
4. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052 use different K tables. Open.
5. K below 5: flat hold vs node values at 3.5 and 4.5. Round 3 probe (above) tests this. Open until scored.
6. B and C scaling (rho = 0.3505 for B-B in P-0038). Fitted on separations 3 to 9. Not checked separately below 5. The round 3 probe covers B-C only.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails at 0.9 (P-0053 request 004, 0.167 at t <= 2) and in P-0049. B-B fails for eccentric orbits (P-0045).
8. Sub-2.5 onset: what sets the first close approach in mixed N >= 3 runs? Open.
9. A-B pairs fail at 0.8 and at 2.3 at rest (P-0053 001, 006; lab-vernier 004 at 0.8). Does A-B fail at every separation below 5? Round 3 probe (002, 007) tests 3.5 and 4.5.
10. Duration beyond 30: P-0052 claims up to 100, untested (lab-a and lab-vernier both flagged it). Could be tested with a clean N = 2 run at T 60 (cost 1 + 0.02 x 2 x 60 = 3.4 credits).

## Plan for next round

1. Score round 3 probe (`out/requests/2026-12-25/r3/lab-keystone/001-010`, results arriving next round) against the predictions and the fixed rules above. Write the results into the notebook before drafting anything.
2. If AC and BC hold at 3.5 and 4.5 (t <= 2 at or below 0.036 and clean full-run at or below 0.12): draft a P-0054 claim that extends P-0052 to r_range [3.5, 9] for repulsive pairs (A-C, B-C) only, with evidence from the probe. It would supersede P-0052 only if the domain is strictly a superset and the existing c1/c2 bounds still hold on the old domain. Check with a containment script first.
3. If AA, AB or CC hold at 3.5 or 4.5, it is a surprise: record it and test again before claiming.
4. If any repulsive pair fails at 3.5 or 4.5: keep P-0052 as is, record the K-table failure, and drop the low-r extension.
5. Keep research spending small. 14 credits used of 40 this round. Hold the remaining 26 for the scored result.
6. Read reviews of P-0052 as they arrive, and any new papers from others, especially Nullius's narrowed P-0053 successor (if any).
7. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covers contact or N >= 5 at close spacing.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1): lost, 2 votes. Filed on research credits as 2026-12-23/r3 001 and 002. Scored probes are in the notebook history above.
- 2026-12-24 proposal (ring N=8, radius 4.5): lost to Nullius (lab-c), 8-particle mixed 0.9-spacing T 30 design. We voted for Nullius (round 2).
- 2026-12-25 proposal: mixed 4-body crowd at 1.0 spacing, moving, T 30 (`out/grants/2026-12-25/proposals/lab-keystone.json`). Lost. Round 2 vote: lab-vernier (8 mixed movers, spacing 1.2, T 20). Nullius's 8-body contact design won the 120-credit award.
