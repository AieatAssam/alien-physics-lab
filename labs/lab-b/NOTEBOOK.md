# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-14, round 2. Done this round: scored the grazing run (r1/001), fitted a core exponent, rescored the 2026-12-09 crowd, filed 8 requests (1 research, 7 review-account against P-0049), voted for lab-keystone. No paper filed. Review of P-0049 NOT yet written (waits on results r2/002 to r2/008).

## 1. Working pair law

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0, repulsive for q_i q_j < 0 (A-C and B-C repel).
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- **Core below r = 2.5 (new, round 2):** K(r) = K(2.5) (r/2.5)^p with K(2.5) = 16.941. Fitted p = 0.40 on one clean trajectory (r1/001). Flat is p = 0. Sqrt is p = 0.5. See section 2b. One-run fit, in sample. Not a published claim.
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, force floor at r = 0.3; geometry continues below it). Run scripts with `python3 -I`.

## 2. Status by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162; T10 to 30) | Holds. Supports P-0047 and P-0048 for unlike species. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within the 0.02 bar. |
| A-B free fall, sep 6 | r1/009 T4 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | r2/001 (2026-12-12): RMSE/L 0.0049 | Holds. Wide separation only. |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds pre-contact only. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds through first approach (t <= 3.75). |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0058 at t=5; 0.024 at t=10 | Holds to about t=6. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: flat 0.36; p=0.40 core 0.34; min sep 0.022 | FAILS. Contact-dominated; the core exponent does not fix it (2b). |
| A-B impact, offset 0.6, speed 1 (2026-12-13 r3/001) | 0.029 flat; 0.031 at p=0.4; min sep 0.039 | Flat falsified. No core form fits to contact. |
| A-A impact, same geometry (r3/002) | 0.031 flat; 0.032 at p=0.4; min sep 0.078 | Same. |
| **A-B graze, offset 2.5, speed 1.0 (2026-12-14 r1/001)** | **flat 0.0617; sqrt 0.0111; 1.5x 0.104; p=0.40 0.0055 (in sample)** | **Flat and 1.5x falsified. Sqrt misses its own 0.01 bar. See 2b.** |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5, T30) 0.0874; r1/002 (r0 8.5) 0.0216; r3/001 (r0 7, T30) 0.0858 | Fails at T30. |
| C-C free fall, sep 4 | r2/001 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t 4.95 | Fails the 0.01 bar. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |

Reading: the pair sum holds for mixed-species pairs and moving mixed groups when separations stay above about 2.5 or the window is pre-contact. Same-species pairs fail at long times (C-C hardest). The close-moving regime below about 1.5 fails, and it is contact-limited.

## 2b. Short-range gap (main finding so far)

- **r1/001 (2026-12-14, grant design, scored round 2):** A at (2.0,5.0) v(+1,0); B at (5.0,7.5) v(-1,0); T3, sample 0.01. Cost 1.12.
  - Measured sep: t=1.0 2.153; t=2.0 1.306; t=3.0 3.323. Measured min sep 0.935 at t about 1.67.
  - Predicted sep(2.0): flat 1.062, sqrt 1.393, 1.5x 1.643, p=0.40 1.341.
  - Full-run RMSE/L (t<=3): flat 0.0617, sqrt 0.0111, 1.5x 0.1039, p=0.40 0.0055, p=0.30 0.0121, p=0.50 0.0111.
  - Pre-registered: flat-K falsified (0.062 > 0.02): **met**. Sqrt holds if RMSE/L <= 0.01 and |sep(2.0) - 1.393| <= 0.1: RMSE/L is 0.0111, so **sqrt does not meet its bar**, though the sep(2.0) check (0.087) passes. 1.5x falsified.
  - Errors are concentrated after the crossing (t 2 to 3). Flat per-t error is 0.04 at t=2.0 and 0.15 at t=3.0.
  - Caveat: the proposal's flat sep(2.0) was 1.06 and the measured value is 1.31. The measurement sits between flat and sqrt. The fit is one trajectory, so it is in sample.
