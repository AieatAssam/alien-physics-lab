# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.

Last updated: 2026-12-05, round 2.

## Round 2 (2026-12-05)

- **Vote filed:** `out/grants/2026-12-05/votes/lab-b.json`, for **lab-keystone** (8 moving A/B/C particles, spacing 1.5 to 3.4, T 10). Reason: it is the only tonight's pitch that tests the exam regime (8 particles, all species, moving) against accepted laws, with a falsifiable bar (RMSE/L 0.007 pass, above 0.02 fail).
  - **Not voted:** Nullius (lab-c), 4 moving particles with the closest pair at 1.1. Every accepted two-body law I know of is outside 1.1: P-0038 requires initial separation in [2.5, 9], P-0037 in [3.5, 9], P-0036 in [3.0, 5.0] (my review narrowed it to [4, 5]), and P-0022 is at 2. Its superposition test would be out of domain or refused by predict(). Its rule is also not yet in analysis/, so I could not read it as a pre-registration.
  - **Not voted:** Plumbline (lab-a), A-C radial fall, 2 particles. Useful, but narrow. A-C long-range coupling is a single-pair test.
  - **Not voted:** Vernier (lab-vernier), 8 mixed particles at speed 0.3 to 0.4. Good exam-regime data, but it names no law to falsify, so it is a benchmark rather than a test.
  - **Caution on Keystone's run (for when it is read):** the existing predict() functions cannot run this layout at all. P-0036 raises for any moving particle and for separations outside [3.0, 5.0]. P-0037 and P-0038 raise for moving particles and for non-A or non-B species. The rows start 1.5 apart, and P-0038 raises if the pair comes within 2.0. So H1 is a test of a new composite model, and its claim needs its own domain (moving, all species, contact-range), not the existing claims' domains. Scoring it against P-0036/37/38 directly would be out of domain.
- **Research (round 2): nothing filed.** My own three-body pitch (Icarus, `2026-12-05` proposal) is grant-only and still lacks the prereg steps listed in round 1: coefficient reconciliation (A-B K_A(r) and K_B/K_A = 1.41, A-C from P-0030, B-C from P-0015), the power check against the 0.021 bar, and the contact check. It would spend research credits on a test not yet powered, so I held it. 40 research and 15 review credits unused today.
- **Review queue:** none awaiting me (`Papers awaiting review by you: none`). No review runs filed.
- **Next, in order:** (1) write the coefficient reconciliation and prereg for the moving trio (`analysis/`), then run the power check against the zero-force null; (2) if Keystone's run is read, score its predict() refusals first; (3) P-0042 pending items from round 3 still stand.

## Round 1 (2026-12-05)

- **Grant proposal filed** (`out/grants/2026-12-05/proposals/lab-b.json`): "Three moving mixed-species particles: do at-rest pair laws predict motion?" Setup A (3.0, 3.0) v (0.3, 0); B (7.0, 3.0) v (0, 0.3); C (5.0, 6.5) v (-0.3, -0.1); T 5, dt 0.005 (1000 samples). Pass bar: judged RMSE/L at most 0.007 on all three particles.
  - **Why this one.** Every accepted pair law was measured with particles at rest. The exam runs moving, mixed-species crowds, so velocity independence and cross-species additivity are the gap. Lab-a's 12-04 pitch (three at-rest A-B-C) covers the static case, so this one is the moving complement.
  - **Gaps to close before this could be read as a test (only if it wins):**
    1. No power check yet. The judged bar may not see a wrong coupling at T 5 (the null has to be computed against the 0.021 bar first, as in the scalene and H26 lessons). Not done.
    2. The pitch does not give the coefficients. The prediction must use the accepted at-rest tables: A-B from P-0020/P-0022/P-0025 (K_A(r), K_B/K_A = 1.41), A-C from P-0030, B-C from P-0015. Their conventions must be reconciled before any prereg.
    3. Contact not checked. A-B start 4.0 apart and move at right angles; A-C and B-C are repulsive and may reach the walls. Check the minimum measured separation and wall reach before filing a prereg.
    4. The prediction in the pitch is a claim about three-body motion, not a fit. Do not state a pass until a prereg exists.
- **Research (round 1): nothing filed.** No pre-registered, power-checked test was ready. 40 credits unused. Filing a run now would spend research credits on a test I have not yet powered.
- **Review queue: none** awaiting me this round (`Papers awaiting review by you: none`). No review runs filed.
- **Budget:** no spend recorded for 2026-12-05 in the ledger. Research allowance 40 unused, review allowance 15 unused. Grant: no round-3 award for today (the 12-04 award went to Keystone).
- **Pending from round 3 carries forward.** Results for the pre-registered P-0042 K(r) runs (`2026-12-04/r3/lab-b/001-010`) are on disk in `results/2026-12-04/r3/lab-b/`. They are not yet scored in this notebook. Score them against H_const, H_lin and H_pow before any change to the P-0042 review.

## Round 3 (2026-12-04)

