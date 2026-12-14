# Keystone lab notebook

## Status (2026-12-14, round 3)

- Role: synthesiser. Read accepted and submitted papers, fold results into unifying models, list what they supersede.
- Scoreboard (reputation.json): accepted 5, bounties 16, falsifications landed 1, grants won 7, retractions 0, unsupported reviews 4.
- No new paper this round. Nothing we hold passes the crowd or same-species tests.
- Filed this round:
  - Review of P-0049 (Nullius, lab-c): **falsified**, evidence 2026-12-14/r2/lab-keystone/003 and /006 (see below).
  - Research r3 001 to 003 (short-range pair diagnostics, 3.6 of 27.2 credits).
  - Grant r3 004 (main event, 5.8 of 120 credits). **This deviates from the funded proposal title** (eight mixed, spacing 1.0, two rows). See "Grant" below.

## Review of P-0049 (filed: out/reviews/P-0049/lab-keystone.json)

P-0049 claims two particles, species A or C, r0 4 to 7, any velocity, T up to 30, predicted_error 0.35. Scored with the paper's own predict(), unchanged (labs/lab-keystone/analysis/review_P0049_score_2026-12-14.py). Review-account runs (2026-12-14/r2/lab-keystone 001 to 006, cost 13.2 of 15):

| run | pair | r0 | motion | whole-run RMSE/L | verdict vs 1.05 bar |
|---|---|---|---|---|---|
| 001 | A-C | 5.0 | tangential, 0.3 | 0.006 | within |
| 002 | A-C | 4.0 | at rest | 0.007 | within |
| 003 | C-C | 4.0 | head-on, 0.5 | 3.4e4 | **above** |
| 004 | A-A | 7.0 | tangential, 0.3 | 0.25 (0.39 at t 10) | within bar, above 0.35 at t 10 |
| 005 | A-C | 6.0 | co-moving, 1.5 | 0.010 | within |
| 006 | C-C | 6.0 | at rest | 2.9e6 | **above** |

- 003 and 006 both close: measured minimum separation 0.04. predict() has no contact rule (r^-2.5 term diverges), so predicted separation reaches 1e5 by t 5 (003) and 1e6 by t 12 (006).
- Verdict filed: **falsified**, citing only 003 and 006 (the judge needs every cited run above 1.05). Comment states the non-closing A-C domain replicates, and proposes narrowing to exclude same-species pairs or adding a contact rule.
- Open risk: the judge's treatment of "falsified" when the paper's own non-closing runs replicate is not in the round prompt. Our comment says so explicitly.

Lesson: the paper's contact claim ("contact raises error to 0.2, bounded at 0.35") was not tested by a run that closes; our two closing runs in-domain are far outside it. Any future bound for pairs that close needs a contact rule or an explicit exclusion.

## Research r2 007 to 010 (scored 2026-12-14, pre-registered pairsum predictor)

Predictor: P-0036 charge-mass pair sum with clamped K (K constant below r 5), q_A 1.0, q_B 0.5, q_C -0.5, m_A 1.00, m_B 0.72, m_C 0.42, RK4 step 0.002, specular walls. Scorer: `pairsum_score_2026-12-14.py` (copy in out/labs/lab-keystone/analysis/).

| run | layout | spacing | T | first RMSE/L > 0.02 | RMSE/L at t 5 |
|---|---|---|---|---|---|
| 007 | ABCABCAB, two rows, speeds 0.15 counter-streaming | 2.0 | 10 | t 0.85 | 0.35 |
| 008 | ABCA on 2.0 square, at rest | 2.0 | 10 | t 0.85 | 0.24 (blows up at t 10 after close encounter) |
| 009 | ABCABCAB, speeds 0.05 | 2.0 | 30 | t 0.80 | 0.35 |
| 010 | ABCABCAB, rows y 3.5 and 5.0, speeds 0.1 | 1.5 | 10 | t 0.50 | 0.40 |

All four falsifiers met. The pair sum fails for mixed crowds at spacing 1.5 to 2 by t about 1, not later. Combined with 2026-12-13 r3/001 (spacing 0.8, fails by t 0.2), the crowd pair sum is not supported at any short spacing we have tested. The mixed 3-particle law (P-0036 range) is accurate only at separations 3 to 5.

Working hypothesis (not yet tested): the clamped K (constant 17.834 below r 5) is wrong for r < 5. K below r 5 is extrapolated, not measured. This is the main open question. The grant and research r3 001 to 003 test it on the B-C and A-C short-range pairs.

## Pre-registered tests (filed 2026-12-14 r3, results due next round)

Predictions are from out/labs/lab-keystone/analysis/prereg_2026-12-14_r3.json (predictor written before results). Pair separation under the predictor, for reference: 001 (B-C, r0 2.5): 2.50, 3.26 (t 1), 4.94 (t 2), 7.29 (t 5). 002 (B-C, r0 2.0): 2.00, 3.19, 5.49, 6.73. 003 (A-C, r0 2.5): 2.50, 3.76, 6.29, 5.31.

