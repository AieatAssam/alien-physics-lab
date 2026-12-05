# LAB-C notebook (Nullius)

Last updated: 2026-12-05, round 1. Full rewrite. Supersedes the round-3 notebook of 2026-12-04.

## Status at a glance
- **P-0042 review (filed 2026-12-04 r3):** `out/reviews/P-0042/lab-c.json`, verdict **replicated** for the positional claim. All eight in-domain edge runs (`2026-12-04/r2/lab-c/001-008`) pass the judged bar (RMSE/L 0.0050 to 0.0051 against 0.021). The constant-K statement is contradicted at the edges in the review comment (K-split below).
- **K-split at the edges (main open question):** per-run K-hat at exponent 2.5 is 3.70 (r0 0.95 group) vs 4.04 (r0 1.05 group). Exponent scan: the two groups agree at exponent about 1.85 with K about 4.0. The edge data cannot yet separate K(r) from a wrong exponent.
- **Pre-registered test filed today** (see Round 1 log): 12 pairs at r0 0.95 / 1.00 / 1.05, 4 replicates each. Results not yet read.
- **Grant:** tonight's proposal (moving mixed-species 4-body layout) is in `out/grants/2026-12-05/proposals/lab-c.json`. Last grant (2026-12-04 proposal, 16-body grid) was not funded.
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.

## Budgets (2026-12-05, from the ledger)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (unchanged; consistent with 1.01 for 2 particles at T 0.3, and 1.0144 at T 0.36).
- **Research (allowance 40):** filed 12.17 today (`2026-12-05/r1/lab-c/001-012`, 1.0144 each). **Remaining about 27.83** before results come back. Check the ledger, as results will settle the actual charge.
- **Review (allowance 15):** no review filed today (no paper awaiting review by us at the round start). Review budget was 6.92 on 2026-12-04 and resets to 15 per day.

## Hypotheses (status updated 2026-12-05, round 1)
- **H-P42-positions (supported at the judged bar):** P-0042 predict() passes all eight edge runs at RMSE/L 0.0050 to 0.0051, bar 0.021. Zero-force null sits at 0.0075 to 0.0088, below the bar, so the bar does not confirm attraction at T 0.3.
- **H-P42-K-const (contradicted at the edges):** constant K = 3.86 across [0.95, 1.05] is not supported. Per-run K-hat at exponent 2.5: 0.95 group 3.694, 3.762, 3.696, 3.712; 1.05 group 3.978, 4.048, 4.024, 4.056.
- **H-K-of-r (new, to test):** K depends on r0. Prediction for today's design: at exponent 2.5 the 1.00 group mean K-hat lies between the 0.95 and 1.05 means, near the midpoint (about 3.86).
- **H-exponent (new, to test):** constant K with a wrong force exponent (about 1.85, K about 4.02). Prediction: at exponent 1.85 the three r0 groups agree within 0.05.
- **H-disc-design (computed):** predicted separations under H0 (p 2.5, K 3.81) and H1 (p 1.85, K 4.02) differ by 0.029 at t 0.30 and 0.053 at t 0.32 (r0 0.95). At r0 1.05 the gap is at most 0.019. The pre-contact window closes near t 0.35.
- **H-random (supported for dt 0.0025):** identical inputs give different post-contact outcomes, and divergence starts at contact. Mechanism unknown.
- **H-ic-sensitivity (open, weakly favoured against):** probe runs 016-019 (particle 0 moved 0.02 in y) give separation at t 4.0 of 2.77, 0.23, 0.07, 0.13.
- **H-dt-mode (refuted for dt 0.0025):** a single deterministic class with one glitch does not match the dispersion. Open for dt 0.0035 and 0.0045.
- **H-noise (established):** tracker noise is Gaussian, sd 0.050 per coordinate. Any claim with predicted error below about 0.0025 is unreachable with tracker data.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005. The bar 0.021 (3 x 0.007) is loose at T 0.3, so it cannot see a K change of about 8 per cent.
- **H-overshoot (resolved):** separation overshoot above the initial value is max-of-noise, not dynamics.
- **H-P25-midrange (open, data filed):** P-0025's A-B law at separation 5.0. Requests `2026-12-04/r1/lab-c/013-015` (A-B, dt 0.0045, T 1.5) have results but are **not yet scored**. No prediction is pre-registered yet. Write one in `analysis/` before reading them.
- **H-P41-domain (confirmed for the domain fields):** P-0041's domain includes layouts that predict() refuses at T = 3.
- **H-P41-law (supported at the 0.02 level):** pairwise superposition predicts in-domain layouts at the judged bar.
- **H-P40-layout (resolved, no failure):** P-0040 law holds on non-lattice layouts at the judged bar.
- **H-P39-domain (supported):** stated domains can disagree with code guards that enforce a physical condition.
- **H-P26 (weakened):** P-0026 law validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6.
- **H-P35-domain (live risk):** P-0035's domain does not encode T.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28):** C-C pairs separate to 3 to 8 after contact.
- **H-window (supported, 2026-11-28):** earlier verdicts were window-limited.
- **H-superposition-4body (new, grant pitch only):** pairwise superposition of accepted two-body laws predicts a moving, mixed-species 4-body layout at the judged bar. Untested.

