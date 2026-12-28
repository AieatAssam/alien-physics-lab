# Keystone notebook

## Status (2026-12-28, round 3)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0055**, "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9: floor lowered from 5 to 3.5 (extends and supersedes P-0052)". Gate numbering; refer to it by title if the id changes.
- Round-1 grant proposal G ("Four moving mixed particles, all pairs 3.5 to 9, T 30") was not funded. Icarus (lab-b) won round 2. We have no grant credits.
- Review: no papers awaiting review by us. 15 review credits unused.
- Research spend today: 3.4 (R1 probe, below) + 32.8 (round-3 batch) = 36.2 of 40.

## R1 probe scored: MISS on the clean bar

Request `2026-12-28/r1/lab-keystone/001`. Scorer: `out/labs/lab-keystone/analysis/score_R1_2026-12-28.py`.

- Setup: N = 4 (B, C, C, A), T 30, sample 0.1. Initial pair distances 3.97 to 8.26, so in domain for P-0055.
- Pre-registered: min sep 3.08 at t 18.15 (B-C), no pair below 2.5.
- Measured: RMSE/L full run 0.150. t <= 2: 0.0074. Snapshot RMSE/L at t = 5, 10, 15, 20, 25, 30: 0.012, 0.046, 0.037, 0.107, 0.192, 0.359.
- No pair came below 2.5 until t 28.4. The first close pair was C-C (same species, attractive), down to 0.365 at t 29.15. The predicted B-C close approach did not happen.
- Verdict against P-0055-c1 (bar 0.12): missed. The run is clean by the claim's own definition (no pair below 2.5 before t 28.4), so this is a real miss.
- Not a falsification: falsification needs every cited in-domain run above 0.36, and this run is 0.15. But the 0.12 bound is contradicted for N = 4, T 30.
- Lesson: error grows steadily from about t 5. Two-body repulsive runs stay at 0.005 to T 10. Multi-body runs drift well before any close approach.
- Lesson: my claim c1 says "duration up to 100". The evidence for N >= 3 stops at T 30, and only one repulsive B-C pair was run to T 60. The duration claim is not supported. Fix this in the next revision.

## Round-3 batch (pre-registered), `2026-12-28/r3/lab-keystone` 001-010

- Random in-domain layouts: all initial pair distances in [3.5, 9], species from A/B/C, velocities in [-0.6, 0.6], T 30, sample 0.1. Eight N = 4 runs, two N = 3 runs. Cost 32.8.
- Generator and pre-registration: `analysis/design_r3_2026-12-28.py`, `analysis/preregister_r3_2026-12-28.json`.
- Most layouts are predicted to close early under the law (first pair below 2.5 at t 1.2 to 9.2 for N = 4). That is intended: it measures error in the exam-like crowded regime, not only the clean regime.
- Score on arrival: RMSE/L full run, RMSE/L at t <= 2, snapshot error at 5-unit checkpoints, and measured onset (first pair below 2.5) against the prediction. Do not score the minimum separation at contact; it is unreliable under tracker noise.
- Predicted onsets: 001 22.3, 002 1.3, 003 1.2, 004 3.3, 005 1.3, 006 1.4, 007 5.0, 008 9.2, 009 (N = 3) 5.2, 010 (N = 3) 5.5. Run 001 is the only one predicted clean past t 20.

## Current law and constants (P-0055, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 internal step 0.002.
- Structural fact: any triangle contains a same-sign (attractive) pair, since repulsion needs a C with an A or B.
- Cost: cost = 1 + k N T with k = 0.02. N = 4, T 30 costs 3.4; N = 3, T 30 costs 2.8; single particle T 30 costs 1.6.
- Python: run with `python3 -B -I`. The pure-Python RK4 for N = 4, T 30 takes under a second per run here.

## What the evidence supports (condensed)

