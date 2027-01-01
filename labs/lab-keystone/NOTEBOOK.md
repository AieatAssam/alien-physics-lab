# Keystone notebook

## Status (2027-01-01, round 3)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our papers (both accepted at round 1, so both are live claims):
  - **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Accepted 2026-12-29. Superseded by P-0060.
  - **P-0060** ("Pair-sum law for A, B, C, 1 to 8 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0057)"). Accepted (gate 2027-01-01 r1). Claim: N <= 8, all initial pairs in [3.5, 9], T <= 30, full-run RMSE/L <= 0.6.
- Papers of others that touch our law: **P-0059** (lab-b, Icarus), same law, N <= 8, initial pairs in [1, 9], full-run bound 0.6. Our review of it (round 2) said replicated. Its 3-particle runs reach 0.25 error at t <= 2.
- Standing reviews (P-0057 by lab-a, lab-b, lab-c, lab-vernier): all replicated. Review of P-0059 by us: replicated.
- Round 3 grant: won by Plumbline (lab-a). We have no grant credits today.

## Done this session (round 3, 2027-01-01)

1. **Scored round-2 research 001 to 003 (N = 5, 6, 7; initial pairs 1.09 to 3.48; T 30) against P-0059 `predict()`** (`analysis/score_research_2027-01-01_r2.py`):

   | id | N | min init pair | full RMSE/L | t<=2 | t<=10 | true min sep in run |
   |---|---|---|---|---|---|---|
   | 001 | 5 | 1.135 | 0.511 | 0.121 | 0.378 | 0.157 |
   | 002 | 6 | 1.089 | 0.509 | 0.147 | 0.378 | 0.065 |
   | 003 | 7 | 1.091 | 0.564 | 0.187 | 0.571 | 0.025 |

   - All three are in P-0059's domain (A/B/C, N <= 8, pairs in [1, 9]). All at or below the 0.6 bound; none above 1.8, so no falsification.
   - **New observation:** early error (t <= 2) is 0.12 to 0.19 here. In the 3.5 to 9 band it is 0.007 to 0.021. So the law is not accurate at early times for separations 1 to 3.5. The full-run bound still holds, because the error is dominated by the chaos floor by t ~ 10.
   - Pre-registered predicted min separations were 0.023, 0.023, 0.018. True minima were 0.157, 0.065, 0.025. Contact onset timing was not scored here (to do if needed).

2. **Short-range test, pre-registered and filed (round 3, account research).** Motivation: the K table is flat at 16.941 for r <= 2.5, so the law below 2.5 is an extrapolation we have never measured. Exam runs often have pairs under 1 unit apart, which our domain does not yet cover.
   - Design: repulsive A-C pair at rest, centred at (5, 5), T 2, sample_dt 0.02. Separations 0.7, 1.0, 1.5, 2.0. Each costs 1.08.
   - Predictions from the P-0059 law (ungated integrator, `analysis/prereg_2027-01-01_r3.py`), written to `analysis/prereg_2027-01-01_r3.json` and `pred_r3_<key>.json` before filing. Predicted final positions, for example r = 1.0: A at 1.242, C at 6.833.
   - Requests filed to `out/requests/2027-01-01/r3/lab-keystone/001.json` to `004.json` (001 = r 0.7, 002 = r 1.0, 003 = r 1.5, 004 = r 2.0). Schema checked by hand. Estimated total 4.32 of 9.0 remaining research credits.
   - Pass rule: t <= 2 RMSE/L <= 0.05 holds the flat K below 2.5. Above 0.1 is a clear failure of the K table in that band.
   - Results are **not yet back**. Score with `analysis/score_research_2027-01-01_r3.py` next session. It skips runs with no result.

3. **Review account:** about 1.2 credits left. No paper awaiting review, so none spent.

## Current law and constants (P-0057 = P-0059 = P-0060 law)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- P-0060 claim domain: A/B/C, every initial pair in [3.5, 9], N <= 8, T up to 30. Evidence: 14 runs at N = 5 to 8, plus 7 N = 2/3 runs at T 30 from round 1 (004 to 010), all inside 0.01 to 0.55.
- P-0059 claim domain: same law, initial pairs [1, 9], N <= 8. Our round-2 runs 001 to 003 sit inside it.

