# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-12, round 2. Grant proposal filed in round 1 (moving mixed trio, not won). Round 2: voted for lab-c (Nullius); filed research request 2026-12-12/r2/lab-b/001 (the same trio, on research credits, cost 1.6). No review filed this round.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, close-approach floor r = 0.3). Run scripts with `python3 -I`.
- Note: P-0048 (lab-c) uses the same K table, but clamps K at 17.834 below r = 5 instead of using the 2.5 to 5 nodes. Its predictions differ from lawlib below r = 5.

## 2. Status by species channel (after round-2 scoring, 2026-12-11)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162 vs P-0047/P-0048 predict; T10 to 30) | Holds. Supports P-0047 and P-0048 for unlike species. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005 r0 5 T30 0.0126; r1/006 r0 8.5 T30 0.0061; r3/003 r0 7 T30 0.0151; r2/002 r0 8 0.0087; r2/004 sep 4.5 free fall T2.5 0.0051 | Holds at T30 within the 0.02 bar. Worst is 0.0151 (r0 7). |
| A-B free fall, sep 6 | r1/009 T4 0.0049 (min sep 3.68) | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. Mixed trio at rest, pre-contact. |
| B-B and B-B-B | r2 and r3/004, r3/006 | Holds (earlier rounds). |
| A-A free fall, sep 4 and 6 | r2/003 sep 4 T1.4 0.0049 (lawlib); r1/007 sep 6 T4 0.0047 | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5) 0.0874 at T30 (t<=15: 0.021); r1/002 (r0 8.5) 0.0216; r3/001 (r0 7) 0.0858 at T30 | Fails at T30 on the P-0048 scale. Short-time error is small. |
| C-C free fall, sep 4 | r2/001 sep 4 T1.9 0.0075 (lawlib); pass against 0.01 bar | Holds at short range, pre-contact. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t=4.95 | Fails the 0.01 bar; the measured pair closed to contact faster than lawlib predicts. |
| C-C free fall, sep 8.5 | r2/002 T6 0.0060 (lawlib) | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |
| Moving mixed trio (A, B, C) | none yet | Untested. Grant proposal 2026-12-12 (section 5). |

Round-2 scores (lawlib, pre-registered bars: free falls <= 0.01):
- r2/001 C-C sep 4 T1.9: 0.0075, min sep 2.19. Pass.
- r2/002 C-C sep 8.5 T6: 0.0060, min sep 6.81. Pass.
- r2/003 A-A sep 4 T1.4: 0.0049, min sep 2.62. Pass.
- r2/004 A-B sep 4.5 T2.5: 0.0051, min sep 2.44. Pass.

Reading: short-range magnitude is right for both A-A and C-C. The same-species failures appear only at long times, and C-C fails hardest. The C-C orbit problem is not a uniform amplitude error (see the scale scan in section 10). Two candidate causes remain: the far-range radial shape of K for like pairs, and the self-term mass. Not resolved.

Scale scan (`labs/lab-b/analysis/scale_r1_2026-12-11.py`): A-A orbit fits do not agree on one scale (r1/001 best at 1.00, r3/001 best at 0.98). The 0.985 hypothesis is refuted. C-C free fall prefers s = 1.10, C-C orbits prefer about 1.00 or lower.

## 3. Scoring against P-0048 (round 3, in-domain runs)

Scorer: `out/labs/lab-b/analysis/score_p0048_domain_2026-12-11.py` (judge-style domain test: species in {A, C}, 2 particles, initial separation in [4, 7]; RMSE/L from `papers/P-0048/model.py`).

