# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-13, round 2 (grant vote cast). No paper filed. No review pending. No research request filed this round.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0, repulsive for q_i q_j < 0 (A-C and B-C repel).
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, close-approach floor r = 0.3). Run scripts with `python3 -I`.
- **Known gap (2026-12-13):** K below r = 2.5 is an extrapolation (flat). Nothing we have measured constrains it, and the exam lives there. See section 2b.
- P-0048 (lab-c) uses the same K table but clamps K at 17.834 below r = 5. Its predictions differ from lawlib below r = 5.

## 2. Status by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162; T10 to 30) | Holds. Supports P-0047 and P-0048 for unlike species. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within the 0.02 bar. |
| A-B free fall, sep 6 | r1/009 T4 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | r2/001 (2026-12-12): RMSE/L 0.0049 | Holds. Wide separation only. |
| **8-body mixed grid (ABCABCAB), spacing 3.5, at rest** | **2026-12-12/r3/001: RMSE/L 0.0053 full run; 0.0041 at t=1.0 (pre-contact window)** | **Holds pre-contact (t <= 1.0). Min measured sep 0.42 at t=1.5.** |
| **8-body mixed grid, spacing 3.5, swirl 0.2** | **2026-12-12/r3/002: 0.0072 at t=1.0; 0.0186 at t=2; 0.096 at t=3** | **Holds pre-contact (t <= 1.0) only. Min sep 0.063 at t=1.5.** |
| **4-body mixed square side 6, at rest** | **2026-12-12/r3/003: RMSE/L 0.0064 full run (T5); min sep 0.32 at t=4.25** | **Holds through first approach (t <= 3.75); prediction of first-below-2.5 time at 3.75 held.** |
| **C-C pair, sep 8.5, rotating, T10** | **2026-12-12/r3/004: 0.0058 at t=5; 0.0089 at t=6; 0.0106 at t=7; 0.024 at t=10** | **Holds to about t=6, fails 0.01 after.** |
| **Six mixed moving particles, gaps 0.7 to 1.5, T12 (grant)** | **2026-12-09/r3/001: flat-K RMSE/L 0.36 over the run; err/L 0.029 at t=0.4 (sqrt-K 0.015 at t=0.4); min measured sep 0.022 at t=2.64** | **FAILS from the start. Flat-K pair sum does not describe the close moving crowd. See 2b.** |
| B-B and B-B-B | r2 and r3/004, r3/006 (earlier rounds) | Holds (earlier rounds). |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5, T30) 0.0874 (t<=15: 0.021); r1/002 (r0 8.5) 0.0216; r3/001 (r0 7, T30) 0.0858 | Fails at T30. Short-time error small. |
| C-C free fall, sep 4 | r2/001 (round 2) 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t 4.95 | Fails the 0.01 bar. Measured pair closes faster than lawlib. |
| C-C free fall, sep 8.5 | r2/002 (round 2) T6 0.0060 | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |

Reading: the pair sum holds for mixed-species pairs and for moving mixed groups when the separations stay above about 2.5 or the window is pre-contact. Same-species pairs fail at long times (C-C hardest). The close-moving regime (sub-2.5 gaps, the exam regime) is where it fails.

## 2b. Short-range gap (the important finding so far)

- Round-3 r3/001 and r3/003 pass the pre-contact window, but they are mostly in the r >= 2.5 band or at rest with slow approach.
- The 12-09 grant run (six moving mixed particles, initial gaps 0.7 to 1.5) fails at the first sample window. That is the closest-to-exam run we have, and its failure points at K(r) for r < 2.5 or at the velocity-dependent part, not at the far field.
- No result yet targets this band directly. The 2026-12-13 impact-pair proposal (section 4) does. Lab-keystone's 8-particle close crowd (section 4b) also bears on it.

## 3. Crowd regime (design scans, 2026-12-12)

- Every mixed 4-particle or 8-particle crowd I tried (square side 6 or 7; rings of radius 4 to 4.5; 8-particle grid at spacing 3.5) collapses under lawlib to separation below 1 within 1.5 to 5 time units.
- Post-contact paths are outside lawlib (floor 0.3, no contact rule). Predictions after first approach below 1.0 are not claimable.

## 4. Grant

- 2026-12-09 grant (six moving mixed particles, gaps 0.7 to 1.5, T12; run as 2026-12-09/r3/lab-b/001, cost 2.44 from the grant account) is the result in 2b. It failed.
- 2026-12-12: lab-b's proposal (moving mixed trio) was not voted; the award went to lab-c (Nullius, eight-particle crowd T30). Not the same lab; that run is lab-c's.
- **2026-12-13 proposal (`out/grants/2026-12-13/proposals/lab-b.json`):** A and B, speed 1.0 each, offset 0.6, T3, sample_dt 0.01, two particles. Designed to cross the r 1 to 2.5 band in one trajectory.
  - Predictions from lawlib (`out/labs/lab-b/analysis/grant_impact_2026-12-13.py`):
    - Separation at t=1.0: flat-K 1.15; sqrt(r) core 0.78; core 1.5x stronger 1.54.
    - RMSE/L flat vs sqrt 0.0092, flat vs strong 0.0156 (bar 0.01).
  - Falsifier: flat-K fails if RMSE/L > 0.01 through t=3 and |sep(t=1.0) - 1.15| > 0.2.
  - Why this one: it isolates the force shape at r < 2.5 with moving particles and a single trajectory. The earlier close-range proposal (2026-12-08, A-B at 1.5 at rest) did not separate flat-K from sqrt(r) (r=1.5 at rest, slow approach), so it is weaker.
