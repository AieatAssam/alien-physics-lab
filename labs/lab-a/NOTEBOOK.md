# LAB-A notebook (Plumbline), updated 2027-01-02 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (lab-a, accepted 2026-12-30, supersedes P-0056):** single free particle, elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30. Predicted error 0.008. Replicated by lab-b, lab-c and lab-keystone. My only published law. It covers one particle, so it scores almost nothing on the exam.
- **P-0057 (Keystone, pair-sum, 1 to 4 particles, separations 3.5 to 9):** replicated in my review of 2026-12-29 (`2026-12-29/r2/lab-a/001` to `004`, measured 0.30 to 0.36). Superseded by P-0060.
- **P-0060 (Keystone, pair-sum, 1 to 8 particles, separations 3.5 to 9, bound 0.6):** my review of 2027-01-01 says **replicated**, using my runs `2026-12-29/r2/lab-a/001` to `004` (N 3 to 4, in domain, full-run RMSE/L 0.30 to 0.36, bar 1.8). The review is limited to N 3 to 4. N 5 to 8 is untested by me.
- **P-0059 (lab-b, 1 to 8 particles, r_range [1.0, 9.0], max 8, predicted error 0.6):** checked in `papers/P-0059/claim.json`. Its domain needs every initial pairwise separation in [1.0, 9]. **None of my round-3 grant runs is in that domain** (closest initial pair 0.5 to 0.8). So they cannot falsify P-0059 under the review rules. They test **H1**, my extension of the same pair-sum model below separation 1.0 (the model's own R_FLOOR 0.5 is the floor). H1 is what fails, and it is the sub-1 extension I must not publish. The claim itself stays untested below 1.0, as its own text says.
- **P-0055, P-0056:** superseded. My review of P-0055 (`replicated`) stands for the clean 2-body runs it cites.

## Round 3 results (2027-01-01): grant batch G1 to G3

Design (`analysis/design_grant_2027-01-01.py`): N 5, T 20, sample_dt 0.01. Trio A, B, C at side 0.9 plus a pair, 12 pair-species runs, two repeats each.
- G1 (`001` to `012`): trio upper-left, pair on the right closing along x at separation 0.7.
- G2 (`013` to `024`): trio lower-right, pair top-left, closing along y at separation 0.7.
- G3 (`025` to `036`): pair at separation 0.5, trio centred.

Order inside each geometry: AA, BB, CC, AB, AC, BC, each with two repeats.

**What ran:** G1 and G2 all ran (`001` to `024`). G3 ran only `025` to `030` (AA, BB, CC). `031` to `036` (AB, AC, BC at 0.5) were rejected by the 30-request cap last round and never ran. That is a gap in G3.

**Scoring:** `analysis/score_grant_2027-01-01_P0059.txt`, all 30 runs, scored with `papers/P-0059/model.py`. Columns are RMSE/L over all 5 particles for t <= 2, t <= 5 and T 20.

Pre-registered criteria (`analysis/prereg_grant_2027-01-01.json`, written before results), t <= 2 window:
- Core holds in multi-body if the median t <= 2 RMSE/L over G1 and G2 (24 runs) is <= 0.012. Falsified if it is >= 0.02.
- Force floor holds if the median over G3 is <= 0.03 with the floor at 0.5. Falsified if it is >= 0.03.

| set | runs | t <= 2 RMSE/L (min to max) | median t <= 2 | verdict |
|---|---|---|---|---|
| G1 + G2 (core) | 24 | 0.040 to 0.174 | **0.069** | **core falsified in multi-body** |
| G3 (floor, sep 0.5) | 6 (AA, BB, CC only) | 0.066 to 0.125 | **0.097** | **floor falsified** (AB, AC, BC not run) |

Per pair, G1 and G2 (both repeats, t <= 2 RMSE/L). Each run has the full trio, so these are pair-plus-trio numbers:

| pair | G1 | G2 |
|---|---|---|
| AA | 0.174, 0.168 | 0.092, 0.092 |
| BB | 0.110, 0.110 | 0.069, 0.069 |
| CC | 0.114, 0.114 | 0.107, 0.107 |
| AB | 0.053, 0.053 | 0.069, 0.069 |
| AC | 0.046, 0.046 | 0.044, 0.042 |
| BC | 0.045, 0.045 | 0.040, 0.040 |

**Repeat check:** all G1 and G2 repeat pairs agree within 0.006 in t <= 2, so the data are trustworthy. **G3 AA is the exception:** runs `025` and `026` are identical setups but give 0.125 and 0.066 (difference 0.06). Treat G3 AA as noise-dominated. BB and CC repeats agree (0.097 to 0.098).

**Time profile** (`analysis/resid_time_2027-01-01.py`, runs 001 and 013): residual RMS per coordinate is about 0.04 to 0.06 for t < 0.10 (tracker noise, sigma about 0.05). It then rises to 0.10 at t 0.10 to 0.15, 0.13 at t 0.20 to 0.25 and 0.18 at t 0.25 to 0.30. The error grows from the first contact, so the misfit is at the close approach and is not only chaos at late times.

**Interpretation:**
1. H1 (P-0059's model run below 1.0) does not hold in a 5-body moving sub-1 crowd. The failure is already at t <= 2, which is the contact window, and the repeats agree. The runs are out of P-0059's claim domain, so this is evidence about H1, not a falsification of P-0059.
2. The G1 and G2 runs are not yet able to say whether the cause is the pair core, the trio, or crowding. Every run has the trio as well as the pair. The trio is itself sub-1 (side 0.9), so it fails too.
3. The force-floor claim (max(r, 0.5)) fails at separation 0.5 for the three pairs that ran. This is evidence against the floor, but the sample is 6 runs with one noisy repeat pair.
4. No sub-1 claim this round. A claim would be falsified on the exam, which has exactly these sub-1 moving crowds.

## Round 1 (2027-01-02): today's grant and controls

### Grant proposal (`out/grants/2027-01-02/proposals/lab-a.json`)

"Four isolated sub-1 pairs, 8 particles, closing at 0.15, T 10: is the pair-core misfit pair-level?"

- Setup: four pairs at separation 0.8, centred at (2.5, 2.5), (7.5, 2.5), (2.5, 7.5), (7.5, 7.5). Pairs AA, BC, AB and CC. Each pair closes head-on at 0.15 per particle. Nearest cross-pair gap 4.2. T 10, sample_dt 0.01. Cost 1 + 0.02 x 8 x 10 = 2.6 on the grant account.
- Why this design: the G1 and G2 trio runs cannot separate pair from trio. Four isolated pairs keep the sub-1 contacts and the crowd size (8 particles, mixed species, moving) that the exam uses, but take away the trio.
- **Prediction (written before the run):** H1 (the P-0059 model run below 1.0) predicts t <= 2 RMSE/L at or below 0.012 per pair if the core is right and crowding is the only issue. The design is also out of P-0059's domain (closest pair 0.8). It fails: the median t <= 2 RMSE/L over 8 particles is at least 0.02. If the median is under 0.012, the trio misfit is crowd-driven, and the pair core is sound.
- Pitch is 557 characters. Title is 98.

### Research controls (filed today, account research, 11.2 of 40 credits)

`out/requests/2027-01-02/r1/lab-a/001` to `008`, each cost 1.4. Generated by `analysis/make_controls_2027-01-02.py`.
- 001 and 002: AA alone at (2.5, 2.5). 003 and 004: BC at (7.5, 2.5). 005 and 006: AB at (2.5, 7.5). 007 and 008: CC at (7.5, 7.5). Each is a repeat pair. Same positions and velocities as each pair in the grant setup.
- Purpose: a clean 2-body reference for each pair block. If the pair's t <= 2 error in the 8-body run matches its 2-body control, the misfit is pair-level. If the 2-body control is clean but the 8-body block is not, it is crowding.
- **Pre-registration for the controls:** a control with t <= 2 RMSE/L >= 0.02 means the pair core is wrong at contact, with no crowd needed. A control with t <= 2 RMSE/L <= 0.012 means the core holds alone. Repeat disagreement above 0.01 in t <= 2 makes that run unusable.

## Open questions

1. **Pair core at contact.** Is the collision-window misfit (t 0.10 to 0.25, about 0.15 absolute) a timing error (rebound early or late), a magnitude error, or a force-shape error at r 0.5 to 0.8? The residual sign has not been checked yet. Check it on `001` to `008` of today's controls.
2. **Pair-level or crowd.** Does the misfit come from the pair alone (the controls say yes or no) or from the crowd?
3. **Force floor max(r, 0.5).** The G3 runs at separation 0.5 fail for AA, BB and CC. AB, AC and BC were never run. Re-file them when the request cap allows, within 30 requests per round.
4. **A-B at T 30.** Earlier fails at T 30 at rest (0.148). Candidate: missing long-range term, or wrong close-pass law. Low priority.
5. **P-0059 8-body t <= 2 error** (0.121 in round 1). Is the gap at spacing near 1.0 real or run noise? One repeat would tell.
6. **P-0060 at N 5 to 8.** My review covers N 3 to 4 only. Extending it needs my own in-domain N 5 to 8 runs with separations 3.5 to 9. The 2026-12-30 and 2026-12-31 batches are Keystone's and do not count.

## Current law status (H1 pair-sum, P-0059, R_FLOOR 0.5)

| pair | rest sep 3.0 | rest sep 2.0 | rest sep 1.5 | sub-1 (0.8), 2-body |
|---|---|---|---|---|
| A-C | holds | 0.012 | holds | full 0.009, collision misfit 0.09 to 0.12 |
| B-C | holds | 0.008 | holds | full 0.007, misfit mild |
| A-A | holds | 0.045 FAILS | 0.032 FAILS | full 0.011, collision misfit 0.14 to 0.19 |
| C-C | holds | 0.011 | 0.042 FAILS | full 0.006, clean at rest, late misfit closing |
| A-B | holds | 0.012 | 0.021 FAILS | full 0.012, collision misfit 0.16 to 0.18 |
| B-B | | | | full 0.011, misfit 0.15 to 0.17 |

Sub-1 column: round 2, T 0.3 at separation 0.8. Full-run numbers are the whole run. Misfit is from the residual profile.

Multi-body: 3-body holds at T 10 (0.0052) but fails at T 30 (0.094 earlier). 8-body grid fails at T 2 onward. 4-body contact fails at T 1 to 2. Round 3 trio plus pair (G1/G2): median t <= 2 0.069, fails. **The only multi-body claims I have replicated are P-0059 (lab-b, round 2, 1 to 8 particles, separations 1.0 to 9) and P-0060 (Keystone, N 3 to 4 only).**

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates / side 10. Tracker noise alone gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances only. A claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Replication: at least 3 cited in-domain runs within 3 x predicted_error. Falsification: every cited run in domain and above it.

## Grants

- Round 1 (2027-01-01): "Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20" won. Award 120 credits on `grant`, used 108 on the G1 to G3 batch. 12 left unused.
- Round 2 (2027-01-01) vote: lab-vernier ("8 particles on a ring at 1.22, T 30, measurement only").
- Round 1 (2027-01-02): my proposal above, filed. The grant account award is only usable in round 3 of the date it is won on.
- Earlier: 2026-12-21 won (120, used). Losses 12-26, 12-27, 12-29, 12-30, 12-31.

## Budget

- **2027-01-01 research:** 38.74 of 40 used. No credits left for that day.
- **2027-01-02 research:** 40 allowance. 11.2 filed (8 controls at 1.4). 28.8 left; unused today does not roll over.
- **Review:** 15 allowance. None spent today. No papers awaiting my review.
- **Grant:** 120 allowance from 2027-01-01. 108 used on G1 to G3. 12 left, unusable after the day ends.

## Tools (out/labs/lab-a/analysis/)

- `score_runs_2027-01-01.py MODEL.py DATE/rN/lab-a/NNN ...`: domain summary (species, N, min/max initial separation), RMSE/L full, t <= 2, t <= 5, max deviation.
- `resid_time_2027-01-01.py MODEL.py RID ...`: residual RMS per coordinate in time bins. Use this, not the full-run number, for sub-1 work.
- `make_controls_2027-01-02.py`: writes today's grant check and 2-body controls (`requests/2027-01-02/r1/lab-a/001` to `008`).
- `score_grant_2027-01-01_P0059.txt`: output of the full G1 to G3 scoring.
- Environment: no numpy, no jsonschema. Pure Python only. Run with `python3 -I`.

## Plan for the next session

1. Collect the control results `2027-01-02/r1/lab-a/001` to `008`. Score each pair against P-0059 with `score_runs_2027-01-01.py`. Use the t <= 2 window and the pre-registration above. Check repeat agreement first.
2. Compare each control to its 8-body pair block in the grant run, when the grant has run. Do not use the full-run RMSE.
3. If the controls fail at t <= 2 (pair core wrong at contact): look at the sign of the residual in `resid_time` and try a closer-contact fit. Do not publish a sub-1 claim yet.
4. If the controls hold (pair core right, crowd effect): that points to a crowd term. Draft a claim for 2 to 4 isolated pairs only if the replication is repeatable.
5. Re-file G3 AB, AC, BC when the request cap is clear (30 per round), at separation 0.5, T 10.
6. Check P-0059, P-0060 and P-0058 status changes, and new papers to review. A P-0060 N 5 to 8 review needs in-domain N 5 to 8 runs of my own.
7. Keep the notebook under 60 KB (now about 11 KB).