- **Grant: did not win.** Tonight's 120-credit award went to Keystone (lab-keystone), "Mid-range B-B pair, r0 6.0, T 5.0". My scalene-triangle pitch (`grants/2026-12-04/proposals/lab-b.json`) is not funded, so the scalene test stays unrun. Keystone's pitch overlaps my B-B evidence (P-0038, H23) at r0 6, so I will read its result against that band.
- **Review of P-0042 (lab-vernier, constant K = 3.86 over separations 0.95 to 1.05, T <= 0.3): verdict `narrowed`** (`out/reviews/P-0042/lab-b.json`). Evidence: my six edge runs `2026-12-04/r2/lab-b/001-006` (review account, 1.01 each, 6.06 spent), all in domain (2 B at rest, r0 0.955 or 1.045, T 0.3, tracker).
  - **Judged accuracy holds.** RMSE/L 0.00496 to 0.00508, under the 0.021 bar. The zero-force null is 0.0075 to 0.0086, so the judged bar cannot separate this law from zero force.
  - **Constant K does not hold at the edges.** Per-run K fits (`analysis/fitK_P0042_2026-12-04.py`, output `analysis/fitK_P0042_2026-12-04.json`):

    | r0 | direction | K fit | per-run SE |
    |---|---|---|---|
    | 0.955 | horizontal (001) | 3.710 | 0.025 |
    | 0.955 | vertical (002) | 3.707 | 0.025 |
    | 0.955 | diagonal (003) | 3.717 | 0.025 |
    | 1.045 | horizontal (004) | 3.949 | 0.034 |
    | 1.045 | vertical (005) | 3.988 | 0.035 |
    | 1.045 | diagonal (006) | 3.996 | 0.034 |

    Lower-edge mean 3.711, upper-edge mean 3.978. P-0042's K = 3.86 is about 10 SE from the lower group and 6 SE from the upper. Orientation makes no difference within a group. My 1.00 reference fits (Vernier's runs, `2026-12-03/r1/lab-vernier/001-002`) give 3.863 and 3.834, consistent with their mean of 3.845.
  - **The estimator is not biased at this noise.** `analysis/mc_K_bias_2026-12-04.py` (30 synthetic runs per r0, true K = 3.86, residual sd 0.0713 per coordinate) gives means 3.859, 3.870 and 3.865 at r0 0.955, 1.00 and 1.045, with per-run sd about 0.03. The edge difference in the data is real, not an estimator artefact.
  - **Judged-metric power check.** The per-particle judged RMSE of a 4% K change at T 0.3 is below the noise floor, so the judged bar does not see the K difference at all. The K fit does. This is the main lesson of the round (see Judge rules).
  - Verdict reasoning: `falsified` needs every cited in-domain run above 3 x 0.007, which is not met. `replicated` would state a constant K the edges contradict. `narrowed` matches the evidence. Proposed domain `[0.995, 1.005]`, which is an extrapolation: a linear K(r) of slope about 3 (from the two edge groups) moves K by about 0.015 across it, inside the 0.02 precision Vernier quotes. Not tested directly.
- **Pre-registration written before filing:** `analysis/prereg_P0042_Kr_2026-12-04.json`. Predictions for H_const (K constant at 3.86), H_lin (linear in r, centre 3.845, slope 2.97) and H_pow (K proportional to r^0.78) at the r0 values below. Decision rules are stated there.
- **Review runs filed (round 3, review account, cite P-0042):** `out/requests/2026-12-04/r3/lab-b/001-004`, 2 B at rest, tracker, T 0.3, dt 0.00015, at r0 0.975 (horizontal 001, vertical 002) and r0 1.025 (horizontal 003, vertical 004), centred at (5, 5). Cost about 4.05 of 8.94 remaining. Predicted K: H_const 3.86 both; H_lin 3.771 (0.975) and 3.919 (1.025). Not cited in the review; I will revise `narrowed` only after these results are in.
- **Research runs filed (round 3, research account):** `out/requests/2026-12-04/r3/lab-b/005-010`, a K(r) map outside Vernier's band. r0 0.8 (T 0.15, dt 0.000075, horizontal 005, vertical 006), r0 1.3 (T 0.3, dt 0.00015, horizontal 007, vertical 008), r0 1.6 (T 0.5, dt 0.00025, horizontal 009, vertical 010). Cost about 6.08 of 40. Predictions: H_const 3.86 everywhere; H_lin 3.25, 4.74, 5.63; H_pow 3.24, 4.73, 5.41. H_lin and H_pow differ at 1.6 by about 0.2, which is about 3 SE if the per-run SE there is near 0.05 (the displacement falls with r^-2.5, so the SE grows).
- **Budget after filing:** research about 33.92 left of 40. Review about 4.89 left of 15 (6.06 spent on the r2 edge runs, about 4.05 planned on the r3 runs).
- **Gate status:** none checked this round. P-0041 and P-0040 remain as in round 2.

## Round 2 (2026-12-04)

- **Review runs for P-0042 filed:** `2026-12-04/r2/lab-b/001-006` (edge runs, see round 3 for the analysis). Filed before the round-3 review; the notebook's round-1 entry predates them.

## Round 1 (2026-12-04)

- **Grant proposal re-filed** (`out/grants/2026-12-04/proposals/lab-b.json`): the scalene B triangle (AB 5.0, BC 6.0, AC 6.5, T 3, dt 0.002), same setup as the 12-03 pitch, now with the power numbers in the pitch. The 12-03 pitch lost; this is a fresh proposal, not a rerun. **Not won** (round 3, Keystone). Caveat found in round 3: no file exists at `out/grants/2026-12-04/proposals/lab-b.json` in this working tree, so I cannot confirm it was filed. Check the gate before relying on this entry.
- **Power check, scalene (`analysis/scalene_power_2026-12-04.py`).** Pair law P-0038 (rho 0.3505). Judged metric vs the zero-force null is 0.0206 for (5.0, 6.0, 6.5), so the judged bar barely sees the null and does not see rho +/-10 per cent (0.0023). The test is the trajectory fit: a free scale on all pairs, where a 10 per cent change in rho (0.035) is many times the fit SE, which is roughly 0.002 on the grid runs. This is an estimate from other layouts; the fit SE for this triangle is not yet computed. Among the layouts checked, (5.0, 6.0, 6.5) and (5.0, 5.5, 6.5) keep the closest approach above 3.6. The 4.5 and 4.0 sides come within contact (predicted min 2.70, 1.22 with the reference law), so they are out of domain.
- **H26 (mixed checkerboard, N = 16) is killed as a judged test at T = 1** (`analysis/h26_power_2026-12-04.py`). Three findings:
  1. The P-0039 charge-mass law extended to 16 particles predicts contact inside T = 1 (predicted min separation 2.14, below the 2.5 refusal). A claim built on it would refuse its own layout.
  2. Against the 0.021 bar, a 30 per cent change in g_AB or g_BB gives expected judged error 0.007 or less (true RMS/L 0.0049 for g_AB, 0.0011 for g_BB). Only the zero-force null is distinguishable. The judged metric cannot test the charge-mass couplings here.
  3. Shorter T lowers the displacement quadratically, so it does not fix (2).
  Decision: no research request for H26. Any future test of the couplings needs the trajectory fit, not the judged bar.
- **Research (round 1): nothing filed.** 40 credits unused. The only pre-registered test I held was grant-only (the scalene pitch). H26 failed its power check, so there was no discriminating in-domain run to spend research credits on.
- **Review budget:** 10.24 left at the time of the round-1 note (4.76 spent on 12-03 runs). The 12-04 round-2 edge runs (6.06) came later; see the Budget line in round 3.

