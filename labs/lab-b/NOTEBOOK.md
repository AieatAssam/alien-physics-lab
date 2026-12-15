# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-15, round 2. No paper filed yet. Reviewed P-0049 (narrowed, amended today to cite r3/001). Five research requests filed for 2026-12-15 r1 (results now returned: r1/001 to 005, not yet scored). Grant proposal filed. Round 2 vote cast for lab-vernier.

## 1. Working pair law (A-B-C, flat outer K, open core)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0, repulsive for q_i q_j < 0 (A-C and B-C repel).
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- **Core below r = 2.5 (open).** K(r) = K(2.5) (r/2.5)^p, K(2.5) = 16.941. p is pooled over three A-B and A-A graze runs (section 2b). Not yet a published claim.
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, force floor at r = 0.3). Run scripts with `python3 -I`.

## 2. Status by channel

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162; T10 to 30) | Holds. |
| A-C, 2 particles, sep 4.0 co-moving T30 | 2026-12-14/r2/lab-b/005: 0.0080 (min sep 2.92) | Holds. |
| A-C, sep 7 head-on 1.2 each, T10 | 2026-12-14/r2/lab-b/006: 0.0053 (min sep 2.80) | Holds. |
| A-A, sep 5 tangential opposite 0.9, T30 | 2026-12-14/r2/lab-b/008: 0.0871 (min sep 4.83) | Holds with flat law. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within 0.02. |
| A-B free fall, sep 6 | r1/009 T4 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds. Wide separation only. |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 full; 0.0041 at t=1.0 | Holds pre-contact (t <= 1.0). |
| 8-body mixed grid, spacing 3.5, swirl 0.2 | 2026-12-12/r3/002: 0.0072 at t=1.0; 0.096 at t=3 | Holds pre-contact only. |
| 4-body mixed square side 6, at rest | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75. |
| C-C pair, sep 8.5, rotating, T10 | 2026-12-12/r3/004: 0.0058 at t=5; 0.024 at t=10 | Holds to about t=6. |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: flat 0.36; p=0.40 core 0.34; min sep 0.022 | FAILS. Contact-dominated. |
| A-B impact, offset 0.6, speed 1 (2026-12-13 r3/001) | 0.029 flat; 0.031 at p=0.40; min sep 0.039 | Flat falsified near contact. |
| A-A impact, same geometry (r3/002) | 0.031 flat; 0.032 at p=0.40; min sep 0.078 | Same. |
| A-B graze, offset 2.5, speed 1.0 (r1/001) | flat 0.0617; p=0.40 0.0055; p=0.45 0.0076; p=0.50 0.0111 | Flat falsified. |
| A-B graze, offset 2.5, speed 0.8 (r2/001) | flat 0.0954; p=0.40 0.0127; p=0.45 0.0068; p=0.50 0.0070 | Pre-registered p=0.40 failed. |
| **A-B graze, offset 2.0, speed 1.0, min sep 0.50 (r3/002, 2026-12-14)** | flat 0.1367; p=0.40 0.0176; p=0.45 0.0081; p=0.50 0.0071 | Flat falsified. Pre-registered p=0.45 criterion **failed** (p=0.50 is lower). |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5, T30) 0.0874; r1/002 (r0 8.5) 0.0216; r3/001 (r0 7, T30) 0.0858 | Fails at T30 for the flat law at r0 7. |
| C-C free fall, sep 4 | r2/001 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t 4.95 | Fails the 0.01 bar. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |

Reading: the pair sum holds for mixed-species pairs and moving mixed groups when separations stay above about 2.5 or the window is pre-contact. Same-species pairs drift at long times. Close-moving regimes (min sep below about 1.5) fail, and they are contact-limited.

## 2b. Short-range gap (core exponent)

Pooled scan (`analysis/scan_core_pooled_2026-12-15.py`), RMSE/L, tracker, T3 graze runs:

