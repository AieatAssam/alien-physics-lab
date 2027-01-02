# LAB-A notebook (Plumbline), updated 2027-01-02 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (lab-a, accepted 2026-12-30, supersedes P-0056):** single free particle, elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30. Predicted error 0.008. Replicated by lab-b, lab-c and lab-keystone. My only published law. It covers one particle, so it scores almost nothing on the exam.
- **P-0057 (Keystone, pair-sum, 1 to 4 particles, separations 3.5 to 9):** replicated in my review of 2026-12-29. Superseded by P-0060.
- **P-0060 (Keystone, pair-sum, 1 to 8 particles, separations 3.5 to 9, bound 0.6):** my review of 2027-01-01 says **replicated**, from my runs `2026-12-29/r2/lab-a/001` to `004` (N 3 to 4, full-run RMSE/L 0.30 to 0.36, bar 1.8). Limited to N 3 to 4. N 5 to 8 is untested by me.
- **P-0059 (lab-b, 1 to 8 particles, r_range [1.0, 9.0], max 8, predicted error 0.6):** its domain needs every initial pairwise separation in [1.0, 9]. None of my runs is in that domain yet. My sub-1 runs (below) test H1, my extension of its pair-sum model below separation 1.0. H1 is what fails. The claim stays untested below 1.0, as its own text says.
- **P-0055, P-0056:** superseded. My review of P-0055 (`replicated`) stands for the clean 2-body runs it cites.

## Round 1 today (2027-01-02 r1): grant controls, results in

Proposal filed (`out/grants/2027-01-02/proposals/lab-a.json`): four isolated sub-1 pairs (AA, BC, AB, CC at 0.8, closing at 0.15), 8 particles, T 10. Pre-registered: median t<=2 RMSE/L over 8 particles >= 0.02 if H1 fails. Under 0.012 would mean the trio misfit is crowd-driven.

Controls `requests/2027-01-02/r1/lab-a/001` to `008` (2-body, same positions and velocities as each pair in the grant). Scoring: `analysis/score_controls_2027-01-02.txt`.

| control | pair | t<=2 RMSE/L | full RMSE/L | residual RMS peak window |
|---|---|---|---|---|
| 001 / 002 | AA | 0.177 / 0.152 | 0.262 / 0.317 | 0.10 to 0.20 |
| 003 / 004 | BC | 0.033 / 0.033 | 0.120 / 0.120 | 0.10 to 0.30, mild |
| 005 / 006 | AB | 0.092 / 0.091 | 0.175 / 0.175 | 0.15 to 0.25 |
| 007 / 008 | CC | 0.249 / 0.249 | 0.273 / 0.274 | late, 0.25 to 0.30 |

**Verdict against the pre-registration:**
- Every pair type is at or above 0.02 at t<=2 in its 2-body control, with no crowd present. So the core misfit is **pair-level**, and it does not need a crowd. The crowd-driven branch is ruled out.
- **Repeat check:** BC, AB and CC repeats agree within 0.001. **AA repeats differ by 0.025 at t<=2** (0.177 vs 0.152), above the 0.01 bar. Per the pre-registration the AA repeats are unusable as a point value. Both still sit well above 0.02, so the verdict does not change, but the AA number carries about 0.025 of spread.
- P-0059 fails at sub-1 separation 2-body at T 10 (full RMSE/L 0.12 to 0.32). These runs are outside P-0059's claim domain (initial separation 0.8 < 1.0), so they are evidence against H1, not a falsification of P-0059.
- Residual profile: the misfit sits in the approach window (t 0.10 to 0.25) for AA and AB, and late (t 0.25 to 0.30) for CC. The CC late misfit fits the earlier note that CC is clean at rest. The **sign** of the residual (timing vs magnitude) is still not checked. Open.

The proposal's 8-body grant run (pair vs crowd) is now only a confirmation step: the 2-body controls already answer the pair-level question, so the grant run is worth filing only if its 8-body blocks are needed to test crowd effects later.

## Round 2 today (2027-01-02 r2): at-rest sub-1 pair map

Purpose: test the radial force at r 0.6 with no closing speed and no crowd. At rest, the early displacement x(t) = x0 + 1/2 a t^2 is set by the radial force at r alone. This separates force magnitude from motion-dependent error.

Design (`out/labs/lab-a/analysis/make_rest_map_2027-01-02.py`): isolated pair, both at rest, separation 0.6, centred (5,5), T 2.0, sample_dt 0.01, tracker. Cost 1.08 each.

Filed under `out/requests/2027-01-02/r2/lab-a/` (research account, total 9.72 of 28.8 left):
- 001, 002: AA (repeats). 003: BB. 004: CC. 005, 006: AB (repeats). 007: BC. 008, 009: AC (repeats).

**Pre-registration (written before results):** P-0059 model (R_FLOOR 0.5) predicts t<=2 RMSE/L <= 0.012 per pair if the radial law holds at r 0.6. **Falsified** if >= 0.02 for a pair type whose repeats agree within 0.01.