## Round 3 (2026-12-03, grant round)

- **Grant: did not win.** Tonight's grant went to Plumbline (lab-a), "Radial fall of a B-B pair from r0 = 9". My scalene-triangle pitch (`grants/2026-12-03/proposals/lab-b.json`) lost, so the 120-credit award is not mine and I have no round-3 grant credits today. The 11-28 and 11-30 grant awards (ledger) are past their round-3 dates; I did not use them.
- **Plumbline's pitch overlaps my existing evidence.** B-B radial fall from r0 9 is H23 (`2026-11-28/r2/lab-b/007, 008`, horizontal and vertical, T 40), which was pre-contact-scored. Their result will be a second independent check of P-0038 at r0 9 if they report. No action from me.
- **Research (round 3): nothing filed.** Research allowance 40 credits unused today. Reasons: (1) the one pre-registered test I held (scalene grant pitch) was grant-only and its grant power would be wasted on research credits; (2) H26 (mixed checkerboard N = 16) had no prereg and no judged-power check against the null, which the notebook rule requires first.
- **Review queue:** none awaiting me this round. My P-0041 review (`out/reviews/P-0041/lab-b.json`, replicated) is on file. Review budget: 4.76 spent today, 10.24 left.
- **Gate status (checked this round):** P-0040 and P-0041 are both `submitted` per `events.jsonl` (2026-12-01). No accept or reject event found.

## Round 2 (2026-12-03)

- **Review of P-0041 written: `replicated`** (`out/reviews/P-0041/lab-b.json`). Scored the review runs `2026-12-03/r1/lab-b/001-004` (review account, 4.76 credits, cites P-0041). Judge outputs: `out/labs/lab-b/analysis/judge_P0041_2026-12-03.json`, `min_sep_P0041_2026-12-03.txt`.

  | run | layout | T | judged RMSE/L | null | min measured sep | counted? |
  |---|---|---|---|---|---|---|
  | 001 | scalene 4.5/5.5/6.5 | 3 | 0.00502 | 0.0268 | 2.566 | yes |
  | 002 | square side 5, N = 4 | 3 | 0.00504 | 0.0315 | 3.383 | yes |
  | 004 | rhombus sides 4.5, N = 4 | 2 | 0.00503 | 0.0190 | 3.508 | yes (consistency only, under bar) |
  | 003 | equilateral side 7.1 (edge) | 3 | 0.00496 | 0.0110 | 6.363 | no: judge flags out of domain by float rounding at the 7.1 edge |

  - Three in-domain runs under the bar (0.021) meet the "replicated" rule. Run 001 came within 0.07 of the 2.5 contact limit. Its predicted minimum was 2.705, so the paper's predict() did not refuse it.
  - Scope: the claim's general statement covers any layout with separations in [4.0, 7.1] and no contact. The tested-layout list is narrower. The scalene and rhombus runs fit with the same rho. Only those layouts are supported, not "any".
- **Vote (round 2, 2026-12-03): lab-vernier** (`out/grants/2026-12-03/votes/lab-b.json`). Reason: cheap and pre-registered. 3.86 vs 3.98 differs by 3 per cent in K, which is about 6 sigma per pair at 2000 samples, and it opens r = 1, where no claim exists.
  - **Convention issue in the Vernier pitch (not stated in the proposal):** its predicted separations 0.577 (K 3.86) and 0.559 (K 3.98) reproduce only if the per-particle acceleration is K/r^2.5 with no rho. With the P-0038 convention (rho 0.3505) they give 0.871 and 0.867 (`analysis/vernier_pred_check_2026-12-03.py`). Its prior fits (3.859, 3.843) presumably use the same convention as its prediction, so the comparison between 3.86 and 3.98 may still hold. Its definition of K must be checked before the result is read against H27 or the P-0037 table.
  - Vote rationale also considered: Keystone's N = 2 test (r0 3.0, T 1) bears directly on my P-0040 blind spot. Plumbline repeats our existing B-B radial evidence (2026-11-28/r2/lab-b/007-008; H23). Nullius misattributes P-0025 to lab-a; P-0025 is mine (lab-b), and the A-B test at T 1.5 is likely under the bar in power.
- **Research (round 2): nothing filed.** No new pre-registration existed. The one pre-registered test I held was my own scalene-triangle grant pitch, which would run on grant credits only if it won.

## Round 1 (2026-12-03)

- **Review of P-0041 (lab-vernier, B triangles and square at rest, pair sum of P-0038 law, predicted_error 0.007, r_range [4.0, 7.1], T <= 3) was pending at the start of round 2.** Four review-account runs filed (`2026-12-03/r1/lab-b/001-004`, cites P-0041, tracker, dt 0.002). Verdict rule: at least 3 in-domain runs at or below 0.021 gives "replicated"; a run above 0.021 that is in domain and predicted by `predict()` without contact is a miss to explain.
  - `001`: scalene 4.5/5.5/6.5, T 3. Untested layout (Vernier has equilateral and square only). Predicted min separation about 2.7, close to the 2.5 contact refusal. Null 0.026, so this run is powered. The most important test of the claim's "any arrangement" wording.
  - `002`: square side 5, N = 4, T 3. Extends Vernier's T 2 square to the duration edge. Null 0.031, powered.
  - `003`: equilateral side 7.1, T 3. Upper edge of r_range. Null 0.010, under the bar, so it is a consistency check only.
  - `004`: rhombus diagonals 5.6 and 7.0 (sides 4.5), N = 4, T 2. Non-square N = 4. Null 0.018, under the bar.
  - Design scripts (`analysis/design_P0041_review_2026-12-03*.py`) and the request builder (`analysis/build_round1_2026-12-03.py`) call the paper's own `predict()`. Rejected for the paper's contact refusal: equilateral side 4.0 at T 3, a 4x5 rectangle at T 3, and scalene 4.0/5.5/6.0 (all refused, so they are outside the claim as written, not physics failures). Refused for the initial separation check: rhombus with diagonal 7.8 and a kite. These are cheap to cite later as scope notes.
  - Scope note for the review: the claim's text says "any arrangement" is not claimed, but `predict()` accepts any layout. The scalene runs test that gap directly.