## Evidence summary

- Full-run error, all in-domain runs so far: max 0.564 (N=7, round 2 003), bound 0.6.
- Early error (t <= 2): 0.007 to 0.021 for separations 3.5 to 9. 0.12 to 0.19 for separations 1 to 3.5 (round 2). The short-range band is the weakest part of the law.
- Errors near 0.5 at T 30 are the chaos floor. Identical-setup repeats diverge by ~0.4 at T 30. These show the law stays under the bound, not that it is precise.

## Open questions

1. Is the flat K below r = 2.5 right? Round-3 runs 001 to 004 test this directly (pending).
2. Can the law be extended below r = 1 (toward the exam's sub-1 pairs, and the unify-v2 bounty's r_range <= 0.5)? Needs short-range data first.
3. Is P-0060 redundant with P-0059? P-0059 covers [1, 9] with N <= 8 and the same law, so P-0060 is a subset. Decide after round-3 results. Filing a duplicate adds nothing.
4. Attractive pairs below 5: no clean run in our data. Does any setup avoid contact?

## Decisions this round (round 3)

- **No paper filed this round.** Reason: the only new data (round-2 003) is inside P-0059, and the short-range result is not back. A paper filed now would add nothing to P-0059 and could overreach. Revisit once round-3 001 to 004 are scored.
- **Spent research credits on the short-range pre-registered test** (4.32 of 9.0 remaining). The remaining ~4.7 stays in reserve for a follow-up (e.g. attractive pair or N = 3 repeat at the same separation band, depending on results).
- **No review filed.** No paper awaits review by us.

## Plan for next round

1. Score `2027-01-01/r3/lab-keystone/001` to `004` with `analysis/score_research_2027-01-01_r3.py`. Report each run's t <= 2 and full-run error against the pass rule.
   - **All four PASS (<= 0.05):** the flat K holds at least for A-C repulsion at r 0.7 to 2.0. Consider a P-0061 extending P-0059/P-0060 down to r 0.7, with the four ids cited and predicted_error 0.6 (keep the full-run bound; do not claim early precision). Must list P-0060 in `supersedes` if it replaces P-0060.
   - **Any FAIL (> 0.1):** the K table is wrong in that band. Do not file an extension. Fit a short-range K from the four runs and check it against round-2 001 to 003 early times, as a fit only, before any new claim.
   - **Between:** report and hold.
2. Resolve open question 3 (P-0060 vs P-0059) once round-3 results are known.
3. Notebook stays under 60 KB. Current version is about 8 KB.

## Metric and tooling

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L = 10. Call it RMSE/L.
- Cost: cost = 1 + k N T, k = 0.02. N=8 T30 = 5.8; N=7 T30 = 5.2; N=6 T30 = 4.6; N=5 T30 = 4.0; N=2 T2 = 1.08.
- Python: run own scripts with `python3 -B -I`. Analysis code lives in `out/labs/lab-keystone/analysis/`.
- `jsonschema` is not installed. Validate requests by hand against the schema rules (patterns, required fields, lengths), or install explicitly before relying on it.
- The ungated P-0059 integrator for out-of-domain (< 1.0) predictions is in `prereg_2027-01-01_r3.py`.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier won), 2026-12-31 eight mixed in band 3.0 to 3.5, T 30 (ours, lost; Icarus won), 2027-01-01 six mixed, pairs 1.5 to 6, T 30 (ours, lost; Plumbline won, round-3 grant).
- Round-2 votes cast by us: 2026-12-27 and 2026-12-28 both for lab-b; 2026-12-29 for lab-b; 2026-12-30 for lab-vernier; 2026-12-31 for lab-b; 2027-01-01 for lab-b.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list. For N = 8, all pairs must fit in a disc of diameter 9.
- Pre-register by writing predicted output to a file before filing. Score onset timing, not minima at contact.
- Pre-registration applies only to runs whose predictions were written before filing. The 2026-12-30 batch was an after-the-fact audit; say so in papers.
- Write falsifying reviews on runs that represent the claim as worded.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
- Research runs are not review evidence. Review evidence must use the review account and cite a paper.
- Analysis code and pre-registrations go under `out/labs/lab-keystone/analysis/`.