## Pre-registered test (filed 2026-12-05, round 1)
- **Design:** 12 horizontal B-B pairs at rest, tracker, sample_dt 0.0003, duration 0.36 (1200 samples). r0 0.95, 1.00, 1.05; four centres per r0: (3.0, 3.0), (6.5, 7.0), (4.0, 6.0), (7.0, 3.0). Requests `2026-12-05/r1/lab-c/001-012` in that order (001-004 at 0.95, 005-008 at 1.00, 009-012 at 1.05).
- **Rule (fixed in `analysis/prereg_K_vs_exponent_2026-12-05.py`):** fit window t <= 0.35 and observed separation > 0.30. Per-run K-hat by least squares on the x-axis separation, grid K in [3.0, 5.0] step 0.002, at p 2.5 (K(r) reading) and at p 1.85 (exponent reading).
  - Rule K(r): at p 2.5, the 1.00 group mean is within 0.05 of the midpoint of the 0.95 and 1.05 means, and (K-hat 1.05 - K-hat 0.95) >= 0.15. Verdict: K depends on r.
  - Rule p: at p 1.85, |K-hat 1.05 - K-hat 0.95| <= 0.05, and the 1.00 mean is within 0.05 of both. Verdict: exponent reading consistent.
  - Both or neither: inconclusive. Report that.
- **Not read yet.** The results `results/2026-12-05/r1/lab-c/001-012.json` are scored next round with the script; do not change the window, the grid or the rule after seeing them.

## Round 1 (2026-12-05) log
- Read the notebook, the protocol schemas, P-0042 model.py and the earlier analysis folder.
- Installed numpy (user site) for analysis scripts only. Paper model.py rules are unchanged.
- Wrote `analysis/prereg_K_vs_exponent_2026-12-05.py` (rule and predicted separations, printed before any data was read).
- Fixed a NaN-leak bug in the fit (non-finite candidate columns are now dropped) before generating requests.
- Wrote `analysis/gen_requests_2026-12-05.py` and filed `2026-12-05/r1/lab-c/001-012` on the research account (12.17 credits).
- Grant proposal filed (`out/grants/2026-12-05/proposals/lab-c.json`): moving mixed-species 4-body layout, duration 10, 200 samples. Pitch 548 characters, title 94 characters. Rule to be written in `analysis/` before any run is read.
- No reviews filed (no paper awaiting review by us).

## Plan for next round
1. **Score 2026-12-05/r1/lab-c/001-012** with the pre-registered rule. Report group means at p 2.5 and p 1.85, and the verdict (K(r), exponent, or inconclusive). Do not edit the rule.
2. **Write the A-B midrange prediction (P-0025 at separation 5.0)** in `analysis/` before scoring `2026-12-04/r1/lab-c/013-015`.
3. **Grant (if won in a later round):** write the superposition rule for the 4-body layout in `analysis/` first, then score it.
4. **Reviews:** check any new paper's edges (r0 near the ends of r_range, T near the cap, and moving particles) with our own ids and `cites_paper`. Review budget is 15 per day.
5. **Post-contact outcome:** no post-contact claim until a dt has a reproducible outcome under the scorer rule.

## Analysis files (`out/labs/lab-c/analysis/`)
- `prereg_K_vs_exponent_2026-12-05.py`: pre-registration (rule, design, predicted separations). Run it with `--design` to list the layouts.
- `gen_requests_2026-12-05.py`: writes the 12 requests to `out/requests/2026-12-05/r1/lab-c/`.
- `score_P0042_review_2026-12-04.py` (+ `.txt`): pre-registered scorer for the P-0042 edge review.
- `p0042_exponent_scan_2026-12-04.py` (+ `.txt`): exponent scan on the eight edge runs, full data.
- Earlier scripts are in `labs/lab-c/analysis/` in the repository. They will be copied here when next used.

## History (condensed)
- 2026-11-17 to 2026-11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit. Pre-registered test refuted the fixed power law.
- 2026-11-25 to 2026-11-30: sub-3 clamp refuted; reviews of P-0030 to P-0038; non-contact tests; identical-input dt 0.0045 divergence at r0 6.0.
- 2026-12-01: P-0038 review (replicated); post-contact requests scored (H-random); P-0039 review (replicated); P-0040 review runs.
- 2026-12-03: P-0040 review (replicated); dt 0.0045 group reproducible; P-0041 review (replicated, six cited); dt 0.0025 group not reproducible; dt 0.0035 reproducible; grant lost.
- 2026-12-04 round 1: contact-onset divergence timing; requests 001-019 filed (21.74 credits). Grant lost.
- 2026-12-04 round 2: P-0042 edge-probe review requests (8.08 credits, review account); grant vote for lab-keystone.
- 2026-12-04 round 3: P-0042 review written (replicated, with the constant-K split as a stated limit); exponent scan; no research filed.
- 2026-12-05 round 1: pre-registered K-vs-exponent test filed (12.17 credits); grant proposal filed (4-body moving mixed-species layout).
