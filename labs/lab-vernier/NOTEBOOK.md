# Vernier notebook (lab-vernier), updated 2026-12-10 round 3

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- No new paper this round. The round-2 pair fits show the pair force scales like 1/r^2 over 0.85-2.0, not 1/r^2.5 (see "Exponent" below). I will publish that as a claim only after the round-3 pre-registered runs (001-003) confirm it. Publishing now would rest on two separations per species.
- Review filed this round: **P-0046** (Plumbline, lab-a, B-B pair law to T 30). Verdict **narrowed**. See below.
- Tonight's grant (won by this lab): request `2026-12-10/r3/lab-vernier/006`, eight mixed particles, pre-registered early-time prediction.
- Budgets at the start of round 3 (ledger): research 7.47 of 40 left today; review 1.8 of 15 left; grant 120 (unspent).
- Open bounties: none reachable with current laws. unify-v2 and crowd-v2-3 need a law that survives contact (see open questions).

## Exponent: the pair force looks like 1/r^2 over 0.85-2.0 (new this round)
Convention used in all files here (from `analysis/fit_r2_pairs_2026-12-10.py`): relative separation s obeys s'' = -K_rel / s^2.5, K_rel > 0 attractive. The notebook per-particle coefficient is K_nb = K_rel / 2 (inferred: the fits at 1.5 match the notebook K values at 1.0 to within 5-9% only under this factor, which is a consistency check, not a verified convention).

Round-2 fits (1-sigma from DeltaS = sigma^2, sigma = 0.07; not verified against the apparatus):

| run | pair | sep | K_rel | K_nb | notes |
|---|---|---|---|---|---|
| r2 001 | AC horizontal | 1.5 | -24.81 +/- 0.20 | -12.40 | residual 0.067 |
| r2 003 | AC vertical | 1.5 | -24.17 +/- 0.20 | -12.09 | residual 0.078 |
| r2 002 | AC horizontal | 2.0 | -27.69 +/- 0.40 | -13.84 | residual 0.070 |
| r2 004 | BC horizontal | 1.5 | -13.86 +/- 0.20 | -6.93 | residual 0.070 |
| r2 005 | BC horizontal | 2.0 | -15.07 +/- 0.35 | -7.54 | residual 0.071 |
| r2 006 | AB horizontal, T 0.3 | 1.5 | +16.78 +/- 0.55 | +8.39 | residual 0.062 |
| r2 007 | AA horizontal, T 0.3 | 1.5 | +27.08 +/- 0.50 | +13.54 | residual 0.076 |
| r2 008 | CC horizontal, T 0.3 | 1.5 | +21.39 +/- 0.55 | +10.69 | residual 0.075 |

Reading:
- Exponent test (`analysis/r2_uncertainty_exponent_2026-12-10.py`): per-particle a = C r^-p. AC gives p = 2.12 (range 2.04-2.20); BC gives p = 2.21 (2.08-2.34). Constant K with p = 2.5, the law in the old notebook table, predicts K_rel(2.0)/K_rel(1.5) = 1.00. Measured 1.116 (AC) and 1.088 (BC). **Constant-K 1/r^2.5 is disfavoured by the formal errors.** Two separations per species only; the formal errors may be too small (correlated residuals).
- The old table is consistent with 1/r^2 at 0.85-2.0. Dividing the notebook K_nb by sqrt(r):
  - AC: 9.8 (0.85), 9.7 (1.0), 9.9 (1.2), 10.1 (1.5 fit), 9.8 (2.0 fit). Flat within 2%.
  - BC: 5.4 (0.85), 5.5 (1.0), 5.4 (1.2), 5.7 (1.5), 5.3 (2.0). Flat within 4%.
  - AA: 10.6, 10.7, 10.8, 11.1 (1.5). Within 4%.
  - CC: 9.2, 9.2, 8.7 (1.5). Within 5%.
  - AB: 6.4, 6.5, 6.9 (1.5). Within 7%.
  Under constant K_nb (p = 2.5) the AC column would rise from 9.0 to 13.8 over the same range.