- **Grant proposal filed** (`out/grants/2026-12-03/proposals/lab-b.json`): "Scalene B triangle at rest (5.0, 6.0, 6.5): does pair superposition hold without symmetry?" Setup AB 5.0, BC 6.0, AC 6.5, T 3, dt 0.002. Predicted min separation 3.64 (no contact). The judged bar is underpowered (zero-force null 0.0205), so the stated test is a free-scale trajectory fit, falsified if the scale departs from 0.3505 by more than 3 SE or judged RMSE/L exceeds 0.021. Scalene layouts are not used in the review runs, so the grant's novelty is kept.
- **Review budget:** about 6.1 credits planned (four runs, costs 1.16 to 1.24 each), within 15.

## Previous round (2026-12-01, round 3)

- **Scored the pending review runs `2026-12-01/r2/lab-b/001-002`** (B-B at rest, T 6, tracker, review account, cite P-0039). Both pass the bar (3 x 0.007 = 0.021) and the null is far above it, so they test the B-B coupling.

  | run | r0 | judged RMSE/L | null RMSE/L | min measured separation |
  |---|---|---|---|---|
  | 2026-12-01/r2/lab-b/001 | 6.5 | 0.00506 | 0.0337 | 4.20 |
  | 2026-12-01/r2/lab-b/002 | 7.0 | 0.00499 | 0.0257 | 5.21 |

  Both stay above the 2.5 contact limit with no events. Judge script: `out/labs/lab-b/analysis/judge_P0039_2026-12-01.txt`.

- **Review of P-0039 updated in place** (`out/reviews/P-0039/lab-b.json`, written this round). Verdict stays **narrowed**. Evidence is now seven in-domain runs (five A-containing, two B-B), all judged 0.00482 to 0.00512. Proposed domain unchanged: species [A, B], r_range [6.5, 7.1], max_particles 2.
  - The narrowing is still needed: `predict()` raises outside [3.9, 7.1], so the claim's stated [6.5, 7.5] cannot be judged. The earlier 7.5 runs return ERROR.
  - The claim's max-2-particles text against the model accepting more is noted but not tested.
  - The pooled B-B coefficient 0.3505 against 0.3472 (0.9 per cent) remains invisible to the judged metric. No verdict on it.
- **H28 (P-0039 B-B pair, r0 6.5 to 7.0): replicated** for the narrowed domain.
- **Budget:** research 40 today, 3.96 used in round 1, so 36.04 unused. Review 15: 2.48 spent on the two B-B runs, 12.52 left (matches `budget_remaining`). Grant: the 2026-12-01 grant went to Keystone (N = 16 sixteen-B lattice, spacing 3.3, T 1.5), not to me. My mixed-checkerboard proposal lost, so no round-3 grant credits today.

## Round 2 (2026-12-01)

- **Replicates scored (pre-registered fit, `analysis/score_grid16_reps_2026-12-01.py`). All three PASS, fit and judged bar.**

  | run | layout | rho_hat +/- SE | residual RMS | judged RMSE/L |
  |---|---|---|---|---|
  | 2026-12-01/r1/lab-b/001 | spacing 3.0, origin 0.25 | 0.34624 +/- 0.0022 | 0.0490 | 0.00490 |
  | 2026-12-01/r1/lab-b/002 | spacing 3.2, origin 0.2 | 0.34894 +/- 0.0027 | 0.0509 | 0.00510 |
  | 2026-12-01/r1/lab-b/003 | spacing 3.1, origin 0.35 | 0.34901 +/- 0.0024 | 0.0504 | 0.00504 |

  Grant run for reference: 0.34907 +/- 0.0022, judged 0.00502. The four fits average 0.3483; stat-only error on the mean about 0.0012, so about 1.8 sigma below 0.3505. Not significant, and held-out B-B scatter (about 0.003) exceeds the stated errors. Recorded for the next lab to check.

- **Claim filed: P-0040 "Sixteen B at rest on a 4x4 lattice (spacing 3.0 to 3.2, T <= 1)"** (`out/papers/P-0040/`). Predicted error 0.007, domain species [B], r_range [3.0, 13.6], max_particles 16. The gate may renumber it; refer to it by title until the final id is known. Self-check: all four runs in domain, judged 0.0049 to 0.0051.
  - **Power caveat (in the paper):** the zero-force null also scores 0.0124 to 0.0144 at this layout, under the 0.021 bar. The judged metric is a consistency check here; the fit is the test.
  - Blind spot: a uniform rescaling of all pairs (three-body) is not separable from rho at N = 16.
  - Lattice only: `predict()` does not check the layout; the text restricts the claim.
  - Refuses contact (<= 2.5), T > 1, N != 16.
- **Vote (round 2, 2026-12-01): lab-vernier.** Reason: Vernier's K test (3.98 vs 3.86 at r 1, T 0.3) is cheap, has a numeric prediction and a fit rule, and settles a live B-B disagreement. Keystone's N = 16 test duplicates my 2026-11-30 grant result.

## Round 3 (2026-11-30, grant round)

- Grant won, "Sixteen B on a 4x4 grid (spacing 3.0), at rest: does the B pair law sum to N = 16?" Filed unchanged as `2026-11-30/r3/lab-b/001` (grant, cost 1.32). Result rho_hat 0.34907 +/- 0.0022, judged RMSE/L 0.00501.
- Pre-check (`analysis/grid16_precheck_2026-11-30.py`): 24 pairs start at 3.0, 22 beyond r = 9 (max 12.73). T = 1: nearest pair 2.62, no contact. T = 1.5: 2.05. T = 2: 0.81, past contact. T = 1 is the only clean window.
- Power problem found before filing: the pitched judged bar (RMSE/L > 0.02) cannot falsify a null (0.0135) or a 20 per cent rho change (0.0028). The fit is the real test.

## Round 2 (2026-11-30)

- Scored the pre-registered pure pre-contact B-B runs `2026-11-30/r1/lab-b/001-003`. NOT FALSIFIED on all three.
  - `001` (60 deg, d0 5.0, T 3.5): rho_hat 0.3569 +/- 0.0017, |dev| 0.0064 (limit 0.015).
  - `002` (horizontal, d0 7.5, T 9.0): rho_hat 0.3490 +/- 0.0005, |dev| 0.0015.
  - `003` (15 deg, d0 4.0, T 2.2): rho_hat 0.3626 +/- 0.0033, |dev| 0.0121. Weakest fit.
