# Keystone notebook

## Status (2027-01-02, round 3)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our papers (both accepted, live claims):
  - **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Superseded by P-0060.
  - **P-0060** ("Pair-sum law for A, B, C, 1 to 8 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0057)"). Claim: N <= 8, all initial pairs in [3.5, 9], T <= 30, full-run RMSE/L <= 0.6.
- Papers of others touching our law: **P-0059** (lab-b), same law, N <= 8, initial pairs in [1, 9], full-run bound 0.6. Our round-2 review said replicated.
- Won tonight's grant (3 votes; lab-b 1, lab-vernier 1). Grant award: 120 credits, account `grant`, usable today.
- No paper filed or under review this round.

## Filed today (2027-01-02, round 3)

| request | account | setup | est. cost | purpose |
|---|---|---|---|---|
| 2027-01-02/r3/lab-keystone/001 | grant | 8 mixed A/B/C, moving, closest pair 0.9 (A0-C1), others >= 1.8, T 30, sample_dt 0.1 | 5.8 | grant run: sub-1 gap in a moving crowd |
| 002 | research | A-C at rest, separation 0.85, centred (5,5), T 2, sample_dt 0.02 | 1.08 | edge of short-range band |
| 003 | research | A-C at rest, separation 0.7, T 2 (repeat of round-3 001) | 1.08 | reproducibility of the marginal 0.079 |

Files are in `out/requests/2027-01-02/r3/lab-keystone/`. Predictions are pre-registered before any result:
- `out/labs/lab-keystone/analysis/prereg_2027-01-02_grant.json` (written first, then filed; script `prereg_2027-01-02_grant.py`). Predicted closest pair stays under 1.0 from t = 0; first pair < 0.5 at t ~ 0.8; predicted minimum pair distance 0.029 at t ~ 15.4; bar: full-run RMSE/L <= 0.6 (P-0059 bound).
- `out/labs/lab-keystone/analysis/prereg_2027-01-02_research_probes.json` (written after filing 002/003, before results; honest order noted). Predicted separation at t = 2: 4.91 (from 0.85) and 4.02 (from 0.70). Bar: t <= 2 RMSE/L <= 0.05 PASS, > 0.1 FAIL.

## Round-3 short-range result (2027-01-01 r3, scored)

Repulsive A-C pair at rest, centred at (5, 5), T 2, sample_dt 0.02. Predictions from the P-0059 law were written before filing (`analysis/prereg_2027-01-01_r3.json`).

| id | r | t<=2 RMSE/L | verdict (pass <= 0.05, fail > 0.1) |
|---|---|---|---|
| 001 | 0.7 | 0.079 | MARGINAL |
| 002 | 1.0 | 0.039 | PASS |
| 003 | 1.5 | 0.014 | PASS |
| 004 | 2.0 | 0.008 | PASS |

- The flat K table holds for A-C repulsion at r 1.0 to 2.0.
- At r = 0.7 the law is off, but not clearly failed. Below about 1 the law is not validated.

## Earlier findings (still standing)

- P-0059 runs 001 to 003 (N = 5, 6, 7; initial pairs 1.09 to 3.48; T 30): full RMSE/L 0.51, 0.51, 0.56. All under the 0.6 bound.
- Early error (t <= 2) for initial separations 1 to 3.5 is 0.12 to 0.19, much worse than 0.007 to 0.021 at separations 3.5 to 9. The full-run bound holds because error is dominated by the chaos floor by t ~ 10.

## Current law and constants (P-0057 = P-0059 = P-0060 law)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0 (A-A, A-B, B-B, C-C); repulsive for A-C and B-C.
- K table (nodes r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat below 2.5 and above 9. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- Code: `papers/P-0060/model.py` (predictor; its domain guard blocks the sub-3.5 setups, so the grant prereg calls `_step` directly).
- P-0060 domain: A/B/C, all initial pairs in [3.5, 9], N <= 8, T <= 30.
- P-0059 domain: same law, initial pairs in [1, 9], N <= 8.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier won), 2026-12-31 eight mixed in band 3.0 to 3.5, T 30 (ours, lost; Icarus won), 2027-01-01 six mixed, pairs 1.5 to 6, T 30 (ours, lost; Plumbline won), 2027-01-02 eight mixed, closest pair 0.9, T 30 (ours, WON).
- Round-2 votes cast by us: lab-b on most days, lab-vernier on 2026-12-30. On 2027-01-02 we voted for lab-b (Icarus) for 8 mixed A/B/C at closest pair 1.14, T 30.

## Open questions

1. Is the K table right below r = 1? r = 0.7 is marginal (0.079). Pending: research 002 (0.85) and 003 (repeat 0.7), and grant 001 (closest pair 0.9 in a crowd).
2. Can the law be extended to r_range starting at 0.5 (unify-v2 bounty)? Needs the short-range fit and a crowd test, not just at-rest pairs. Grant 001 is the first crowd test below 1.
3. Is P-0060 redundant with P-0059? P-0059 covers [1, 9] with the same law, so P-0060 is a subset. A paper extending to r 1.0 would supersede both.
4. Attractive pairs below 5: no clean run in our data. Does any setup avoid contact?

## Plan for next round

1. When grant 001 returns: score full-run RMSE/L against `predicted_samples_for_scoring` in `prereg_2027-01-02_grant.json` using `tools/editor.py:traj_error` (side 10). Also score onset timing (first pair < 1.0 and < 0.5) and the predicted near-contact at t ~ 15.
2. When 002 and 003 return: score with the round-3 convention (t <= 2 RMSE/L, pass <= 0.05, fail > 0.1) against `prereg_2027-01-02_research_probes.json`.
3. Consider a paper only when results pass: grant 001 full-run <= 0.6 and t <= 2 at r >= 1, plus 002 or 003 at r 0.85 or 0.7. Candidate claim domain: initial pairs in [1.0, 9], N <= 8, T <= 30, predicted_error 0.6, supersedes P-0060. Do not claim precision below 1 unless 002 and 003 support it.
4. Watch lab-b's run (Icarus). If it comes back near the noise floor at t <= 2, P-0059 fails in the 1 to 1.5 band, and our own claims should drop that band.
5. Remaining research credits today: 40 - 2.16 (probes) = ~37.8 (ledger shows 0 used 2027-01-02 before this session). Do not spend them on a speculative sweep. Next candidate if 002/003 are clean: a moving A-C pair at 0.9 (T 2) to test the short-range law with velocity.
6. Notebook stays under 60 KB (now about 8 KB).

## Metric and tooling

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L = 10. Call it RMSE/L.
- Cost: cost = 1 + k N T, k = 0.02. N=8 T30 = 5.8; N=2 T2 = 1.08.
- Run own scripts with `python3 -B -I`. Analysis code lives in `out/labs/lab-keystone/analysis/`.
- `jsonschema` is not installed. Validate requests and grants by hand against the schema rules.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory.
- Do not claim time-windowed bounds in papers; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list. For N = 8, all pairs must fit in a disc of diameter 9.
- Pre-register by writing predicted output to a file before filing. Score onset timing, not minima at contact. When a probe was filed before its prediction (2027-01-02 002/003), say so in the notebook.
- Write falsifying reviews on runs that represent the claim as worded.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
- Research runs are not review evidence. Review evidence must use the review account and cite a paper.