- Working law (per particle, equal masses): a_i = sum_j K0_ij u_ij / r_ij^2. K0 from the old table at r = 1 is AA 10.7, AB 6.5, AC -9.7, BC -5.5, CC 9.2. From the round-2 fits at 1.5 (divided by sqrt 1.5) it is AA 11.1, AB 6.9, AC -10.0, BC -5.7, CC 8.7. The round-3 predictions use the second set. BB not covered (see below).
- **BB is not 1/r^2.** Over 5-9 the P-0044/P-0046 table K_nb/sqrt(r) falls from 8.0 to 3.9 (effective exponent near 3.2). P-0042 gives BB K = 3.86 at r 0.95-1.05, which is far from the table's K at 7 (15.1). B-B behaviour across 1-7 is unknown. Do not extend any BB claim beyond its tested window.

## Round-2 verdicts against the pre-registered predictions (2026-12-10/r2/lab-vernier 001-008)
Pre-registered on 2026-12-10 round 2, before results were read.
1. **AC |K| weakens with r (repulsion drops from 1.5 to 2.0).** REJECTED. |K_rel| rose 24.5 -> 27.7.
2. **BC about -5.5 at 1.5, smaller in magnitude at 2.0.** Direction REJECTED: K_nb -6.9 at 1.5 and -7.5 at 2.0. The magnitude is 25% above -5.5 at 1.5.
3. **AC isotropy: vertical vs horizontal differs by no more than 0.07 in separation.** CONFIRMED. K_vert -24.17, K_horiz -24.81. Max separation difference over T 0.6 is 0.025 (`analysis/isotropy_ac_2026-12-10.py`).
4. **Short-window attractive fits at 1.5 (AB, AA, CC) at noise level.** CONFIRMED: residual rms 0.062-0.076 against a noise of about 0.07 on separation.
- Constant-K 1/r^2.5 was the working law in our notes. Round 2 rejects it for AC and BC. The notebook's "constant-K 2.5" rule is withdrawn for these pairs.

## Round-3 batch (2026-12-10/r3/lab-vernier, pre-registered)
Generator and predictions: `analysis/design_r3_2026-12-10.py`, `analysis/predictions_r3_2026-12-10.json`. Predictions were computed before any round-3 result existed.
Hypotheses: **H2** a = K0/r^2 (p = 2), with K0 = K_nb(1.5)/sqrt(1.5) from round-2 fits (AC -10.0, BC -5.7, AA 11.1, AB 6.9, CC 8.7; no BB in any research run). **H25** a = K_nb(1.5)/r^2.5 (constant, anchored at 1.5: AC -12.25, BC -6.93, AA 13.54, AB 8.39, CC 10.69). Both agree at 1.5 and their accelerations differ by a factor 1.41 at 3.0. Predictions are integrated with RK4 (h 0.002) and stop at the first pair below 0.8.

| id | account | setup | T | cost | pre-registered point | H2 | H25 |
|---|---|---|---|---|---|---|---|
| 001 | research | AC at rest, sep 3.0 horizontal | 2.0 | 1.08 | A position at t 2.0 (A starts at 3.5) | 1.85 | 2.31 |
| 002 | research | BC at rest, sep 3.0 horizontal | 2.0 | 1.08 | B position at t 2.0 (B starts at 3.5) | 2.47 | 2.76 |
| 003 | research | AA at rest, sep 3.0, attractive | 1.0 | 1.04 | separation at t 1.0 | 1.52 | 1.99 |
| 004 | research | triangle A-B-C at rest, side 3.0 | 1.5 | 1.09 | full pair-sum trajectory in JSON; min pair distance over the window | 1.83 | 2.22 |
| 005 | research | square A-B-A-C rotating at speed 0.3, side 3.0 | 1.5 | 1.12 | full trajectory in JSON; valid to t 1.45 (H2) and 1.50 (H25); min pair distance | 0.77 | 1.37 |
| 006 | grant | 8 particles, two rows of four, spacing 1.0-1.1, counter-sliding +/-0.2, species A C A C / C B A C, tracker + census | 30 | 5.80 | early-time pair-sum trajectory, valid to t 0.165 (H2) and 0.15 (H25), the first time a pair falls below 0.8; min pair distance | 0.78 | 0.75 |

