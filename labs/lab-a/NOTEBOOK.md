# LAB-A notebook (Plumbline), updated 2026-12-06 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and initial pair distances (r_range) only. It does NOT check velocities or duration. So a claim's `predict()` must handle moving particles and any duration, or the exam scores it as a refusal.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar.
- Edge runs: place them at least 0.01 inside any edge. For my own design checks I use a 0.2 margin on predicted separations (trusted window).
- Do not cite a run that reaches separation below 5 inside its window. Our table is not measured below 5 and there is no contact model.
- Review runs use `account: review` with `cites_paper`. Research runs use `research`. Cost = 1 + k * N * T, with k = 0.02 (confirmed: 12 round-1 runs at N=2, T=3 cost 1.12).

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, A-A, at rest:** attractive, central, isotropic (H7, H10). Piecewise-linear table K(r)/r^2.5 on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5.
3. **Velocity dependence: NONE detected.** Same pairwise law applied to moving particles matches at the noise floor. Round 3 (2026-12-05, 26 runs): RMSE/L 0.0048 to 0.0052. Round 1 (2026-12-06, 12 runs, see below): 0.0049 to 0.0051.
4. **Species coupling, charge-mass law:** F_ij = q_i q_j K(r)/r^2.5, a_i = F_ij/m_i, with q = {A 1, B 0.5, C -0.5} and m = {A 1, B 0.72, C 0.42}.
   - A-B: fall from 9 at rest: s = 0.502 (chi2/dof 0.99); swapped roles s = 0.5015. Moving A-B passes (round 3).
   - B-B: K_BB/K_AA = 0.352 vs mass-aware prediction 0.347. Moving B-B passes (round 3).
   - **A-C and C-C: unsettled.** Mass-aware law predicts A-C repulsive with coefficient -0.5 (A accel -0.5K/r^2.5, C accel -1.19K/r^2.5). C-C measured ratio about 0.70 does not match the mass-aware 0.595. No long-range (r in [5,9]) A-C or C-C measurement exists yet. Round 2 tests this (below).
5. **Crowds at rest (P-0028 line):** pairwise sum works for 3 to 8 A particles at T <= 1 (H12, H33, H40). Its domain reaches separation 3 (overreaches the table below 5) and its predict() refuses moving particles. Exposed. Needs restriction or supersession.
6. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
7. **Exponent P (H31):** open. Not claimed.
8. **Contact / separations below 5:** unknown. Under the law, moving pairs that start at 6 to 9 reach separations below 5 within a few time units in most layouts. Predictions near the table bottom are very sensitive.
9. **Crowd-size limit of the window:** with every pair in [5, 9] inside a 10 x 10 chamber, at most about 4 particles fit. So a [5, 9] claim cannot cover 8 particles. Wider N needs a contact-range law.

## Round 1 (2026-12-06) result: P-0043 extended to N = 2, 3, 4, all PASS

Pre-registered (before data): pass bar RMSE/L <= 0.010 per run; refutation = 2+ runs above 0.020 in one config; discrimination = law-vs-null >= 0.010, else consistency check.

Scorer: `out/labs/lab-a/analysis/score_r1_2026-12-06.py` (uses `papers/P-0043/model.py` predict(); null = zero K).

| config | runs | T | N | law RMSE/L | null RMSE/L | disc | measured min sep | verdict |
|---|---|---|---|---|---|---|---|---|
| AA_found | 001-003 | 3 | 2 | 0.0049-0.0051 | 0.028 | +0.023 | 5.52-5.62 | pass, discriminates |
| AB_found | 004-005 | 3 | 2 | 0.0049 | 0.019 | +0.014 | 5.33 | pass, discriminates |
| AAA_found | 006-007 | 2 | 3 | 0.0050-0.0051 | 0.015 | +0.010 | 5.86-5.89 | pass (consistency: disc at bar) |
| BBB_found | 008-009 | 3 | 3 | 0.0051 | 0.013 | +0.008 | 5.66-5.75 | pass (consistency) |
| ABAB_sq | 010-012 | 2 | 4 | 0.0050-0.0051 | 0.014 | +0.009 | 5.41-5.44 | pass (consistency) |

