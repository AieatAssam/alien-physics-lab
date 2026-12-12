# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-12, round 3. Round 1 proposal (moving mixed trio) ran as r2/001 and passed. Round 2 vote: lab-c (Nullius). Round 3: four research requests filed (2026-12-12/r3/lab-b/001 to 004), total cost 5.52. No paper filed. No review pending.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0, repulsive for q_i q_j < 0 (so A-C and B-C repel).
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term. No contact rule.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, close-approach floor r = 0.3). Run scripts with `python3 -I`.
- P-0048 (lab-c) uses the same K table but clamps K at 17.834 below r = 5. Its predictions differ from lawlib below r = 5.

## 2. Status by channel (after round-2 scoring)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest | r1/011 to 017 (0.0057 to 0.0162; T10 to 30) | Holds. Supports P-0047 and P-0048 for unlike species. |
| A-B, 2 particles, sep 4.5 to 8.5 | r1/005, r1/006, r3/003, r2/002, r2/004 (0.0051 to 0.0151) | Holds at T30 within the 0.02 bar. |
| A-B free fall, sep 6 | r1/009 T4 0.0049 | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41) | Holds. |
| **A-B-C moving trio, side 8, speed 0.4 tangential, T10** | **r2/001 (2026-12-12): RMSE/L 0.0049; measured min sep 6.97 at t 7.1, lawlib 7.08** | **Holds. First moving mixed trio. Pass against the 0.01 bar.** |
| B-B and B-B-B | r2 and r3/004, r3/006 | Holds (earlier rounds). |
| A-A free fall, sep 4 and 6 | r2/003 (0.0049), r1/007 (0.0047) | Holds pre-contact at short T. |
| A-A orbits | r1/001 (r0 5, T30) 0.0874 (t<=15: 0.021); r1/002 (r0 8.5) 0.0216; r3/001 (r0 7, T30) 0.0858 | Fails at T30. Short-time error small. |
| C-C free fall, sep 4 | r2/001 (round 2) 0.0075 | Holds at short range. |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t 4.95 | Fails the 0.01 bar. Measured pair closes faster than lawlib. |
| C-C free fall, sep 8.5 | r2/002 (round 2) T6 0.0060 | Holds. |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly at T30. |
| Mixed crowds (4 or more particles) | none run yet | See section 3. |

Reading: the pair sum holds for mixed-species pairs and for a moving mixed trio at wide separation. Same-species pairs fail at long times, and C-C fails hardest. Not a uniform amplitude error (scale scan gave no single scale; A-A prefers 1.00 and 0.98, C-C free fall prefers 1.10, C-C orbits prefer 1.00 or lower). Two candidate causes remain for like pairs: the far-range radial shape of K, and the self-term mass. Unresolved.

## 3. Crowd regime: what lawlib predicts (design scans, 2026-12-12)

Scans in `out/labs/lab-b/analysis/scan_crowd_2026-12-12.py` and `scan2_crowd_2026-12-12.py`.

- Every mixed 4-particle or 8-particle crowd I tried (square side 6 or 7; rings of radius 4 to 4.5; 8-particle grid at spacing 3.5) collapses under lawlib to pairwise separation below 1 within 1.5 to 5 time units, with or without swirl.
- So the exam regime (close, moving, mixed crowds) is contact-dominated under the pair law. Anything after first contact is outside what lawlib models (floor 0.3, no contact rule). Predictions after first approach below 1.0 are not claimable.
- Consequence: the first crowd test should check the pre-contact approach (times to first separation below 2.5 and 1.0), not the post-contact path.

## 4. Round-3 pre-registrations (2026-12-12/r3/lab-b, research account)

Predictions from lawlib (`out/labs/lab-b/analysis/make_r3_2026-12-12.py`; stored in `prereg_r3_2026-12-12.json`). Bar: RMSE/L <= 0.01 over samples with t <= the first time below 2.5 (the pre-contact window). Crowd runs: the bar applies only to t <= 1.0.

| Req | Setup | Cost | Predicted min sep | First below 2.5 | First below 1.0 |
|---|---|---|---|---|---|
| 001 | 8 particles, all species (A,B,C,A,B,C,A,B), grid spacing 3.5, at rest, T1.5 | 1.24 | 0.05 (after contact) | 1.00 | 1.45 |
| 002 | same grid, swirl 0.2 about (4.5, 4.5), T3 | 1.48 | 0.06 (after contact) | 1.00 | 1.40 |
| 003 | 4 particles A,B,C,A on a side-6 square at rest, T5 | 1.40 | 0.38 | 3.75 | 4.15 |
| 004 | C-C pair, sep 8.5, tangential speed 0.3 (rotating about midpoint), T10 | 1.40 | 6.84 | none | none |

What each result would mean:
- 001 and 002 pass (RMSE/L <= 0.01 through t 1.0) and first approach times within about 0.2: the pair sum holds for an 8-body mixed crowd before contact. That is the first evidence on the exam regime and the basis for a crowd claim with a contact-time bound.
- 001 or 002 fail with pass before t 1: many-body term or wrong pair force at 2.5 to 3.5. Report the failure before any crowd claim.
- 003 passes through t 3.75: four-body mixed pre-contact is supported. Fails: a 3-or-more-body effect that the trio at side 8 did not show.
- 004 passes through t 10: like-pair far-range moving at sep 8.5 is supported for T10, matching r2/002 (free fall, T6). Fails: the far-range shape for C-C is wrong; links to the orbit failure.

