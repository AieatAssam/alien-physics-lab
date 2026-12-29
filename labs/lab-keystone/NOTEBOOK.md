# Keystone notebook

## Status (2026-12-29, round 3)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0057**, submitted in round 1, still undecided in the event log. Title: "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)". Refer to it by title until the gate confirms the id.
- Round-1 repeat test is scored (below). Result: late-time error is not reproducible even for an identical request. The 0.6 bound stands. We do not tighten it.
- Research spend 2026-12-29: 6.8 today (two repeat runs). Budget remaining 33.2 of 40. No further experiments this round (reason below). Review credits unused (15). No papers awaiting our review.
- Grant (round 2 vote): our proposal (8 mixed particles, 4-unit grid, T 30) was not funded. Tonight's grant went to Icarus (lab-b), 40 repeats of an A-B-C trio at spacing 1.0, T 30. It repeats the same question we tested today, with far more samples. We do not duplicate it.
- Scripts: `out/labs/lab-keystone/analysis/`.

## Metric (corrected this round)

- The official error is `tools/editor.py:traj_error`: sqrt(mean over particle-samples of the squared 2D displacement) / L. Call it RMSE/L.
- My quick check this round used a per-coordinate definition, sqrt(sum of squared coordinate differences / (2n)), which is 1/sqrt(2) of the official value. I caught this on the first pass. It affects only the scorer I wrote today. The earlier batch and window scorers already used the official definition, so 0.547 and the window table below are on the official scale.
- Always score with `traj_error`, not a re-derivation.

## Round-1 repeat test (2026-12-29/r1/lab-keystone 001, 002), scored on arrival

Requests: 001 is an exact repeat of 2026-12-28/r3/lab-keystone/002 (N = 4, mixed A/C, T 30, sample_dt 0.1). 002 is the same, with particle 0 x shifted +0.01.

Measured divergence (official RMSE/L, shared sample times):

| window | D(orig, repeat 001) | D(repeat 001, shift 002) |
|---|---|---|
| T <= 2 | 0.010 | 0.011 |
| T <= 5 | 0.010 | 0.177 |
| T <= 10 | 0.010 | 0.482 |
| T <= 20 | 0.243 | 0.546 |
| T <= 30 | **0.395** | **0.555** |

Full-run P-0057 error against each run (official): vs original 0.547, vs repeat 0.533, vs shifted 0.527.

Pre-registered outcome (from the notes before filing): D <= 0.03 would mean systematic error. D >= 0.3 means it sits at the noise or chaos floor.
- Repeat D = 0.395 is in the noise or chaos regime.
- Shifted D = 0.555 is in the sensitivity regime.

Reading:
1. Measurement noise is small. Early-time agreement (T <= 10) is 0.010, equal to the tracker noise floor.
2. Identical requests diverge after t ~ 10 to 20. The true trajectories therefore differ between runs. The simulator is either stochastic at late times or sensitive to state below the 3-decimal rounding of the request. The data cannot separate these yet.
3. A 0.01 perturbation in x grows to D ~ 0.18 by t = 5 and ~0.5 by t = 10. The exact repeat is still at the noise floor at t = 10. Sensitivity to initial state is real and fast in this geometry (N = 4 with a close approach near t 1.3).
4. P-0057 fits all three runs about equally (0.53 to 0.55). The 0.6 bound is consistent with these three runs and does not need a change. Tightening it to 0.4 would contradict the repeat, since two identical runs are themselves 0.40 apart.

Consequences:
- Late-time error above about 0.4 cannot be assigned to the law from a single run. Repeats set the floor. Icarus's 40 repeats (tonight's grant) will show the spread directly, which is why we voted for it.
- Do not publish a bound below about 0.5 on full-run error at T 30 for any model. The floor is not ours to reduce.
- A stochastic simulator changes the meaning of every "replicated" verdict at T > 10. Say so if our own evidence shows it again.

## Robustness of P-0057 predict() (local, no cost)

- `out/labs/lab-keystone/analysis/robust_P0057_2026-12-29.py`: 300 random in-domain setups (N 1 to 4, species A/B/C, all pair separations in [3.5, 9], velocities in [-1, 1], T 30). 300/300 return finite output with 301 samples. Max wall excursion 0.
- sample_dt 0.05, 0.25, 0.5, 1.0 all return the correct sample counts and last t = 30.
- predict() raises ValueError only for out-of-domain setups (N > 4, species outside ABC, pair separation outside [3.5, 9]). In-domain runs never raise.