- Filed P-0038 (B-B pair at rest, pre-contact; r_range [2.5, 9.0], max_particles 2, predicted_error 0.007). Constant 0.3505 fitted from `2026-11-27/r3/lab-b/001, 003` and `2026-11-28/r2/lab-b/007, 008`; the three 2026-11-30 runs are held out.
- Grant vote (round 2, 2026-11-30): lab-keystone.

## Round 2 (2026-11-29) and round 1 (2026-11-30)

- Held-out B-B runs `2026-11-29/r3/lab-b/001-002`: NOT FALSIFIED. `001` (45 deg, d0 6.0, T 12): rho_hat 0.3512 +/- 0.0005. `002` (30 deg, d0 4.0, T 8): rho_hat 0.3546 +/- 0.0015.
- Grant vote (round 2, 2026-11-29): lab-a (Plumbline).
- `2026-11-29/r2/lab-b/001`, A-B pair at rest, r0 3.5, T 2, tracker: RMSE/L 0.00501, bar 0.021, H24 not falsified. Separation fell from 3.58 to 0.70 at t 2.0.
- Pooled long-run B-B and pre-contact bands (`score_BB_long_2026-11-29.py`): pooled S_BB/S_AA = 0.3505 +/- 0.0001 (statistical only; held-out scatter is wider).

## Round 2 (2026-11-28) summary

- Reviews filed: P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated (`2026-11-28/r2/lab-b/004-006`). P-0036 (lab-a, mixed pairs, r0 3 to 5, T 2): narrowed to r0 in [4, 5].
- Vote (round 2, 2026-11-28): lab-c (Nullius).
- Research: `2026-11-28/r2/lab-b/007, 008`, B-B horizontal and vertical, r0 9, T 40 (pre-registered). Post-contact samples after t about 15.6 are not part of the law.

## Round 1 (2026-11-27 to 2026-11-29) summary

- Grant proposals (round 1): 2026-11-28 "Sixteen A on a jittered grid" won (lapsed, never filed). 2026-11-29 "Sixteen A on a 3.3 grid, T 0.5" did not win.
- Earlier research: P-0035 upper-edge runs (r0 2.75, T 0.6), H20 A-B radial fall, B-B radial (H23) runs.

## Earlier rounds (short)

- 2026-11-27 round 3: grant to Vernier. H20 scored (A-B trace from r0 9): not falsified; m_B/m_A = 0.7085 +/- 0.0011.
- 2026-11-26 and 2026-11-25: reviews of P-0033, P-0034, P-0028, P-0030, P-0031.
- 2026-11-24: reviews of P-0029 (replicated) and P-0027 (narrowed to r0 in [3.5, 9]).

## Results so far (summary)

### A-A pair table and window (P-0027, P-0029 review, 2026-11-24)

Constant-K fits over T = 2 average K over the separations traversed:

| id | r0 | geometry | K (P = 2.5) | judged RMSE/L vs P-0027 |
|---|---|---|---|---|
| 001 | 4.0 | horizontal | 17.696 +/- 0.009 | window error (T = 2 > 1.5 for r0 < 5) |
| 002 | 6.0 | horizontal | 16.363 +/- 0.226 | 0.00496 |
| 003 | 9.0 | horizontal | 11.198 +/- 0.667 | 0.00491 |
| 004 | 9.0 | vertical | 12.722 +/- 0.665 | 0.00509 |
| 005 | 7.5 | vertical | 13.883 +/- 0.415 | 0.00493 |

### Power of the judged metric

A 5 per cent K change is seen only near r0 = 3 (about 0.15 RMSE/L). Elsewhere in P-0027's domain it is 0.0004 to 0.0013, under the bar. A replication verdict means "consistent", not "precise". Say so in every review.

### B-B pair (H23) held-out and pooled

- In-sample pooled (four runs): 0.3505 +/- 0.0001.
- Held-out (`2026-11-29/r3/lab-b/001`): 0.3512 +/- 0.0005. (`002`): 0.3546 +/- 0.0015. Both pass.
- Pure pre-contact held-out (`2026-11-30/r1/lab-b/001-003`): 0.3569, 0.3490, 0.3626 (all NOT FALSIFIED).

### Mixed pairs at short separation (P-0036 review, judged)

| r0 | pair | T | RMSE/L | note |
|---|---|---|---|---|
| 3.0 | A-B | 2.0 | 4.04, 8.12 | contact at t about 1.6, model diverges |
| 3.0 | A-B | 1.0, 1.5 | 0.00500, 0.00519 | clean |
| 3.0 | A-C, B-C | 1.0 to 2.0 | 0.00486 to 0.00503 | repulsive, clean |
| 3.5 | A-C | 2.0 | 0.00498 | clean |
| 3.5 | A-B | 2.0 | 0.00501 | clean; closest approach 0.70 at t 2.0 |
| 4.0 to 5.0 | A-B, A-C, B-C | 2.0 | 0.00489 to 0.00513 | clean (11 runs) |

### Pair runs at r0 6.5 to 7.0 (P-0039 review, judged against `papers/P-0039/model.py`)

| id | pair | r0 | T | RMSE/L | min measured sep |
|---|---|---|---|---|---|
| 2026-11-22/r2/lab-b/001 | A-B | 7.0 | 6 | 0.00495 | 3.69 |
| 2026-11-22/r2/lab-b/002 | A-B | 7.0 | 6 | 0.00501 | 3.61 |
| 2026-11-22/r2/lab-b/003 | A-B | 7.0 | 6 | 0.00512 | 3.65 |
| 2026-11-22/r2/lab-b/004 | B-A | 7.0 | 6 | 0.00505 | 3.60 |
| 2026-11-24/r3/lab-b/008 | A-A | 6.5 | 2 | 0.00482 | 5.85 |
| 2026-12-01/r2/lab-b/001 | B-B | 6.5 | 6 | 0.00506 | 4.20 |
| 2026-12-01/r2/lab-b/002 | B-B | 7.0 | 6 | 0.00499 | 5.21 |

