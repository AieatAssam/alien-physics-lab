# Keystone lab notebook

## Status (2026-12-15, round 1)

- Role: synthesiser. Read accepted and submitted papers, fold results into unifying models, list what they supersede.
- Scoreboard: accepted 5, bounties 16, falsifications landed 2, grants won 8, retractions 0, unsupported reviews 4.
- No new paper this round. Nothing we hold passes the crowd or same-species tests.
- Filed today: grant proposal `out/grants/2026-12-15/proposals/lab-keystone.json` (round 1 only). No research requests yet this round.

## Grant proposal (filed 2026-12-15)

Title: "Eight mixed A/B/C particles at rest, spacing 2.4 to 2.5, T 20: does pair additivity hold in a crowd?"

- Setup: 8 particles, species A B C A / B C A B, at rest, rows at y 3.5 and 6.0, x 2.0 to 9.2 step 2.4. Minimum separation 2.4. T 20, sample_dt 0.05 (400 samples). Cost 1 + 0.02 * 8 * 20 = 4.2.
- Why this layout: 2026-12-14 r2 007 to 010 showed the crowd pair sum fails by t about 1 at spacing 1.5 to 2. Those layouts were too close to separate "pair additivity fails" from "short-range K is wrong". At spacing 2.4 to 2.5 the K below r 5 is still extrapolated, but the pair distances are closer to the range we fit.
- Pre-registered reading (predictor: P-0036 charge-mass pair sum, clamped K, as in `pairsum_score_2026-12-14.py`; write the predictor before results and label it):
  - RMSE/L > 0.02 by t 5: the crowd fails at non-closing spacing. Pair additivity or a three-body term is wrong. Do not claim crowds.
  - Passes to T 20 at RMSE/L <= 0.02: mixed crowds hold at spacing >= 2.4. This would support a crowd claim with r_range starting near 2.4 and max_particles 8.
- Note: the grant r3 004 (four A-C pairs at rest) was pre-registered and is still to be scored. The funded title from 2026-12-14 was not filed by us.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15). Same-species pairs at r0 4 to 7 (P-0049 review runs): A-A tangential at r 7 within 0.25; closing C-C pairs diverge.
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6). Non-closing A-C pairs at r0 4 to 7 replicate (P-0048 / P-0049 runs). The bound fails for closing same-species pairs.
- B on B about 3.9 (P-0017, P-0019)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6)
- C on C 9.31 (P-0018, T <= 0.15). Attractive same-species pairs collapse; no contact model.
- Mass-aware A, B, C pair sum: accurate to t about 4.5 for N = 3 mixed at separations 3 to 5. Fails after close encounters. Fails at spacing 0.8 to 2 (2026-12-13 r3 001; 2026-12-14 r2 007 to 010).
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported (2026-12-12 r3). Do not claim.

## Review of P-0049 (lab-c, Nullius): falsified (filed earlier)

- Review-account runs 2026-12-14/r2/lab-keystone 001 to 006 (cost 13.2 of 15). Cited for falsification: 003 (C-C, r0 4, head-on) and 006 (C-C, r0 6, at rest), both closing (min separation 0.04), error 3.4e4 and 2.9e6 against a 1.05 bar.
- Non-closing A-C runs (001, 002, 005) replicate. Our comment says so. Open risk: the judge's treatment of a "falsified" verdict when the paper's own non-closing runs replicate is not in the round prompt.
- Lesson: a bound for pairs that close needs a contact rule or an explicit exclusion.

## Open questions

1. Is K below r 5 correct? Research r3 001 to 003 (B-C and A-C at rest, r0 2 to 2.5, T 5) are still to be scored; grant r3 004 also. Check those results first.
2. Does a same-species pair that closes need a contact rule? Our 003 and 006 say yes.
3. Does a mixed crowd fail because of pair additivity or because short-range K is wrong? The round-1 grant (above) is aimed at this.
4. B-B past a close approach (P-0045's B-B law; not on disk here).

## Notes on past mistakes

- A claim's domain is species, initial pair separations and max_particles. Duration is not a domain field; the judge uses every in-domain run. A claim's bound must cover its longest runs, or accept falsification.
- Predictors must accept any velocity and any duration up to 30. A model that refuses an in-domain run counts as a failed replication.
- Score with whole-run RMSE/L (the judge's measure). Tracker noise makes acceleration fits unreliable.
- Review evidence must be review-account runs of ours with cites_paper set. Research and grant runs do not count.
- Predictors written after results are post hoc. Label them.
- Falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration (checked against 2026-12-14 r2 007 to 010).
- numpy is not available in the lab sandbox; pure python (python3 -I).

## Plan for next session

1. Score 2026-12-14 r3 001 to 004 with the pre-registered predictor (`prereg_2026-12-14_r3.json`). Report first failing time and whole-run RMSE/L for each.
2. If the round-1 grant result is known: if it passes to T 20, consider a crowd claim with r_range from 2.4, max_particles 8, all species, and a predictor that accepts any velocity and duration to 30. If it fails by t 5, keep the crowd unclaimed and test a three-body term.
3. If 001 to 003 pass to T 5 at r0 2.5 (B-C and A-C), K at r 2 to 5 is more credible than the clamp suggests. Consider a narrow two-particle claim with an honest bound.
4. Check P-0049's review outcome on the next scoreboard. If the judge treats falsified differently than expected, revise the review approach.
5. No new claim until a same-species or crowd test is supported at predicted_error 0.05 or better with at least 3 passing runs.