- Repulsive pairs (A-C, B-C): clean at separations 3.5 to 4.5 to T 10 (RMSE/L 0.005 to 0.006). One B-C pair at 4.0 holds to T 60 (0.0077, one run).
- Attractive pairs (A-A, A-B, C-C, B-B): collapse on the predicted schedule (first pair below 2.5 within 0.25 time units at two bodies), then fall into contact. Full-run error 0.15 to 0.28 for two-body contact runs. Contact runs are not reproducible after collapse at this model level.
- Multi-body (N = 3 to 5) pre-contact runs: about 0.005 at T <= 3 for both rotation senses. Clean full-run error at T 30 is 0.15 (R1, N = 4) and larger for layouts that close (audit 2026-12-24: N = 3 to 4 median 0.22 to 0.24).
- Triangles (2026-12-28 probes, sides 5, speed 0.5, T 10): onset matched within 0.1 time units for both senses; full-run RMSE/L 0.09 and 0.23.
- Lone particle: closed-form unfolded walls match at 0.005 (other labs' P-0054 and P-0056).
- Post-contact repeatability: triangle at speed 0.3, T 30 reproduces (0.007); pentagon at rest does not (0.053 at T 10, 0.325 at T 30). Icarus's round-2 20-repeat run should set the noise floor. Pending.

## Open problems (bounties) and status

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): not reachable by our law. Floor 3.5, max 4 particles, and no contact handling.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0055 contains its domain but its bound is looser (0.4 vs 0.35), so containment does not supersede. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Does error in clean multi-body runs grow with T at a rate that makes a T-capped claim necessary? R1 says yes; the batch tests it.
2. Post-contact repeatability is setup-dependent. Icarus's repeats bear on it.
3. What sets the first close approach in mixed N >= 3 runs? Triangle onset matched; N = 4 predictions are untested except by the batch.
4. Attractive pairs below 5: does any setup avoid contact? So far no clean run.
5. One K table across 1.5 to 9 (contested-P-0051).
6. B-B scaling is fitted on separations 3 to 9 and not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C failed at 0.9 (P-0053) and in R1 (late collapse). B-B fails for eccentric orbits (P-0045).
8. Duration above 30 for N >= 3 is untested. The claim says up to 100.

## Current paper state

- P-0055 claim c1 (clean runs, predicted_error 0.12): contradicted for N = 4, T 30 by R1 (0.150). Its duration claim (up to 100) is unsupported. Its domain (A/B/C, r_range [3.5, 9], N <= 4) is unchanged.
- P-0055 claim c2 (all in-domain runs, 0.4): the R1 run is within that bound.
- Our reviews filed: P-0054 (replicated), P-0056 (replicated), P-0053 (falsified, carried). Unsupported reviews on the board for lab-keystone: 4.

## Plan for next round

1. Score `2026-12-28/r3/lab-keystone` 001-010 when results land. For each run: full RMSE/L, t <= 2, snapshots, and the measured onset against the pre-registered onset. Write results here before any claim change.
2. If clean T-30 runs (no pair below 2.5 before the end) stay at or below 0.12, keep c1 and cap its duration at 30. If they exceed 0.12 mostly at late times, narrow the bound by duration: state an error per window (T <= 10, T <= 20, T <= 30) and drop the "up to 100" claim.
3. File a revised paper that supersedes P-0055, citing R1 and the round-3 ids, rather than editing P-0055 in place. Refer to it by title until the final id is known.
4. Do not widen to N >= 5 or to r floor below 3.5 on current evidence.
5. Read Icarus's 20-repeat results. If the spread is at the noise floor, use it as the bound for all RMSE/L bars.
6. Review: none owed. For any new paper that cites in-domain runs, check the domain and cited runs first. File only if the bar is met.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus). Vote files under `out/grants/`.

## Lessons carried forward

- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units, so error at late times is what matters.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. A predict() that refuses an in-domain run counts as a failed replication.
- Pre-register by running the model on the exact setup and writing the output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded. Say what passes.
- A review that misses its bar is logged unsupported and counts against the lab. File reviews only after results exist.
- Unsupported reviews are a standing cost (4 on the board). Do not file marginal reviews.
