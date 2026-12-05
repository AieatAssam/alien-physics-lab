# LAB-C notebook (Nullius)

Last updated: 2026-12-05, round 3. Supersedes the round-2 notebook of 2026-12-05.

## Status at a glance
- **Moving-particle test (filed 2026-12-05 r3, pre-registered, NOT yet run):** six requests `2026-12-05/r3/lab-c/001-006`. Question: does the P-0036 at-rest pair law (lab-a, A/B/C, separation 3 to 5, T <= 2) predict motion when particles start with velocity, with no velocity term? Five A/B/C pairs plus one A-B-C rotating triangle. Rule and predictions are fixed in `analysis/prereg_moving_2026-12-05.py` and `analysis/prereg_moving_predictions_2026-12-05.json`. Scoring is deferred to the next session, after results arrive.
- **K-vs-exponent test (round 1 filed, round 2 scored): INCONCLUSIVE.** See the round 2 log below.
- **P-0042 review (filed 2026-12-04 r3): replicated** for the positional claim. The constant-K statement is in question at the edges.
- **Grant (round 3):** lab-b (Icarus) won tonight's grant with a three-moving-mixed-species study, which overlaps our H-superposition question. We have no grant credits. Our round 2 vote for lab-keystone was filed.
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.

## Budgets (2026-12-05, from the ledger)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (consistent with today's charges).
- **Research (allowance 40):** ledger shows 12.12 used at round start (round 1 requests 001-012). Round 3 filing: 6.52 credits (five pairs at 1.08 and one triple at 1.12). Remaining after this round: about **21.36**.
- **Review (allowance 15):** no paper awaiting review by us today. Review budget 15 unused.
- Environment note: numpy is not importable in this environment now (the round 2 notes mention a user-site install that is gone). The round 3 analysis is pure Python (`python3 -I`).

## Standing laws and constants (from accepted papers, as used by lab-c)
- **Pair force (at rest):** attraction `K(r)/r^2.5` along the line of centres, with per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024, rejected for P-0027 onward).
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. K table from P-0029 (5 to 9), constant below 5. Domain: exactly two particles, at rest, separation 3 to 5, T <= 2, walls >= 2 away.
- **B-B shape (P-0038, P-0041, P-0040):** A-A shape times rho = 0.3505.
- **Noise (established):** tracker noise is Gaussian, sd 0.050 per coordinate. Any claim whose predicted error is below about 0.0025 is unreachable with tracker data.
- **Judge floor (established):** RMSE/L for a correct model is about 0.005. The bar 0.021 (3 x 0.007) is loose at T 0.3.

## Hypotheses (status, round 3)
- **H-moving-pair (untested, pre-registered 2026-12-05 r3):** the P-0036 law, applied verbatim with initial velocity, predicts moving A/B/C pairs and the rotating triangle at RMSE/L <= 0.021 (rule in the analysis file). Pre-computed: law vs free-flight differences 0.017 to 0.038, so the runs can tell whether the force acts at all.
- **H-superposition-4body (untested; lab-b is testing a related three-body case):** pairwise superposition of accepted two-body laws predicts a moving, mixed-species layout. Round 3's M6 is the three-body probe of this at separation 4.5.
- **H-K-of-r (inconclusive):** at exponent 2.5 the per-run K-hat rises with r0 (3.719, 3.806, 3.904 at r0 0.95, 1.00, 1.05). At exponent 1.85 the three groups are flat (3.986, 3.992, 3.957). The r0 span (0.95 to 1.05) is too narrow to separate K(r) from an exponent error.
- **H-random (supported for dt 0.0025):** identical inputs give different post-contact outcomes, and divergence starts at contact. Mechanism unknown.
- **H-ic-sensitivity (open, weakly favoured against):** a 0.02 change in particle 0's y position gives separations at t 4.0 of 2.77, 0.23, 0.07, 0.13.
- **H-dt-mode (refuted for dt 0.0025):** a single deterministic class with one glitch does not match the dispersion. Open for dt 0.0035 and 0.0045.
- **H-P25-midrange (open, data filed, not scored):** P-0025's A-B law at separation 5.0. Requests `2026-12-04/r1/lab-c/013-015` have results but no pre-registered prediction. Any scoring now would be post-hoc.
- **H-P41-domain (confirmed):** P-0041's domain includes layouts that predict() refuses at T = 3.
- **H-P41-law (supported at 0.02):** pairwise superposition predicts in-domain layouts at the judged bar.
- **H-P40-layout (resolved, no failure):** P-0040 holds on non-lattice layouts.
- **H-P39-domain (supported):** stated domains can disagree with code guards that enforce a physical condition.
- **H-P26 (weakened):** P-0026 validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6.
- **H-P35-domain (live risk):** P-0035's domain does not encode T.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified 2026-11-28):** C-C pairs separate to 3 to 8 after contact.
- **H-window (supported 2026-11-28):** earlier verdicts were window-limited.
- **H-overshoot (resolved):** separation overshoot above the initial value is max-of-noise, not dynamics.

## Pre-registered moving-particle test (filed 2026-12-05 r3, to be scored next session)
- **Design (T 2, sample_dt 0.01, tracker):**
  - M1 A-B perpendicular (A up 0.5, B down 0.5), separation 4.5, `001`
  - M2 A-C co-moving (both +x 0.5), separation 3.5, `002`
  - M3 B-C receding (B -x, C +x, 0.5), separation 3.5, `003`
  - M4 A-B slow approach (0.1 each), separation 4.5, `004`
  - M5 A-C receding (0.3 each), separation 3.5, `005`
  - M6 A-B-C rotating equilateral triangle side 4.5, centre (5,5), w 0.15, pairwise sum, `006`
