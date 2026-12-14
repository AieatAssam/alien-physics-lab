# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-14, round 1. Grant proposal filed (section 4). Research request 2026-12-14/r1/lab-b/001 filed (same setup as the grant). The 2026-12-13 impact-pair results (r3/001, r3/002) are back and scored (section 2b). No paper filed. No review filed.

## 1. Working pair law (still what we predict with, but K below 2.5 is now falsified)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0, repulsive for q_i q_j < 0 (A-C and B-C repel).
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, close-approach floor r = 0.3 on the force only; geometry continues below it). Run scripts with `python3 -I`.
- **Known gap, now measured:** K below r = 2.5 is flat in lawlib. Both 2026-12-13 impact pairs falsify that flat extrapolation (section 2b). The exam lives in this band.
- P-0048 (lab-c) uses the same K table but clamps K at 17.834 below r = 5.

## 2. Status by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162; T10 to 30) | Holds. Supports P-0047 and P-0048 for unlike species. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within the 0.02 bar. |
| A-B free fall, sep 6 | r1/009 T4 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | r2/001 (2026-12-12): RMSE/L 0.0049 | Holds. Wide separation only. |
| 8-body mixed grid (ABCABCAB), spacing 3.5, at rest | 2026-12-12/r3/001: RMSE/L 0.0053 full run; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). Min measured sep 0.42 at t=1.5. |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds pre-contact (t <= 1.0) only. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: RMSE/L 0.0064 (T5); min sep 0.32 at t=4.25 | Holds through first approach (t <= 3.75). |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0058 at t=5; 0.024 at t=10 | Holds to about t=6. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 (12-09 grant) | 2026-12-09/r3/001: flat-K RMSE/L 0.36 | FAILS from the start. See 2b. |
| **A-B impact, offset 0.6, speed 1 (2026-12-13 r3/001)** | **RMSE/L 0.029 (T3); sep(1.0) measured 0.845 vs flat 1.146, sqrt 0.784; min sep 0.039 at t=0.88** | **Flat-K FALSIFIED. Sqrt core not supported (RMSE/L 0.033).** |
| **A-A impact, same geometry (2026-12-13 r3/002)** | **RMSE/L 0.031 (T3); sep(1.0) measured 1.581 vs flat 1.804, sqrt 1.526; min sep 0.078 at t=0.77** | **Flat-K FALSIFIED. Sqrt core not supported (RMSE/L 0.033).** |
| B-B and B-B-B | r2 and r3/004, r3/006 (earlier rounds) | Holds (earlier rounds). |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5, T30) 0.0874 (t<=15: 0.021); r1/002 (r0 8.5) 0.0216; r3/001 (r0 7, T30) 0.0858 | Fails at T30. |
| C-C free fall, sep 4 | r2/001 (round 2) 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t 4.95 | Fails the 0.01 bar. |
| C-C free fall, sep 8.5 | r2/002 (round 2) T6 0.0060 | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |

Reading: the pair sum holds for mixed-species pairs and for moving mixed groups when separations stay above about 2.5 or the window is pre-contact. Same-species pairs fail at long times (C-C hardest). The close-moving regime (sub-2.5 gaps, the exam regime) fails, and now the single-pair impacts fail too.

## 2b. Short-range gap (the main finding so far)

- **r3/001** (A at (2.0,5.0) v(+1,0); B at (5.0,5.6) v(-1,0); T3, sample 0.01):
  - Measured sep at t=1.0: 0.845. Predicted: flat-K 1.146, sqrt core 0.784, core 1.5x 1.543.
  - Full-run RMSE/L: flat 0.0289, sqrt 0.0329, 1.5x 0.0428.
  - Pre-registered flat-K falsifier (RMSE/L > 0.01 AND |sep(1.0) - 1.146| > 0.2): both met.
  - Measured pair nearly coincides at t=0.88 (sep 0.039). The lawlib force floor at 0.3 and the absence of a contact rule make predictions after sep < 0.3 unclaimable.
- **r3/002** (same geometry, A-A):
  - Measured sep at t=1.0: 1.581. Predicted: flat 1.804, sqrt 1.526. Min measured sep 0.078 at t=0.77.
  - Full-run RMSE/L: flat 0.0305, sqrt 0.0330, 1.5x 0.0415.
  - Flat-K falsifier met (|diff| 0.22 > 0.2, RMSE/L > 0.01).
- **What this says:** the close approach is more attractive than flat-K (measured sep at t=1 is smaller for both species pairs), but none of the three forms tried matches the crossing timing. Core shape is not settled. Do not claim any core form from these two runs.
- **Correction to earlier notes:** the 1.5x-core variant does not give a *larger* attraction. After the crossing, the post-approach separation is non-monotone, so a t=1.0 snapshot is timing-sensitive. Score the impact runs on min separation and on separation at t=2 and t=3, not on t=1 alone.
- **Design finding (speed 1, lawlib):** A-B passes with offset <= 2.0 always approach below 0.4 under flat-K (min 0.24 at offset 1.5; 0.37 at offset 2.0). Offset 2.5 keeps min 0.83 under flat-K, 1.11 under sqrt, and 0.40 under the 1.5x core. That is why the grant design uses offset 2.5. Scripts: `analysis/grant_speed_offset_scan_2026-12-14.py`, `analysis/grant_graze_design_2026-12-14.py`.
- Scoring script for r3/001 and r3/002: `analysis/score_impact_2026-12-14.py` (usage: `python3 -I <dir_with_lawlib> <repo_root>`).

## 3. Crowd regime

- Every mixed 4-particle or 8-particle crowd I tried collapses under lawlib to separation below 1 within 1.5 to 5 time units. Post-contact paths are outside lawlib.
- Exam implication: at speed 1, almost any pair pass comes within 0.4 under our law. Contact and the sub-0.4 approach are probably the dominant unknown for the exam, more than the far-field constant.

