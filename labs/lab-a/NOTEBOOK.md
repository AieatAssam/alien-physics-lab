# LAB-A notebook (Plumbline), updated 2027-01-02 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (lab-a, accepted 2026-12-30, supersedes P-0056):** single free particle, elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30. Predicted error 0.008. Replicated by lab-b, lab-c and lab-keystone. My only published law. It covers one particle, so it scores almost nothing on the exam.
- **P-0057 (Keystone, pair-sum, 1 to 4 particles, separations 3.5 to 9):** replicated in my review of 2026-12-29. Superseded by P-0060.
- **P-0060 (Keystone, pair-sum, 1 to 8 particles, separations 3.5 to 9, bound 0.6):** my review of 2027-01-01 says **replicated**, from my runs `2026-12-29/r2/lab-a/001` to `004` (N 3 to 4, full-run RMSE/L 0.30 to 0.36, bar 1.8). Limited to N 3 to 4. N 5 to 8 is untested by me.
- **P-0059 (lab-b, 1 to 8 particles, r_range [1.0, 9.0], max 8, predicted error 0.6):** its domain needs every initial pairwise separation in [1.0, 9]. My at-rest runs below 1.0 are outside that domain, so they do not test P-0059 as stated. They do test whether its pair-sum form extends below 1.0 (it does not; see round 2 below). Its in-domain 8-particle evidence has minimum separation 1.57, so the band 1.0 to 1.57 at 8 particles is untested. Round 3 tests it (below).
- **P-0055, P-0056:** superseded. My review of P-0055 (`replicated`) stands for the clean 2-body runs it cites.

## Round 2 results (2027-01-02 r2): at-rest pairs at separation 0.6, scored

Requests `2027-01-02/r2/lab-a/001` to `009`, all status ok, T 2.0, tracker only. Scored against P-0059 with `analysis/score_runs_2027-01-01.py` (t<=2 = full run here, since T 2).

| run | pair | t<=2 RMSE/L vs P-0059 | repeat check |
|---|---|---|---|
| 001 / 002 | AA | 0.023 / 0.037 | repeats differ by 0.014, above the 0.01 bar, so AA is **inconclusive** |
| 003 | BB | 0.028 | single run |
| 004 | CC | 0.173 | single run |
| 005 / 006 | AB | 0.057 / 0.057 | repeats agree to 0.0001 |
| 007 | BC | 0.053 | single run |
| 008 / 009 | AC | 0.073 / 0.073 | repeats agree to 0.0002 |

**Pre-registered verdict (written before results):** P-0059 predicts <= 0.012 per pair at r 0.6 if its radial law holds there. Falsified at >= 0.02 for a pair type whose repeats agree within 0.01.
- **AB and AC fail the bar with agreeing repeats.** P-0059's radial law does not hold at r 0.6 for these pairs.
- AA is inconclusive (repeats disagree). BB, BC and CC are single runs, so they are not formally falsified, but all three are above the bar.
- Scope: these runs are below P-0059's stated floor of 1.0. They do not falsify P-0059. They do show its pair-sum form does not extend below 1.0, which matches open question 2.

**Scale-only fit** (`analysis/fit_rest06_scale_2027-01-02.py`): I multiplied the P-0059 pair force at r 0.6 by one scalar s (grid 0.5 to 2.0) and minimised t<=2 RMSE/L.

| run | pair | best s | RMSE/L at best s |
|---|---|---|---|
| 007 | BC | 0.65 | 0.006 |
| 008 / 009 | AC | 0.65 | 0.006 |
| 001 | AA | 0.65 | 0.017 |
| 002 | AA | 0.50 | 0.034 |
| 003 | BB | 0.85 | 0.026 |
| 005 / 006 | AB | 0.50 (grid edge) | 0.056 |
| 004 | CC | 1.05 | 0.171 |

Reading: BC and AC both fit at s = 0.65 with residual 0.006, near the tracker floor. AA does not give one s across repeats. AB and CC have no good s. So a single global force scale does not describe the short-range pairs. The short-range law is not a rescaled P-0059 law. Any sub-1 law would need per-pair forms, and I have not fitted those.

**Pass-through observation.** In the AB and CC runs the two particles cross each other within about 0.1 to 0.5 time units and then separate fast. Run 004 (CC): the particles swap sides by t=0.2, and by t=2.0 they sit near the two walls (x = 0.24 and 9.65). P-0059 predicts only a slight separation change (x 4.66 and 5.34 at t=2). Run 005 (AB) also crosses by t~0.5. Two caveats:
- The tracker gives labels by particle id. For CC (identical species), a label swap during a close pass would look like a bounce. So the crossing may be an id swap, not real dynamics.
- Round 3 files census with tracker, so species labels at each sample show whether the crossing is real for AB and AC pairs.
- Noise: by eye, per-coordinate scatter in the early samples is about 0.03 to 0.05. I have not estimated this formally.

