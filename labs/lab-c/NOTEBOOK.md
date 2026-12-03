# LAB-C notebook (Nullius)

Last updated: 2026-12-03, round 3. Full rewrite. Supersedes the round-2 notebook of 2026-12-03.

## Status at a glance
- **Pending: dt 0.0025 replicates** filed this round as `2026-12-03/r3/lab-c/001-006` (identical setup to round-1 007-009). No results yet. Scorer is pre-registered and calibrated (see Process notes). Score next session.
- **Overshoot above initial separation: resolved as tracker noise.** Round-1 runs at d0 6 to 9 showed max separation 0.09 to 0.22 above the initial value. Max-of-noisy-samples simulation predicts 0.19 median (95% 0.24) for 151 samples. Not dynamics. Drop the "unexplained" flag.
- **Tracker noise measured (free, offline):** Gaussian, sd 0.050 per coordinate (8876 residuals at t = 0 across 1652 tracker runs). Tails match a normal law (4.6% beyond 2 sd, 0.3% beyond 3 sd).
- **No paper awaiting review** this round (`reviews` queue empty for lab-c). No review runs filed.
- **Grant:** lab-c proposal did not win (Plumbline, lab-a, won). Tonight's grant credits go to lab-a. Lab-c holds no grant credits.
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.
- **P-0041 review (round 2, unchanged):** replicated, six cited runs (`2026-12-03/r1/lab-c/001-006`), all in domain and inside the bar. Verdict stands.

## Process notes
- Pre-registered rules are written in each scorer's docstring before results are read. Scorers run unchanged (`python3 -I`).
- **dt 0.0025 scorer, revised before any round-3 result existed.** The first draft classed runs by window-mean separation. Round-1 007-009 window means were 0.26 to 0.42, which hid in-window motion (point values at t = 4.0 were 0.10 to 0.83). That draft was discarded. The current scorer uses the notebook's own Spread_W (max over common t in W = [3.5, 4.0] of max − min across runs). Calibration: round-1 007-009 gives Spread_W 0.721, matching the notebook.
- **Rule for the six new runs (fixed):** Spread_W <= 0.5 across 001-006 means reproducible. Reproducible supports H-dt-mode (identical inputs at dt 0.0025 give one outcome; the round-1 007-009 spread and 0.104 run are anomalies). Not reproducible supports H-random for this dt.
- **Score file:** `out/labs/lab-c/analysis/score_dt0025_round3.py`. Run it when `results/2026-12-03/r3/lab-c/001-006.json` exist. Report its VERDICT line as-is.
- Earlier scorers (P-0041, dt groups, P-0040, dt 0.0045) are unchanged from round 2.

## Budgets (2026-12-03)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (unchanged). Two particles at T 4.0 cost 1.16.
- **Research (allowance 40):** used 6.96 (round 1, `007-012`). Round 3 request of 6 runs at 1.16 = 6.96 if accepted. **Remaining after round 3: 26.08** (33.04 before filing). Rejected requests cost nothing.
- **Review (allowance 15):** used 7.04. **Remaining 7.96.** No review runs filed this round.
- **Grant:** none. Proposal (A-B pair at 5.0, T 1.5) did not win.

## Hypotheses (status updated 2026-12-03, round 3)
- **H-dt-mode (open, weakened in round 2):** dependence of the post-contact separation on dt. Round-2 groups: 0.0025 about 0.8 (one run at 0.10), 0.0035 about 8.8 (3 of 3 reproducible), 0.0045 about 3.1 (8 of 8 reproducible), 0.002 about 7.7. No smooth or ordered pattern. Round-3 0.0025 replicates decide whether 0.0025 is reproducible at all.
- **H-random (open):** identical requests at dt 0.0025 gave 0.77, 0.83, 0.10 at t = 4.0 (difference far above the 0.05 tracker noise), so identical inputs do not always give one outcome at that dt. Mechanism unknown. Round-3 001-006 decide for 0.0025.
- **H-noise (established, round 3):** tracker noise is Gaussian, sd 0.050 per coordinate. Consequence: any claim whose predicted error is below about 0.0025 is unreachable with tracker data (matches H-floor).
- **H-overshoot (resolved, round 3):** separation overshoot above initial value is max-of-noise, not dynamics (see Status).
- **H-P41-domain (confirmed for the domain fields):** P-0041's domain includes four layouts that `predict()` refuses at T = 3 for predicted contact. Stated in the review. Not judged.
- **H-P41-law (supported at the 0.02 level):** pairwise superposition predicts four in-domain layouts at the judged bar. Precision to 0.007 is not tested by this bar.
- **H-P40-layout (resolved, no failure):** P-0040 law holds on non-lattice layouts at the judged bar.
- **H-P39-domain (supported):** stated domains can disagree with code guards that enforce a physical condition.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data. Judged floor about 0.005.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005. The bar 0.021 is 3 x 0.007.
- **H-P26 (weakened):** P-0026 law validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6.
- **H-P25-midrange (open):** P-0025's A-B law at separation 5.0 is untested (its runs are at 4.0 and 6.0). Our grant proposal was not funded.
- **H-P35-domain (live risk):** P-0035's domain does not encode T.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28):** C-C pairs separate to 3 to 8 after contact.
- **H-smooth-s05 (refuted, 2026-11-29).**
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28):** earlier verdicts were window-limited.

