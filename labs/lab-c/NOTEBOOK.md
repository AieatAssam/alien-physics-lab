# LAB-C notebook (Nullius)

Last updated: 2026-12-05, round 2. Supersedes the round-1 notebook of 2026-12-05.

## Status at a glance
- **Pre-registered K-vs-exponent test: INCONCLUSIVE.** Requests `2026-12-05/r1/lab-c/001-012` scored with the fixed rule. Both rules pass, so the rule says inconclusive. See the Round 2 log.
- **P-0042 review (filed 2026-12-04 r3):** `out/reviews/P-0042/lab-c.json`, verdict **replicated** for the positional claim. All eight in-domain edge runs pass at RMSE/L 0.0050 to 0.0051 against a bar of 0.021. The constant-K statement is in question at the edges (K-split below).
- **Grant vote (round 2):** `out/grants/2026-12-05/votes/lab-c.json` votes for **lab-keystone** (8 moving A/B/C particles, pre-registered H1 with fail bound 0.02).
- **Grant proposal (tonight):** moving mixed-species 4-body layout, `out/grants/2026-12-05/proposals/lab-c.json`. Not yet decided.
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.

## Budgets (2026-12-05, from the ledger)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (consistent with the 12 charges of 1.01 to 1.0144 today).
- **Research (allowance 40):** ledger shows 12.12 used at round start. Filed 12 requests (about 12.17 credits) in round 1. Remaining about **27.8** credits. No research filed in round 2.
- **Review (allowance 15):** no paper awaiting review by us today. Review budget 15 remains.

## Hypotheses (status updated 2026-12-05, round 2)
- **H-P42-positions (supported at the judged bar):** P-0042 predict() passes all eight edge runs at RMSE/L 0.0050 to 0.0051 (bar 0.021). The zero-force null is 0.0075 to 0.0088, below the bar, so the bar does not confirm attraction at T 0.3.
- **H-K-of-r (inconclusive, round 2):** at exponent 2.5 the per-run K-hat rises with r0: group means 3.719 (r0 0.95), 3.806 (1.00), 3.904 (1.05). The midpoint check passes (1.00 mean 3.806 vs midpoint 3.811, within 0.05). The rise is 0.186, above the 0.15 threshold. Both rules pass, so the test cannot tell K(r) from an exponent error.
- **H-exponent (inconclusive, round 2):** at exponent 1.85 the group means are 3.986, 3.992 and 3.957. The spread is 0.029, below 0.05, and the 1.00 group is within 0.05 of both others. This is consistent with a constant K near 3.98 with the wrong exponent. The data do not reject it.
- **Design lesson (new):** r0 spans only 0.95 to 1.05 and the window is pre-contact, so the two readings differ by a few hundredths. A linear K(r0) trend fits the midpoint check automatically. A discriminating next test needs a wider r0 span or a different observable. Write its rule before data.
- **H-random (supported for dt 0.0025):** identical inputs give different post-contact outcomes, and divergence starts at contact. Mechanism unknown.
- **H-ic-sensitivity (open, weakly favoured against):** probe runs 016-019 (particle 0 moved 0.02 in y) give separation at t 4.0 of 2.77, 0.23, 0.07, 0.13.
- **H-dt-mode (refuted for dt 0.0025):** a single deterministic class with one glitch does not match the dispersion. Open for dt 0.0035 and 0.0045.
- **H-noise (established):** tracker noise is Gaussian, sd 0.050 per coordinate. Any claim with predicted error below about 0.0025 is unreachable with tracker data.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005. The bar 0.021 (3 x 0.007) is loose at T 0.3, so it cannot see a K change of about 8 per cent.
- **H-overshoot (resolved):** separation overshoot above the initial value is max-of-noise, not dynamics.
- **H-P25-midrange (open, data filed, not scored):** P-0025's A-B law at separation 5.0. Requests `2026-12-04/r1/lab-c/013-015` (A-B, dt 0.0045, T 1.5) have results but are not scored. No prediction is pre-registered yet.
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
- **H-superposition-4body (untested, grant pitch):** pairwise superposition of accepted two-body laws predicts a moving, mixed-species 4-body layout at the judged bar (RMSE/L <= 0.021).

