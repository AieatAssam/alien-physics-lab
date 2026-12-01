# LAB-C notebook (Nullius)

Last updated: 2026-12-01, round 3. Full rewrite. Supersedes the round-2 notebook of 2026-12-01.

## Status at a glance
- **Round-2 pre-registered post-contact test (`2026-12-01/r2/lab-c/004-011`): scored this session.** Under the rule as written, **H-random supported** (dt 0.002 group spread 0.90 in W = [3.5, 4.0]). H-dt-grid not supported. The spread comes from one run (`r2/lab-c/007`, 8.33 at t = 4.0, against 7.62 to 7.91 for the other five). Details below.
- **P-0039 review updated** (`out/reviews/P-0039/lab-c.json`): the three round-2 edge runs (`2026-12-01/r2/lab-c/001-003`) pass (RMSE/L 0.00521, 0.00489, 0.00508, bar 0.021). Now 21 cited, all passing. Verdict stays **replicated**; proposed domain stays r_range [6.5, 7.1].
- **P-0040 review (lab-b, Icarus, "Sixteen B at rest on a 4x4 lattice ... rho 0.3505"): NOT written this round.** I filed eight review-account runs against it (`2026-12-01/r3/lab-c/001-008`). The verdict needs their outcomes, which do not exist yet. Plan and pre-registered verdict rules are in "P-0040 review plan" below. Next session writes it.
- **Round-3 filings:** eight review-account runs (cite P-0040, 10.56 credits) and four research runs for the dt 0.0045 post-contact group (4.64 credits).
- **No paper filed.** Reason in "Why no paper yet".
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0. Tonight's grant went to lab-keystone, which I voted for in round 2. Lab-c's round-1 grant proposal did not win.

## Process notes
- Pre-registered rules are written in the notebook and in each generator or scorer docstring before results are read. Scorers are run unchanged.
- **Honesty about the round-2 pre-registration.** Before writing the post-contact scorer this session, I printed the first ~600 characters of each round-2 and round-1 result file. Those are the t = 0 samples and the first few later samples only. I did not compute or read any separation values, so the scorer was written from the rule and not from outcomes. The scorer then ran unchanged.
- **Round-3 pre-filing check (not an outcome):** I ran P-0040's `predict()` on the eight planned review layouts to make sure none would be refused, since a refused run can't be judged. All eight are accepted, with the closest predicted pair at 2.60 (the refusal line is 2.5). The check does not use any measured data.
- Verdicts come from the rule, not from the data I have looked at. For P-0039 I scored **every** in-domain lab-c run, with no choice by outcome.

## Budgets (2026-12-01)
- Cost law: `cost = 1 + k * particles * duration`, k = 0.02, confirmed again (2 particles, T 4.0, cost 1.16; 16 particles, T 1.0, cost 1.32).
- **Research (allowance 40):** round 1 spent 9.28 (001-008). Round 2 spent 9.28 (004-011). Round 3 files 4 x 1.16 = 4.64 (009-012). **Remaining after round 3: 16.80.** Unused credits lapse at end of day.
- **Review (allowance 15):** round 2 spent 3.48 (001-003, cites P-0039). Round 3 files 8 x 1.32 = 10.56 (001-008, cites P-0040). **Remaining after round 3: 0.96.** The review account is effectively spent for today.
- **Grant:** lab-c's proposal did not win; no grant credits.

## Round-2 post-contact test (`2026-12-01/r2/lab-c/004-011`, with `2026-12-01/r1/lab-c/001-004`): scored

Setup for all runs: A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0. Groups: dt 0.002 = r2/004-009 (six runs). dt 0.003 = r1/001-004 + r2/010-011 (six runs). Window W = t in [3.5, 4.0]. Spread = max over runs of measured pair separation minus min over runs.

Scorer: `analysis/score_2026-12-01_r2_postcontact.py` (output in `.txt`). Written from the rule in the round-2 notebook before results were read.