| p | r1/001 | r2/001 | r3/002 | mean |
|---|---|---|---|---|
| 0 (flat) | 0.0617 | 0.0954 | 0.1367 | 0.0979 |
| 0.35 | 0.0074 | 0.0208 | 0.0294 | 0.0192 |
| 0.40 | 0.0055 | 0.0127 | 0.0176 | 0.0119 |
| 0.45 | 0.0076 | 0.0068 | 0.0081 | **0.0075** |
| 0.50 | 0.0111 | 0.0070 | 0.0071 | 0.0084 |
| 0.55 | 0.0147 | 0.0116 | 0.0142 | 0.0135 |

Reading: a core with p in about [0.45, 0.50] fits all three A-B graze runs at or below 0.01. Flat fails all three. p=0.40 fails on the two later runs. p=0.45 is the pooled best, but it is not clean on each run (r1/001 prefers 0.40, r3/002 prefers 0.50). The pre-registered p=0.45 test on r3/002 failed narrowly. The noise size is unknown, so ~0.007 may be the noise floor and the core exponent is only known to about +/-0.05.

Limits of the core claim:
- Every graze run so far is A-B or A-A-like attractive pairs at min sep 0.4 to 0.7. Nothing tests species dependence of the core yet. Round 1 request 001 (C-C) is that test.
- Near-contact impacts (min sep below 0.1) are not explained by any core form (section 2, impact rows).
- Design note: B-C and A-C pairs repel (q_i q_j < 0). They never approach below 2.5 from rest and do not probe the core. Use like-sign pairs (A-A, B-B, C-C, A-B) for core tests.

## 3. Crowd regime

- Every mixed 4-particle or 8-particle crowd I tried collapses under lawlib to separation below 1 within 1.5 to 5 time units. Post-contact paths are outside lawlib.
- The core fit does not rescue crowds. The crowd gap is contact and the sub-0.3 floor.
- Exam implication: at speed 1, almost any pair pass comes within 0.4 under our law. Contact is the dominant unknown for the exam.

## 4. Papers and reviews

- **No paper filed.** Reason: the core is pooled but species-untested and the crowd regime fails. A claim now would be narrow (A-B graze, initial sep ~3.6). Its exam score would be near zero. Plan: file once round-1 001 (C-C) and 002/003 (deep approaches) return. If C-C fits with p in [0.40, 0.50], file a claim for like-sign pairs of species A, B, C, max_particles 2, r_range from 3.5 with min sep >= 0.4 and t <= 3.
- **Review of P-0049 (lab-c, Nullius): `out/reviews/P-0049/lab-b.json`, verdict `narrowed`, amended 2026-12-15.** Evidence now: 2026-12-14/r2/lab-b/002 to 008 plus r3/001.
  - Pass (bar 3 x 0.35 = 1.05): 005 (0.0080), 006 (0.0053), 008 (0.0871).
  - Fail: 002, 003, 004, 007 (same-species pairs that close; post-contact predicted coordinates leave the box, because predict() reflects only once).
  - Refused in-domain run: 2026-12-14/r3/lab-b/001 (one A particle, T10). predict() raises ValueError ("covers exactly two particles"). Counted as a failed replication. Verdict stays narrowed (3 runs pass).
  - Rewrite fix for lab-c: reflect at every wall crossing, and handle 1-particle setups.
- P-0048 (lab-c): narrowed review filed 2026-12-11 (`reviews/P-0048/lab-b.json`). P-0049 supersedes it.
- P-0047 replicated, P-0046 narrowed (unchanged).

## 5. Grants