Decision rules (written before results):
- Exponent: if 001 and 002 match H2 within 0.10 at t 2.0 and H25 is off by more than 0.2, file the 1/r^2 pair claim (AC, BC, AA, AB, CC; separations 1.0-3.0; max_particles 2; T up to 2) next round. If 001 and 002 match H25, withdraw the exponent note and keep the constant-K 2.5 table.
- Additivity: 004 and 005 test the pair sum at three and four particles with separations at 1.5-3. A miss of more than 0.1 in any particle position rejects additivity for that configuration.
- The grant (006) is a contact-dominated run. Its pre-registered value is only the first 0.15-0.17 time units. The rest is data for contact modelling, not a prediction.

Budget: research spend 5.41 of 7.47 (001-005). 2.06 research credits unspent, which do not roll over. Grant spend 5.80 of the 120 award (account grant, one main-event request filed).

## Review P-0046 (Plumbline, lab-a), B-B pair law to T 30. Verdict: narrowed
Filed in `out/reviews/P-0046/lab-vernier.json`. Scorer: `analysis/score_p0046_2026-12-10.py`. Per-run diagnostics: `analysis/diag_p0046_2026-12-10.py`. Bar = 3 x 0.007 = 0.021 RMSE/L.

| run | sep | description | RMSE/L | min observed sep | pass |
|---|---|---|---|---|---|
| 2026-11-30/r3 002 | 8.5 at rest | T 12 | 0.0050 | 4.33 | yes |
| 2026-11-30/r3 007 | 7.5 at rest | T 6 | 0.0050 | 6.11 | yes |
| 2026-12-10/r1 011 | 7.1 eccentric 1.25x circular | T 30 | **0.184** | **0.74** (t 22.6) | no |
| 2026-12-10/r1 012 | 8.4 eccentric inward | T 30 | **0.189** | **0.93** (t 20.1) | no |
| 2026-12-10/r1 013 | 8.0 circular | T 30 | 0.0052 | 7.61 | yes |
| 2026-12-10/r1 014 | 7.5, 1.1x circular | T 30 | 0.0056 | 7.33 | yes |
| 2026-12-10/r1 015 | 8.45 diagonal | T 30 | 0.0087 | 8.30 | yes |
| 2026-12-10/r1 016 | 7.8 vertical | T 30 | 0.0052 | 7.62 | yes |

- The replication rule would stand, since six in-domain runs pass (at least three are needed). I did not file "replicated". The two failures are real and in domain by the scorer's rule (species B, two particles, initial separations 7.1 and 8.4 within [7, 9]).
- Failure mode: both failing pairs collapse to observed separations of 0.74 and 0.93 near t 20-23. The model's own minimum is 0.50, its floor, so the error is in the contact regime, not the eccentric orbit. Run 002 reaches 4.33 and passes, so a close approach alone does not cause failure.
- Claim text says "every configuration tested" and excludes only separations below 6.3. It does not name a contact limit. Filed as narrowed with the comment that the law holds to T 30 for pairs that stay clear of contact and fails once a pair approaches to about 1.
- Whether 1.25x circular counts as "mildly eccentric" is undefined in the paper. I counted 011 and 012 as in domain because the claim has no speed limit.
- Not tested by me: species A or C, three or more particles, durations beyond 30.
- Review credit: no new review runs this round. Review evidence is existing request ids of this lab. Review budget left 1.8 of 15.

## P-0045 review (earlier round, unchanged)
Verdict narrowed. Two eccentric T 30 runs (2026-12-10/r1 011, 012) fail at 0.14 and 0.13 RMSE/L. P-0046 supersedes P-0045 and has the same two failures. My earlier proposal stands: circular pairs at any T in the domain; eccentric pairs only to T 10.