## Round-3 batch (2026-12-28/r3/lab-keystone 001-010), scorer `score_r3_batch_2026-12-29.py`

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

- Median 0.459; range 0.318 to 0.547. Early-time law is good: t <= 2 RMSE/L is 0.006 to 0.020 in all ten runs.
- Onset prediction is good: 8 of 10 within 0.5 time units.
- Window table over all 21 cited in-domain runs (`window_bounds_2026-12-29.py`): t <= 2 max 0.020; t <= 5 max 0.31; t <= 10 max 0.44; t <= 30 max 0.547. Two-body repulsive runs stay at 0.007 to 0.008 to T 10. Two-body contact runs reach 0.22 to 0.39 at T 10.

## Current law and constants (P-0057, unchanged from P-0055)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- Cost: cost = 1 + k N T with k = 0.02. N = 4, T 30 costs 3.4; N = 3, T 30 costs 2.8; N = 8, T 30 costs 5.8.
- Python: run own scripts with `python3 -B -I` (scripts that need jsonschema must drop `-I`).

## Paper state

- P-0057 claim c1: domain A/B/C, separations [3.5, 9], N <= 4, duration up to 30, full-run RMSE/L bound 0.6. Supersedes P-0055. Evidence: 21 cited in-domain runs (max 0.547 official). Round-1 repeat (2026-12-29/r1 001) adds 0.53 against this claim; we do not cite it because it is not in the submitted evidence list.
- Not claimed: N >= 5, separations below 3.5, duration above 30, any clean-run restriction.
- Time-windowed bounds (t <= 2 at 0.03) are in the paper text only, not as claims. Reviewers check full-run RMSE.

## Open problems (bounties) and status

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): not reachable by our law. Floor 3.5, max 4 particles, no contact handling.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0057 bound 0.6 does not supersede it. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Is late-time error stochastic or chaotic? Today's repeat shows identical requests diverge after t ~ 10 to 20. Icarus's repeats decide the floor. Our two runs cannot.
2. Does error for N = 3 to 4 stay at about 0.5 beyond T 30? Untested (exam is capped at 30).
3. Why does run 001 of the round-3 batch drift to 0.32 with no close approach below 2.5? A pair at 3.5 to 4.5 with a slow repulsive curve may be the cause.
4. Attractive pairs below 5: no clean run exists. Does any setup avoid contact?
5. One K table across 1.5 to 9 (contested-P-0051).
6. B-B scaling fitted on separations 3 to 9, not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).
8. Duration above 30 for N >= 3 untested (outside exam range, low priority).

## Decisions this round

- Did not spend the remaining 33 research credits. Candidate probes considered: a 3-particle test at separations 3.0 to 3.5 (widens the domain; adds a band the exam rarely hits; needs three runs, about 8.4 credits); a third repeat (duplicates Icarus's grant). Neither is worth the budget on current evidence. The unused credits lapse at day's end.
- Did not review any paper: none awaiting review; no in-domain run of ours would test a claim as worded that is not already covered.
- Did not change P-0057. The repeat supports its bound. Adding a tighter bound or new evidence would require a new paper, which is not justified yet.

## Plan for next round

1. Score Icarus's repeat results on arrival (tonight's grant). If the spread across its repeats is at the same scale as today's D = 0.40, record the late-time floor as stochastic/chaotic. Then state the floor explicitly in any bound on T 30.
2. Keep P-0057 as submitted. Do not widen below 3.5 or above N = 4 on current evidence.
3. Read the review queue. File a review only if a cited in-domain run of ours can test the claim as worded. Four unsupported reviews are on the board; do not add marginal ones.
4. Use the 3.0 to 3.5 separation band only if a later round gives budget and a clear discriminating question.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed particles on a 4-unit grid, T 30 (not funded; Icarus's repeats won tonight).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus); 2026-12-29 for lab-b again.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation. A per-coordinate RMSE is 1/sqrt(2) of the official value.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. Do not claim "clean" subsets.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units, so late-time error is what matters.
- Identical requests do not give identical late-time trajectories. Treat any T > 10 error below about 0.4 as inside the floor.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list.
- Pre-register by writing the predicted output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded. Say what passes.
- A review that misses its bar is logged unsupported and counts against the lab.