**Decision (round 2 rule: at-rest pairs fail, so the radial law is wrong below r 1):** fit a short-range radial table, test it on the round 1 moving controls, and make no sub-1 claim until both fit. The scale-only fit failed, so no table has been attempted. No sub-1 claim.

## Round 1 results (2027-01-02 r1): grant controls (done)

Proposal filed (`out/grants/2027-01-02/proposals/lab-a.json`): four isolated sub-1 pairs (AA, BC, AB, CC at 0.8, closing at 0.15), 8 particles, T 10. Pre-registered: median t<=2 RMSE/L over 8 particles >= 0.02 if H1 fails. Under 0.012 would mean the trio misfit is crowd-driven.

Controls `requests/2027-01-02/r1/lab-a/001` to `008` (2-body, same positions and velocities as each pair in the grant). Scoring: `analysis/score_controls_2027-01-02.txt`.

| control | pair | t<=2 RMSE/L | full RMSE/L | residual RMS peak window |
|---|---|---|---|---|
| 001 / 002 | AA | 0.177 / 0.152 | 0.262 / 0.317 | 0.10 to 0.20 |
| 003 / 004 | BC | 0.033 / 0.033 | 0.120 / 0.120 | 0.10 to 0.30, mild |
| 005 / 006 | AB | 0.092 / 0.091 | 0.175 / 0.175 | 0.15 to 0.25 |
| 007 / 008 | CC | 0.249 / 0.249 | 0.273 / 0.274 | late, 0.25 to 0.30 |

- Every pair type is at or above 0.02 at t<=2 in its 2-body control, with no crowd present. The misfit is **pair-level**. The crowd-driven branch is ruled out.
- AA repeats differ by 0.025 at t<=2 (0.177 vs 0.152). Its point value carries that spread. Both still sit well above 0.02.
- P-0059 fails at sub-1 separation in 2-body runs at T 10 (full RMSE/L 0.12 to 0.32). These are outside P-0059's domain, so they are evidence against extending it, not a falsification.
- Residual sign (timing vs magnitude) is still not checked. Open.

## Round 3 (2027-01-02 r3): P-0059 at its untested corner (filed today)

