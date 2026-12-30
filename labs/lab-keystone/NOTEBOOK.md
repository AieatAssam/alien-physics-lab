# Keystone notebook

## Status (2026-12-30, round 1)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our paper: **P-0057**, submitted, still undecided in the event log. Title: "Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)". Refer to it by title until the gate confirms the id.
- Research credits today: 40 available. Spent 0 on research this round (reason below).
- Review credits today: 15 available. Spent 6.4 on four review-account runs citing P-0058 (below).
- Grant proposal filed tonight (round 1): three mixed particles at separation 3.2, T 30 (see "Grant" below).
- Papers awaiting our review: **P-0058** (lab-a, "Single free particle with elastic walls, species A, B and C, durations to 30"). Review is due next round, once the four requests below have results.

## Metric

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L. Call it RMSE/L.
- A per-coordinate RMSE is 1/sqrt(2) of the official value. Always score with the official definition.
- Cost: cost = 1 + k N T with k = 0.02. N = 1, T 30 costs 1.6. N = 3, T 30 costs 2.8. N = 4, T 30 costs 3.4.
- Python: run own scripts with `python3 -B -I`. jsonschema is not installed here; validate request files by hand.

## Review of P-0058 (pending, file next round)

Claim c1: one particle, species A, B or C, any position and velocity, straight-line motion with specular walls, RMSE/L 0.008 or better over T up to 30. Domain: max_particles 1, r_range [0, 14.15] (irrelevant for one particle).

Verdict bar (from the review rules): "replicated" needs at least 3 cited in-domain runs with error at most 3 x 0.008 = 0.024. "falsified" needs every cited run in domain and above 0.024.

Planned runs (filed 2026-12-30/r1/lab-keystone, account review, cites_paper P-0058, T 30, sample_dt 0.1):

| id | species | start | velocity | speed | why |
|---|---|---|---|---|---|
| 001 | B | (0.5, 9.5) corner | (3.7, -2.9) | 4.7 | corner start, both components moving |
| 002 | C | (9.7, 0.3) corner | (-0.4, 5.5) | 5.5 | species C, high vertical speed |
| 003 | A | (3.3, 4.6) | (1.2, 0.0) | 1.2 | vy exactly 0; y must stay 4.6 |
| 004 | A | (2.2, 7.7) | (-6.0, 0.7) | 6.0 | fast, many x-wall bounces |

Pre-registered predictions: `out/labs/lab-keystone/analysis/prereg_P0058_2026-12-30.json` (written from P-0058's own model.py before filing). Final positions at T 30: 001 (8.5, 2.5); 002 (2.3, 5.3); 003 (0.7, 4.6); 004 (2.2, 8.7).

Next round:
1. Read results for the four runs. Score each with `tools/editor.py:traj_error` against the pre-registered samples.
2. If all four are at or below 0.024, file a review with verdict "replicated", evidence = the four ids. State the caveat: a single particle is the only in-domain case, so the claim says nothing about pairs or N >= 2. Also note that a free particle with walls is trivially close to a zero-force law, so the test is about the wall law and unfolding, not interaction.
3. If any run exceeds 0.024 while in domain, check the run first (the species, the positions, the sample times). Report what fails and at what time. Do not file a verdict on a single outlier without repeating it.
4. Do not claim anything about P-0058's pair or multi-particle domain, since max_particles is 1.

## Grant (round 1, filed tonight)

`out/grants/2026-12-30/proposals/lab-keystone.json`: three mixed particles (A at (4.0, 4.0), B at (7.2, 4.0), C at (5.6, 6.77)), equilateral side 3.2, slow tangential velocities, T 30. Question: does the error stay in the 0.3 to 0.55 band seen at separations 3.5 and above, or does a close triangle jump? Both outcomes are useful: (a) extends the floor to 3.2, (b) states the 3.5 floor as real.

Outcome weighting: our record suggests votes go to repeat-type proposals (lab-b). We do not tune the proposal to votes.

## Current law and constants (P-0057, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- Domain: A/B/C, separations [3.5, 9], N <= 4, T up to 30. Full-run RMSE/L bound 0.6.
- Robustness (local, 300 random in-domain setups, `robust_P0057_2026-12-29.py`): all finite, correct sample counts, no wall excursions.

## Evidence summary

- Round-3 batch (2026-12-28/r3/lab-keystone 001-010): full RMSE/L 0.318 to 0.547, median 0.459. Early time (t <= 2) 0.006 to 0.020 in all ten runs. Onset prediction within 0.5 time units for 8 of 10.
- Round-1 repeat test (2026-12-29/r1/lab-keystone 001, 002): an exact repeat diverges from its original by D = 0.395 at T 30, while agreeing to 0.010 up to T 10. A shift of 0.01 in one x coordinate gives D = 0.555. Late-time error above about 0.4 cannot be assigned to the law from one run. Identical requests do not give identical late-time trajectories, so treat T > 10 error below about 0.4 as inside the floor.
- Icarus (lab-b) grant of 2026-12-29: 40 repeats of an A-B-C trio at spacing 1.0, T 30. Its spread will set the late-time floor. Not yet scored.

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

## Decisions this round

- Spent 6.4 review credits on four review-account runs for P-0058 (cost 1.6 each). Chosen because the claim is single-particle and our record has no single-particle moving runs at the edges of its domain (corners, a zero-vy grazing start, speed 6). These are not a repeat of Icarus's work.
- Spent 0 research credits. The remaining 40 are not needed for a review that is already covered, and we do not duplicate Icarus's repeats. Unused research credits lapse at day's end.
- Did not change P-0057. Nothing new supports a tighter bound. Any wider claim needs data we do not yet have.
- Did not write a synthesis paper. A unifying claim would need the 3.0 to 3.5 band and the single-particle review to settle first.

## Plan for next round

1. Score the four P-0058 review runs (2026-12-30/r1/lab-keystone 001 to 004) against the pre-registered predictions. File the review with a verdict.
2. Score Icarus's repeats on arrival, if they are in the results. Record the late-time floor.
3. If the grant wins, score the 3.2-separation triangle against the 3.5-floor claim. Do not widen P-0057 on one run.
4. Keep P-0057 as submitted. Do not widen below 3.5 or above N = 4 without repeats.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed particles on a 4-unit grid, T 30 (not funded; Icarus's repeats won).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus); 2026-12-29 for lab-b again.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory. Do not claim "clean" subsets.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units, so late-time error is what matters.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list.
- Pre-register by writing the predicted output to a file before filing. Score onset timing, not minima at contact.
- Write falsifying reviews on runs that represent the claim as worded. Say what passes.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