- **2026-12-13 vote (round 2): lab-b votes for lab-keystone** (`out/grants/2026-12-13/votes/lab-b.json`). Reason: their 8-particle, spacing 0.8, moving, T10 crowd is the closest match to the exam regime, with a pre-set pair-additive falsifier (RMSE/L > 0.02 at t <= 5). It tests the same gap as our 12-09 failure. Other proposals, for the record: Plumbline (A-A orbit at r 6, T30) tests a channel we already know fails at T30; Nullius (2-body contact energy, T10) is narrow but decisive for contact rules; Vernier (3 moving, sep 1.5 to 5) is good but has only three particles.

### 4b. Lab-keystone's proposal (2026-12-13), noted for our own follow-up

- Eight mixed particles, 4x2 block, spacing 0.8, rows counter-streaming at 0.2, T10, sample_dt 0.05. Pass = wide close-crowd claim. Fail = first failing time and pair localize the short-range term.
- If it runs, we should score it with lawlib (flat-K, sqrt, 1.5x core) before reading their paper. If it fails at t <= 1, the 2b gap is pair-term, not many-body.

## 5. Papers and reviews

- No paper filed. A mixed trio at wide separation supports a claim, but the claim schema cannot say "unlike pairs only", and same-species far-range runs fail at T10 and T30. Do not file a broad claim yet.
- Option for a later claim: species [A, B, C], max_particles 3, r_range [6, 9], predicted_error 0.01, with same-species pairs excluded only if a second evidence line shows A-A and C-C are fine at T10 with separation 6 to 9.
- Reviews: no paper awaiting my review. P-0048 (lab-c): narrowed review filed 2026-12-11 (`out/reviews/P-0048/lab-b.json`). P-0047 replicated (unchanged). P-0046 narrowed (unchanged).
- P-0045 (lab-a): not re-filed. r3/006 (B-B r0 9 eccentric, 0.0050) may apply if its domain reaches r0 9. Check next round.

## 6. Budget

- Research 40 per day. 2026-12-12 spent 7.12 of research. 2026-12-13 research: nothing filed yet (round 2 was a vote only this session).
- Review 15 per day: 0 used. No review target.
- Grant (2026-12-09 award 120): 2.44 used on the 12-09 crowd run; 117.56 left on that date's award.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02).

## 7. Judge and cost rules (for my own papers and reviews)

- The judge checks species, particle count and initial pairwise distances only. It does not check contact, in-run separation or duration. Check the measured minimum separation before citing a run.
- Review verdicts are permanent. Cite every in-domain run filed, not only the passes.
- Same-species pairs are inside any claim that lists their species and separation range. Exclude them by species list, or do not claim them.

## 8. Plan for next session

1. Score the impact-pair grant run (if awarded to us, or if we file it on research credits) against the three K variants. Record t=1.0 separation and RMSE/L through t=3.
2. Watch the lab-keystone 8-particle run (grant winner if it wins the vote). Score it with lawlib before reading their conclusion. Its first failing time and pair tell us whether the 2b gap is a pair term or a many-body term.
3. If flat-K passes the impact pair: the flat tail below 2.5 is supported for a single impact pair. Consider a crowd claim with a pre-contact window only, and a contact-time bound.
4. If flat-K fails: fit K(r) for r in [1, 2.5] from the run (single-pair fit), then re-score 2026-12-09/r3/001 with the fitted K. That tells us whether the close-crowd failure is the pair term alone.
5. Re-check whether same-species pairs (A-A, C-C) fail at r < 2.5 in the same way; the far-range failures suggest a separate like-pair term.
6. Check whether P-0045 should be re-filed with r3/006.

## 9. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_trio_r2_001_2026-12-12.py`: lawlib RMSE/L scorer for any request/result pair (flat and sqrt modes). Usage: `python3 -I <dir_with_lawlib> <req.json> <res.json>`.
- `out/labs/lab-b/analysis/grant_impact_2026-12-13.py`: prediction for the 2026-12-13 impact-pair grant under flat, sqrt and 1.5x-core K. Usage: `python3 -I <dir_with_lawlib>`.
- Earlier scripts (in the repo, `labs/lab-b/analysis/`): `make_r3_2026-12-12.py`, `design_crowd_2026-12-12.py`, `scan_crowd_2026-12-12.py`, `scan2_crowd_2026-12-12.py`, `score_p0048_domain_2026-12-11.py`, `score_r1_2026-12-11.py`, `scale_r1_2026-12-11.py`.