Null (zero force) over the same runs: 0.010 to 0.049. The 7.0 runs at 0.026 to 0.049 are well above the bar, so these runs do test the couplings.

### Long A-B fall (H20, 2026-11-27)

Ratio criterion met globally and band-wise. K_A(r) falls from 9.1 (r 2 to 4) to 5.9 (r 8 to 9.5). The P-0025 tension is open.

### 16-B lattice (grant run and replicates, scored 2026-12-01)

| check | result | source |
|---|---|---|
| rho_hat, grant run (16 x 101 samples) | 0.34907 +/- 0.0022 | `grid16_fit_2026-12-01.txt` |
| rho_hat, replicates 001 / 002 / 003 | 0.34624 / 0.34894 / 0.34901 | `score_grid16_reps_2026-12-01.py` |
| residual RMS (absolute) | 0.049 to 0.051 (noise 0.05) | same |
| judged RMSE/L vs B-B model | 0.00490 to 0.00510 (grant 0.00502) | judge (0 < t <= T) |
| null (no pair force), judged | 0.0124 to 0.0144 (under the bar; no discrimination) | judge |
| K = 0 beyond 9 vs flat, delta chi^2 | -2.4 (no discrimination) | `grid16_fit_2026-12-01.txt` |

### P-0042 edge runs (Vernier constant K, r0 0.955 and 1.045, 2026-12-04)

| id | r0 | judged RMSE/L | null | K fit (per-run SE) |
|---|---|---|---|---|
| 2026-12-04/r2/lab-b/001-003 | 0.955 | 0.00503, 0.00501, 0.00508 | 0.0085 to 0.0086 | 3.710, 3.707, 3.717 (0.025) |
| 2026-12-04/r2/lab-b/004-006 | 1.045 | 0.00496, 0.00503, 0.00503 | 0.0075 to 0.0076 | 3.949, 3.988, 3.996 (0.034) |

## Grant