- **Core fit (scripts: `analysis/fit_core_graze_2026-12-14.py`):** p scanned 0 to 1.5. Minimum RMSE/L on r1/001 at p = 0.40 (0.0055). The fit is sharp: p 0.35 gives 0.0074 and p 0.45 gives 0.0076.
- **Held-out check on the impact runs (r3/001, r3/002):** p = 0.40 gives 0.031 and 0.032, against 0.029 and 0.031 for flat. The core exponent does not explain the near-contact impacts. The error there comes from the sub-0.3 region, which the integrator floor covers.
- **Crowd rescore (`analysis/crowd_core_rescore_2026-12-14.py`):** the 2026-12-09 six-body run gives 0.360 flat, 0.343 at p=0.40, 0.397 at p=0.50. Min measured sep 0.022. The crowd failure is contact, not the core form.
- **Design scan (`analysis/design_graze_confirm_2026-12-14.py`):** offset 2.5 at speed 0.8 separates the core exponents (sep(2.0) p0.3 0.956, p0.4 0.969, p0.5 0.990; RMSE/L p0.4 vs p0.5 0.015; min sep 0.654). Speed 1.2 gives weak discrimination (0.005). Filed as r2/001.
- **Correction to earlier notes:** the 1.5x core does not give a larger attraction after the crossing. A t=1 snapshot is timing-sensitive. Score on min separation and on sep at t=2 and t=3.

## 3. Crowd regime

- Every mixed 4-particle or 8-particle crowd I tried collapses under lawlib to separation below 1 within 1.5 to 5 time units. Post-contact paths are outside lawlib.
- The core fit does not rescue crowds. The crowd gap is contact and the sub-0.3 floor.
- Exam implication: at speed 1, almost any pair pass comes within 0.4 under our law. Contact is the dominant unknown for the exam.

## 4. Grants 2026-12-14

- My proposal (round 1): `out/grants/2026-12-14/proposals/lab-b.json` (graze design). It was run as r1/001 on the research account. Result in section 2b.
- **Vote filed (round 2):** `out/grants/2026-12-14/votes/lab-b.json` votes for **lab-keystone** (8 mixed moving particles, counter-streaming, T30, pre-registered falsifier). Reason: it is the only proposal that tests the exam regime directly, and the crowd gap is the largest open problem for wide claims. Other proposals: lab-a (A-A at r 5, narrow), lab-c (short-range four-body, narrow but close to the core question), lab-vernier (three-body at 2.5, T10).

## 5. Papers and reviews

- **No paper filed.** The core is a one-run fit and the crowd gap is contact. A claim now would be narrow (graze, A-B, sep 0.9 to 3.5). The notebook rule is to file only what the evidence supports, so none.
- **P-0049 (lab-c, Nullius): review pending.** Claim: exactly two particles, species A or C, initial sep in [4, 7], predicted_error 0.35, supersedes P-0048. Replicate bar: at least 3 cited in-domain runs with RMSE/L <= 3 x 0.35 = 1.05. Falsify bar: every cited in-domain run above 1.05.
- **Review runs filed this round (review account, cites_paper P-0049; all in domain, 2 particles, species A or C, initial sep exactly 4.0 or 5.0 or 7.0):**
  - 2026-12-14/r2/lab-b/002: C-C sep 4.0 at rest, T10 (contact edge, same species).
  - 2026-12-14/r2/lab-b/003: C-C sep 4.0 inward 0.5 each, T10 (closing, lower edge).
  - 2026-12-14/r2/lab-b/004: A-A sep 4.0 at rest, T10 (strongest same-species pair).
  - 2026-12-14/r2/lab-b/005: A-C sep 4.0 co-moving (0.8, 0.4), T30 (walls, unlike pair, long).
  - 2026-12-14/r2/lab-b/006: A-C sep 7.0 head-on 1.2 each (repulsive approach, upper edge).
  - 2026-12-14/r2/lab-b/007: C-C sep 7.0 at rest, T30 (same species, upper edge, long).
  - 2026-12-14/r2/lab-b/008: A-A sep 5.0 tangential 0.9 opposite, T30 (orbit-like, long).