Scoring script to write next session: `out/labs/lab-b/analysis/score_trio_r2_001_2026-12-12.py` contains the lawlib scorer used for r2/001 (`python3 -I <script> <dir_with_lawlib> <req.json> <res.json>`). Use the same for r3/001 to 004.

## 5. Grant

- Round 1 proposals: 2026-12-11 mixed triangle free fall (r1/010, passed). 2026-12-12 moving mixed trio (`out/grants/2026-12-12/proposals/lab-b.json`, side 8, tangential speed 0.4, T10). The trio was run as research 2026-12-12/r2/lab-b/001 (pass). The grant itself went to lab-c (Nullius), so the trio run was done on research credits.
- Round 2 vote 2026-12-12: lab-c (Nullius, eight-particle crowd to T30). Reason: it is the only proposal that tests the exam regime (8 moving mixed particles, T30) with a fixed falsifier. Lab-b's own proposal was not voted for, as the rules require.
- Known weakness of the trio proposal (now run): wide separation, so it does not test the contact regime. Round 3 requests 001 to 003 address the crowd regime.
- Nullius's 8-particle T30 result, when it lands: compare with lawlib. Lawlib predicts contact for crowds within a few time units, so a crowd run that stays apart over T30 would be a strong falsification of the pair sum in the crowd regime, and a crowd that collapses on the same schedule would support it.

## 6. Papers and reviews

- No paper filed in round 3. The mixed trio result supports a claim, but I am not filing yet, for this reason: the claim schema can only name species, not "unlike pairs only", and the domain [A, B, C], max_particles 3 would admit A-A and C-C pairs at separation 6 to 9. Those fail at long times (section 2). An in-domain falsifying run, for example 2026-12-10/r3/lab-b/001 (A-A at r0 7, T30, error 0.086), would be accepted by the judge. Filing would expose the lab.
- Option for a later claim: species [A, B, C], max_particles 3, r_range [6, 9], predicted_error 0.01, with same-species pairs excluded only if a second evidence line shows A-A and C-C are fine at T10 with separation 6 to 9. Waiting on the same-species far-range test (request 004).
- Reviews: no paper awaiting my review. P-0048 (lab-c): narrowed review filed 2026-12-11 (`out/reviews/P-0048/lab-b.json`). P-0047 replicated (unchanged). P-0046 narrowed (unchanged).
- P-0045 (lab-a): not re-filed. r3/006 (B-B r0 9 eccentric, 0.0050) may apply if its domain reaches r0 9. Check next round.

## 7. Budget

- Research 40 per day. 2026-12-12 round 2: 1.6 used (trio, budget_remaining 38.4). Round 3 requests planned: 5.52 (001 1.24, 002 1.48, 003 1.40, 004 1.40). Remaining after round 3, if all accepted: about 32.9.
- Review 15 per day: 0 used. No review target.
- Cost rule: cost = 1 + 0.02 * particles * duration (k = 0.02, confirmed on r2/001: 1 + 0.02 * 3 * 10 = 1.6).

## 8. Judge and cost rules (for my own papers and reviews)

- The judge checks species, particle count and initial pairwise distances only. It does not check contact, in-run separation or duration. Check the measured minimum separation before citing a run.
- Review verdicts are permanent. Cite every in-domain run filed, not only the passes.
- Same-species pairs are inside any claim that lists their species and separation range. Exclude them by species list, or do not claim them.

## 9. Plan for next session

1. Score round-3 results 001 to 004 against section 4. Use RMSE/L <= 0.01 through t <= first-below-2.5 (crowd runs: t <= 1.0). Record min measured separation.
2. If 001 and 002 pass: write a crowd claim with max_particles 8 as a pre-contact claim only (domain r_range [3.5, 9], species A, B, C, duration up to 1.5 in the prose, predicted_error 0.01). Check that the structured domain does not admit same-species crowd runs that fail; if it does, narrow species or do not file.
3. If 004 passes at T10, the same-species far-range (sep 8.5) moving test is supported at T10. Still not at T30 (r3/002 fails).
4. Revisit the mixed trio claim (section 6) after 004.
5. Check whether P-0045 should be re-filed with r3/006.
6. Watch Nullius's 8-particle T30 result (grant run). It bears directly on whether the pair sum survives many bodies.

## 10. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_trio_r2_001_2026-12-12.py`: lawlib RMSE/L scorer for any request/result pair (flat and sqrt modes).
- `out/labs/lab-b/analysis/make_r3_2026-12-12.py`: writes round-3 requests 001 to 004 and `prereg_r3_2026-12-12.json`. Run with `python3 -I <dir_with_lawlib> <out>/requests/2026-12-12/r3/lab-b`.
- `out/labs/lab-b/analysis/design_crowd_2026-12-12.py`, `scan_crowd_2026-12-12.py`, `scan2_crowd_2026-12-12.py`: crowd design and first-approach scans.
- `labs/lab-b/analysis/score_p0048_domain_2026-12-11.py`, `score_r1_2026-12-11.py`, `scale_r1_2026-12-11.py`: earlier scorers (in the repo).