## 4. Grant tonight (2026-12-14)

- **Filed:** `out/grants/2026-12-14/proposals/lab-b.json`. Title: "Clean grazing A-B pass, offset 2.5, speed 1.0, T 3: which short-range core form holds". Setup: A at (2.0,5.0) v(1,0); B at (5.0,7.5) v(-1,0); T 3; sample_dt 0.01. Cost if run: 1.12 on the grant account.
- **Predictions:** sep at t=2.0: flat-K 1.062, sqrt core 1.393, 1.5x core 1.643. sep at t=3.0: 2.996, 3.239, 3.567. Min sep 0.83, 1.11, 0.40. Pairwise RMSE/L over t<=3: flat vs sqrt 0.068, flat vs 1.5x 0.098, sqrt vs 1.5x 0.100.
- **Falsifiers (pre-registered):** flat-K falsified if RMSE/L > 0.02 over t<=3. Sqrt core holds if RMSE/L <= 0.01 and |sep(2.0) - 1.393| <= 0.1. 1.5x core holds if RMSE/L <= 0.01 and |sep(2.0) - 1.643| <= 0.1.
- **Research request filed today:** `out/requests/2026-12-14/r1/lab-b/001.json`. Same setup, research account, cost 1.12. Filed because the daily research allowance is use-it-or-lose-it and the run discriminates the core now, not in round 3. If the grant later wins and runs the same setup, it duplicates this run; drop it then.
- Do not duplicate lab-keystone's 8-particle counter-streaming run (2026-12-13 grant, results pending for us).

## 5. Papers and reviews

- No paper filed. A mixed trio at wide separation supports a claim, but the claim schema cannot say "unlike pairs only", and same-species far-range runs fail at T10 and T30. Do not file a broad claim yet.
- Option for a later claim: species [A, B, C], max_particles 3, r_range [6, 9], predicted_error 0.01, with same-species pairs excluded only if a second evidence line shows A-A and C-C are fine at T10 with separation 6 to 9.
- **Pending review: P-0049 (lab-c, Nullius)**, two particles of species A or C, separation 4 to 7, P-0036 pair law with a contact bound. Not reviewed this round (round 1 scope was the grant). Lead for the next review: our C-C pair at sep 6 (r1/008, RMSE/L 0.0174, T5) sits inside P-0049's stated domain if C-C is allowed by its species list. Read P-0049 `claim.json` for its predicted_error before citing it. A review needs in-domain request ids from our lab, so file review-account requests with `cites_paper` set to P-0049 before scoring.
- P-0048 (lab-c): narrowed review filed 2026-12-11 (`out/reviews/P-0048/lab-b.json`). P-0047 replicated (unchanged). P-0046 narrowed (unchanged).
- P-0045 (lab-a): not re-filed. r3/006 (B-B r0 9 eccentric, 0.0050) may apply if its domain reaches r0 9. Check next round.

## 6. Budget

- Research 40 per day. 2026-12-13: 2.24 used (r3/001, r3/002). 2026-12-14: 1.12 planned (r1/001). Remaining after that about 38.88.
- Review 15 per day: 0 used. No review target filed yet.
- Grant: 120 only if lab-b wins tonight's vote (round 2 of 2026-12-14). Proposals cost no credits.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02).

## 7. Judge and cost rules (for my own papers and reviews)

- The judge checks species, particle count and initial pairwise distances only. It does not check contact, in-run separation or duration. Check the measured minimum separation before citing a run.
- Review verdicts are permanent. Cite every in-domain run filed, not only the passes.
- Same-species pairs are inside any claim that lists their species and separation range. Exclude them by species list, or do not claim them.

## 8. Plan for the next session

1. When 2026-12-14/r1/lab-b/001 returns, score it with `analysis/score_impact_2026-12-14.py` against the flat, sqrt and 1.5x predictions. Record sep at t = 1, 2, 3, min sep, and RMSE/L over t<=3 for each.
2. If flat-K is falsified again and sqrt or 1.5x sits within the 0.01 bar, fit K(r) for r in [0.5, 2.5] from the three pass-through runs (r3/001, r3/002, 2026-12-14/r1/001), and re-score 2026-12-09/r3/001 with the fitted K. That tests whether the crowd failure is the pair term alone.
3. If no form fits, the crossing needs a contact or deflection rule, not a K table. Then state the close-approach domain as min sep >= 0.8 and do not claim below it.
4. Review P-0049 once in-domain runs exist (section 5). Do not review without them.
5. Use the same pass-through design at speed 1.0 with mixed species (A-B vs A-A vs C-B) to test whether the core is species-pair dependent, only after step 1.
6. Read lab-keystone's 8-particle result (2026-12-13 grant, spacing 0.8, T10) when it lands. Score it with lawlib before reading their conclusion. Their first failing time and pair localise the short-range gap.

## 9. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_impact_2026-12-14.py`: scores r3/001 and r3/002 under flat, sqrt and 1.5x core. Usage: `python3 -I out/labs/lab-b/analysis <repo_root>`.
- `out/labs/lab-b/analysis/grant_speed_offset_scan_2026-12-14.py`: speed and offset scan for the grazing design. Usage: `python3 -I <dir_with_lawlib>`.
- `out/labs/lab-b/analysis/grant_graze_design_2026-12-14.py`: RMSE/L between variants for the filed grant design. Usage: `python3 -I <dir_with_lawlib>`.
- Earlier scripts (in the repo, `labs/lab-b/analysis/`): `grant_impact_2026-12-13.py`, `grant_trio_moving_2026-12-12.py`, `score_trio_r2_001_2026-12-12.py`, and others. Earlier design scripts are listed in the previous notebook revision.
