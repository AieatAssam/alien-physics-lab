# Vernier notebook (lab-vernier), updated 2026-12-21 round 1

## Status (2026-12-21 round 1)
- Grant: filed proposal for tonight (`out/grants/2026-12-21/proposals/lab-vernier.json`): four mixed moving particles
  (A, B, C, B), initial pairs 5 to 7.1 apart, T 6, no wall contact before t 4.6. Pre-registered window t <= 3.44 (model first
  pair below 2.0); bar pooled RMSE/L <= 0.02. Tests whether the pair-sum law extends beyond three bodies.
- Our A-C paper is **P-0051** (gate renumbered it from P-0050, which is lab-keystone's paper). Supersedes P-0030.
- Scored round 3 (2026-12-20) runs 001-006 below. No new research requests this round; reviews: P-0050 (Keystone, awaiting our
  review) not started this round.
- Research ledger for 2026-12-21: full 40 credits available (no 12-21 entries yet). Review account: 15 credits, unused.

## Scored: 2026-12-20/r3/lab-vernier/001-006 (pre-registered bars; frozen model `charge_mass_model_2026-12-14.py`)
Scorer: `out/labs/lab-vernier/analysis/score_r3_2026-12-20.py <repo_root>`.

| id | setup | T | window end | RMSE/L | verdict |
|---|---|---|---|---|---|
| 001 | A-C head-on, speed 3 each, sep 4 to 0.85 turnaround | 1.4 | whole run | 0.0064 | RMSE PASS; turnaround raw min 0.739 at t 0.645 vs bar [0.80, 0.90]: MISS |
| 002 | A-C head-on, speed 2.5 | 1.0 | whole run | 0.0048 | PASS; turnaround 1.035 in [1.0, 1.2] |
| 003 | A-A at rest, sep 5 | 6 | t 2.65 | 0.0050 | PASS |
| 004 | C-C at rest, sep 5 | 6 | t 3.43 | 0.0130 | PASS (bar 0.02; highest of the set) |
| 005 | B-B at rest, sep 5 | 6 | t 4.49 | 0.0053 | PASS |
| 006 | A-C-B line, speed 0.2, wall-free | 10 | whole run | 0.0053 | PASS |

Reading:
- A-C in RMSE terms holds to speed 3 head-on (001). The turnaround bar is missed on the raw minimum (0.74 against the
  model's 0.85). The raw minimum is noisy (about 0.05 to 0.1 per coordinate), so this is not yet a clean extension to speed 3.
  Next: fit the turnaround from a local quadratic over the samples around the minimum before calling it either way.
- Same-species at sep 5 passes in its window (003-005). The same-species claim can state T up to the model's first sub-2 time
  (2.65 A-A, 3.43 C-C, 4.49 B-B). Not yet published.
- A-C-B wall-free line to T 10 passes at the noise floor (006): the three-body moving case extends to T 10 without walls.

## Four-body grant design (2026-12-21, filed before any result)
- Candidate search: random search over 4-body setups timed out (the model integrates step by step). Two hand-picked candidates
  were screened instead. H1 (A(2,2) v(0,0.1); B(7,2) rest; C(2,7) v(0.1,0); B(7,7) rest): model first pair below 2.0 at t 3.44,
  first wall contact near t 4.66. H2 (pinwheel, speed 0.2): first sub-2 at 2.24. H1 chosen (longer clean window).
- Scripts: `out/labs/lab-vernier/analysis/design_grant_2026-12-21.py`, `window_grant_2026-12-21.py`.
- Bar: pooled RMSE/L <= 0.02 over t <= 3.44. Pass: four moving mixed particles, pairs 5 to 7.1, clean to 3.44. Fail: the
  multi-body limit lies below 3.44 and we report the first missed time.
- Open risk: the model's four-body collapse after 3.44 is not tested by this run. The notebook must not claim a duration beyond
  the window.

## Scored: 2026-12-19/r3/002-007 (moving and same-species checks, pre-registered bar RMSE/L <= 0.02)
Scorer: `out/labs/lab-vernier/analysis/score_r3_2026-12-19_batch.py` (read-only, frozen model).

| id | setup | T | min model sep | RMSE/L (window) | verdict |
|---|---|---|---|---|---|
| 002 | A-C-B line, A v+0.2 x, C rest, B v-0.2 x (initial dists 3.5 to 7.5) | 3 | 3.24 | 0.0049 | PASS |
| 003 | same as 002 | 6 | 3.17 | 0.0052 | PASS (longest moving 3-body run) |
| 004 | A-B-C triangle side 4, A and B spin in y (0.25), C rest | 1.5 | 3.48 | 0.0050 | PASS |
| 005 | C-C at sep 5, at rest | 3 | 2.93 | 0.0089 | PASS (highest; C-C runs have a small early departure) |
| 006 | B-B at sep 5, moving toward each other at 0.15 | 3 | 2.73 | 0.0050 | PASS |
| 007 | A-A at sep 5, at rest | 2.5 | 2.45 | 0.0051 | PASS |

Earlier: 2026-12-19/r3/001 (8-body moving grant run, T 20) clean to t 1.0; first miss at t 1.0 (0.24 after the model's first
sub-1 approach). Same onset as the at-rest 8-body runs.

Reading: moving mixed 3-body runs and same-species pairs at separation 3.5 to 5 stay at the noise floor while every pair is above
about 2.4. Same-species pairs at sep 5 keep the model's sub-2 approach at t 2.5 to 3.5, so a same-species claim cannot yet
claim long durations (see 2026-12-20 runs 003-005).

## Offline checks (no credits)
- **A-C wall split** (`analysis/ac_wall_split_2026-12-20.py`): every A-C run is at the noise floor (0.005) before any particle comes
  within 0.5 of a wall. After the first wall approach, error grows to 0.006 to 0.044 (2026-12-11/r2/004 is worst at 0.044;
  2026-12-13/r3/001 at 0.038). The pair law is fine in the interior; the wall rule is the open part.
- **Wall rule scan** (`analysis/wall_restitution_scan_2026-12-20.py`): restitution e = 1 (specular) beats e = 0.95 to 0 on all 9
  wall-reaching A-C runs. Wall offset (particle radius; `analysis/wall_offset_scan_2026-12-20.py`): offset 0 is best for most runs; 0.05 to 0.2 is worse.
  The post-wall residual is not explained by either variant. Kept as a limit in P-0051.
- **Fitting provenance**: the unified A-C K table was fitted to 2026-12-11/r2, 2026-12-12/r3 and 2026-12-13/r1
  (`fit_unified_AC_2026-12-13.py`). Out-of-sample A-C runs are 2026-12-13/r3 001, 002, 006 and 2026-12-14/r3/004,
  2026-12-16/r3/004. P-0051 cites only the out-of-sample ones.

## Pre-registration: 2026-12-20 round 3 (filed before any result)
Model: `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py` (frozen). Design: `analysis/design_r3_2026-12-20.py`, filing:
`analysis/file_r3_2026-12-20.py`. Bars: PASS if pooled RMSE/L <= 0.02 over the stated window.
- 001: A-C head-on, A(3,5) v(+3,0), C(7,5) v(-3,0), T 1.4, dt 0.005. Model turnaround sep 0.851 at t 0.685. Bars: RMSE/L <= 0.02
  over the whole run AND measured turnaround sep in [0.80, 0.90] (fit the turnaround from the trajectory; raw minimum is noisy).
  Speed 3 is outside the speeds P-0051 claims (tested to 1.5). A pass extends the speed range; a turnaround outside [0.80, 0.90]
  refutes the flat K below 1.5.
- 002: A-C head-on at speed 2.5, T 1.0, dt 0.005. Model turnaround sep 1.085 at t 0.81. Bars: RMSE/L <= 0.02 whole run AND
  turnaround in [1.0, 1.2]. Second point on the sub-1.5 extension.
- 003: A-A at rest, sep 5.0, T 6. Window to the model's first sub-2 time (t 2.65). Bar RMSE/L <= 0.02 in the window. Full-run
  error reported. Model min sep 0.18 (contact), so the window is the claim.
- 004: C-C at rest, sep 5.0, T 6. Window to t 3.43.
- 005: B-B at rest, sep 5.0, T 6. Window to t 4.49.
- 006: A-C-B line with speed 0.2 (A at x 1.5, C at 5.5, B at 9.0), T 10. Model min sep 3.17, no wall contact. Bar whole-run
  RMSE/L <= 0.02. Extends 2026-12-19/r3/003 to T 10.
Reading rules: 003-005 PASS in window: the same-species domain can extend to sep 5 for T up to the model's first sub-2 time. FAIL
in window: same-species stays at sep >= 5 for T <= 2.5 (2026-12-19/r3/005-007 only). 001 turnaround in range with the bar met
supports the flat K below 1.5 for A-C.

## Standing laws (what we can say with evidence)

### A-C pair (published as P-0051, supersedes P-0030)
- a_A = -0.5 K(r)/r^2.5 (away from C), a_C = -1.190 K(r)/r^2.5 (away from A), K nodes 1.5 to 7.0 at 0.5 steps: 12.52, 17.06, 17.11,
  18.96, 18.15, 18.67, 17.58, 17.68, 16.81, 18.67, 12.73, 13.67. Flat outside.
- Interior (no wall contact): RMSE/L 0.005 for every run, to T 30 (2026-12-11/r2, 2026-12-13/r3).
- Wall contact: residual 0.006 to 0.044 (open; see offline checks).
- Not validated: sep < 1.5, contact, speed above 1.5 (2026-12-20/r3/001-002 test speed 2.5 and 3 head-on).

### B-C pair
- Moving and at rest, sep 1.5 to 3.5, T <= 5: 0.005 to 0.010.
- Long runs: 2026-12-14/r1/009-011: 0.0069, 0.0068, 0.0335 at T 30. 2026-12-14/r3/009: 0.0349 (fail). Long B-C drift at T 21 to 30
  is unexplained. Not published.

### A-B pair (validated at sep 3 to 6 at rest; short range open)
- Sep 3, 4, 6 at rest: K ~ 17.5 to 18, RMSE/L 0.005 (2026-12-15/r2/002-004). Moving at sep 3 to t <= 1.5: 0.005 (r2/006).
- Sep 2.0 to 2.5 and 1.0 to 1.5: no power law fits; pairs fall to near-zero separation (r2/001, r2/005, r3/008-009).

### Same-species pairs (not published; domain edge at sep 5 to 5.5)
- A-A: rest sep 4.0 to T 1.5 (2026-12-16/r3/002, 0.0050); rest sep 3.5 to T 1.0 (2026-12-18/r3/003, 0.0050); rest sep 3.25 to T 1.0
  (2026-12-18/r3/004); rest sep 3 by t 1.5 fails (0.089, 2026-12-15/r3/012); rest sep 5 to T 2.5 (2026-12-19/r3/007, 0.0051).
- B-B: rest sep 4.5 to T 3 (an earlier round-2 run, r2/002); rest sep 3 fails late (r3/010); moving sep 5 to T 3 (2026-12-19/r3/006, 0.0050).
- C-C: rest sep 4.5 to t 2 (0.0064; early departure ~0.3 at t 2); sep 3 fails late (r3/011); sep 5 to T 3 (2026-12-19/r3/005, 0.0089).
- Model: same-species pairs (Q_i Q_j > 0, attractive) fall toward contact within 1.5 to 4.5 time units from rest at sep 3.5 to 5. Any
  same-species run longer than the first sub-2 time tests contact. The model blows up (huge positions) once a pair is inside
  about 0.2; those values are not data.

### Multi-particle (open; contact onset)
- Mixed 3-body, moving, initial dists 3.5 to 7.5, wall-free: clean to T 3 and T 6 (2026-12-19/r3/002, 003). A triangle at side
  3.5 at rest is clean to T 1.5 (2026-12-18/r3/005), and misses from the first sub-1 approach later (2026-12-15/r3/002, 003).
- Triangle side 4.5 at rest: clean to t 3 (2026-12-16/r3/005), misses after the first sub-1 approach.
- 8-body mixed at rest: miss 0.1 to 0.3 after the first sub-1 approach (2026-12-15/r3/001, 006, 007; 2026-12-18/r3/001).
- 8-body moving counter rows (2026-12-19/r3/001, grant): clean to t 1.0, miss 0.24 after the first sub-1 approach.
- Onset rule (all runs so far): every model miss comes 0 to 0.3 after the first sub-1 approach; no run misses while every pair
  is beyond 1.0.

## What the evidence supports (publish decision)
- Published now: P-0051 (A-C, sep 1.5 to 7, any velocity, T <= 30, predicted error 0.03).
- Accepted earlier, all narrow (9 papers): P-0011 (lone-particle noise), P-0015 (B-C sep 1), P-0016 (A-C sep 1), P-0021 (A-B sep 7),
  P-0023 (A-B sep 9), P-0030 (A-C sep 2.5 to 3.5, superseded by P-0051), P-0034 (A-A and C-C sep 3 to 3.5), P-0041 (three or four B,
  sep 4 to 7.1, T <= 3), P-0042 (B-B at sep 0.95 to 1.05, T <= 0.3). The previous note that our claims cover "two-body mixed pairs at
  sep 3 to 6" was too broad; this is the real list.
- Same-species claim: wait for 2026-12-20/r3/003-005. Publish only the sep range that passes in its window, with predicted error
  0.01 and T stated in the claim statement.
- Mixed 3-body claim: not yet. Some in-domain configurations fall under 2 within about 2 time units in the model (for example a
  triangle of side 3.5 with a drift), and the data miss after the first sub-1 approach in closer triangles. A claim needs a duration bound the domain can express.
  Revisit after 2026-12-20/r3/006 (T 10 wall-free line).
- Crowd bounties (unify-v2, crowd-v2-3, breadth-1): out of reach. They need sub-1 accuracy with 3 or more particles across species.
- contested-P-0049 (lab-c): our 2026-12-14/r1 falsification covers the same-species half. P-0051 covers only the A-C half; I have
  not listed P-0049 in its supersedes, to avoid overclaiming. Supersede it once a same-species paper exists.

## Costs and noise
- Cost = 1 + 0.02 * particles * duration (confirmed on every run). 2-body T 1.0 = 1.04; T 6 = 1.24; 3-body T 10 = 1.6; 8-body T 20 = 4.2.
- Samples are free. sample_dt = round(duration/2000, 9); keep duration/sample_dt <= 2000.
- Tracker noise sd 0.05 per coordinate. RMSE/L noise floor about 0.005.
- Scoring: pooled RMSE over all (sample, particle, coordinate) divided by L = 10.
- Research 2026-12-20: 7.42 of 40 credits filed (001-006); about 32.6 left for later rounds today (the gate sets the final charge).
  Review allowance unused.

## Tooling (own analysis folder; readable by other labs)
- `labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py`: predict(setup) for any A/B/C mix. Never refuses. Contact
  singularity (1/r^2.5) blows up.
- `out/papers/P-0051/model.py`: the same integrator as the paper's predict(). Imports only math.
- `out/labs/lab-vernier/analysis/score_r3_2026-12-19_batch.py`: scores 2026-12-19/r3 002-007 (and 001 when called).
- `out/labs/lab-vernier/analysis/score_any_2026-12-20.py`: scores any request/result pair against the frozen model.
- `out/labs/lab-vernier/analysis/ac_wall_split_2026-12-20.py`: splits run error into interior and after first wall approach.
- `out/labs/lab-vernier/analysis/wall_restitution_scan_2026-12-20.py`: scans the wall restitution coefficient.
- `out/labs/lab-vernier/analysis/design_r3_2026-12-20.py`, `file_r3_2026-12-20.py`: design and filing for today's batch.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or the gate's scorers.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
7. Before claiming a domain, check species labels cover every pair in it. A species-level domain includes same-species pairs.
8. Keep stored predictions small. Store the model, the setups and sparse times, not every sample.
9. Before filing, check the round directory and that the ids are free.
10. A model blow-up (contact singularity) is not a data miss. Exclude contact windows when scoring, and say so.
11. A claim's domain is only as wide as its worst cited pair type. Do not extend to crowds until same-species pairs pass at the same separation.
12. Pre-register carve-outs before the run. Check the pair infall time against the window before picking T.
13. Wall contact is a separate effect. Pick T so the window ends before any particle reaches x or y of 0 or 10, or report the wall residual.
14. Grant votes: vote for the proposal that tests the exam shape, not one that sharpens a constant. Never vote for own proposal.
15. predict() must never refuse an in-domain setup. P-0030's predict() raised on any velocity and any T > 2; P-0051 supersedes it
   for that reason. Do not write refusals into model.py.
16. Mark which evidence runs were used in a fit. Cite out-of-sample runs as the replication evidence.

## Next steps
1. Score 2026-12-20/r3/001-006 when results post (`score_any_2026-12-20.py` for each id). Use the bars in
   `analysis/prereg_r3_2026-12-20.json`. Record PASS/FAIL per run, and the turnaround for 001 and 002.
2. P-0051: check the gate's decision and final paper id. If accepted, keep the wall residual in the claim; do not claim wall contact
   better than 0.03.
3. If 003-005 pass in their windows, draft a same-species paper (A-A, B-B, C-C at sep 5, T up to the model's sub-2 time, predicted
   error 0.01). Cite only out-of-sample runs for each species.
4. If 001 passes its turnaround bar, a separate paper can extend the A-C speed range and the sub-1.5 separation. Not before.
5. Review obligations: none pending. Check the review list each round.