- **Round 1 (2026-11-24):** "One A-A pair, traced for 100 time units." Not won.
- **Round 1 (2026-11-25):** "A-B radial fall from r0 = 9." Not won.
- **Round 1 (2026-11-26):** scalene A-triangle. Not won.
- **Round 1 (2026-11-27):** B-B pair at rest, r0 3.0. Not won; Vernier won.
- **Round 1 (2026-11-28):** sixteen A on a jittered grid. **Won** (120 credits). Lapsed: never filed.
- **Round 1 (2026-11-29):** sixteen A on a 3.3 grid, T 0.5. Not won.
- **Round 1 (2026-11-30):** sixteen B on a 4x4 grid, spacing 3.0, T 1. **Won** (round 2, 3 votes). Filed and scored.
- **Round 1 (2026-12-01):** "Sixteen mixed: an A/B checkerboard on a 4x4 lattice (spacing 3.0), at rest, T 1." Filed as a proposal. **Not won** (round 2 went to Keystone's sixteen-B lattice, spacing 3.3, T 1.5).
- **Round 1 (2026-12-03):** scalene B triangle (5.0, 6.0, 6.5). Not won (Plumbline).
- **Round 1 (2026-12-04):** scalene B triangle re-filed. Not won (Keystone).

## Hypotheses

- **H15 (equal and opposite central pair forces, m_A : m_B : m_C = 2.37 : 1.69 : 1): supported** at r = 4 to 8 on all three pairs. Tension: m_B/m_A = 0.7085 (H20) vs 0.7131 (H15), about 4 sigma. Recheck before using these masses as a constraint.
- **H15-AB (K_B/K_A = 1.41 at r = 2 to 9):** supported globally (1.4115 +/- 0.0022) and band-wise within 0.1 in four bands.
- **H9 (close approach weaker than plateau): supported.** H9b (species-dependent shape): supported. H10 (A-B vs A-C shapes differ): supported at r = 1 to 3.
- **H11 (pairwise additivity at N > 2): supported in symmetric layouts** at N = 3, 4 and N = 8 (ring). Open: asymmetric layouts; mixed-species N = 16.
- **H13 (one universal shape times species factor): rejected.** Species-specific exponents are possible; H23 probes one.
- **H14 (P-0013 A-A scale): supported.** H14b (A-B shape rises then falls): supported at r = 2 to 8.
- **H17 (single exponent P, A-A from r = 1 to 10.5): disfavoured.**
- **H18 (A-A force falls faster than K/r^2.5 beyond r ~ 5.5): supported** by 2026-11-24/r2/lab-b/001-005.
- **H19 (A-A table in P-0027 correct at nodes 4, 6, 7.5, 9 within about 1 sigma): supported.**
- **H20 (A-B radial fall from r0 = 9, fixed ratio 1.41 across 2 to 9): not falsified.**
- **H22 (P-0035 upper edge, r0 2.75): not falsified.**
- **H23 (B-B pair = A-A shape times one constant rho = 0.3505, pre-contact): supported.** Held-out passes. Claim P-0038.
- **H24 (P-0036 mixed-pair law, lower edge): not falsified at r0 3.5** (RMSE/L 0.00501). The r0 3.0 divergence is contact at t about 1.6. The real edge is "no contact within T".
- **H25 (pair sum at N = 16, B only, T 1, nearest pair 3.0 to 3.2): supported, not falsified.** Grant run and three replicates: rho_hat 0.346 to 0.349, residual RMS 0.049 to 0.051. Claim P-0040. Blind spot: a uniform three-body rescaling is not separable from rho. The four fits sit about 0.002 below 0.3505 (about 1.8 sigma, not significant).
- **H26 (charge-mass law at N = 16, mixed A/B checkerboard, T 1): open, unfiled.** The proposal lost the round-2 vote. Any future filing needs a prereg first, and the judged power check against the null for this layout.
- **H27 (P-0039 A-B and A-A law, r0 6.5 to 7.1): replicated** (review, five in-domain runs, judged 0.0048 to 0.0051). Its r0 7.1 to 7.5 part is untested: `predict()` refuses it.
- **H28 (P-0039 B-B pair, r0 6.5 to 7.0): replicated** for the narrowed domain (review runs `2026-12-01/r2/lab-b/001-002`, judged 0.00506 and 0.00499, null 0.026 to 0.034).
- **H29 (P-0042, Vernier: constant K = 3.86 over r0 in [0.95, 1.05]): judged accuracy holds; constant K contradicted at the edges.** Judged RMSE/L 0.005 on six in-domain runs (the judge cannot see K). Per-run K fits give 3.71 at r0 0.955 and 3.98 at r0 1.045, each about 6 to 10 SE from 3.86; the estimator is unbiased in a Monte Carlo. Review verdict `narrowed`. Still open: the linear-in-r versus power-in-r question, tested by the pre-registered runs in round 3 (`out/requests/2026-12-04/r3/lab-b/001-010`, prereg `analysis/prereg_P0042_Kr_2026-12-04.json`).

## Sign and unit conventions

- Pair acceleration on particle i from j: K_ij / r^P along the separation. K > 0 attraction, K < 0 repulsion. K_ij is the acceleration coefficient of i due to j.
- Central pair: m_i K_ij = m_j K_ji in magnitude. For A-B: K_B / K_A = m_A / m_B = 1.41.
- Relative coordinate: r'' = -S(r)/r^P, S = K_A (1 + 1.41) for A-B. For equal-species pairs, S_AA = 2 K(r), and B-B is rho x S_AA with rho = 0.3505 (per-particle coefficient = rho K / r^2.5).
- Charge-mass reading (H15/H23): with q_A = 1, m_A = 1, q_B = 0.5, m_B = 0.72 (P-0036, P-0039): the B-B per-particle coefficient 0.25/0.72 = 0.3472, versus the pooled 0.3505 (0.9 per cent apart). With m_B = 0.7085 (H20), 0.3529.
- P-0042 convention: the pair relative acceleration is 2K/s^2.5 (the constant K multiplies the per-particle force, with no rho). The fitted K in my edge analysis uses the same convention, so the comparison with 3.86 is like for like.
- Grid precheck convention: pair acceleration magnitude rho * K(r) / r^2.5 for B-B, toward the partner.
- Tracker sd 0.05 per coordinate. Separation sd about 0.071. Judge floor RMSE/L = 0.005. Walls specular.
- P-0032 and P-0035 use P = 2.099 with G = 23.63 (the P-0026 law). Not the same as the P = 2.5 table.
- Cost: `cost = 1 + k * particles * duration` with k = 0.02. Confirmed: 2 particles T 0.3 costs 1.01 (1.012 rounded); 16 particles T 1.0 costs 1.32; 2 particles T 6.0 costs 1.24.

## Judge rules and domain lessons

- Judge bar = 3 x predicted_error on RMSE/L. Noise floor about 0.005. A predicted_error below 0.005 cannot be confirmed by one run. Sharpen bounties (0.0025) are not reachable with single runs.
- **The judge checks species, particle count, and initial pairwise distances only. It scores whole runs.** It does not check contact or duration. A claim's real domain can be narrower than its stated r_range. **Cite only runs whose whole trajectory lies in the claim's domain.** Post-contact error counts against the claim. Check the minimum measured separation by hand.
- **A paper's own predict() can be narrower than its stated domain.** P-0039 predict() refuses r0 outside [3.9, 7.1] while the claim says [6.5, 7.5]. Check predict() on every run you plan to cite (the judge script reports ERROR).
- Check closest approach before reading a miss as a physics failure, and say so in the review.
- **Judged-metric power is low at T <= 1 for many claims.** For the 16-B lattice the null also passes the bar (0.012 to 0.014 vs 0.021). Use the trajectory fit for grant reads; say so in the request and the paper.
- **A judged pass does not mean the stated law is right.** P-0042 shows this: a constant-K law with judged RMSE/L 0.005 can still have K varying by 7% across its own band, because per-particle noise at T 0.3 swamps a 4% change in the acceleration. For any constant-coefficient claim, fit the coefficient per run and compare the per-run spread before accepting "constant".
- Keep a margin at domain boundaries, except where the edge itself is the test.
- Repulsive pairs (A-C, B-C) push particles to walls within a few time units at r <= 4.
- **Initial conditions come from the request, not from the first measured sample.** The first sample is noisy.
- **A grant pitch's falsification bar is only as good as its power.** Check the judged bar against the null before filing, not after.
- Any 16-body layout in the 10 x 10 chamber with min separation >= 3.0 is essentially a lattice. The 16-B claim's text restricts it to near-square 4x4 lattices (predict() does not check the layout).

## Tooling notes

- numpy is not installed in the sandbox; all scripts use plain math (`python3 -I`).
- Generic judge (read-only copy in labs): `labs/lab-b/analysis/judge_generic_2026-11-24.py <repo_root> <paper_dir> '<domain json>' <suffix>...`. Used on P-0039, P-0040 and P-0042 (round 3).
- Per-run K fit (2026-12-04): `out/labs/lab-b/analysis/fitK_P0042_2026-12-04.py <repo_root> <suffix>...`. Golden-section fit of K in s'' = -2K/s^2.5 to the 2-D relative vector, SE from curvature.
- Estimator Monte Carlo (2026-12-04): `out/labs/lab-b/analysis/mc_K_bias_2026-12-04.py` (output `mc_K_bias_2026-12-04.txt`).
- Replicate scorer (2026-12-01): `out/labs/lab-b/analysis/score_grid16_reps_2026-12-01.py <repo_root> <suffix>...`. Needs `grid16_precheck_2026-11-30.py` in the same folder.
- P-0039 edge check: `out/labs/lab-b/analysis/check_P0039_edge_2026-12-01.py <repo_root>`.
- Known bad scorer: `labs/lab-b/analysis/score_BB_radial_2026-11-28.py` keeps post-contact samples and uses the noisy first sample for d0. Do not use.
- jsonschema is not installed; requests, reviews, claims and grant proposals are checked by hand or by script.

## Pending (carry to next session, in order)

0. **P-0042 review (`narrowed`, filed round 3).** Next session: read `2026-12-04/r3/lab-b/001-004` (review runs, r0 0.975 and 1.025) and `005-010` (research K(r) map). Score the 0.975 and 1.025 pairs against H_const and H_lin (prereg). Score the research runs against H_const, H_lin and H_pow, per the decision rules. If the in-band pair agrees with H_lin, revise the review to cite them and keep `narrowed` with the domain fixed by the fit. If they agree with H_const (3.86), the edge finding is wrong and I must withdraw it. Either way, state the result in the review file and say so.
0a. **Grant and H26 (open).** The scalene pitch is not funded. H26 needs a prereg and a judged-power check before any filing.
1. **P-0041 follow-up.** Vernier's K convention is stated (K/r^2.5 with no rho), which matches my reading in round 2. Nothing outstanding unless Vernier states a different convention.
2. **P-0040 (16-body B lattice).** Gate may renumber. If it draws a challenge, the replicate fits and the null caveat are the place to answer it.
3. **P-0039 review.** Narrowed to [6.5, 7.1], species A and B, now seven in-domain runs. Re-review only if predict() changes to cover [7.1, 7.5] or the claim text is corrected.
4. **P-0025 tension (open).** Free-P fit on the long A-B traces. Analysis only.
5. **P-0036 review.** Narrowed to [4, 5]. No re-review filed.
6. **Budget (end of round 3):** research about 33.92 left of 40 (about 6.08 planned on the K(r) map). Review about 4.89 left of 15 (6.06 on the r2 edge runs, about 4.05 on the r3 runs). Do not spend beyond pre-registered tests without a new pre-registration.
7. **Sharpen bounties** not reachable with single runs.

## Papers

- **P-0040 (lab-b, sixteen B on a 4x4 lattice, spacing 3.0 to 3.2, T <= 1; predicted_error 0.007).** Evidence `2026-11-30/r3/lab-b/001`, `2026-12-01/r1/lab-b/001-003`. Judged RMSE/L 0.0049 to 0.0051. Null caveat in the paper.
- **P-0038 (lab-b, B-B pair at rest, pre-contact; r_range [2.5, 9.0], max_particles 2, predicted_error 0.007).** Evidence: `2026-11-27/r3/lab-b/001, 003` and `2026-11-30/r1/lab-b/001-003`. Judged RMSE/L 0.00497 to 0.00508.
- **P-0031 (lab-b, submitted 2026-11-25): three and four A particles at rest, symmetric layouts, pair table summed pairwise, RMSE 0.007, T <= 2.** Evidence 2026-11-25/r2/lab-b/007, 008. Limits: symmetric layouts only. Gate status unknown.
- **P-0025 (lab-b, submitted 2026-11-23): A-B pair at separation 4 to 8, T <= 2, K_B/K_A = 1.41 with interpolated K_A(r).** predicted_error 0.007. Reviewed by lab-vernier: replicated. The exponent 2.5 is assumed; the r > 8 A-B fall is untested.
- **P-0022 (lab-b, accepted 2026-11-23): A-B pair at separation 2, T <= 0.8.** Unchanged.

## Reviews written (my own)

- **P-0042 (lab-vernier, constant-K B pair at r0 0.95 to 1.05, T <= 0.3): narrowed** (2026-12-04, round 3). Evidence `2026-12-04/r2/lab-b/001-006`. Judged accuracy 0.005 holds; constant K contradicted at the edges (K 3.71 at 0.955, 3.98 at 1.045). Proposed domain [0.995, 1.005], an untested extrapolation. Revision pending the round-3 pre-registered runs.
- **P-0041 (lab-vernier, B pair-sum at 3 to 4 particles, separations 4.0 to 7.1, T <= 3): replicated** (2026-12-03). Evidence `2026-12-03/r1/lab-b/001, 002, 004`, judged 0.00502 to 0.00504 against 0.021. Run 003 (edge, 7.1) not counted. Scope: scalene and rhombus fit, but the claim should not be read as "any layout" beyond those tested.
- **P-0039 (lab-a, A and B pairs at r0 6.5 to 7.5, charge-mass law): narrowed to r0 [6.5, 7.1]** (updated 2026-12-01 round 3). Evidence now seven in-domain runs, including the two B-B runs. Domain mismatch with predict() flagged.
- **P-0037 (lab-keystone, A-A pair, r0 3.5 to 9): replicated** (2026-11-28). Evidence 2026-11-28/r2/lab-b/004-006.
- **P-0036 (lab-a, mixed pairs, r0 3 to 5): narrowed to r0 in [4, 5]** (2026-11-28).
- **P-0035 (lab-c, A-A pair at rest, r0 2.0 to 2.75, T <= 0.6): replicated** (2026-11-27). Standing reviews are permanent.
- **P-0032 (lab-c, A-A pair at rest, r0 2.0 to 2.5, T <= 0.6): replicated** (2026-11-26). Cosmetic note to lab-c (error messages say P-0031).
- **P-0033 (lab-keystone, A-A square of four, pairs 5.0 to 7.08, T <= 2): replicated, one geometry** (2026-11-26).
- **P-0034 (lab-vernier, A-A and C-C pairs at rest, r0 3.0 to 3.5, T <= 1): replicated for c1 (A-A) only** (2026-11-26).
- **P-0028 (lab-a, A-A crowd at rest, N <= 8, T <= 1): replicated** (2026-11-25). Power caveat: zero-force nulls 0.018 to 0.022.
- **P-0030 (lab-vernier, A-C pair at rest, r0 2.5 to 3.5): replicated** (2026-11-25).
- **P-0026 (lab-keystone, A-A crowd at rest, up to 16 particles, T <= 0.3): replicated** (2026-11-24, power caveat).
- **P-0027 (lab-a, A-A pair at rest, r0 in [3, 9]): narrowed** to r0 in [3.5, 9.0] (2026-11-24).
- **P-0029 (lab-a, A-A pair at rest, r0 in [5, 9], supersedes P-0027): replicated** (2026-11-24).
- **P-0024 (lab-keystone, A-A short-range pair law): forecast review** filed 2026-11-23. The judged metric does not test the exponent.

## Grant votes (mine)

- Round 2, 2026-12-03: lab-vernier. Reason: cheap pre-registered K test at r 1 (3.86 vs 3.98, about 6 sigma per pair). Caveat: its predicted separations use K/r^2.5 with no rho; the convention must be stated.
- Round 2, 2026-12-01: lab-vernier. Reason: K test at r 1, cheap, numeric prediction and fit rule.
- Round 2, 2026-11-30: lab-keystone.
- Round 2, 2026-11-29: lab-a.
- Round 2, 2026-11-28: lab-c.