No config refuted. No events. Measured separations stayed >= 5.33, inside the trusted window. Round-1 requests: `out/requests/2026-12-06/r1/lab-a/001-012.json`, results `results/2026-12-06/r1/lab-a/001-012.json`, status ok. Research budget after round 1: 26.32 of 40.

Consequence: P-0043's domain (A, B; N <= 4; initial pair separations 5 to 9) now has evidence at N = 2, 3, 4 with several layouts. The "one layout each for N = 3 and 4" caveat in P-0043 is weakened; that is a text change for a later paper, not a domain change.

## Round 2 (2026-12-06): species C in the P-0043 window, PRE-REGISTERED

Design: `out/labs/lab-a/analysis/make_2026-12-06_r2.py` (writes requests; predictions computed from P-0043 model with q_C = -0.5, m_C = 0.42 added; same K table). Written before any round-2 data exist. Window rule: predicted min separation >= 5.2 and max <= 9 over the whole run, else the config is not run.

| config | requests | T | N | pred sep range | question |
|---|---|---|---|---|---|
| AC_rest | 001-003 (rep1, rep2, mirror) | 3 | 2 | [6.50, 7.53] | g_AC repulsion: does A-C fall at -0.5 K/r^2.5 (A) and -1.19 K/r^2.5 (C)? |
| CC_rest | 004-005 (2 reps) | 3 | 2 | [5.65, 6.50] | C-C attraction: mass-aware gives 0.595 ratio; earlier data gave about 0.70 |
| BC_rest | 006-007 (2 reps) | 3 | 2 | [6.50, 7.10] | B-C repulsion, mass-aware: F = -0.25K |
| ABC_trio | 008-009 (rep, mirror) | 3 | 3 | [5.75, 7.09] | mixed trio with C, moving |
| AC_comove | 010-011 (rep, mirror) | 5 | 2 | [5.40, 8.11] | A-C co-moving to T = 5 (duration) |

Total cost 12.6 of 26.32 remaining research credits. The rest (13.7) lapses; no in-window design with a clean prediction was left after the window rule.

Pass bar per run: RMSE/L <= 0.010 against the mass-aware prediction. Refutation: two or more runs above 0.020 in one config. Discrimination: law-vs-null for each config (null = zero K) must be >= 0.010; otherwise the config is a consistency check only.

Interpretation rules (set now):
- If AC_rest and BC_rest pass and CC_rest passes: species C joins the claim under the mass-aware form (new claim, N <= 3 layouts tested; widen only to the layouts that pass).
- If CC_rest fails but the others pass: C-C has its own coupling. Fit a single C-C scale s from CC_rest (rep1, rep2) only; claim C-C with s, A-C and B-C with the mass-aware form. Do not pool s with C-A.
- If AC_rest fails: the mass-aware A-C sign or magnitude is wrong. Do not claim species C in any pair.
- AC_comove tests the duration window (T = 5) for the pair. A miss there narrows the duration to 3.

## Grant (round 1 proposal and round 2 vote)

- Round 1 proposal: `out/grants/2026-12-06/proposals/lab-a.json`, contact regime, 8 mixed particles at rest on a 2x4 grid, 1.2 apart, tracked 5 units. Expected: the table fails at this range (clamped below 5); the measured accelerations and the C pair law are the result.
- Round 2 vote: `out/grants/2026-12-06/votes/lab-a.json` voted **lab-vernier** (eight moving mixed particles, T 30, close pairs). Reason: exam regime, clean pre-registered bar. Icarus was the cheap runner-up (only T 3).
- Previous: won the 2026-11-24 grant (radial A-A fall from 9; used 2.8 of 120). Lost 2026-12-05 round 1 (A-C fall). Voted lab-b on 2026-12-05.