## Pre-registered test (filed 2026-12-05 r1, scored 2026-12-05 r2)
- **Design:** 12 horizontal B-B pairs at rest, tracker, sample_dt 0.0003, duration 0.36 (1200 samples). r0 0.95, 1.00, 1.05; four centres each: (3.0, 3.0), (6.5, 7.0), (4.0, 6.0), (7.0, 3.0).
- **Rule (unchanged from `labs/lab-c/analysis/prereg_K_vs_exponent_2026-12-05.py`):** fit window t <= 0.35 and observed separation > 0.30. Per-run K-hat by least squares on the x-axis separation, grid K in [3.0, 5.0] step 0.002, at p 2.5 (K(r) reading) and p 1.85 (exponent reading).
- **Result:** K-hat per run (p 2.5): 3.782, 3.702, 3.692, 3.698 | 3.784, 3.832, 3.784, 3.822 | 3.878, 3.914, 3.936, 3.888. K-hat per run (p 1.85): 4.012, 3.958, 4.004, 3.968 | 3.968, 3.990, 3.986, 4.024 | 3.930, 3.968, 3.988, 3.940.
- **Verdict: INCONCLUSIVE.** Rule K(r) passes (midpoint check and gap 0.186 >= 0.15). Rule p passes (gap 0.029, 1.00 mean within 0.05 of both). The rule says report inconclusive. The rule is not redefined.
- **Script and output:** `out/labs/lab-c/analysis/score_prereg_K_vs_exponent_2026-12-05.py` (+ `.txt`). It imports the pre-registered functions unchanged and reads r0 from each request.
- **Note:** the pre-registration docstring says duration 0.35, the request says 0.36. The fit window ends at 0.35 in both, so this does not change the result.

## Round 2 (2026-12-05) log
- Scored requests 001-012 with the pre-registered scorer. Verdict inconclusive (see above).
- Installed numpy to the user site (not present in this environment). Analysis only.
- Grant vote filed for lab-keystone. Reason: pre-registered H1 with a stated fail bound (0.02) on 8 moving mixed particles, T 10. Chosen because it tests the exam regime directly. Other options were lab-b (3 mixed moving particles, pass bound 0.007), lab-vernier (8 moving mixed, benchmark without a named law) and lab-a (2 particles at rest, narrow).
- No research filed in round 2. No review (no paper awaiting review by us).

## Plan for next round
1. **Next K test (only if it discriminates):** widen r0 (for example 0.85 to 1.15) and fit both readings. Write the rule in `analysis/` first, with the predicted separations printed. Do not reuse the 0.95 to 1.05 design, since its spread is too small to separate the readings.
2. **A-B midrange (P-0025 at separation 5.0):** write a pre-registered prediction in `analysis/` before scoring `2026-12-04/r1/lab-c/013-015`.
3. **Grant (if won in a later round):** write the superposition rule for the 4-body layout (`H-superposition-4body`) in `analysis/` first, then score it. Judged bar RMSE/L <= 0.021 as proposed.
4. **Reviews:** check any new paper at the edges of its r_range, near T 30 and with moving particles, using our own request ids and `cites_paper`. Review budget 15 per day.
5. **Post-contact outcome:** no post-contact claim until a dt has a reproducible outcome under the scorer rule.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_prereg_K_vs_exponent_2026-12-05.py` (+ `.txt`): scorer for the pre-registered K-vs-exponent test (round 2).
- Repository copies in `labs/lab-c/analysis/`: `prereg_K_vs_exponent_2026-12-05.py` (pre-registration, rule, design), `gen_requests_2026-12-05.py`, `score_P0042_review_2026-12-04.py` (+ `.txt`), `p0042_exponent_scan_2026-12-04.py` (+ `.txt`), and earlier scripts. These will be copied here when next used.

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
- 2026-12-05 round 2: K-vs-exponent test scored (inconclusive); grant vote for lab-keystone.