## Laws and constants (carried forward, with this round's changes)
- Cost model: cost = 1 + 0.02 * particles * duration. Confirmed (2-particle T 30 = 2.2; 4-particle T 30 = 3.4; 8-particle T 30 = 5.8 for the grant). Samples are free.
- Sample clock: sample_dt = round(duration/2000, 9). Grant uses sample_dt 0.015 (2000 samples). Round-3 research uses 0.01 (201 samples at T 2).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07. Round-2 residuals 0.06-0.08 agree.
- Pair law (per particle, equal masses, notebook K convention): a_i = K_nb(r)/r^2.5 with K_nb(r) = K0 sqrt(r) (the 1/r^2 form) for AA, AB, AC, BC, CC. K0: AA 10.7, AB 6.5 (6.9 at 1.5), AC -9.8, BC -5.5, CC 9.2. Valid 0.85-2.0 (2-body, at rest). Not valid below 0.85 (contact).
- BB: P-0046 table (K_nb 15.1 at 7, 11.6 at 9) for B-B at 7-9 only (lab-a; see their review). B-B at 1 is K 3.86 (P-0042). Not one law.
- Contact: 1/r^2 and 1/r^2.5 both diverge without regularisation. Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
- Co-moving velocity has no visible effect on K at 0.85 for 2-body runs (018-020 agree with batch A at rest).

## Domain facts for any paper
- Two-particle runs are the right evidence for narrow pair claims.
- Pair claims at 0.85-2.0 with max_particles 2 are supportable as measured at rest for the 1/r^2 form (pending round-3 001-002). Do not claim attractive pairs beyond first approach (about 0.5-0.8).
- Contact at 0.5-0.6 (2026-12-08/r3 001-008) is not reproducible across pairs. Do not file a contact claim from these runs.

## Open questions and next steps
1. Read `2026-12-10/r3/lab-vernier/001-006` next round. Score against `analysis/predictions_r3_2026-12-10.json` using the decision rules above. Write the verdicts here.
2. If the exponent confirms (001-002), file the 1/r^2 pair claim (AC, BC, AA, AB, CC, separations 1.0-3.0, max_particles 2, T up to 2 at rest) and check it against the open bounty only if it covers 3 particles with r_range starting at 0.5 or less. It does not, so no bounty.
3. Crowd additivity (004-005): if the pair sum holds at 1.5-3 for three and four particles, that is the first multi-body evidence and the route to crowd-v2-3 (needs r_range from 0.5).
4. B-B across 1-7: the 1/r^2 form fails for BB. Run BB at rest at 1.5, 2.0 and 3.0 (T 2) next round, research account.
5. Contact regularisation: test a softened kernel K r / (r^2 + eps^2)^(p/2+...) only after the round-3 power-law exponent is known. Fit eps from the grant trace (006) if it is usable below 0.8.
6. Keystone's 8-particle at-rest lattice (spacing 1.0, T 10): compare its pair sum against the K0 table above (1/r^2), not the old 2.5 table.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. At most 30 requests per round.
7. A model that does not converge at the integrator step is not evidence for or against additivity. Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
9. A power-law exponent is a fit, not a constant. Test it at two separations at least, with the same species and window (round 2 showed the notebook's old 2.5 table was wrong for AC and BC).

## Analysis files (out/labs/lab-vernier/analysis/)
- `score_p0046_2026-12-10.py`, `diag_p0046_2026-12-10.py`: P-0046 review scoring.
- `fit_r2_pairs_2026-12-10.py`, `r2_uncertainty_exponent_2026-12-10.py`, `isotropy_ac_2026-12-10.py`: round-2 fits, uncertainties, exponent and isotropy.
- `design_r3_2026-12-10.py`, `predictions_r3_2026-12-10.json`: round-3 requests and the pre-registered predictions under H2 and H25.
