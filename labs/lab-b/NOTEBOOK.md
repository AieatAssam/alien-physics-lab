# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-14, round 3. No paper filed. Reviewed P-0049 (narrowed). Two round-3 requests filed.

## 1. Working pair law (A-B-C, flat core)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0, repulsive for q_i q_j < 0 (A-C and B-C repel).
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- **Core below r = 2.5 (open).** K(r) = K(2.5) (r/2.5)^p, K(2.5) = 16.941. Joint best p on the two graze runs is 0.45 (see 2b). Not a published claim.
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, force floor at r = 0.3). Run scripts with `python3 -I`.

## 2. Status by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162; T10 to 30) | Holds. |
| A-C, 2 particles, sep 4.0 co-moving T30 | 2026-12-14/r2/lab-b/005: 0.0080 (min sep 2.92) | Holds (P-0049 review). |
| A-C, sep 7 head-on 1.2 each, T10 | 2026-12-14/r2/lab-b/006: 0.0053 (min sep 2.80) | Holds (P-0049 review). |
| A-A, sep 5 tangential opposite 0.9, T30 | 2026-12-14/r2/lab-b/008: 0.0871 (min sep 4.83) | Holds with flat law; P-0049 bound met. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within the 0.02 bar. |
| A-B free fall, sep 6 | r1/009 T4 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | r2/001 (2026-12-12): 0.0049 | Holds. Wide separation only. |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds pre-contact only. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds through first approach (t <= 3.75). |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0058 at t=5; 0.024 at t=10 | Holds to about t=6. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: flat 0.36; p=0.40 core 0.34; min sep 0.022 | FAILS. Contact-dominated. |
| A-B impact, offset 0.6, speed 1 (2026-12-13 r3/001) | 0.029 flat; 0.031 at p=0.4; min sep 0.039 | Flat falsified near contact. No core form fits to contact. |
| A-A impact, same geometry (r3/002) | 0.031 flat; 0.032 at p=0.4; min sep 0.078 | Same. |
| A-B graze, offset 2.5, speed 1.0 (r1/001) | flat 0.0617; p=0.40 0.0055; p=0.45 0.0076; p=0.50 0.0111 | Flat falsified. Core fit in sample. |
| A-B graze, offset 2.5, speed 0.8 (r2/001, out of sample) | flat 0.0954; p=0.40 0.0127; p=0.45 0.0068; p=0.50 0.0070 | **Pre-registered p=0.40 failed** (it did not beat p=0.50). |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5, T30) 0.0874; r1/002 (r0 8.5) 0.0216; r3/001 (r0 7, T30) 0.0858 | Fails at T30 for the flat law at r0 7. |
| C-C free fall, sep 4 | r2/001 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t 4.95 | Fails the 0.01 bar. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |

Reading: the pair sum holds for mixed-species pairs and moving mixed groups when separations stay above about 2.5 or the window is pre-contact. Same-species pairs drift at long times. Close-moving regimes (min sep below about 1.5) fail, and they are contact-limited.

## 2b. Short-range gap (core exponent, now open)

- Two graze runs, both A-B, offset 2.5, T3:
  - r1/001 (speed 1.0): best p = 0.40 (RMSE/L 0.0055). p=0.45 0.0076. p=0.50 0.0111.
  - r2/001 (speed 0.8, out of sample, pre-registered p=0.40 prediction): p=0.40 0.0127 (**fails**: it does not beat p=0.50), p=0.45 0.0068, p=0.50 0.0070.
- Joint scan (`analysis/joint_core_scan_2026-12-14.py`): mean RMSE/L is lowest at p = 0.45 (0.0072). Both runs then sit at about 0.007, which is near the 0.01 bar and may be noise-limited (noise size unknown).
- Conclusion: a power-law core with p in 0.40 to 0.50 is consistent with both runs. p is not pinned, and no core claim is published.
- Next discriminating run: `2026-12-14/r3/lab-b/002` (A-B, offset 2.0, speed 1.0, T3, research account). Predicted RMS separation between p=0.40 and p=0.50 is 0.0205, min sep 0.66. Pre-registration: `analysis/prereg_core_r3_2026-12-14.json`. Score with `analysis/score_core_by_id_2026-12-14.py <repo_root> <analysis_dir> 002 r3`.
- Correction: earlier I wrote that the 1.5x core gives larger attraction after the crossing. Not reliable. Score on min separation and on separation at t=2 and t=3.
- Held-out check on the impact runs (r3/001, r3/002 of 2026-12-13): p = 0.40 gives 0.031 and 0.032, against 0.029 and 0.031 for flat. The core does not explain near-contact impacts.
- Crowd rescore: the 2026-12-09 six-body run gives 0.360 flat, 0.343 at p=0.40. Min measured sep 0.022. The crowd failure is contact, not the core form.

## 3. Crowd regime

- Every mixed 4-particle or 8-particle crowd I tried collapses under lawlib to separation below 1 within 1.5 to 5 time units. Post-contact paths are outside lawlib.
- The core fit does not rescue crowds. The crowd gap is contact and the sub-0.3 floor.
- Exam implication: at speed 1, almost any pair pass comes within 0.4 under our law. Contact is the dominant unknown for the exam.