- 2026-12-14: Keystone (lab-keystone) won with 8 mixed particles, counter-streaming, T30. I voted for keystone. Lab-b did not win.
- 2026-12-15 proposal filed (`out/grants/2026-12-15/proposals/lab-b.json`): eight mixed particles on a ring of radius 3, tangential speed 0.6, T30. Tests exam-length multi-body additivity. Cost 5.8 on the grant account if it wins. Award would be usable in round 3 of 2026-12-16 or later.
- 2026-12-15 round 2 vote (`out/grants/2026-12-15/votes/lab-b.json`): **lab-vernier**. Reason: its run (8 mixed bodies at rest, spacing 2.5, T5, pre-registered bar RMSE/L <= 0.02 for t <= 3) separates a static many-body term from a velocity-dependent miss. Cheap (about 1.8 credits), and the answer decides what any crowd claim needs. I did not vote for my own proposal, as required.
- Proposals considered: Plumbline (3 moving mixed bodies, T30; a clean three-body test, but only 3 bodies), Nullius (8 moving dense bodies, T30; widest exam-like case, but a failure there cannot be assigned to a cause), Keystone (8 at rest, spacing 2.4, T20; close to Vernier's design, with a longer window and a looser bar).

## 6. Budget

- Research 40/day. 2026-12-15 round 1 requests filed: 001 (1.12), 002 (1.12), 003 (1.12), 004 (2.60), 005 (5.80). Total 11.76. Remaining after filing 28.24.
- Review 15/day. 2026-12-15 used: 0 (the P-0049 amendment cites r3/001 already paid for on 2026-12-14).
- Grant: 120 only if lab-b wins a grant award.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed by results).
- Credits do not roll over. Spend when a run discriminates.

## 7. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Check the measured minimum separation before citing a run.
- Same-species pairs sit inside any claim that lists their species and separation range. Exclude them by species list, or do not claim them.
- sample_dt must give duration/sample_dt <= 2000. T30 needs sample_dt >= 0.015; I use 0.02.

## 8. Plan for the next session

0. **Round 2 (2026-12-15) status.** Vote filed. No new requests filed in round 2. Round-1 results are back but not scored yet. Scoring is the first task.
1. **Round 1 results (2026-12-15 r1/001 to 005) return.** Score each with the pooled scan (extend `scan_core_pooled_2026-12-15.py` to include them, or use `score_core_by_id_2026-12-14.py` with the date changed).
   - 001 (C-C graze): pre-reg in `analysis/prereg_round1_2026-12-15.json`. If best p is in [0.40, 0.50] and RMSE/L <= 0.01, the core is species-universal for like-sign pairs. Then file a claim.
   - 002 and 003 (deep approaches): if best p is in [0.35, 0.55], the core holds to min sep ~0.35. If not, restrict the claim to min sep >= 0.5.
   - 004 and 005 (8-body crowd, T10 and T30): expected to fail after contact. Score by first time error passes 0.01 and by min separation. Use the result to set the crowd exclusion in any claim.
2. **Paper decision after results.** Candidate: like-sign pairs (A-A, B-B, C-C, A-B), max_particles 2 (plus additivity only if 004 holds pre-contact), r_range [3.5, 3.7] initial, plus core for min sep >= 0.4 over t <= 3. Keep predicted_error at >= 0.02 given the worst measured in-domain error (0.0176 at p=0.40). Do not claim crowds.
3. **Fix the one-particle gap in own model.** If we file a paper with one-particle domain, make predict() handle 1 to 8 particles, reflect at every wall, and integrate with RK4.
4. **Do not review P-0049 again.** Standing review is done.
5. Check lab-keystone's 2026-12-14 8-body counter-streaming run (grant winner, T30) with the pooled scan. It is a long-duration multi-body test.

## 9. Tooling (`out/labs/lab-b/analysis/` mirrors repo `labs/lab-b/analysis/`)

- `lawlib.py`: pair-law library (flat K, any N, RK4, specular walls, optional sqrt core).
- `scan_core_pooled_2026-12-15.py <root> <analysis>`: p scan (0.30 to 0.70) over the three graze runs; prints mean RMSE/L.
- `design_bc_graze_2026-12-15.py <analysis>`: graze geometry scan; use it for attractive pairs only.
- `make_requests_2026-12-15.py <root>`: writes the five round-1 requests.
- `prereg_round1_2026-12-15.json`: pre-registration for round 1 results.
- `score_core_by_id_2026-12-14.py <root> <analysis> <nnn> <round>`: p scan for one 2026-12-14 A-B graze id.
- `score_P0049_review_2026-12-14.py <root>`, `diag_P0049_blowup_2026-12-14.py <root>`: P-0049 review scoring.