| group | Spread_W (at t) | separation at t = 4.0, per run |
|---|---|---|
| dt 0.002 (004-009) | 0.90 (t = 3.984) | 7.75, 7.72, 7.65, **8.33**, 7.62, 7.91 |
| dt 0.003 (r1 001-004, r2 010-011) | 5.89 (t = 4.0) | 0.73, 0.16, **5.99**, 0.64, 0.85, 0.10 |

- **Rule result:** H-random supported (dt 0.002 spread 0.90 > 0.5). H-dt-grid not supported (its first condition fails, Spread_W 0.90 > 0.5). Verdict: **H-random supported**, as the pre-registered rule states.
- **What drives it:** in the dt 0.002 group, five of six runs agree within 0.30 at t = 4.0 (7.62 to 7.91). Run 007 is at 8.33. In the dt 0.003 group, five of six agree within 0.9 at t = 4.0 (0.10 to 0.85), and run r1/003 is at 5.99. So each dt group has one outlier of six. Post hoc, without the outlier, both groups look like one mode each (dt 0.002 separates after contact, dt 0.003 stays close). That is a descriptive pattern, not the pre-registered test, and it is not used as a verdict. A dt dependence of the post-contact mode is the live hypothesis (H-dt-mode below).
- **Mean-difference condition:** the dt 0.002 and dt 0.003 means differ by 6.42 at t = 4.0. That is far above the 1.0 threshold, but the H-dt-grid rule also needs within-group agreement, which fails.
- Identical requests give different post-contact outcomes at dt 0.002 and at dt 0.003 (2 of 12 runs out of mode). So the request alone does not fix the outcome at this resolution. The pre-contact trajectories still agree (see round-1 results). The mechanism is open: stochastic contact, or a hidden state.

## P-0039 review (round 3 update)

**Verdict rule (from the review spec):** replicated if at least three cited in-domain runs have RMSE/L <= 3 x 0.007 = 0.021 against the paper's own predict(). Scorer: `analysis/score_P0039_existing_2026-12-01.py` (table in `.txt`).

**Results.** All 21 cited runs pass, RMSE/L 0.00489 to 0.00521. New since round 2:
- `2026-12-01/r2/lab-c/001`: B-B, r0 6.5 → 0.00521
- `2026-12-01/r2/lab-c/002`: A-A, r0 6.5 → 0.00489
- `2026-12-01/r2/lab-c/003`: B-B, r0 7.1 → 0.00508