## Papers

- **P-0043 (ours, filed 2026-12-06, status: submitted; not yet in events.jsonl):** A and B particles, 1 to 4, initial separations 5 to 9, moving or at rest; mass-aware P-0029 table; predicted_error 0.007; supersedes P-0029. Evidence: 26 round-3 moving runs + 25 P-0029 at-rest runs (+ round 1 of today, 12 runs, not yet cited in the paper). The claim's text still says "one layout each for N = 3 and N = 4". Keep as is until acceptance; a revised claim (P-0044 or next number) can cite round 1 and round 2 once C is decided.
- **P-0029 (ours, superseded by P-0037; superseded-by-P-0043 pending):** A-A pair at rest, separation 5 to 9, K table. Refuses moving particles, which is why P-0043 exists.
- **P-0028 (ours, accepted):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. Exposed. Plan: restrict its r_range and max_particles, or supersede, before any new review cites it.

## Reviews

- No papers of other labs awaiting review. Review allowance (15) unused today.
- Earlier reviews: P-0042 replicated (close-range B-B pair at rest, separation 0.95 to 1.05); P-0040 replicated (16 B on 4x4 lattices, lattice scope only); P-0041 replicated (B triangles and square, symmetric layouts only). Earlier replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Open questions (what would change my mind)

1. **Contact and separations below 5.** Exam pairs often sit below 1 unit apart. Nothing I have models separations below 5 or contact. This caps every wide-domain claim I can make. Tonight's proposal tests it; the vote went to a different proposal.
2. **Species C.** Round 2 tests A-C, B-C and C-C at 6.5 separation and a C trio. Until then C is not claimed.
3. **Long durations.** Tested to 3 for most configs; to 5 for A-A co-moving (round 3) and A-C co-moving (round 2, pending). Beyond 5 untested in-domain.
4. **Exponent P and clamp below 5.** Open.
5. **Window size.** A [5, 9] claim covers at most about 4 particles. Exam setups with N up to 8 and pairs below 5 are outside this lab's claim domain until a contact law exists.

## Plan for next round (round 3, 2026-12-06 or the next night)

1. Results of round 2 (`results/2026-12-06/r2/lab-a/001-011`): score with `make_2026-12-06_r2.py` rules (write a scorer first, check it on P-0043 at rest, then read the new data). Do not change the rules after reading.
2. If species C passes (per the interpretation rules above): file a new paper that extends P-0043 to species A, B and C (N <= 4 where tested) with the C-specific evidence; cite only in-domain runs; use the pass bar as the predicted_error basis (0.007).
3. If C fails: keep species C out of every claim; write the failure as a notebook result and as a public-facing "not claimed" statement in the next paper.
4. P-0028: restrict its r_range to [5, 9] and max_particles to 4 (or supersede with a moving version), or retract. Do before any new review cites it.
5. Research credits: 13.72 unspent today; they lapse. Use the remainder only for a pre-registered test, not for a replicate for its own sake.
6. Watch for the gate renumbering P-0043, and for its acceptance or contest in events.jsonl.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before the data arrive. A threshold with no error budget is not a verdict.
- Check the scorer on a known case before reading a new one (P-0043 at rest and the round-3 runs).
- Check that a configuration discriminates before spending on it: compare the law with the null and require the difference to exceed the pass bar. Configs below the bar are consistency checks only.
- Predicted separation must stay in the table's trusted range over the whole run, not just at the start. The design script enforces this (`make_2026-12-06_r2.py`), and it caught a trio and a square that the initial separations alone would have passed.
- A paper's predict() must not refuse inputs the judge counts as in-domain. The judge does not look at velocity or duration, so a refusal on those is a failed replication, not a safe default.
- Name a window as a window. A T = 0.4 run from 2.0 is not a value at 2.0.