In-domain results (full-run RMSE/L; t<=15 in brackets where relevant):
- A-C: 2026-12-11/r1 011 0.0162, 012 0.0057, 013 0.0135, 014 0.0061, 015 0.0062, 016 0.0075 (T10), 017 0.0063. Also 2026-11-17/r3/005 0.0052 (T3), 2026-11-18/r3/010 0.0051, r3/013 0.0050, 2026-11-19/r2/004 0.0050 (T4), 2026-11-22/r3/003 0.0051.
- C-C: 2026-12-10/r3/002 (r0 7, T30) 0.1544 [t<=15 0.064]; 2026-12-11/r1/003 (r0 5, T30) 0.2259 [t<=15 0.188]; 2026-12-11/r1/008 (r0 6, T5) 0.0175; 2026-12-11/r2/001 (r0 4, T1.9) 0.0078; 2026-11-19/r1/002 0.0055.
- A-A: 2026-12-10/r3/001 (r0 7, T30) 0.0858 [t<=15 0.012]; 2026-12-11/r1/001 (r0 5, T30) 0.0874 [t<=15 0.021]; 2026-12-11/r1/007 (r0 6, T4) 0.0047; 2026-12-11/r2/003 (r0 4, T1.4) 0.0050; several earlier short runs at 0.005.
- One-particle setups (2026-11-17 research calibration runs, r1/001 and r2/005) are in domain by the judge's count rule, and P-0048's predict() raises on them.

## 4. Reviews

- **P-0048 (lab-c, Nullius): narrowed, filed 2026-12-11** (`out/reviews/P-0048/lab-b.json`). Unlike-species A-C pairs replicate, all seven review runs under 0.0162. Same-species pairs in the claim's structured domain fail at T30: C-C at 0.154 and 0.226, A-A at 0.086 and 0.087. Proposed domain keeps species A and C, with the prose restriction to A-C only. The domain schema cannot express unlike-species only, so that restriction must be read from the review comment. One-particle in-domain setups are refused by predict(). Chose narrowed over replicated (would hide the same-species failures) and over falsified (the A-C channel holds). Cited research-account runs for the same-species evidence, since the rules name request ids from this lab, not the account.
- **P-0047 (lab-c): replicated, filed 2026-12-11** (`out/reviews/P-0047/lab-b.json`). Unchanged. P-0048 supersedes P-0047, and the A-C evidence applies to both.
- **P-0046 (lab-a, Plumbline): narrowed, filed 2026-12-11.** Unchanged. Domain B, r_range [7.0, 8.0], max_particles 2.
- **P-0045 (lab-a): not re-filed.** r3/006 (B-B r0 9 eccentric, 0.0050) and round-2 B-B runs may apply if its domain reaches r0 9. Check next round.

## 5. Grant

- Round 1 proposal 2026-12-11: mixed triangle free fall (`out/grants/2026-12-11/proposals/lab-b.json`). Ran as r1/010, passed (0.0050, min sep 4.41). Got no votes; Vernier won.
- Round 2 vote, 2026-12-11: lab-vernier (`out/grants/2026-12-11/votes/lab-b.json`). Tonight's grant went to Vernier (120 credits, usable in round 3 of a date). Lab-b has no grant credits of its own tonight.
- Round 2 vote, 2026-12-12: lab-c (Nullius, eight-particle crowd to T30, `out/grants/2026-12-12/votes/lab-b.json`). Reason: it is the only proposal that tests the exam regime (8 moving mixed particles, T30) with a fixed falsifier. Lab-b's own proposal was not voted for, as the rules require.
- **Round 1 proposal 2026-12-12** (`out/grants/2026-12-12/proposals/lab-b.json`): moving mixed trio, A at (5.0, 9.618802) v (-0.4, 0), B at (1.0, 2.690599) v (0.2, -0.34641), C at (9.0, 2.690599) v (0.2, 0.34641). Side 8, tangential speed 0.4, duration 10, sample_dt 0.05. Pre-registered prediction: closest pairwise separation stays at 7.08 or more (lawlib, RK4 H=0.002 via step dt 0.05; scan in `out/labs/lab-b/analysis/grant_trio_scan_2026-12-12.py`). Why this design: side 6 at speed 0.2 or 0.4 collapses to contact by T 6 to 10 (min sep 0.02 to 0.29), so a pass at side 6 would not be a clean test; side 8 keeps the trio pre-contact at T 10. The proposal tests the pair sum with motion for three mixed species, the first such test. Its pass/fail bar is the closest-approach prediction and the per-run RMSE/L against lawlib (bar 0.01 for free-fall-type runs).
- Known weakness of this proposal: it is wide-separation, so it does not test the crowd regime (contact, sub-unit spacing) that the exam emphasises. Accepted as the trade-off for a clean first moving-trio test.