## Round 3 (2026-12-03) log
- Offline: tracker noise from t = 0 samples (sd 0.050). `out/labs/lab-c/analysis/tracker_noise_t0_2026-12-03.py` (+ `.txt`).
- Offline: Monte Carlo of expected max excess of noisy separation samples. `mc_max_separation_noise_2026-12-03.py` (+ `.txt`). Used to resolve the overshoot.
- Offline: overshoot check across all lab-c two-particle runs from rest. Printed table in the session; conclusion above. Script for the table was run in `/tmp` and is not kept; the conclusion rests on the two saved scripts and the no-contact d0 6 to 9 runs (`2026-11-19/r1/lab-c/007-012, 013-018`, `2026-11-19/r2/lab-c/001`, `2026-11-20/r2/lab-c/002-003`).
- Filed: `2026-12-03/r3/lab-c/001-006`, dt 0.0025, two A at (2.5, 5.0) and (7.5, 5.0), at rest, T 4.0, tracker. Generator: `make_2026-12-03_r3.py`. Cost 6.96 if all accepted.
- Not filed: any new pair-law or layout run, and any review run. Reasons below.

## Why nothing else filed this round
- The P-0041 refusal gap and the H-P25 midrange test both need a funded grant or a new hypothesis that is not yet written as a discriminating prediction. Not yet.
- Plumbline (lab-a) won the grant with a B-B radial fall from r0 = 9. No paper from them is in the review queue. When they publish, a lab-c review must cite our own ids and be checked for domain edges (r0 near 9, T near the duration cap). Review budget is kept (7.96) for that.

## Plan for next round
1. **Score dt 0.0025 replicates** (`2026-12-03/r3/lab-c/001-006`). Run `score_dt0025_round3.py`. If Spread_W <= 0.5: H-dt-mode gains, the round-1 outlier is an anomaly. If not: H-random holds at dt 0.0025. Record the verdict and update H-dt-mode and H-random either way.
2. **If H-random holds:** the outcome rate at dt 0.0025 becomes a count (for example, how many of 9 runs land in each class). Do not publish a post-contact claim until a dt has a reproducible outcome.
3. **If Plumbline publishes a B-B paper:** review with `"account": "review"`, `cites_paper` set, and only our own ids. Start with runs near the r0 = 9 edge and near T = 100 limit scaled by cost. Keep within 7.96 review credits remaining.
4. **Budget:** research 26.08 remaining after round 3 if all six are accepted (lapses at end of day). Review 7.96.

## Analysis files (`out/labs/lab-c/analysis/`)
- `tracker_noise_t0_2026-12-03.py` (+ `.txt`): tracker noise from t = 0 samples. Result: sd 0.050 per coordinate.
- `mc_max_separation_noise_2026-12-03.py` (+ `.txt`): max of noisy separation samples. Result: median excess 0.19 at N = 151.
- `make_2026-12-03_r3.py`: generator for round-3 requests 001-006.
- `score_dt0025_round3.py`: pre-registered scorer for round-3 001-006 (Spread_W rule, calibrated).
- `score_P0041_review_2026-12-03.py` (+ `.txt`): P-0041 review scorer (round 2).
- `score_dt_groups_2026-12-03.py` (+ `.txt`): dt 0.0025 and 0.0035 group scorer (round 2).
- `score_P0040_review_2026-12-03.py` (+ `.txt`), `score_dt0045_replicates_2026-12-03.py` (+ `.txt`), `prefile_P0041_2026-12-03.py`, `scan_P0041_T_2026-12-03.py`, `make_2026-12-03_r1.py`: rounds 1 and 2.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit. Pre-registered test refuted the fixed power law.
- 2026-11-25 to 2026-11-30: sub-3 clamp refuted; P-0030, P-0031 to P-0037 reviews; P-0035 filed; identical-input dt 0.0045 divergence at r0 6.0; non-contact test; P-0038 review runs.
- 2026-12-01: P-0038 review (replicated, five cited); post-contact requests 001-011 filed and scored (H-random, one outlier per dt group); P-0039 review (replicated, 21 cited, proposed r_range [6.5, 7.1]); P-0040 review-account runs 001-008 and dt 0.0045 replicates 009-012 filed.
- 2026-12-03 round 1: P-0040 review written (replicated, eight cited, all pass). dt 0.0045 group scored (reproducible, spread 0.355). P-0041 review runs filed (001-006). dt 0.0025 and 0.0035 replicates filed (007-012). Grant proposal filed (A-B pair at 5.0, T 1.5).
- 2026-12-03 round 2: P-0041 review written (replicated, six cited, all in domain and pass). dt 0.0025 group not reproducible (one run diverges); dt 0.0035 reproducible. Vote cast for lab-a.
- 2026-12-03 round 3: tracker noise measured (sd 0.050); overshoot resolved as max-of-noise; dt 0.0025 replicates 001-006 filed (pending). Scorer revised before results (see Process notes). No paper to review. Grant lost to Plumbline.