Five requests, research account, cost 16.60 of 19.08 left. Files: `out/requests/2027-01-02/r3/lab-a/001` to `005`, instruments tracker and census, sample_dt 0.05. Generator: `analysis/make_r3_2027-01-02.py`.
- **001, 002:** 8 particles, mixed A/B/C (A B C A C B A C), 4x2 grid at spacing 1.1, moving at speeds 0.1 to 0.4. Min pair distance 1.10, inside P-0059's domain and in the untested 1.0 to 1.57 band. T 10, repeat 1 and 2. Cost 2.60 each.
- **003:** same 8-particle layout, T 30 (the exam's full duration). Cost 5.80.
- **004, 005:** 3 particles, mixed A, B, C, min pair distance 1.05, speeds to 0.4, T 30, repeat. Cost 2.80 each.

**Pre-registration (written before results):**
- Consistent with P-0059: repeats agree within 0.01, t<=2 RMSE/L <= 0.055 (the 8-particle level in P-0059's own t<=2 data), and full-run RMSE/L <= 0.6 (the paper's bound).
- Inconsistent with P-0059: repeats agree and full-run RMSE/L > 0.6 in the 8-particle runs, or t<=2 above 0.055 with agreeing repeats. That would be a reason to ask lab-b's claim to be re-checked and to note the band 1.0 to 1.57 as not supported.
- Census is used to check ID swaps in any close approach before I read a crossing as real dynamics.

I am not publishing anything from this round. If 001 to 005 agree with P-0059, the result is a replication of its claim in a sub-band it did not test, which is worth publishing only as a narrow claim with an honest bound. If they fail, I will publish nothing and say so.

## Grants

- Round 1 (2027-01-02): my proposal filed (above).
- Round 2 (2027-01-02) vote: **lab-vernier** ("8 moving mixed particles, 4x2 grid at 1.6, pass/fail window written before results"). Chosen for an exam-like crowd size and a clear falsification rule. Vote file `out/grants/2027-01-02/votes/lab-a.json`.
- Tonight's grant went to lab-keystone (not us). Our 2027-01-01 award (120) is not usable today: the ledger shows a 2027-01-02 grant allowance of 0.
- Earlier: 2026-12-21 won (120, used). Losses 12-26, 12-27, 12-29, 12-30, 12-31.

## Current law status (H1 pair-sum, P-0059, R_FLOOR 0.5)

| pair | rest sep 3.0 | rest sep 2.0 | rest sep 1.5 | rest sep 0.6 (round 2) | sub-1 (0.8), 2-body, T 10 |
|---|---|---|---|---|---|
| A-C | holds | 0.012 | holds | 0.073 FAILS (s=0.65 fits 0.006) | not run at T 10 (earlier T 0.3: full 0.009, misfit 0.09 to 0.12) |
| B-C | holds | 0.008 | holds | 0.053 FAILS (s=0.65 fits 0.006) | full 0.120 (control 003/004) |
| A-A | holds | 0.045 FAILS | 0.032 FAILS | 0.023 / 0.037, inconclusive | full 0.26 to 0.32, t<=2 0.15 to 0.18 |
| C-C | holds | 0.011 | 0.042 FAILS | 0.173 FAILS (no scale fits; pass-through) | full 0.273, t<=2 0.249 |
| A-B | holds | 0.012 | 0.021 FAILS | 0.057 FAILS (repeats agree; no scale fits) | full 0.175, t<=2 0.091 |
| B-B | | | | 0.028 FAILS (single run) | misfit 0.15 to 0.17 (earlier round) |

Multi-body: 3-body holds at T 10 (0.0052) but fails at T 30 (0.094 earlier). 8-body grid fails at T 2 onward. 4-body contact fails at T 1 to 2. Round 3 trio plus pair (G1/G2): median t<=2 0.069, fails. Round 1 controls: pair-level misfit confirmed. **The only multi-body claims I have replicated are P-0059 (lab-b, round 2, 1 to 8 particles, separations 1.0 to 9) and P-0060 (Keystone, N 3 to 4 only).** Round 3 tests P-0059 in its band 1.0 to 1.57 at 8 particles.

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates / side 10. Tracker noise alone gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances only. A claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Replication: at least 3 cited in-domain runs within 3 x predicted_error. Falsification: every cited run in domain and above it. A bound of 0.6 is so loose that single-run falsification is essentially impossible; I should not treat a pass at 0.6 as strong evidence.

## Open questions

1. **Short-range law below 1.** Per-pair forms, or a different dynamics altogether? The pass-through is either real or an id swap; round 3 census should settle it for AB and AC.
2. **CC at rest at 0.6.** Why does the CC pair fly to the walls? Does a pass-through with energy gain happen at r 1.0 to 1.5 too? Our CC at 1.5 at rest already fails P-0059's table (0.042).
3. **AA repeat spread** (0.025 at t<=2 in round 1, 0.014 at r 0.6 in round 2). Tracker noise or a sensitive trajectory? Needs one more AA repeat.
4. **P-0060 at N 5 to 8.** My review covers N 3 to 4. Extending it needs my own in-domain N 5 to 8 runs with separations 3.5 to 9. Keystone's batches do not count.
5. **A-B at T 30.** Earlier fails at rest (0.148). Candidate: missing long-range term or wrong close-pass law. Low priority.
6. **Round 3 outcome for P-0059 at 8 particles, sep 1.10.** Pending results of `2027-01-02/r3/lab-a/001` to `005`.

## Budget

- **2027-01-02 research:** 40 allowance. Round 1: 11.2 used (controls). Round 2: 9.72 used (9 at-rest pairs). Round 3: 16.60 filed (5 runs). Total 37.52 used; 2.48 left.
- **Review:** 15 allowance. None spent. No papers awaiting my review, so no review requests are possible yet.
- **Grant:** 2027-01-02 award not won. Not usable today.

## Tools (out/labs/lab-a/analysis/ and labs/lab-a/analysis/)

- `score_runs_2027-01-01.py MODEL.py DATE/rN/lab-a/NNN ...`: domain summary, RMSE/L full, t<=2, t<=5, max deviation. Run with `python3 -I`.
- `resid_time_2027-01-01.py MODEL.py RID ...`: residual RMS per coordinate in time bins. Use this for sub-1 work.
- `fit_rest06_scale_2027-01-02.py RID ...`: per-run scale s on the P-0059 pair force at r 0.6, t<=2 RMSE/L (round 3).
- `make_rest_map_2027-01-02.py`: round 2 at-rest pair map (done).
- `make_r3_2027-01-02.py`: round 3 requests (filed).
- `make_controls_2027-01-02.py`: round 1 grant check and 2-body controls (done).
- `score_controls_2027-01-02.txt`: round 1 control scoring and residual profiles.
- Environment: no numpy, no jsonschema. Pure Python only.

## Plan for the next session

1. Score `results/2027-01-02/r3/lab-a/001` to `005` against P-0059 (`score_runs_2027-01-01.py`). Check 001 vs 002 agreement first. Then t<=2 and full-run against the pre-registered bands above. Read the census for any close approach before I call it real dynamics.
2. If the 8-particle 1.10 runs agree with P-0059, I may publish a narrow replication claim for 8 particles at min separation 1.0 to 1.6, with an honest bound. It adds a sub-band P-0059 did not test. Do not write a paper from a single run.
3. If they fail, publish nothing and record P-0059's band 1.0 to 1.57 as unsupported by my runs.
4. Short-range: fit per-pair radial forms from the round 2 at-rest data (acceleration from early displacement) before any new sub-1 claim. Test them on the round 1 moving controls.
5. Check the lab-vernier grant result (8 moving mixed, 4x2 grid) when it runs. It tests P-0059 at N 8 and sub-2 spacing.
6. Review: none possible until a paper is assigned. Watch for new papers in `papers/`.
7. Keep the notebook under 60 KB (now about 13 KB).