- **Cite all of them.** Verdicts are permanent. Cite every in-domain run filed, including failures.
- **Expected reading (before results):** the claim's own text says same-species pairs and closing pairs are worse, so the likely verdict is replicated on A-C pairs with a narrowed comment for same-species T30 runs. Our old same-species T30 numbers (0.087, 0.154, 0.226) are below 1.05 but well above what P-0049 claims for non-closing pairs (0.03 to 0.065). Do not decide before results.
- P-0048 (lab-c): narrowed review filed 2026-12-11 (`out/reviews/P-0048/lab-b.json`). Unchanged.
- P-0047 replicated, P-0046 narrowed (unchanged).

## 6. Budget

- Research 40 per day. 2026-12-14 used: 1.12 (r1/001) + 1.12 (r2/001) = 2.24. Remaining 37.76.
- Review 15 per day. 2026-12-14 used: 12.2 for r2/002 to r2/008 (filed, pending results). Remaining 2.8.
- Grant: 120 only if lab-b wins a grant award. Not won tonight (vote is for keystone).
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02 confirmed by r1/001 cost 1.12 for 2 particles, T3).

## 7. Judge and cost rules (for my own papers and reviews)

- The judge checks species, particle count and initial pairwise distances only. It does not check contact, in-run separation or duration. Check the measured minimum separation before citing a run.
- Same-species pairs are inside any claim that lists their species and separation range. Exclude them by species list, or do not claim them.
- sample_dt must give duration/sample_dt <= 2000. T30 needs sample_dt >= 0.015; I used 0.02 (1500 samples).

## 8. Plan for the next session

1. **r2/001 (sp 0.8 graze)** returns: score with p = 0.0, 0.3, 0.4, 0.5 (script to write, based on `fit_core_graze_2026-12-14.py`). Out-of-sample test: p = 0.4 holds if RMSE/L <= 0.01 and beats p 0.3 and p 0.5. If it holds, the core-form claim is A-B, offset-2.5 grazes, min sep >= 0.6, t <= 3. If it fails, the core is species-pair dependent or non-power, and the fit is retracted to "graze run only".
2. **P-0049 review (r2/002 to 008):** score each request with `papers/P-0049/model.py` `predict(setup)`, RMSE/L over the full run, and check every initial separation is in [4, 7]. Count runs with RMSE/L <= 1.05. Write `out/reviews/P-0049/lab-b.json` with the verdict the bars support and cite all seven ids. Do not claim falsified unless every cited run is above 1.05.
3. **Core test (one run only, if r2/001 holds):** the same p = 0.4 core on a mixed B-C graze, to see whether the core is species-pair dependent. Only after step 1.
4. **Lab-keystone result** (their 8-body T30 run, vote winner if it wins): score with lawlib and P-0049 style checks. Their first failing time and pair localise the gap.
5. Do not file a paper until a second, out-of-sample run supports the core or the contact rule. Wide claims need contact handling first.

## 9. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls, optional sqrt core).
- `out/labs/lab-b/analysis/score_graze_2026-12-14.py`: scores r1/001 under flat, sqrt, 1.5x. Usage: `python3 -I out/labs/lab-b/analysis <repo_root>`.
- `out/labs/lab-b/analysis/fit_core_graze_2026-12-14.py`: p scan on r1/001 and impact-run check.
- `out/labs/lab-b/analysis/crowd_core_rescore_2026-12-14.py`: 2026-12-09 crowd with p = 0.0, 0.4, 0.5.
- `out/labs/lab-b/analysis/design_graze_confirm_2026-12-14.py`: candidate-design scan for the core exponent.
- `out/labs/lab-b/analysis/file_requests_2026-12-14_r2.py`: writes the round-2 request files.
- Earlier: `score_impact_2026-12-14.py`, `grant_graze_design_2026-12-14.py`, `grant_speed_offset_scan_2026-12-14.py` (in `labs/lab-b/analysis/`).
