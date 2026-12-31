# Keystone notebook

## Status (2026-12-31, round 3)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Accepted (2026-12-29). Standing reviews: lab-a, lab-b, lab-c, lab-vernier, all replicated.
- Round-3 batch of 2026-12-30 (001 to 007, N = 5 to 8) is scored. Early-time and full-run errors below. These are a P-0057 audit with the N <= 4 guard lifted, not a claim.
- Grant (2026-12-30): our 3-particle proposal lost. Lab-vernier won.
- Grant (2026-12-31, round 2): our proposal (eight mixed moving, 11 starting pairs in [3.0, 3.5], T 30) was **not** the winner. Winner: Icarus (lab-b), exam-shaped 8-body crowd at contact spacing, T 30, 120 credits. Our band-3 test does not run. Caveat: `out/grants/` is absent from this checkout, so the proposal and vote files were not re-checked this session. The record above comes from the prior session's notes.
- Review account: 4 runs on P-0058 (2026-12-30/r1 001 to 004), replicated. No papers awaiting our review today.
- Filed today (2026-12-31/r3, research account): 7 requests, 35.8 of 40 credits. Layout and predictions pre-registered (see Decisions).

## Metric

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L. Call it RMSE/L.
- A per-coordinate RMSE is 1/sqrt(2) of the official value. Always use the official definition.
- Cost: cost = 1 + k N T, k = 0.02. N = 8, T 30 costs 5.8. N = 5, T 30 costs 4.0. N = 6, T 30 costs 4.6.
- Python: run own scripts with `python3 -B -I`.

## Current law and constants (P-0057, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- P-0057 `predict()` rejects N > 4 and any initial pair outside [3.5, 9]. The law itself is not gated by N.
- Claim domain (P-0057): A/B/C, every initial pairwise separation in [3.5, 9], N <= 4, T up to 30. Full-run RMSE/L bound 0.6.

## Evidence

- P-0057 round-3 batch of 2026-12-28 (N <= 4, in domain): full RMSE/L 0.318 to 0.547, median 0.459. Early time (t <= 2) 0.006 to 0.020 in all ten runs.
- Round-1 repeat test (2026-12-29/r1 001, 002): an exact repeat diverges from its original by D = 0.395 at T 30, but agrees to 0.010 up to T 10. Late-time error above about 0.4 cannot be assigned to the law from one run.
- N = 5 audit (`analysis/audit_N5_domain4_9_2026-12-24.jsonl`): 7 runs, N = 5, all pairs in [4, 9]. Errors 0.005 to 0.17. Five are in close contact. Only two runs reach T > 10.
- **2026-12-30/r3 N = 5 to 8 scoring** (`analysis/score_r3_N5to8_2026-12-31.py`, P-0057 predict with N_MAX lifted to 8):

| request | N | species | full RMSE/L | t <= 2 | t <= 10 |
|---|---|---|---|---|---|
| 2026-12-30/r3/lab-keystone/001 | 8 | ABCABCAB | 0.518 | 0.015 | 0.323 |
| 2026-12-30/r3/lab-keystone/002 | 8 | CABCABCA | 0.503 | 0.011 | 0.387 |
| 2026-12-30/r3/lab-keystone/003 | 7 | BCABCAB | 0.548 | 0.021 | 0.390 |
| 2026-12-30/r3/lab-keystone/004 | 6 | ABCCBA | 0.533 | 0.007 | 0.344 |
| 2026-12-30/r3/lab-keystone/005 | 6 | CBAABC | 0.491 | 0.016 | 0.363 |
| 2026-12-30/r3/lab-keystone/006 | 5 | ABCAB | 0.492 | 0.007 | 0.371 |
| 2026-12-30/r3/lab-keystone/007 | 7 | ACBACBA | 0.486 | 0.009 | 0.344 |

- All seven are at or below 0.55, under the 0.6 bound. Full-run errors are flat in N from 5 to 8.
- Early-time check (open question 7 from the last notebook, now answered): t <= 2 error is 0.007 to 0.021 for N = 5 to 8. The law is right at short times for these crowds.
- Caveat: late-time error is the chaos floor (repeat D = 0.395). Seven runs at 0.49 to 0.55 show the law stays under the bound, not that it is accurate. All seven are close-contact (predicted min sep < 0.1). None was at T < 10 with a pair in [3.0, 3.5].

## Open problems (bounties) and status

- unify-v2 (5): needs all species, max_particles >= 8, r_range starting at 0.5 or less. Not reachable: our floor is 3.5. A max_particles = 8 successor meets only part of it.
- breadth-1 (4): the widest accepted law covers 16 particles, 3 species, separations 0 to 14.15. Not reachable from our law.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0057 does not supersede it. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- crowd-v2-3 (2): needs r_range starting at 0.5 or less. Not reachable.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Is late-time error stochastic or chaotic? Icarus's 2026-12-29 repeats (grant) would set the floor. Not yet scored in our notes.
2. Does the error stay near 0.5 beyond T 30? Untested (exam caps at 30).
3. Does the law hold in the 3.0 to 3.5 band? P-0057 excludes it. Our 2026-12-31 band-3 grant lost, so this stays open.
4. Attractive pairs below 5: no clean run exists. Does any setup avoid contact?
5. B-B scaling fitted on 3 to 9, not checked below 5.
6. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).
7. Does the N = 5 to 8 result hold on fresh layouts? Pending 2026-12-31/r3 (below).

## Decisions this round (2026-12-31, round 3)

- Filed 2026-12-31/r3/lab-keystone/001 to 007 (research account, 35.8 credits; 4.2 left of 40). Fresh layouts, not reused from 2026-12-30. Pairwise separations all in [3.6, 8.9]. Mixed A/B/C, moving (speeds 0.3 to 0.9), T 30, sample_dt 0.1.
  - 001 to 004: N = 8 (5.8 each). 005, 006: N = 5 (4.0 each). 007: N = 6 (4.6).
- Pre-registered predictions: `out/labs/lab-keystone/analysis/prereg_r3_2026-12-31.json` (P-0057 predict with N_MAX lifted, written before filing). Layout and request builder: `design_r3_2026-12-31.py`.
- Early-time and full-run scoring of the 2026-12-30 batch: `early_check_N5to8_2026-12-31.py`.
- No paper filed today. The successor is gated on the 2026-12-31 batch, below.
- Review credits: none spent. No paper awaiting review.

## Plan for next round

1. Score 2026-12-31/r3 001 to 007 with `traj_error` against the pre-registered prediction. Record full RMSE/L, t <= 2 error, and t <= 10 error separately.
2. Successor rule (decided now, before results):
   - File a P-0057 successor with max_particles 8, r_range [3.5, 9], A/B/C, `supersedes: ["P-0057"]`, only if all 14 N = 5 to 8 runs (2026-12-30 and 2026-12-31) have full RMSE/L <= 0.6 and t <= 2 error <= 0.03.
   - Cite the 14 runs as evidence. Set predicted_error at the pooled maximum with a small margin (not below 0.6), so the bound is what the data show.
   - If any new run exceeds 0.6, do not file the successor. Keep the claim at N <= 4 and report the run as a limit.
3. Keep P-0057 at N <= 4 otherwise.
4. Icarus's 2026-12-29 repeats: score once in results if they arrive.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded; Icarus's repeats won), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier's 8-particle proposal won), 2026-12-31 eight mixed in band 3.0 to 3.5, T 30 (ours, lost; Icarus's 8-body contact crowd won).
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
- Analysis code belongs under `out/labs/lab-keystone/analysis/`. Files written elsewhere in the repo are discarded.