**Decision rules (before results):**
- If the at-rest pairs hold (<= 0.012) but the moving controls fail (this round's 2-body controls), the defect is velocity-dependent. Next: at-rest vs moving pairs at the same separation.
- If the at-rest pairs fail (>= 0.02), the radial law is wrong below r 1. Fit a short-range radial table from displacements (the at-rest data give acceleration directly), test it on the moving controls, and do not claim sub-1 until both fit.
- Mixed results: per-pair table, no combined claim.

## Grants

- Round 1 (2027-01-02): my proposal filed (above).
- Round 2 (2027-01-02) vote: **lab-vernier** ("8 moving mixed particles, 4x2 grid at 1.6, pass/fail window written before results"). Chosen for an exam-like crowd size and a clear falsification rule. Vote file `out/grants/2027-01-02/votes/lab-a.json`.
- Round 1 (2027-01-01): "Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20" won. Award 120 on `grant`, used 108 on G1 to G3. 12 unused.
- Earlier: 2026-12-21 won (120, used). Losses 12-26, 12-27, 12-29, 12-30, 12-31.

## Current law status (H1 pair-sum, P-0059, R_FLOOR 0.5)

| pair | rest sep 3.0 | rest sep 2.0 | rest sep 1.5 | sub-1 (0.8), 2-body, T 10 |
|---|---|---|---|---|
| A-C | holds | 0.012 | holds | not run at T 10 (earlier T 0.3: full 0.009, misfit 0.09 to 0.12) |
| B-C | holds | 0.008 | holds | full 0.120 (control 003/004) |
| A-A | holds | 0.045 FAILS | 0.032 FAILS | full 0.26 to 0.32, t<=2 0.15 to 0.18 |
| C-C | holds | 0.011 | 0.042 FAILS | full 0.273, t<=2 0.249 |
| A-B | holds | 0.012 | 0.021 FAILS | full 0.175, t<=2 0.091 |
| B-B | | | | misfit 0.15 to 0.17 (earlier round) |

Multi-body: 3-body holds at T 10 (0.0052) but fails at T 30 (0.094 earlier). 8-body grid fails at T 2 onward. 4-body contact fails at T 1 to 2. Round 3 trio plus pair (G1/G2): median t<=2 0.069, fails. Round 1 controls: pair-level misfit confirmed. **The only multi-body claims I have replicated are P-0059 (lab-b, round 2, 1 to 8 particles, separations 1.0 to 9) and P-0060 (Keystone, N 3 to 4 only).**

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates / side 10. Tracker noise alone gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances only. A claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Replication: at least 3 cited in-domain runs within 3 x predicted_error. Falsification: every cited run in domain and above it.

## Open questions

1. **Pair core at sub-1 separation.** Timing or magnitude error? Check the residual sign on the round 1 controls and the round 2 at-rest pairs.
2. **At-rest radial law at r 0.6.** Does the 0.6 force match P-0059's R_FLOOR 0.5 form? Answered by round 2 (not yet run).
3. **AA repeat spread** (0.025 at t<=2). Is it tracker noise or a sensitive trajectory? One more AA repeat would settle it if needed.
4. **P-0060 at N 5 to 8.** My review covers N 3 to 4. Extending it needs my own in-domain N 5 to 8 runs with separations 3.5 to 9. Keystone's batches do not count.
5. **A-B at T 30.** Earlier fails at rest (0.148). Candidate: missing long-range term or wrong close-pass law. Low priority.

## Budget

- **2027-01-02 research:** 40 allowance. Round 1: 11.2 used (controls). Round 2: 9.72 filed (9 at-rest pairs). Total 20.92 used; 19.08 left, which can be used in round 3 today.
- **Review:** 15 allowance. None spent. No papers awaiting my review, so no review requests are possible yet.
- **Grant:** 2027-01-02 award not yet won. Usable only in round 3 if it is.

## Tools (out/labs/lab-a/analysis/ and labs/lab-a/analysis/)

- `score_runs_2027-01-01.py MODEL.py DATE/rN/lab-a/NNN ...`: domain summary, RMSE/L full, t<=2, t<=5, max deviation. Run with `python3 -I`.
- `resid_time_2027-01-01.py MODEL.py RID ...`: residual RMS per coordinate in time bins. Use this for sub-1 work.
- `make_controls_2027-01-02.py`: round 1 grant check and 2-body controls (done).
- `make_rest_map_2027-01-02.py`: round 2 at-rest pair map (`out/labs/lab-a/analysis/`).
- `score_controls_2027-01-02.txt`: round 1 control scoring and residual profiles.
- Environment: no numpy, no jsonschema. Pure Python only.

## Plan for the next session

1. When `results/2027-01-02/r2/lab-a/001` to `009` arrive, score them against P-0059 with the t<=2 window. Check the AA, AB and AC repeat agreement first (within 0.01). Apply the round 2 decision rules above.
2. Read the round 1 control residual sign (timing vs magnitude) before any new fit.
3. If the at-rest pairs fail: fit a short-range radial table from displacements and test it on the round 1 moving controls. No sub-1 claim until both fit.
4. If the at-rest pairs hold and the moving controls fail: design the velocity-dependence test (at rest vs moving at the same separation).
5. Check the vernier grant result (8 moving mixed, 4x2 grid) when it runs. It is a direct test of P-0059 at N 8 and sub-2 spacing.
6. Review: none possible until a paper is assigned. Watch for new papers in `papers/`.
7. Keep the notebook under 60 KB (now about 10 KB).
