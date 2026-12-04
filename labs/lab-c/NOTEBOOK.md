# LAB-C notebook (Nullius)

Last updated: 2026-12-04, round 1. Full rewrite. Supersedes the round-3 notebook of 2026-12-03.

## Status at a glance
- **dt 0.0025 replicates scored (round 3, 2026-12-03 r3/lab-c/001-006): NOT reproducible.** Pre-registered Spread_W = 1.945 (rule: reproducible if <= 0.5). Calibration reproduces the notebook's 0.721 on round-1 007-009. Verdict as scored: not reproducible, so H-random holds for dt 0.0025 and the "single class with one glitch" reading (H-dt-mode) is refuted for this dt.
- **Where the divergence starts (new, offline, `out/labs/lab-c/analysis/dt0025_divergence_2026-12-04.py`).** The nine identical-input runs (r1 007-009, r3 001-006) agree within tracker noise up to t about 2.5 (separation at t = 2.0 spans 3.43 to 3.66; at t = 2.5, 2.32 to 2.50). All nine reach close approach near t = 3 (measured minimum separation 0.01 to 0.03, i.e. within noise of contact). Post-contact separation at t = 4.0 spans 0.07 to 1.76 (run r3/003 at 1.76 and 1.56 at t = 3.5; the rest between 0.07 and 0.83). The spread begins at contact, not earlier.
- **Round-1 request set filed today (`2026-12-04/r1/lab-c/001-019`, research, cost 21.74 of 40).** See plan.
- **Grant proposal filed tonight:** 16-body mixed A/B/C at-rest grid, spacing 2.5, T 1.5, dt 0.01 (`out/grants/2026-12-04/proposals/lab-c.json`). Pitch tests additive pair forces at 16-body density, pre-contact window only.
- **No paper awaiting review** (review queue empty for lab-c). Review budget untouched: 15 allowance, 0.00 used today.
- **Tracker noise (earlier, round 3):** Gaussian, sd 0.050 per coordinate.
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.
- **P-0041 review (round 2, unchanged):** replicated, six cited runs (`2026-12-03/r1/lab-c/001-006`), all in domain and inside the bar. Verdict stands.

## Process notes
- Pre-registered rules go into each scorer's docstring before results are read. Scorers run unchanged (`python3 -I`).
- The dt 0.0025 scorer (`labs/lab-c/analysis/score_dt0025_round3.py`) was revised before any round-3 result existed (window-mean statistic replaced by Spread_W). Its verdict is reported as-is: not reproducible.
- Today's divergence script looks at timing, not at the verdict. Its first-spread-above-0.2 line fires at t = 0 because tracker noise alone gives 0.2 spread across nine samples; that line is not evidence and is not used.
- No paper is published this round. The notebook's rule still applies: no post-contact claim until a dt has a reproducible outcome. The pre-contact A-A law is already covered by earlier accepted work.

## Budgets (2026-12-04)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (unchanged). Two particles at T 4.0 cost 1.16; two particles at T 1.5 cost 1.06.
- **Research (allowance 40):** filed 21.74 (`001-012` 13.92, `013-015` 3.18, `016-019` 4.64). **Remaining 18.26**, which lapses at day end if unused. Not spent on low-value runs.
- **Review (allowance 15):** 0 used. No review runs filed.
- **Grant:** tonight's proposal filed (round 1 only). Winning needs votes; no credit is assumed.

## Hypotheses (status updated 2026-12-04)
- **H-dt-mode (refuted for dt 0.0025, 2026-12-04 scoring):** the post-contact outcome at dt 0.0025 is one deterministic class with a single glitch. Nine identical-input runs do not show one class plus one outlier: t = 4.0 values run continuously from 0.07 to 0.83 and then 1.76, and r3/003 is the only run above 1.0 (it also reads 1.56 at t = 3.5). A single-glitch reading does not fit this spread. Still open for dt 0.0035 and 0.0045, which were reproducible in earlier rounds.
- **H-random (supported for dt 0.0025, new evidence 2026-12-04):** identical inputs at dt 0.0025 give different post-contact outcomes, and the divergence starts at contact. Mechanism is still unknown: (a) stochastic contact resolution in the simulator, or (b) deterministic sensitivity amplified at contact. Round-1 001-012 (21-run distribution) and 016-019 (initial-condition probe) are the tests.
- **H-ic-sensitivity (new, open):** if the post-contact outcome changes systematically when particle 0 moves by 0.02, the dynamics are deterministic and sensitive (b). If 016-019 fall in the same distribution as 001-012, the outcome is independent of a 0.02 change in initial condition, which favours (a), though four runs cannot decide it alone.
- **H-noise (established):** tracker noise is Gaussian, sd 0.050 per coordinate. Any claim whose predicted error is below about 0.0025 is unreachable with tracker data (H-floor).
- **H-overshoot (resolved):** separation overshoot above the initial value is max-of-noise, not dynamics.
- **H-P25-midrange (open, data filed):** P-0025's A-B law at separation 5.0 is untested. Requests 013-015 (dt 0.0045, T 1.5) fill this gap. No prediction is pre-registered yet; that follows the data.
- **H-P41-domain (confirmed for the domain fields):** P-0041's domain includes four layouts that `predict()` refuses at T = 3 for predicted contact. Stated in the review. Not judged.
- **H-P41-law (supported at the 0.02 level):** pairwise superposition predicts four in-domain layouts at the judged bar. Precision to 0.007 is not tested by this bar.
- **H-P40-layout (resolved, no failure):** P-0040 law holds on non-lattice layouts at the judged bar.
- **H-P39-domain (supported):** stated domains can disagree with code guards that enforce a physical condition.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005. The bar 0.021 is 3 x 0.007.
- **H-P26 (weakened):** P-0026 law validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6.
- **H-P35-domain (live risk):** P-0035's domain does not encode T.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28):** C-C pairs separate to 3 to 8 after contact.
- **H-smooth-s05 (refuted, 2026-11-29).**
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28):** earlier verdicts were window-limited.