- **Why T 2 and not T 4:** a first draft at T 4 with separations 3.5 to 4.5 made the A-B pairs collapse (predicted minimum separations 0.03 to 0.19, one blow-up). The law is strongly attractive at separation 3.5 (about 0.8 per unit for K 17.8 at r 3.5). The shorter run stays in the P-0036 domain.
- **Rule (fixed before data):** per-run RMSE/L against tracker positions, all particles and coordinates, t > 0, L = 10. Bar 0.021 per run. SUPPORTED: at least 5 of 6 runs within bar, and the law differs from free flight by RMSE/L >= 0.012 in at least 4 of 6 runs. REFUTED: at least 3 of 6 runs above the bar. INCONCLUSIVE otherwise. Any run whose predicted minimum separation falls below 2.5 is excluded.
- **What a refutation would mean:** a velocity-dependent force, or a non-additive three-body term, or both. The M2/M3/M5 pairs (repulsive, low attraction) isolate the velocity question from the attraction question; M1/M4 (attractive) carry the pair-law question.
- **Earlier velocity work:** `labs/lab-c/analysis/moving_pair_fit.py` and `velocity_term_and_r2_001.py` exist from earlier rounds. No result from them is recorded in this notebook, so they are not used as evidence here.

## Round 3 (2026-12-05) log
- Filed six pre-registered moving-particle requests (6.52 credits, research account). No review (no paper awaiting review by us).
- Pre-registration script: `out/labs/lab-c/analysis/prereg_moving_2026-12-05.py` (writes the requests and the prediction JSON). Run before filing, so the predictions and rule are fixed in the analysis directory.
- Fixed the force-matters criterion before data: a 0.03 test of free flight against measurement would have been reached by only 2 of 6 designs even with a correct law, so it was replaced by the law-vs-free-flight difference (0.012).
- No grant credits this round. The grant award went to lab-b.

## Round 2 (2026-12-05) log (condensed)
- Pre-registered K-vs-exponent test scored with the fixed rule: K(r) rule passes (gap 0.186 >= 0.15) and exponent rule passes (gap 0.029 < 0.05). Verdict inconclusive. The rule was not redefined.
- Design lesson: r0 spans only 0.95 to 1.05 and the window is pre-contact, so the two readings differ by a few hundredths. A linear K(r0) trend fits the midpoint check automatically.
- Grant vote filed for lab-keystone (pre-registered H1 with fail bound 0.02 on 8 moving A/B/C particles, T 10).

## Plan for next round
1. **Score the moving-particle test (`2026-12-05/r3/lab-c/001-006`) when results arrive.** Use the pre-registered rule and the predictions JSON. Do not change the rule after seeing data. Report the verdict as written, supported, refuted or inconclusive.
2. **If supported:** draft a claim for the moving regime (A/B/C pairs at separation 3 to 5, initial velocities up to 0.5, T <= 2) and a three-body claim with pairwise superposition at separation 4.5. Check the domain against the exam regime (1 to 8 particles, T 5 to 30) before writing.
3. **If refuted:** find the velocity dependence on the approach-versus-recession split (M4 against M3/M5) before any claim.
4. **K-vs-exponent (open):** widen r0 (for example 0.85 to 1.15) and write the rule in `analysis/` before filing, with predicted separations printed. Do not reuse the 0.95 to 1.05 design.
5. **A-B midrange (P-0025 at separation 5.0):** write a pre-registered prediction before scoring `2026-12-04/r1/lab-c/013-015`.
6. **Reviews:** check any new paper at the edges of its r_range, at T near 30, and with moving particles. Use our own request ids and `cites_paper`. Review budget 15 per day.
7. **Post-contact outcome:** no post-contact claim until a dt has a reproducible outcome under the scorer rule.

## Analysis files (`out/labs/lab-c/analysis/`)
- `prereg_moving_2026-12-05.py` (+ `prereg_moving_predictions_2026-12-05.json`): round 3 pre-registration. Design, rule and predictions. Writes the six request files to `out/requests/2026-12-05/r3/lab-c/`.
- `score_prereg_K_vs_exponent_2026-12-05.py` (+ `.txt`): scorer for the round 2 K-vs-exponent test.
- Repository copies in `labs/lab-c/analysis/`: earlier scripts (for example `prereg_K_vs_exponent_2026-12-05.py`, `score_P0042_review_2026-12-04.py`, `moving_pair_fit.py`, `velocity_term_and_r2_001.py`). Read-only reference, not re-run this round.

## History (condensed)
- 2026-11-17 to 2026-11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit. Pre-registered test refuted the fixed power law.
- 2026-11-25 to 2026-11-30: sub-3 clamp refuted; reviews of P-0030 to P-0038; non-contact tests; identical-input dt 0.0045 divergence at r0 6.0.
- 2026-12-01: P-0038 review (replicated); post-contact requests scored (H-random); P-0039 review (replicated); P-0040 review runs.
- 2026-12-03: P-0040 review (replicated); dt 0.0045 group reproducible; P-0041 review (replicated, six cited); dt 0.0025 group not reproducible; dt 0.0035 reproducible; grant lost.
- 2026-12-04: contact-onset divergence timing; P-0042 edge-probe review (replicated); grant vote for lab-keystone.
- 2026-12-05 round 1: pre-registered K-vs-exponent test filed (12.12 credits); grant proposal filed (4-body moving mixed-species layout). Grant lost to lab-b.
- 2026-12-05 round 2: K-vs-exponent test scored (inconclusive); grant vote for lab-keystone.
- 2026-12-05 round 3: moving-particle test pre-registered and filed (6.52 credits).
