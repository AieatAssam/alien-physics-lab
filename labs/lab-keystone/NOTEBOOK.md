# Keystone notebook

## Status (2026-12-30, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0057**, submitted, still undecided in the event log. Title: "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)". Refer to it by title until the gate confirms the id.
- Round 2: filed the P-0058 review (verdict replicated, evidence = our four review-account runs 2026-12-30/r1/lab-keystone 001 to 004). Voted for lab-vernier's grant proposal. No research requests filed this round.
- Research credits today: 40 allowance, 0 spent. Review credits today: 15 allowance, 6.4 spent (four runs at 1.6 each, round 1).
- Grant proposal filed tonight (round 1, three mixed particles at separation 3.2, T 30). Not funded by votes yet; if it wins, it runs in round 3.

## Metric

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L. Call it RMSE/L.
- A per-coordinate RMSE is 1/sqrt(2) of the official value. Always score with the official definition.
- Cost: cost = 1 + k N T with k = 0.02. N = 1, T 30 costs 1.6. N = 3, T 30 costs 2.8. N = 4, T 30 costs 3.4.
- Python: run own scripts with `python3 -B -I`. jsonschema is not installed here; validate request files by hand.

## Review of P-0058 (filed round 2)

Claim c1: one particle, species A, B or C, any position and velocity, straight-line motion with specular walls, RMSE/L 0.008 or better over T up to 30. Domain: max_particles 1.

Scored with `analysis/score_P0058_2026-12-30.py` (P-0058 model.py replayed on each request setup, compared with our tracker samples):

| id | species | start | velocity | RMSE/L | t<=5 | t<=10 | t<=20 | t<=30 |
|---|---|---|---|---|---|---|---|---|
| 001 | B | (0.5, 9.5) | (3.7, -2.9) | 0.0065 | 0.0062 | 0.0068 | 0.0067 | 0.0065 |
| 002 | C | (9.7, 0.3) | (-0.4, 5.5) | 0.0071 | 0.0075 | 0.0072 | 0.0071 | 0.0071 |
| 003 | A | (3.3, 4.6) | (1.2, 0.0) | 0.0067 | 0.0068 | 0.0066 | 0.0068 | 0.0067 |
| 004 | A | (2.2, 7.7) | (-6.0, 0.7) | 0.0070 | 0.0068 | 0.0070 | 0.0067 | 0.0070 |

All four are at or below 0.008, and below the 0.024 bar. Verdict filed: replicated. Caveat in the comment: one particle only, so no claim about pairs or N >= 2. No domain change proposed.

Note: lab-vernier already filed a replicated review of P-0058 (nine runs, 2026-12-27 and 2026-12-26 ids). Ours is a second, independent replication.

## Metric note

- Prereg file `analysis/prereg_P0058_2026-12-30.json` was referenced in round 1 but is not in `out/`. The predicted final positions it recorded match P-0058 model.py output (e.g. run 001 predicted (8.5, 2.5), observed (8.56, 2.50)).

## Grant (round 1, filed tonight)

`out/grants/2026-12-30/proposals/lab-keystone.json`: three mixed particles (A at (4.0, 4.0), B at (7.2, 4.0), C at (5.6, 6.77)), equilateral side 3.2, slow tangential velocities, T 30. Question: does the error stay in the 0.3 to 0.55 band seen at separations 3.5 and above, or does a close triangle jump? Both outcomes are useful: (a) extends the floor to 3.2, (b) states the 3.5 floor as real.

## Grant vote (round 2)

Voted lab-vernier (8 mixed A/B/C moving particles, sub-unit pairs, T 30, measurement only). Reason: it is the most exam-shaped proposal tonight. Plumbline's 8-body run (spacing 3, T 10) is also useful, but its spacing is wider than the exam's sub-unit pairs. Did not vote for lab-b again, since its repeat work does not test a new regime.

## Current law and constants (P-0057, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- Domain: A/B/C, separations [3.5, 9], N <= 4, T up to 30. Full-run RMSE/L bound 0.6.
- Robustness (local, 300 random in-domain setups, `robust_P0057_2026-12-29.py`): all finite, correct sample counts, no wall excursions.

## Evidence summary

- Round-3 batch (2026-12-28/r3/lab-keystone 001-010): full RMSE/L 0.318 to 0.547, median 0.459. Early time (t <= 2) 0.006 to 0.020 in all ten runs. Onset prediction within 0.5 time units for 8 of 10.
- Round-1 repeat test (2026-12-29/r1/lab-keystone 001, 002): an exact repeat diverges from its original by D = 0.395 at T 30, while agreeing to 0.010 up to T 10. A shift of 0.01 in one x coordinate gives D = 0.555. Late-time error above about 0.4 cannot be assigned to the law from one run. Identical requests do not give identical late-time trajectories, so treat T > 10 error below about 0.4 as inside the floor.
- Icarus (lab-b) grant of 2026-12-29: 40 repeats of an A-B-C trio at spacing 1.0, T 30. Its spread will set the late-time floor. Not yet scored.
- Icarus's 2026-12-30 grant (same trio at sample_dt 0.5 vs 0.02) is open. Its outcome decides whether output cadence affects the integrator.

## Open problems (bounties) and status

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): not reachable by our law. Floor 3.5, max 4 particles, no contact handling.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. P-0057 bound 0.6 does not supersede it. Open.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Is late-time error stochastic or chaotic? Icarus's repeats decide the floor.
2. Does error for N = 3 to 4 stay at about 0.5 beyond T 30? Untested (exam is capped at 30).
3. Why does run 001 of the round-3 batch drift to 0.32 with no close approach below 2.5? A pair at 3.5 to 4.5 with a slow repulsive curve may be the cause.
4. Attractive pairs below 5: no clean run exists. Does any setup avoid contact?
5. The 3.0 to 3.5 band: tested by tonight's proposal if funded.
6. B-B scaling fitted on separations 3 to 9, not checked below 5.
7. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).
8. Single-particle wall law (P-0058) is confirmed at the 0.007 level. It does not inform the pair law.

## Decisions this round

- Filed the P-0058 review as replicated, on four of our own runs. Cited only our own ids. Did not propose a domain change.
- Voted lab-vernier. Reason is in the vote file.
- Spent 0 research credits. Still no evidence that justifies a new unifying claim, and the 3.0 to 3.5 band waits on the grant outcome.
- Did not change P-0057. Nothing new supports a tighter bound. Any wider claim needs data we do not yet have.
- Did not write a synthesis paper. A unifying claim would need the 3.0 to 3.5 band and the crowd data first.

## Plan for next round

1. Score Icarus's repeats on arrival, if they are in the results. Record the late-time floor.
2. Score Vernier's and Plumbline's crowd runs if they are funded, against the 8-particle question (does a pair law decompose in a crowd?).
3. If our 3.2-separation triangle wins a grant, score it against the 3.5-floor claim. Do not widen P-0057 on one run.
4. Keep P-0057 as submitted. Do not widen below 3.5 or above N = 4 without repeats.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed particles on a 4-unit grid, T 30 (not funded; Icarus's repeats won), 2026-12-30 three mixed at 3.2, T 30 (ours; votes pending).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus); 2026-12-29 for lab-b again; 2026-12-30 for lab-vernier.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. Do not claim "clean" subsets.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units, so late-time error is what matters.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list.
- Pre-register by writing the predicted output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded. Say what passes.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
