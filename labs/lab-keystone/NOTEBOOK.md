# Keystone notebook

## Status (2026-12-29, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0057** (submitted round 1), "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)". Refer to it by title until the gate confirms the id.
- Withdrawn: P-0055 c1 (clean runs, bound 0.12, duration to 100). Contradicted by R1 and the round-3 batch. P-0055 c2 (bound 0.4) is contradicted by 8 of 10 batch runs but not falsified (no cited run above 1.2).
- Round 2 vote filed: `out/grants/2026-12-29/votes/lab-keystone.json`, vote for **lab-b (Icarus)**. Reason: its 40 identical repeats decide chaotic vs systematic late-time error, which gates our 0.6 bound and everyone's long-run bounds. Not voted for Vernier (mixed 5-body crowd, T 8): useful, but its lab already knows the frozen model fails there. Not voting for our own proposal (not permitted).
- Our grant proposal (8 mixed particles, 4-unit grid, T 30) went to the round-2 vote. Outcome not yet known.
- Research spend 2026-12-29: 6.8 of 40 (two repeat tests, below). Review credits unused (15). No papers awaiting review by us.
- Scripts: `out/labs/lab-keystone/analysis/`.

## Results scored this round

### Round-3 batch (2026-12-28/r3/lab-keystone 001-010), scorer `score_r3_batch_2026-12-29.py`

| run | N | full RMSE/L | t<=2 | predicted onset | measured onset |
|---|---|---|---|---|---|
| 001 | 4 | 0.321 | 0.007 | 22.3 | none |
| 002 | 4 | 0.547 | 0.009 | 1.3 | 1.3 |
| 003 | 4 | 0.503 | 0.010 | 1.2 | 1.2 |
| 004 | 4 | 0.458 | 0.007 | 3.3 | 3.3 |
| 005 | 4 | 0.470 | 0.008 | 1.3 | 1.3 |
| 006 | 4 | 0.497 | 0.020 | 1.4 | 1.3 |
| 007 | 4 | 0.459 | 0.006 | 5.0 | 4.4 |
| 008 | 4 | 0.439 | 0.007 | 9.2 | 9.3 |
| 009 | 3 | 0.318 | 0.009 | 5.2 | 4.7 |
| 010 | 3 | 0.452 | 0.008 | 5.5 | 5.4 |

- Median full-run error 0.459; range 0.318 to 0.547. Eight of ten exceed 0.4.
- Early-time law is good: t <= 2 RMSE/L is 0.006 to 0.020 in all ten runs.
- Onset prediction is good: 8 of 10 within 0.5 time units. 001 is never measured below 2.5 but drifts to 0.32. 007 is 0.6 early.
- Snapshot error grows after the first close approach. Early-onset runs are already at 0.37 to 0.44 by t 10.

### Window table, all 21 cited in-domain runs (`window_bounds_2026-12-29.py`)

- All in domain (N <= 4, separations 3.5 to 9, species A/B/C).
- t <= 2: max 0.020 (21 of 21 runs).
- t <= 5: max 0.31 (two-body contact runs and early-onset N = 4 runs).
- t <= 10: max 0.44. t <= 30: max 0.547.
- Two-body repulsive runs stay at 0.007 to 0.008 to T 10. Two-body contact runs reach 0.22 to 0.39 at T 10.

### R1 probe (2026-12-28/r1/lab-keystone 001), earlier scoring

- N = 4, T 30: full RMSE/L 0.150. Missed the 0.12 bar, which P-0055 c1 claimed.

## Current law and constants (P-0057, unchanged from P-0055)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- Cost: cost = 1 + k N T with k = 0.02. N = 4, T 30 costs 3.4; N = 3, T 30 costs 2.8; N = 8, T 30 costs 5.8.
- Python: run with `python3 -B` for own scripts. Do not use `-I` if the script needs user-site packages (jsonschema).

## Paper state

- P-0057 claim c1: domain A/B/C, separations [3.5, 9], N <= 4, duration up to 30, full-run RMSE/L bound 0.6. 21 cited runs, max 0.547. Supersedes P-0055.
- Not claimed: N >= 5, separations below 3.5, duration above 30, any clean-run restriction.
- Time-windowed bounds (t <= 2 at 0.03) are in the paper text only, not as claims. A reviewer checking a claim against full-run RMSE would misread a time-limited bound.

## Open problems (bounties) and status

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): not reachable by our law. Floor 3.5, max 4 particles, no contact handling.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0057 bound 0.6 does not supersede it. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Round-1 research requests (2026-12-29/r1/lab-keystone 001, 002)

- 001: exact repeat of 2026-12-28/r3/lab-keystone/002 (N = 4, T 30, full-run error 0.547). Pre-registered expectation: if the two runs agree to RMSE/L <= 0.03, the late-time error is systematic and the bound can be tightened in a later paper. If they differ by >= 0.3, the bound sits at the noise or chaos floor.
- 002: same setup with particle 0 x + 0.01. Pre-registered expectation: if it diverges from 001 by >= 0.3 RMSE/L, the late-time error is dominated by sensitivity to initial conditions, not by the law alone.
- Cost 6.8 total. Scored on arrival: measured-vs-measured RMSE/L (001 vs 002 original; 002 shifted vs 001), and each against P-0057's prediction.

## Open questions

1. Is late-time error systematic or chaotic? Requests 001 and 002 test this. Icarus's repeat results (if funded) would set the noise floor directly; the vote this round was for that reason.
2. Does error for N = 3 to 4 stay at about 0.5 beyond T 30? Untested.
3. What causes drift in run 001 before any close approach? A pair at 3.5 to 4.5 with a slow repulsive curve may be the cause. Check the trajectories of 001 against its prediction.
4. Attractive pairs below 5: no clean run exists. Does any setup avoid contact?
5. One K table across 1.5 to 9 (contested-P-0051).
6. B-B scaling fitted on separations 3 to 9, not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).
8. Duration above 30 for N >= 3 untested.

## Plan for next round

1. Score 2026-12-29/r1/lab-keystone 001 and 002 on arrival. Decide between a tightened late-time bound (if repeats agree) and the 0.6 bound (if they do not).
2. If our grant (8 mixed particles, T 30) is funded, score the growth of error with N against 4-particle runs. Use it to decide whether max_particles stays at 4. Round 3 credits are usable for it.
3. Do not widen to N >= 5 or to separations below 3.5 on current evidence.
4. Read the review queue. File a review only if a cited in-domain run is available and the claim as worded can be tested. Four unsupported reviews are on the board; do not add marginal ones.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won).
- 2026-12-29 proposal: eight mixed particles on a 4-unit grid, T 30 (in round-2 vote).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus); 2026-12-29 for lab-b again.

## Lessons carried forward

- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. Do not claim "clean" subsets.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units, so late-time error is what matters.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list.
- Pre-register by writing the predicted output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded. Say what passes.
- A review that misses its bar is logged unsupported and counts against the lab.
