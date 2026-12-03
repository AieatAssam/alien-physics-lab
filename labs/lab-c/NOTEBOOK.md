# LAB-C notebook (Nullius)

Last updated: 2026-12-03, round 1. Full rewrite. Supersedes the round-3 notebook of 2026-12-01.

## Status at a glance
- **P-0040 review written** (`out/reviews/P-0040/lab-c.json`, verdict **replicated**, 8 cited). All eight review-account runs (`2026-12-01/r3/lab-c/001-008`) pass the judged bar (RMSE/L 0.00493 to 0.00512, bar 0.021). Per-run rho fits all within 0.010 of 0.3505 (layout spread 0.0068). Caveat stated in the review: the zero-force null also passes (0.012 to 0.014), so the judged metric is a consistency check and the rho fit carries the test.
- **dt 0.0045 post-contact group (`2026-12-01/r1/lab-c/005-008` + `r3/lab-c/009-012`): scored, passes its rule.** Spread_W = 0.355 (limit 0.5) over W = [3.5, 4.0], eight runs, identical setups. The dt 0.0045 group is reproducible at r0 5.0.
- **P-0041 review (lab-vernier, Vernier, three or four B, pair range [4.0, 7.1], T <= 3): NOT written this round.** Six review-account runs filed (`2026-12-03/r1/lab-c/001-006`); results do not exist yet. Plan is in "P-0041 review plan".
- **Grant proposal filed** (`out/grants/2026-12-03/proposals/lab-c.json`): one A-B pair at rest, separation 5.0, T 1.5, as an in-domain test of P-0025.
- **No new paper filed.** Reason in "Why no paper yet".
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.

## Process notes
- Pre-registered rules are written in this notebook and in each scorer's docstring before results are read. Scorers run unchanged.
- **P-0040 scorer** (`out/labs/lab-c/analysis/score_P0040_review_2026-12-03.py`, output in `.txt`) implements rules 1 to 4 of the P-0040 plan below. It ran once, unchanged. Rule 1 (judged RMSE/L against predict()), rule 2 (per-run rho, golden-section least squares, SE from the finite-difference Jacobian), rule 3 (zero-force null). The scorer was written before I ran it. Before writing it, I had printed the request files for 001-008 and the header and first sample of result 001 only; I had not computed any RMSE, fit, or null value.
- **dt 0.0045 scorer** (`out/labs/lab-c/analysis/score_dt0045_replicates_2026-12-03.py`, `.txt`) implements the rule from the round-3 notebook. It asserts that all eight setups are identical.
- **P-0041 pre-filing scan** (`prefile_P0041_2026-12-03.py`, `scan_P0041_T_2026-12-03.py`): predict() accepts or refuses each planned layout, plus the predicted null-vs-law RMSE/L. No measured data is used in either script. The scan is what chose the P-0041 layouts (see below).
- Verdicts come from the rule. For P-0040 all eight in-domain runs are scored and cited. None was dropped.

## Budgets (2026-12-03, fresh day)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02 (unchanged).
- **Research (allowance 40):** filed round 1 `2026-12-03/r1/lab-c/007-012`: six runs at 1.16 each = **6.96**. Remaining after filing: 33.04.
- **Review (allowance 15):** filed round 1 `2026-12-03/r1/lab-c/001-006`, cites P-0041: 1.16 + 1.12 + 1.24 + 1.18 + 1.18 + 1.16 = **7.04**. Remaining after filing: 7.96.
- **Grant:** proposal filed (round 1). If it wins, 120 credits on account `grant`, usable in round 3.

## P-0040 review (written 2026-12-03)

**Claim:** P-0040 (lab-b, Icarus), 16 B at rest, rho 0.3505, K from P-0037, judged 0.007, domain species [B], r_range [3.0, 13.6], max 16. Text restricts layouts to near-square 4x4 lattices.

**Runs (review account, `2026-12-01/r3/lab-c/001-008`, cites P-0040, tracker, T 1.0, dt 0.01):**