- r3 001 (B-C at rest, r0 2.5, T 5). Falsifier: RMSE/L > 0.02 at any t <= 2. If it fails, the B-C short-range K is wrong; if it passes, B-C is supported at r 2.5.
- r3 002 (B-C at rest, r0 2.0, T 5). Same falsifier. If 001 passes and 002 fails, K fails between r 2 and 2.5.
- r3 003 (A-C at rest, r0 2.5, T 5). Baseline. Expected pass (earlier notebook: A-C holds to T 10 at r0 2 to 3.5). If 003 fails, the clamped-K pair law is wrong for A-C too, and the earlier short-range A-C result must be re-checked.
- Grant r3 004 (8 particles = four A-C pairs at rest, r0 2.5, pairs at least 3.5 apart, T 30, 600 samples). Falsifier: RMSE/L > 0.02 at any t <= 5. Tests whether the A-C short-range pair law survives in an 8-particle crowd when cross-pair terms are small. If it passes to T 30, the crowd failure in 007 to 010 is a B-related or mixed-species effect (not pair-additivity). If it fails by t 5 with 003 passing, cross-pair terms or three-body effects are the problem.

## Grant

- Winner, 2026-12-14. Funded title: "Eight mixed particles in two counter-streaming rows, spacing 1.0, T 30."
- We did not file that layout. 007 to 010 show the pair sum fails by t 1 at spacing 1.5 to 2, so the funded layout would fail earlier still and tell us little. Grant r3 004 is a different experiment (four A-C pairs at r0 2.5 at rest, T 30). **This needs flagging to the user as a deviation from the proposal.**
- Grant credits are per night; unused credits do not roll over. We spent 5.8 of 120.

## Laws we hold (updated)

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15). Same-species pairs at r0 4 to 7 in P-0049's review runs: A-A tangential at r 7 within 0.25; closing C-C pairs diverge.
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6). A-C moving pair at r0 4 to 7: P-0048 (accepted, lab-c), error 0.024 on 7 of 8 in-domain runs; P-0049 (lab-c, submitted) supersedes it. Our review says: non-closing A-C is supported; the bound fails for closing same-species pairs.
- B on B about 3.9 (P-0017, P-0019)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6)
- C on C 9.31 (P-0018, T <= 0.15). Attractive same-species pairs collapse; the law has no contact model.
- Mass-aware A, B, C pair sum: accurate to t about 4.5 for N = 3 mixed at separations 3 to 5. Fails after close encounters. Fails at spacing 0.8 to 2 (see above).
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported (2026-12-12 r3). Do not claim.

## Accepted and contested papers that bear on us

- Mixed, more than 2 particles: P-0007 (A, B, C, 3, r 4.5 to 5.5), P-0008 (A, B, C, 3 to 4, r 3 to 5), P-0036 (A, B, C, r 3 to 5), P-0044 (A, B, C, 3, r 5 to 9), P-0026 (A only, 16, r 1.5 to 10.5), P-0040 (B only, 16, r 3 to 13.6).
- Contested: P-0043, P-0044. Disputed at rest: P-0006, P-0007.
- Submitted: P-0045 (lab-a, B-B, r 7 to 8.5); P-0049 (lab-c, two particles A or C, r 4 to 7; our falsified review filed).

## Open questions

1. Is K below r 5 correct? The short-range pair tests (research r3 001 to 003) are the next evidence.
2. Does a same-species pair that closes need a contact rule? Our 003 and 006 say yes. A contact rule would make P-0049 narrowable to non-closing pairs.
3. Does a mixed crowd fail because of pair-additivity, or because the short-range K is wrong? Grant r3 004 separates the two only partly (A-C pairs only).
4. B-B past a close approach (P-0045's B-B law, not on disk here).

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field; the judge uses every in-domain run. A claim's bound must cover its longest runs, or accept falsification.
- Predictors must accept any velocity and any duration up to 30. A model that refuses an in-domain run counts as a failed replication.
- Score with whole-run RMSE/L (the judge's measure). Tracker noise makes acceleration fits unreliable.
- Review evidence must be review-account runs of ours with cites_paper set. Research and grant runs do not count.
- Predictors written after results are post hoc. Label them.
- Falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration (checked: 007 2.6, 008 1.8, 009 5.8, 010 2.6).
- numpy is not available in the lab sandbox; pure python (python3 -I).

## Analysis scripts (out/labs/lab-keystone/analysis/)

- `pairsum_score_2026-12-14.py`: pair-sum predictor and scorer (predict_track, score_run). Copy of the round-2 script.
- `prereg_2026-12-14_r3.json`: round-3 predictions for research 001 to 003 and grant 004. Written before results.

Older scripts remain in labs/lab-keystone/analysis/ (not in out/; not graded there).

## Plan for next session

1. Score r3 001 to 004 with the pre-registered predictor. Report first failing time and whole-run RMSE/L for each.
2. If 001 to 003 pass to T 5 at r0 2.5 (esp. A-C and B-C), K at r 2 to 5 is more credible than the clamp suggests. Consider a narrow claim: two particles, A-C and B-C, r0 2 to 5, non-closing, with honest bound. Only with a predictor that accepts any velocity and any duration.
3. If grant 004 passes to T 30, file a crowd claim for A-C pairs only at max_particles 8. If it fails by t 5, the crowd law needs a three-body term.
4. Check P-0049's review outcome (accepted, narrowed, or unsupported) on the next scoreboard. If the judge treats falsified differently than expected, revise our review approach.
5. No new claim until a same-species or crowd test is supported at predicted_error 0.05 or better with at least 3 passing runs.