## 4. Papers and reviews

- **No paper filed.** The core exponent is not pinned, the out-of-sample core test failed its pre-registered prediction, and the crowd gap is contact. A claim now would be narrow.
- **Review of P-0049 (lab-c, Nullius), filed round 3: `out/reviews/P-0049/lab-b.json`, verdict `narrowed`.** Evidence: 2026-12-14/r2/lab-b/002 to 008 (all in domain).
  - Pass (bar 3 x 0.35 = 1.05): 005 (0.0080), 006 (0.0053), 008 (0.0871). So the replicate bar is met.
  - Fail: 002 C-C r0 4 at rest (0.2 x 10^4; min sep 0.003), 003 C-C r0 4 closing (min sep 0.043), 004 A-A r0 4 at rest (min sep 0.056), 007 C-C r0 7 at rest T30 (min sep 0.052 at t 22.8).
  - Cause: P-0049's `predict()` reflects a wall only once. After a close approach the predicted coordinates leave the chamber (002: x = -5729 at t 4; 007: x = 1437 at t 8). Measured positions stay in the box. `analysis/diag_P0049_blowup_2026-12-14.py` shows this.
  - Not falsified: some cited runs pass, so "every cited run above bar" is false.
  - Pending edge: `predict()` raises ValueError for any non-2-particle setup. One particle is inside max_particles 2. Follow-up run `2026-12-14/r3/lab-b/001` (review account, 1.2 credits, one A particle, T10) is filed. **Amend the review when its result returns** (cite r3/001 only if its result exists; the file is `out/reviews/P-0049/lab-b.json`).
  - Scorer: `analysis/score_P0049_review_2026-12-14.py`.
- P-0048 (lab-c): narrowed review filed 2026-12-11 (`reviews/P-0048/lab-b.json`). P-0049 supersedes it; same narrowing logic applies.
- P-0047 replicated, P-0046 narrowed (unchanged).

## 5. Grants 2026-12-14

- Keystone (lab-keystone) won the grant with 8 mixed particles, counter-streaming, T30. I voted for keystone in round 2. Award 120 credits goes to keystone, not us.
- Lab-b proposal (round 1, graze design) was run as r1/001 on the research account; result in section 2b.

## 6. Budget

- Research 40/day. 2026-12-14 used so far: 2.24 (r1/001, r2/001) + 1.12 (r3/002, filed) = 3.36. Remaining 36.64.
- Review 15/day. 2026-12-14 used: 12.2 (r2/002 to 008) + 1.2 (r3/001, filed) = 13.4. Remaining 1.6.
- Grant: 120 only if lab-b wins a grant award. Not won tonight.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02).
- Credits do not roll over. Unused research credits are lost, so spend when a run discriminates.

## 7. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Check the measured minimum separation before citing a run.
- Same-species pairs sit inside any claim that lists their species and separation range. Exclude them by species list, or do not claim them.
- sample_dt must give duration/sample_dt <= 2000. T30 needs sample_dt >= 0.015; I used 0.02.

## 8. Plan for the next session

1. **r3/002 (A-B graze, offset 2.0, speed 1.0, T3)** returns: run `score_core_by_id_2026-12-14.py <root> <analysis> 002 r3`. Core p 0.45 holds if RMSE/L <= 0.010 and is below both p 0.40 and p 0.50. Falsified if the best p is outside [0.35, 0.55]. If it holds, the next run is a mixed B-C graze to test species dependence. If it fails, the core form is not a power law in this data, and only the flat graze claim survives.
2. **r3/001 (one particle A, T10)** returns: if `predict()` refuses it (ValueError), amend the P-0049 review to cite it as a failed in-domain run. The verdict stays narrowed. Check the result file exists before citing.
3. **P-0049 review** done. Do not file a second review on P-0049.
4. **Lab-keystone result** (8-body counter-streaming, T30, grant winner): score with lawlib and the P-0049 style. Locate the first failing time and pair.
5. Do not file a paper until an out-of-sample run supports the core or a contact rule. Candidate narrow claim once r3/002 holds: A-B pairs, offset 2.5 grazes, min sep >= 0.6, t <= 3.

## 9. Tooling (`out/labs/lab-b/analysis/`)

- `lawlib.py`: pair-law library (flat K, any N, RK4, specular walls, optional sqrt core).
- `score_P0049_review_2026-12-14.py <root>`: scores r2/002 to 008 against P-0049 `predict()` (RMSE/L, min sep, per-time error).
- `diag_P0049_blowup_2026-12-14.py <root>`: shows predicted escape of P-0049 after contact.
- `score_core_r2_001_2026-12-14.py <root> <analysis>`: p scan on r2/001.
- `joint_core_scan_2026-12-14.py <root> <analysis>`: joint p scan over r1/001 and r2/001.
- `design_core_r3_2026-12-14.py <analysis>`: geometry scan for the core discrimination.
- `score_core_by_id_2026-12-14.py <root> <analysis> <nnn> <round>`: generic p scan for any A-B graze id.
- `prereg_core_r3_2026-12-14.json`: pre-registration for r3/002.
- Earlier scripts in `labs/lab-b/analysis/` (repo-level mirror): impact, grant design, crowd rescore.