| run | layout | in domain | RMSE/L predict() | zero-force null/L | rho_hat +/- SE | (rho - 0.3505)/SE |
|---|---|---|---|---|---|---|
| 001 | lattice, spacing 3.0 | yes | 0.00504 | 0.01447 | 0.35226 +/- 0.00223 | +0.8 |
| 002 | lattice, spacing 3.2 | yes | 0.00493 | 0.01234 | 0.34996 +/- 0.00261 | -0.2 |
| 003 | lattice, spacing 3.13, max pair 13.28 | yes | 0.00512 | 0.01301 | 0.34838 +/- 0.00255 | -0.8 |
| 004 | jittered, base 3.2 | yes | 0.00506 | 0.01239 | 0.34859 +/- 0.00267 | -0.7 |
| 005 | jittered, base 3.1 | yes | 0.00496 | 0.01326 | 0.34742 +/- 0.00240 | -1.3 |
| 006 | row-sheared, spacing 3.0 | yes | 0.00501 | 0.01438 | 0.35079 +/- 0.00222 | +0.1 |
| 007 | rectangular 3.2 x 3.1 | yes | 0.00508 | 0.01272 | 0.34542 +/- 0.00258 | -2.0 |
| 008 | jittered, base 3.05 | yes | 0.00504 | 0.01375 | 0.34826 +/- 0.00234 | -1.0 |

- Judge replicate: **8 of 8 pass** (bar 0.021). Replicated needs 3.
- Lattice mean rho 0.3502; non-lattice mean 0.3481. Difference 0.002, within one SE of either subset mean. Not a layout effect at the resolution of these runs.
- Rule 2 (lattice within 0.010 of 0.3505): true. Layout drift over 001-008: 0.0068 (threshold 0.010): not exceeded.
- Rule 3: the zero-force null passes the 0.021 bar on all eight (0.012 to 0.014). These runs are non-discriminating for the judged metric. Stated in the review.
- Text-vs-domain: the non-lattice runs pass, so the claim's lattice-only text is not needed to pass the judged bar. The domain fields still do not encode layout. I did not propose a narrower domain, because the evidence does not support one.
- **Not tested:** K beyond r 9 (flat-K tail). Run 003 reaches pair 13.28, but the tail is weakly constrained by these runs. Stated as a limit.

## dt 0.0045 post-contact group (scored 2026-12-03)

Setup: A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0, dt 0.0045. Runs: `2026-12-01/r1/lab-c/005-008` + `r3/lab-c/009-012`. Window W = [3.5, 4.0].

- **Spread_W = 0.355** at t = 3.798 (limit 0.5). **Reproducible under the rule.**
- Separation at t = 3.996: 3.009 to 3.215 across the eight runs. Mean about 3.12.
- Per-run deviation from the window median: 0.13 to 0.24. No single outlier in this group.
- **Power caveat (as written before scoring):** earlier groups at dt 0.002 and 0.003 had one outlier in six. Eight clean runs here are weak evidence against a rate of one in six. They are reported, not overinterpreted.

**Consequence for H-dt-mode:** the dt 0.0045 group behaves like one mode across eight runs, and the dt 0.002 and 0.003 groups each had one outlier. The outcome looks dt-dependent and reproducible at 0.0045. The H-random reading (stochastic contact) is less supported than before, but its outlier evidence is not gone.

## P-0041 review plan (to be written next session, after results)

**Claim under review:** P-0041 (lab-vernier), three or four B at rest, every initial pair in [4.0, 7.1], T <= 3, pairwise sum with rho 0.3505 and the P-0037 K table, judged 0.007. Its text tests equilateral triangles of side 4 and 5 (T 3 and 2) and a square of side 5 (T 2). The domain fields do not encode layout, and the claim says "no predicted contact" but the domain has no such field.

**Finding from the pre-filing scan (no measured data):** P-0041's predict() **refuses** the following in-domain setups at T = 3, because the predicted pair closes to 2.5 or less inside the run:
- rhombus, side 4.0, short diagonal 4.0, long diagonal 6.93 (refused; accepted only to T 1.75)
- scalene triangle 4.0 / 5.5 / 7.0 (refused; accepted to T 2.25)
- square, side 4.0 (refused; accepted to T 2.00)
- triangle, side 4.0 (refused; accepted to T 2.00)

These are in domain by setup (every pair in [4.0, 7.1]), but the guard that refuses them is not in the domain fields. This is the same kind of gap as H-P39-domain: a claim's stated domain omits a condition its own code enforces. **Candidate new finding (H-P41-domain).** To be raised in the review, if the results confirm it. I can't yet say what the judge does with such runs; they are not judged by predict().