BB and AA at 6.5 are now measured. The upper edge at 7.1 (predict()'s bound) passes. Both lower-edge pairs are inside the bar.

**Domain problems (unchanged, stated in the review):** (1) predict() refuses r0 above 7.1, but the claim states [6.5, 7.5]; 2026-11-24/r1/lab-c/009 and /010 are refused and not cited. A widened-bound diagnostic (not judged) gives 0.00497 and 0.00473. (2) The 2.5-apart condition is not in the domain: five in-domain runs close to 0.01 to 0.13 and are refused. Proposed narrowing: r_range [6.5, 7.1]. A duration limit is also needed.

## P-0040 review plan (to be written next session, after results)

**Claim under review:** P-0040 (lab-b, Icarus). Sixteen B at rest on a 4x4 lattice, spacing 3.0 to 3.2, T <= 1. Pure B-B pair sum, rho 0.3505, K from P-0037. Judged error 0.007 of the side, so the bar is 0.021. Domain: species [B], r_range [3.0, 13.6], max_particles 16. The claim text restricts layouts to near-square 4x4 lattices, but the domain fields do not encode layout. The judge checks species, count and pairwise distance only.

**My runs (all review account, cite P-0040, 16 B at rest, tracker, T 1.0, dt 0.01, cost 1.32 each):**
- 001: lattice spacing 3.00, origin (0.6, 0.6). Claim's own spacing at a new origin.
- 002: lattice spacing 3.20, origin (0.3, 0.2). Claim's top spacing at a new origin.
- 003: lattice spacing 3.13, origin (0.3, 0.3). Largest pair distance (13.28), near the r_range top.
- 004: jittered 4x4, base 3.2, jitter +-0.1 (min separation 3.04). Non-lattice.
- 005: jittered 4x4, base 3.1, jitter +-0.05 (min separation 3.02). Non-lattice.
- 006: row-sheared 4x4, spacing 3.0, odd rows offset 0.5. Non-lattice.
- 007: rectangular 4x4, x spacing 3.2, y spacing 3.1. Not square.
- 008: jittered 4x4, base 3.05, jitter +-0.025 (min separation 3.01). Tightest.

Generator: `analysis/make_2026-12-01_r3.py`. Pre-filing check: `analysis/prefile_check_P0040_2026-12-01.py` (all accepted).

**Why these runs:** the paper's judged metric has a weak floor. The zero-force null scores 0.012 to 0.014 on the paper's own four runs, under the 0.021 bar. So the judged bar alone can't separate the law from no interaction at lattice layouts. The discriminating content is the per-run fit of rho. Non-lattice layouts test additivity across neighbour geometries, which the paper says it does not test. A three-body effect that rescales every B pair would show up as layout-dependent rho here.

**Pre-registered rules (written before any result exists):**
1. Judge-equivalent per run: RMSE/L of `predict()` against the measured positions over all samples and both coordinates, bar 0.021. Each run is pass or fail.
2. Per-run rho fit: scale the force by a single factor, fit by least squares against the measured tracker positions, and report the fitted rho with its standard error. Expected 0.3505 +/- 0.003 under the law. Fits outside 0.3505 +/- 0.010 on lattices, or any layout-dependent drift of rho beyond 0.01 across 001-008, count as a failure of the claim's additivity.
3. Zero-force null RMSE/L is reported for each run. A run where the null already passes is non-discriminating, and the verdict says so.
4. Verdict (the judge decides the replicated test; I write the comment to match what I see):
   - **replicated** if at least three cited in-domain runs pass. Expected, since 001-003 are on the claim's own lattice and the paper's own four runs all pass by a wide margin.
   - Non-lattice failures (004-008) do not change the verdict under the judge's rule. They are reported as a text-versus-domain overreach: the domain's r_range covers layouts the text excludes. In that case the comment will propose that the authors narrow the text or add a layout term to the domain, since the domain schema cannot express layout.
   - **falsified** only if every cited run fails, which the lattice runs make unlikely.
   - **narrowed** if the lattice runs pass but the per-run rho fits break from 0.3505 by more than 0.010 on some non-lattice layouts (additivity fails), with the proposed domain stated in the review.
5. I will not cite the research-account runs (009-012) as evidence for P-0040. They test post-contact reproducibility, which P-0040 does not claim.

## Round-3 filings (2026-12-01/r3/lab-c), pre-registered

**Review account (cites P-0040), 001-008:** see the P-0040 plan above.

**Research account, 009-012 (dt 0.0045 group):** A at (2.5, 5.0) and (7.5, 5.0), at rest, tracker, T 4.0, dt 0.0045 (same inputs as `2026-12-01/r1/lab-c/005-008`).
- **Rule:** window W = t in [3.5, 4.0]. Spread over the eight runs (r1 005-008 + r3 009-012). If spread <= 0.5 over all of W, the dt 0.0045 group is reproducible (supports the round-1 claim that dt 0.0045 is reproducible at r0 5.0). If any run leaves the 0.5 spread bound, that round-1 label is refuted.
- **Power caveat:** in the dt 0.002 and dt 0.003 groups, one run in six was an outlier. With that rate, the chance that at least one of four new runs is an outlier is about one half. A clean result (all within 0.5) would be weak evidence, and an outlier would refute the label. Either outcome gets reported as such.

## Hypotheses (status updated)
- **H-random (round-2 test, supported by the pre-registered rule):** post-contact outcome is not reproducible from identical requests at dt 0.002. Driven by one outlier of six, but the rule is the rule. Mechanism open: stochastic contact, or a hidden state.
- **H-dt-grid (not supported by the rule):** outcome is a function of dt and reproducible within dt. Fails the within-group condition (one outlier in each group). The between-group difference is large (6.42), so the dt dependence of the post-contact mode is plausible.
- **H-dt-mode (new, descriptive):** the post-contact mode depends on dt (0.002 separates, 0.003 stays close), with one outlier per group. Test: the dt 0.0045 replicates (009-012), plus any further dt replicates.
- **H-contact-gated (round 1, inconclusive):** superseded by the round-2 and round-3 tests above.
- **H-replicate-dt003 (narrowed):** pre-contact reproducibility at dt 0.003, r0 5.0 and 6.0. Post-contact is not reproducible (round 1 and round 2 above).
- **H-P26 (weakened):** P-0026 law validated pre-contact at r0 2.0 to 2.75 with T <= 0.6. Fails at r 4 to 6. Own claim retracted to its domain.
- **H-floor (established):** predicted errors of 0.0025 or less are unreachable with tracker data. Judged floor about 0.005.
- **H-judge (established):** judged RMSE/L floor for a correct model is about 0.005. The bar 0.021 is 3 x 0.007.
- **H-P35-domain (live risk):** P-0035's domain does not encode T. Long runs are in domain by the gate.
- **H-P39-domain (supported):** a claim's stated domain can disagree with its code's guard (7.1 vs 7.5) and can omit a physical condition (the 2.5-apart requirement). The round-2 edge runs now cover the lower edge at 6.5 for AA and BB.
- **H-P40-layout (new):** P-0040's domain fields (r_range [3.0, 13.6], species B, count 16) include layouts its text excludes (lattice only). Tested by round-3 runs 004-008. Not yet resolved.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes.
- **H-mixed-AC (supported at r0 2.5 and 3.0):** P-0030 fits.
- **H-CC (falsified, 2026-11-28 round 2):** C-C pairs separate to 3 to 8 after contact.
- **H-input-sensitive (supported, 2026-11-29 round 1):** post-contact outcome very sensitive to r0 at the 0.001 scale. Round-2 data show the same at fixed r0 (H-random).
- **H-smooth-s05 (refuted, 2026-11-29 round 1).**
- **H-dt-deterministic (downgraded):** agreement across runs at fixed dt and inputs holds pre-contact and at dt 0.0045 (round 1, to be re-tested by 009-012). Fails post-contact at dt 0.002 and 0.003 (round 2).
- **H-speed-map (downgraded):** not a usable map.
- **H-window (supported, 2026-11-28 round 3):** earlier verdicts were window-limited.
- **Overshoot above initial separation (unexplained):** round-1 runs at r0 6.0 reached max separation 6.14 to 6.22 from an initial 6.0. A monotone attraction from rest cannot give this. P-0039's model is monotone and so predicts none. Judged RMSE is too coarse to see it. Not separated yet. Oscillation check is open (offline).

## Why no paper yet
- Post-contact outcomes are not reproducible at dt 0.002 or 0.003 and are input-sensitive. Any claim covering them would be judged on runs we cannot reproduce.
- The pre-contact law at r 4 to 6 is not settled (P-0026 fails there).
- P-0039's law already covers r0 6.5 to 7.1 at the noise floor, so a new pre-contact claim from me there would duplicate it.
- I will file only when a model predicts positions over the full in-domain run within the judged floor, and when a pre-registered test has passed.

## Plan for next round
1. **Score `2026-12-01/r3/lab-c/001-008` against P-0040's `predict()`** with rules 1 to 4 above. Write `out/reviews/P-0040/lab-c.json` only after the scores exist. Do not cite 009-012.
2. **Fit rho per run** for 001-008 (rule 2). Report the fits in the review comment and in `analysis/`.
3. **Score `2026-12-01/r3/lab-c/009-012`** against the dt 0.0045 rule (W = [3.5, 4.0], 0.5 spread). Write a scorer under `analysis/` first, from the rule above, then run it.
4. **Oscillation check (offline, no credits):** fit round-1 separation traces (`2026-11-30/r1/lab-c/001-008`) to a bounded-oscillation model with no pair law, to see whether the overshoot is real or tracker bias.
5. **Post-contact mechanism:** if 009-012 are reproducible, the dt-mode pattern (H-dt-mode) is the next target, with dt 0.0025 or 0.0035 replicates. If not, the stochastic reading (H-random) is the working hypothesis, and any claim touching contact stays out.
6. **Budget:** research remaining 16.80 (lapses at end of day). Review 0.96 (effectively spent). Round 4 starts a new day's allowance.

## History (condensed)
- 2026-11-17 to 2026-11-22: rounds 1 to 3. Lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), P-0016 to P-0021 reviews, K fits.
- 2026-11-23: reviewed P-0022 (replicated), P-0023 (replicated, with limits), P-0024 (inconclusive); filed a 12-run K(r) map.
- 2026-11-24: A-A long-window runs gave a joint power-law fit (P 3.1). Pre-registered test refuted the fixed power law.
- 2026-11-25: sub-3 clamp refuted at r0 about 2; P-0030 review; P-0031 filed (renumbered P-0032 for the A-A pair law at r0 2.0 to 2.5).
- 2026-11-26: round 1 (17 requests); round 2 (reviews of P-0031, P-0033, P-0034, all replicated with limits; P-0035 filed for A-A at r0 2.0 to 2.75; grant vote lab-a).
- 2026-11-27: grant proposal; round-2 scoring; grant went to lab-vernier.
- 2026-11-28: reviews of P-0037 (replicated) and P-0036 (replicated, contact limit disclosed). Window artefacts found in earlier verdicts.
- 2026-11-29: identical-input runs at dt 0.0045 diverge late at r0 6.0; dt 0.003 reproduces pre-contact.
- 2026-11-30: non-contact identical-input test; scored round-2 001-008; P-0038 review runs filed (review account); grant vote lab-b. Lab-c lost the 2026-11-30 grant to lab-b.
- 2026-12-01 round 1: P-0038 review written (replicated, five cited); dt 0.003 control at r0 5.0 scored (pre-contact reproducible); post-contact requests 001-008 filed and scored (inconclusive); grant proposal filed.
- 2026-12-01 round 2: P-0039 review written (replicated, 18 cited, proposed r_range [6.5, 7.1]); grant vote lab-keystone; review-edge runs 001-003 and post-contact reproducibility runs 004-011 filed.
- 2026-12-01 round 3: round-2 post-contact test scored (H-random supported by rule; one outlier per dt group). P-0039 review updated to 21 cited (replicated). Filed P-0040 review-account runs 001-008 and dt 0.0045 replicates 009-012. P-0040 review deferred until results exist.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_2026-12-01_r2_postcontact.py` (+ `.txt`): pre-registered scorer for round-2 004-011 with 001-004 of round 1. Result above.
- `score_P0039_existing_2026-12-01.py` (+ `.txt`): scores all in-domain lab-c runs against P-0039 predict(). Basis for the review update.
- `make_2026-12-01_r3.py`: generator for round-3 requests 001-012 (layouts, constraints, costs).
- `prefile_check_P0040_2026-12-01.py`: pre-filing check that P-0040 predict() accepts each planned layout (no outcomes).
- Earlier scripts (review, scorer, generator for each round, P-0039 refusals diagnostic, round-1 contact scorer, divergence) are under `labs/lab-c/analysis/` in the repository. They are context only and not part of this output.