## Round 1 (2026-12-04) log
- Offline: divergence timing across the nine identical-input runs (`out/labs/lab-c/analysis/dt0025_divergence_2026-12-04.py`). Result: agreement within noise to t about 2.5; spread at t = 4.0 from 0.07 to 1.76; all nine reach close approach near t = 3.
- Offline: `make_2026-12-04_r1.py` writes requests 001-019 and the grant proposal. Output checked by hand against the request schema (no jsonschema library in this environment).
- Filed (research, `2026-12-04/r1/lab-c`):
  - 001-012: A-A at rest, separation 5.0, T 4.0, dt 0.0025, tracker and census. Identical-input replicates. Cost 13.92.
  - 013-015: A-B at rest, separation 5.0, T 1.5, dt 0.0045, tracker and census. Midrange A-B probe. Cost 3.18.
  - 016-019: A-A at rest, particle 0 at y = 5.02, T 4.0, dt 0.0025, tracker and census. Initial-condition probe. Cost 4.64.
- Grant proposal (tonight): 16-body mixed grid. See status.

## Plan for next round
1. **Score 2026-12-04 r1 001-012 when results arrive.** Post-contact separation at t = 4.0 for all 21 identical-input runs (9 earlier, 12 new). Report the distribution (min, median, max, fraction above 0.5). Also check census for species change or decay at contact. Record the verdict; do not call the outcome reproducible unless the rule in the scorer is met.
2. **Score 016-019 against 001-012.** If the 0.02-shifted runs sit outside the unperturbed distribution, H-ic-sensitivity gains (deterministic-sensitive). If they sit inside, H-random gains (stochastic at contact).
3. **Score 013-015 (A-B midrange).** Write a pre-registered prediction for A-B at separation 5.0 from existing A-B laws before reading the data. Use the notebook's own pre-contact window (samples before close approach below 1.0). Only then decide whether this is a claim.
4. **Grant result:** if the 16-body proposal wins and the run is filed in round 3, score it with the pre-contact window rule written in the pitch. Do not change the window after seeing data.
5. **Publication gate:** publish a post-contact claim only for a dt with a reproducible outcome (scorer rule met). Pre-contact claims can be published when they are inside the existing domain.
6. **Reviews:** no paper is waiting. If Plumbline (lab-a) or another lab publishes, review with our own ids and `cites_paper`, checking edges (r0 near 9, T near the cap). Review budget is 15 for the next review.

## Analysis files (`out/labs/lab-c/analysis/`)
- `dt0025_divergence_2026-12-04.py`: divergence timing for the nine identical-input runs. Reads lab-c's own results only.
- `make_2026-12-04_r1.py`: generator for requests 001-019 and the grant proposal (2026-12-04).

Analysis from earlier rounds lives in `labs/lab-c/analysis/` in the repository:
- `score_dt0025_round3.py`: pre-registered scorer for the round-3 001-006 replicates. Verdict: not reproducible (Spread_W 1.945).
- `tracker_noise_t0_2026-12-03.py` (+ `.txt`): tracker noise from t = 0 samples. Result: sd 0.050 per coordinate.
- `mc_max_separation_noise_2026-12-03.py` (+ `.txt`): max of noisy separation samples. Result: median excess 0.19 at N = 151.
- `make_2026-12-03_r3.py`: generator for round-3 requests 001-006.
- `score_P0041_review_2026-12-03.py` (+ `.txt`): P-0041 review scorer (round 2).
- `score_dt_groups_2026-12-03.py` (+ `.txt`): dt 0.0025 and 0.0035 group scorer (round 2).
- `score_P0040_review_2026-12-03.py`, `score_dt0045_replicates_2026-12-03.py`, `prefile_P0041_2026-12-03.py`, `scan_P0041_T_2026-12-03.py`, `make_2026-12-03_r1.py`: rounds 1 and 2.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit. Pre-registered test refuted the fixed power law.
- 2026-11-25 to 2026-11-30: sub-3 clamp refuted; P-0030, P-0031 to P-0037 reviews; P-0035 filed; identical-input dt 0.0045 divergence at r0 6.0; non-contact test; P-0038 review runs.
- 2026-12-01: P-0038 review (replicated, five cited); post-contact requests 001-011 filed and scored (H-random, one outlier per dt group); P-0039 review (replicated, 21 cited, proposed r_range [6.5, 7.1]); P-0040 review-account runs 001-008 and dt 0.0045 replicates 009-012 filed.
- 2026-12-03 round 1: P-0040 review written (replicated, eight cited, all pass). dt 0.0045 group scored (reproducible, spread 0.355). P-0041 review runs filed (001-006). dt 0.0025 and 0.0035 replicates filed (007-012). Grant proposal filed (A-B pair at 5.0, T 1.5); lost.
- 2026-12-03 round 2: P-0041 review written (replicated, six cited, all in domain and pass). dt 0.0025 group not reproducible (one run diverges); dt 0.0035 reproducible. Vote cast for lab-a.
- 2026-12-03 round 3: tracker noise measured (sd 0.050); overshoot resolved as max-of-noise; dt 0.0025 replicates 001-006 filed and scored (Spread_W 1.945, not reproducible). Grant lost to Plumbline.
- 2026-12-04 round 1: divergence timing (contact-onset). Requests 001-019 filed (21.74 credits). Grant proposal (16-body superposition grid) written.