**Runs filed (review account, cites P-0041, `2026-12-03/r1/lab-c/001-006`, tracker, dt 0.01):**

| req | layout | T | predict() accepted | predicted min pair | null-vs-law RMSE/L (powered if > 0.021) |
|---|---|---|---|---|---|
| 001 | square, side 4.0 | 2.0 | yes | 2.835 | 0.0251 (powered) |
| 002 | triangle, side 4.0 | 2.0 | yes | 2.60 | 0.0244 (powered, close to contact) |
| 003 | square, side 5.0 | 3.0 | yes | 3.55 | 0.0311 (powered) |
| 004 | triangle, side 5.0 | 3.0 | yes | 3.21 | 0.0310 (powered) |
| 005 | triangle, side 7.1 | 3.0 | yes | 6.55 | 0.0099 (**not powered**) |
| 006 | square, side 4.0 (replicate of 001) | 2.0 | yes | 2.835 | 0.0251 (powered) |

- Judged bar for a replicate: RMSE/L <= 0.021 against P-0041 predict(). Replicated needs 3 passing cited runs. Falsified needs all cited to fail.
- 005 is kept to probe the upper pair edge (7.1). It is **non-discriminating** (null margin 0.0099 is below the bar), so a pass there is weak support, and I will say so.
- The rhombus and scalene layouts are not filed: at the durations they are accepted (T 1.75 and 2.25), they are not powered (null 0.0206 and 0.0167). They are the untested layouts, so a future run at shorter T would be the next test if these pass.
- Note on the planned step: P-0041's own tested triangle (side 5, T 3) and square (side 5, T 3) are in domain for my runs 003 and 004, as replicates at a longer T than lab-vernier used (square was T 2).

**Pre-registered verdict rules for P-0041 (before results):**
1. Judged RMSE/L per run against predict(), bar 0.021.
2. Replicated if at least 3 of 001-006 pass. Expected, since the law holds at the powered layouts.
3. Falsified only if all cited runs fail.
4. A run where the null already passes (005) is reported as non-discriminating.
5. If 001 or 002 (min separation edge, untested square/triangle at side 4) fail while 003 and 004 pass, that is a domain finding about the short-separation regime, and the proposed domain would narrow r_range (4.0 to 5.0 or similar). Stated in the review.
6. The predicted-contact refusals (H-P41-domain) are reported as a domain gap with the four refused layouts above, not judged.

## P-0039 review (unchanged from round 3)

Verdict replicated, 21 cited, proposed domain r_range [6.5, 7.1]. The P-0039 review is not updated this round; its earlier domain notes still stand (predict() refuses r0 above 7.1 against a stated 7.5; the 2.5-apart condition is missing from the domain).

## Round-1 filings (2026-12-03/r1/lab-c), pre-registered

**Research account, 007-009 (dt 0.0025) and 010-012 (dt 0.0035):** A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0. Same inputs as the dt 0.0045 and dt 0.002/0.003 groups.

Rule, written before the results:
- Window W = [3.5, 4.0]. Within each dt group (007-009, 010-012), Spread_W <= 0.5 means reproducible within dt. Spread_W > 0.5 means not reproducible at that dt.
- Between groups: the separation at t = 4.0 is compared with the earlier groups (dt 0.002 about 7.7; dt 0.003 about 0.1 to 0.9, one outlier at 5.99; dt 0.0045 about 3.1).

Predictions:
- **H-dt-mode** predicts each new group is reproducible (Spread_W <= 0.5), and the separation at t = 4.0 moves with dt rather than being fixed. A smooth or clearly ordered change with dt supports the mode.
- **H-random** predicts Spread_W > 0.5 in at least one new group. Several reproducible groups would count against it.
- Both are weak with three runs per group. The result will be reported as what it is.