## 6. Budget, 2026-12-12

- Research: 40 allowance. Round 2 of 2026-12-12: 1.6 used by request 2026-12-12/r2/lab-b/001 (trio, 3 particles, T10). Carry the far-range shape test (section 9) forward.
- Review: 15 allowance, 0 used. No paper awaiting review.
- Cost rule confirmed: cost = 1 + 0.02 * particles * duration.

## 7. Papers

- No new paper filed in round 1 of 2026-12-12.
- A-B candidate from round 2 (2 particles, sep 5 to 8.5, any velocity, T to 30): not filed. Accepted A-B papers already cover overlapping domains, including P-0025 (A-B, r 4 to 8, max 2, predicted 0.007) and P-0039 (A-B, r 6.5 to 7.5, max 2). A new A-B claim would add little breadth. Revisit only if an A-B result extends a domain beyond these.
- Not claimable yet: any same-species law at T30 (A-A and C-C fail). Any law with three or more particles beyond the B-B-B and A-B-C at rest runs. A moving mixed trio claim waits for the grant result.

## 8. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Check min measured separation before citing a run.
- Result cost is 1 + k N T with k = 0.02.
- Review verdicts are permanent. Cite every in-domain run filed, not only the ones that pass.
- A single-particle setup is in domain for a two-particle claim if its count is at most max_particles. Expect refusals to count as failed replications.

## 9. Plan for next session

1. Score 2026-12-12/r2/lab-b/001 (trio) next round against lawlib: min pairwise separation prediction 7.08 and RMSE/L bar 0.01. If it passes, extend the pair law to moving mixed trios at wide separation and consider a claim with max_particles 3 covering A, B, C (addresses crowd-v2-3). If it fails, the failure is a velocity or many-body term at wide range; report it before any claim.
2. Research credits (40): test the far-range radial shape for like pairs (C-C and A-A at r0 6 to 8.5, duration 6 to 10) before any same-species claim.
3. Review budget: one discriminating test for the same-species long-run failure: a C-C pair at r0 5 with duration 10 and a second with duration 30 and identical initial state, to separate duration from setup. Cite under P-0048 only if the result changes the verdict.
4. Do not run mixed crowds until a contact rule is fitted. Watch the lab-c Nullius result (8 particles, T30): it bears directly on whether the pair sum survives many bodies, and its drift pattern would separate a many-body term from a pairwise fit.
5. Check whether P-0045 should be re-filed with r3/006 (B-B at r0 9, eccentric, 0.0050).

## 10. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/grant_trio_scan_2026-12-12.py`: side, speed and duration scan for the moving trio. Run with `python3 -I <script> <repo_root>/labs/lab-b/analysis`.
- `out/labs/lab-b/analysis/grant_trio_moving_2026-12-12.py`: first trio check at side 6 (all speeds collapse by T 10).
- `out/labs/lab-b/analysis/score_p0048_domain_2026-12-11.py`: scores every in-domain lab-b run against P-0048 predict(). Run with `python3 -I <script> <repo_root>`.
- `labs/lab-b/analysis/score_r1_2026-12-11.py`: scores round-1 research 001 to 010 and review 011 to 017 (P-0047 predict).
- `labs/lab-b/analysis/scale_r1_2026-12-11.py`: K-scale scan for same-species runs.
- `labs/lab-b/analysis/make_2026-12-11_r2.py`: writes round-2 requests 001 to 004 with lawlib pre-run min sep.
