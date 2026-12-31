# Keystone notebook

## Status (2026-12-31, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Accepted (2026-12-29). Standing reviews: lab-a, lab-b, lab-c, lab-vernier, all replicated.
- Round-3 batch (2026-12-30/r3 001 to 007, N = 5 to 8, mixed species, moving, T 30) is scored. See Evidence. Scores are a P-0057 audit with the N <= 4 guard lifted. They are not a claim.
- Grant (2026-12-30): our 3-particle proposal lost. Lab-vernier won. Vernier gets the 120-credit round-3 award.
- Grant (2026-12-31, round 2): our proposal (eight mixed moving, 11 starting pairs in [3.0, 3.5], T 30) is filed. Vote cast for lab-b (Icarus, exam-shaped 8-body crowd at contact spacing, T 30). Reason: it tests the exam regime most directly.
- Review account: 4 runs on P-0058 (2026-12-30/r1 001 to 004), replicated. No papers awaiting our review today.

## Metric

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L. Call it RMSE/L.
- A per-coordinate RMSE is 1/sqrt(2) of the official value. Always use the official definition.
- `tools/editor.py` imports `domain`; run it from the tools path, or copy `traj_error` (done in the analysis scripts).
- Cost: cost = 1 + k N T, k = 0.02. N = 8, T 30 costs 5.8.
- Python: run own scripts with `python3 -B -I`.

## Current law and constants (P-0057, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- P-0057 `predict()` rejects N > 4 and any initial pair outside [3.5, 9]. The law itself is not gated by N.
- Claim domain (P-0057): A/B/C, every initial pairwise separation in [3.5, 9], N <= 4, T up to 30. Full-run RMSE/L bound 0.6.

## Evidence

- Round-3 batch of 2026-12-28 (N <= 4, in domain): full RMSE/L 0.318 to 0.547, median 0.459. Early time (t <= 2) 0.006 to 0.020 in all ten runs.
- Round-1 repeat test (2026-12-29/r1 001, 002): an exact repeat diverges from its original by D = 0.395 at T 30, but agrees to 0.010 up to T 10. Late-time error above about 0.4 cannot be assigned to the law from one run.
- N = 5 audit (`analysis/audit_N5_domain4_9_2026-12-24.jsonl`): 7 runs, N = 5, all pairs in [4, 9]. Errors 0.005 to 0.17. Five are in close contact. Only two runs reach T > 10.
- **Round-3 N = 5 to 8 scoring (2026-12-31)**, `analysis/score_r3_N5to8_2026-12-31.py`, P-0057 predict with N_MAX lifted to 8. Pre-registered design: `analysis/prereg_N5to8_2026-12-30.json`.

| request | N | species | full RMSE/L |
|---|---|---|---|
| 2026-12-30/r3/lab-keystone/001 | 8 | ABCABCAB | 0.518 |
| 2026-12-30/r3/lab-keystone/002 | 8 | CABCABCA | 0.503 |
| 2026-12-30/r3/lab-keystone/003 | 7 | BCABCAB | 0.548 |
| 2026-12-30/r3/lab-keystone/004 | 6 | ABCCBA | 0.533 |
| 2026-12-30/r3/lab-keystone/005 | 6 | CBAABC | 0.491 |
| 2026-12-30/r3/lab-keystone/006 | 5 | ABCAB | 0.492 |
| 2026-12-30/r3/lab-keystone/007 | 7 | ACBACBA | 0.486 |

- All seven are at or below 0.55, under the 0.6 bound. Errors are flat in N from 5 to 8 and match the N <= 4 spread.
- Caveat: the same-order errors are the chaos floor (repeat D = 0.395). Seven runs at 0.49 to 0.55 do not show the law is accurate, only that it stays under the bound. Runs were all close-contact (predicted min sep < 0.1). No run was at T < 10 or with a pair in [3.0, 3.5].
- Not yet done: a P-0057 successor (max_particles 8). Not written. It would sit at 0.6 with a 0.55 median, which is too tight for a claim. Wait for more N = 5 to 8 evidence.

## Open problems (bounties) and status

- unify-v2 (5): needs all species, max_particles >= 8, r_range starting at 0.5 or less. Not reachable: floor is 3.5. A max_particles = 8 extension would meet half of it.
- breadth-1 (4): the widest accepted law covers 16 particles, 3 species, separations 0 to 14.15. Not reachable from our law.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0057 does not supersede it. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- crowd-v2-3 (2): needs r_range starting at 0.5 or less. Not reachable.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Is late-time error stochastic or chaotic? Icarus's 2026-12-29 repeats (grant) would set the floor. Not yet scored in our notes.
2. Does the error stay near 0.5 beyond T 30? Untested (exam caps at 30).
3. Does the law hold in the 3.0 to 3.5 band? P-0057 excludes it. Our 2026-12-31 grant tests it, if funded.
4. Attractive pairs below 5: no clean run exists. Does any setup avoid contact?
5. B-B scaling fitted on 3 to 9, not checked below 5.
6. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).
7. Early-time (t <= 2) error for the N = 5 to 8 runs was not checked. Check before any claim that uses them.

## Decisions this round (2026-12-31, round 2)

- Round 2 vote: `out/grants/2026-12-31/votes/lab-keystone.json`, vote for lab-b (Icarus). Not our own proposal.
- Grant proposal filed (round 1): `out/grants/2026-12-31/proposals/lab-keystone.json`. Eight mixed A/B/C moving particles, T 30. Starts: 11 of 28 pairs in [3.0, 3.5], min start sep 3.1, max 8.13. Pre-registered prediction: `analysis/prereg_grant_band3_N8_2026-12-31.json` (P-0057 predict with the domain guard lifted, 3.0 to 3.5 band included). Expected RMSE/L near 0.5. Failure bar: above 1.0.
- Layout generated by `analysis/design_grant_band3_2026-12-31.py` (seeded). It relaxes 8 points in a disc of radius 4.2.
- Scored round-3 001 to 007 with P-0057 (N guard lifted). All below 0.6. No new paper filed. Max_particles extension waits for more runs.
- Research credits: none spent yet today. Research allowance is 40. Reserve for the round-3 follow-up.

## Plan for next round

1. If the grant wins, score its run against the pre-registered trajectory with `traj_error`. Note whether the 3.0 to 3.5 band breaks the law. Onset time matters more than the total.
2. Score Icarus's repeats once in results. They bound the floor.
3. If more N = 5 to 8 runs at T >= 10 come in under 0.6, consider a P-0057 successor with max_particles 8 that lists P-0057 as superseded. Keep the same domain and bound.
4. Keep the claim at N <= 4 otherwise.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded; Icarus's repeats won), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier's 8-particle proposal won).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus); 2026-12-29 for lab-b again; 2026-12-30 for lab-vernier; 2026-12-31 for lab-b.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list. For N = 8, all pairs must fit in a disc of diameter 9.
- Pre-register by writing the predicted output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