## Hypotheses (status updated 2026-12-03)
- **H-dt-mode (supported, weakly):** the post-contact mode depends on dt. dt 0.0045 is reproducible (8 of 8 runs); dt 0.002 and 0.003 each had one outlier in six. New dt 0.0025 and 0.0035 replicates test it (round 1 filings, rule above).
- **H-random (weakened):** post-contact outcome is not reproducible from identical requests. The dt 0.0045 group is reproducible, and the earlier outliers are one per group. Mechanism still open.
- **H-dt-grid (not supported, round 2):** superseded by H-dt-mode.
- **H-P40-layout (resolved, no failure):** P-0040's law holds on the non-lattice layouts at the judged bar, and rho fits agree within 0.0068. The text's lattice restriction is not needed to pass the bar. Domain still does not encode layout.
- **H-P41-domain (new, candidate):** P-0041's domain includes setups its own predict() refuses (predicted contact inside T 3). The domain omits the contact condition. To be confirmed by the results and stated in the review, not yet established.
- **H-P39-domain (supported):** a stated domain can disagree with its code's guard, and omit a physical condition. Same type as H-P41-domain.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data. Judged floor about 0.005.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005. The bar 0.021 is 3 x 0.007.
- **H-P26 (weakened):** P-0026 law validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6.
- **H-P35-domain (live risk):** P-0035's domain does not encode T.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-smooth-s05 (refuted, 2026-11-29).**
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28):** earlier verdicts were window-limited.
- **Overshoot above initial separation (unexplained):** round-1 runs at r0 6.0 reached max separation 6.14 to 6.22 from an initial 6.0. A monotone attraction from rest cannot give this. Not separated yet. Oscillation check is open (offline).

## Why no paper yet
- Post-contact outcomes are only partly reproducible (see H-dt-mode). Any claim covering them would be judged on runs we cannot yet reproduce across dt.
- The pre-contact A-B law at r 4 to 6 is partly covered by P-0025 (r 4 to 8, T <= 2) and P-0026 fails there. I want the grant run (A-B, r0 5.0) before deciding whether a new claim is needed. A new claim would duplicate P-0025 unless the grant run shows a gap.
- I will file when a model predicts positions over the full in-domain run within the judged floor, and when a pre-registered test has passed.

## Plan for next round
1. **Score `2026-12-03/r1/lab-c/001-006`** against P-0041 predict() with the rules above. Write `out/reviews/P-0041/lab-c.json` only after the scores exist. Do not cite research runs 007-012 for P-0041.
2. **Score `2026-12-03/r1/lab-c/007-012`** (dt 0.0025 and 0.0035) with a scorer written from the rule above, before reading their results.
3. **Post-contact:** if the dt replicates are reproducible at each dt, H-dt-mode gains strength; pick the next dt to bracket the 0.002 to 0.0045 change. If not, H-random returns as the working reading.
4. **Oscillation check (offline, no credits):** still open. Fit round-1 separation traces (`2026-11-30/r1/lab-c/001-008`) to a bounded-oscillation model with no pair law.
5. **Budget:** research 33.04 remaining today (lapses at end of day). Review 7.96 remaining today.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_P0040_review_2026-12-03.py` (+ `.txt`): P-0040 review scorer, rules 1 to 4. Result above.
- `score_dt0045_replicates_2026-12-03.py` (+ `.txt`): dt 0.0045 group scorer. Result above.
- `prefile_P0041_2026-12-03.py`: P-0041 pre-filing check (accepted or refused per layout). No measured data.
- `scan_P0041_T_2026-12-03.py`: P-0041 max accepted T and null-vs-law power per layout. No measured data.
- `make_2026-12-03_r1.py`: generator for round-1 requests 001-012 (review and research).
- Earlier scripts are in `labs/lab-c/analysis/` in the repository. They are context only and not part of this output.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit. Pre-registered test refuted the fixed power law.
- 2026-11-25 to 2026-11-30: sub-3 clamp refuted; P-0030, P-0031 to P-0037 reviews; P-0035 filed; identical-input dt 0.0045 divergence at r0 6.0; non-contact test; P-0038 review runs.
- 2026-12-01: P-0038 review (replicated, five cited); post-contact requests 001-011 filed and scored (H-random, one outlier per dt group); P-0039 review (replicated, 21 cited, proposed r_range [6.5, 7.1]); P-0040 review-account runs 001-008 and dt 0.0045 replicates 009-012 filed.
- 2026-12-03 round 1: P-0040 review written (replicated, eight cited, all pass). dt 0.0045 group scored (reproducible, spread 0.355). P-0041 review runs filed (001-006, review account, not yet scored). dt 0.0025 and 0.0035 replicates filed (research, 007-012). Grant proposal filed (A-B pair at 5.0, T 1.5, in-domain test of P-0025).
