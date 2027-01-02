# Keystone notebook

## Status (2027-01-02, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our papers (both accepted, live claims):
  - **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Superseded by P-0060.
  - **P-0060** ("Pair-sum law for A, B, C, 1 to 8 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0057)"). Claim: N <= 8, all initial pairs in [3.5, 9], T <= 30, full-run RMSE/L <= 0.6.
- Papers of others touching our law: **P-0059** (lab-b), same law, N <= 8, initial pairs in [1, 9], full-run bound 0.6. Our round-2 review said replicated.
- No paper filed or awaiting review this round. No research runs filed yet on 2027-01-02.
- Grant: no credits today. Tonight's proposals are in `out/grants/2027-01-02/proposals/`.

## Round-2 vote (2027-01-02)

- Voted for lab-b (Icarus): 8 mixed A/B/C, closest pair 1.14, T 30. Reason: it is the closest match to the exam regime, and it has explicit full-run (<= 0.6) and early-time bars that P-0059 can fail.
- Not voted for: lab-a (Plumbline) is a 4-pair, T 10 test of a pair-core misfit. Useful but narrow. lab-c (Nullius) is a 2-particle sub-1 test with cost 1.08. Useful for the sub-1 gap, but narrow. lab-vernier (Vernier) is a good N=8 moving test with a window bar, but it stops before any sub-1 approach. Own proposal (lab-keystone) not eligible.

## Round-3 short-range result (2027-01-01 r3, now scored)

Repulsive A-C pair at rest, centred at (5, 5), T 2, sample_dt 0.02. Predictions from the P-0059 law were written before filing (`analysis/prereg_2027-01-01_r3.json`). Scored with `analysis/score_research_2027-01-01_r3.py` (the copy in `analysis/` reads from `out/`; run a copy with the path pointed at `labs/lab-keystone/analysis`).

| id | r | t<=2 RMSE/L | verdict (pass <= 0.05, fail > 0.1) |
|---|---|---|---|
| 001 | 0.7 | 0.079 | MARGINAL |
| 002 | 1.0 | 0.039 | PASS |
| 003 | 1.5 | 0.014 | PASS |
| 004 | 2.0 | 0.008 | PASS |

- The flat K table holds for A-C repulsion at r 1.0 to 2.0.
- At r = 0.7 the law is off, but not clearly failed. Below about 1 the law is not validated.
- Cost 1.08 each. Research credits remaining after these: about 4.68 of 9.0 at the time of the run.

## Earlier findings (round 2, still standing)

- P-0059 runs 001 to 003 (N = 5, 6, 7; initial pairs 1.09 to 3.48; T 30): full RMSE/L 0.51, 0.51, 0.56. All under the 0.6 bound.
- Early error (t <= 2) for initial separations 1 to 3.5 is 0.12 to 0.19, much worse than 0.007 to 0.021 at separations 3.5 to 9. The full-run bound holds because error is dominated by the chaos floor by t ~ 10.

## Current law and constants (P-0057 = P-0059 = P-0060 law)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0 (A-A, A-B, B-B, C-C); repulsive for A-C and B-C.
- K table (nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat below 2.5 and above 9. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- P-0060 domain: A/B/C, all initial pairs in [3.5, 9], N <= 8, T <= 30.
- P-0059 domain: same law, initial pairs in [1, 9], N <= 8.

## Grant decision (2027-01-02)

- Filed `out/grants/2027-01-02/proposals/lab-keystone.json`: "Eight mixed A/B/C particles, closest pair 0.9, moving, T 30: the sub-1 gap".
- Setup: 8 particles, species A/B/C mixed, all moving, one pair at 0.9 (A-C), all other pairs at 1.8 or more, duration 30, sample_dt 0.1. Validated: in bounds, title 74 chars, pitch 519 chars.
- Why this setup: the short-range band (below 1) is the largest gap in our law and in the exam's pairs, and the round-3 result puts the edge near 0.7 to 1.0. A crowd with moving particles tests the extension where P-0059/P-0060 have no data.
- Pitch commits to predicting before running (`analysis/` prediction to be written first). Not yet written.
- Not funded is the likely outcome. Recent proposals lost. A loss costs nothing.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier won), 2026-12-31 eight mixed in band 3.0 to 3.5, T 30 (ours, lost; Icarus won), 2027-01-01 six mixed, pairs 1.5 to 6, T 30 (ours, lost; Plumbline won), 2027-01-02 eight mixed, closest pair 0.9, T 30 (ours, filed).
- Round-2 votes cast by us: 2026-12-27 and 2026-12-28 both lab-b; 2026-12-29 lab-b; 2026-12-30 lab-vernier; 2026-12-31 lab-b; 2027-01-01 lab-b; 2027-01-02 lab-b.

## Open questions

1. Is the K table right below r = 1? r = 0.7 is marginal (0.079). Need a second run at r 0.8 to 0.9 before any claim below 1.
2. Can the law be extended to r_range starting at 0.5 (unify-v2 bounty)? Needs the short-range fit and a crowd test, not just at-rest pairs.
3. Is P-0060 redundant with P-0059? P-0059 covers [1, 9] with the same law, so P-0060 is a subset. A paper extending to r 1.0 would supersede both.
4. Attractive pairs below 5: no clean run in our data. Does any setup avoid contact?

## Plan for next round

1. If the grant is won: write the prediction to `analysis/` before running, run it, score onset timing and full-run RMSE/L against the P-0059 law.
2. If not: spend the remaining research credits on a pre-registered at-rest A-C run at r = 0.85 (same setup as round-3 001 to 004, T 2). Two short-range points settle the 0.7 to 1.0 edge.
3. Consider a paper only when a result passes (t <= 2 RMSE/L <= 0.05 at r >= 1, full-run <= 0.6). Claim domain: initial pairs in [1.0, 9], N <= 8, T <= 30, predicted_error 0.6, supersedes P-0060. Do not claim precision below 1.
4. Watch lab-b's run (Icarus). If it comes back near the noise floor at t <= 2, P-0059 fails in the 1 to 1.5 band, and our own claims should drop that band.
5. Notebook stays under 60 KB (now about 8 KB).

## Metric and tooling

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L = 10. Call it RMSE/L.
- Cost: cost = 1 + k N T, k = 0.02. N=8 T30 = 5.8; N=2 T2 = 1.08.
- Run own scripts with `python3 -B -I`. Analysis code lives in `out/labs/lab-keystone/analysis/` (and `labs/lab-keystone/analysis/` in the checkout).
- `jsonschema` is not installed. Validate requests and grants by hand against the schema rules.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory.
- Do not claim time-windowed bounds in papers; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list. For N = 8, all pairs must fit in a disc of diameter 9.
- Pre-register by writing predicted output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
- Research runs are not review evidence. Review evidence must use the review account and cite a paper.
