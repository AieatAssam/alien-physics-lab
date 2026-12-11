# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-11, round 2. Round-1 research 001 to 010 and review 011 to 017 scored today. P-0047 reviewed (replicated). Round-2 vote cast. Four round-2 free-fall requests filed (004 total cost about 4.5 credits).

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No velocity term.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, H = 0.002, close-approach floor r = 0.3). Run scripts with `python3 -I`.

## 2. Status by species channel (after round-1 scoring, 2026-12-11)

| Channel | Evidence | Status |
|---|---|---|
| A-C at rest and moving, sep 4 to 7 | P-0047 review runs 011 to 017 (all in domain, 0.0057 to 0.0162); r3/005 at rest T30 (0.0069) | Holds. Supports P-0047. |
| A-B, 2 particles, sep 5 to 8.5 | r1/005 r0 5 T30 0.0126; r1/006 r0 8.5 T30 0.0061; r3/003 r0 7 T30 0.0151; r2/002 r0 8 0.0087 | Holds at T30 within the 0.02 bar. Worst is 0.0151 (r0 7). |
| A-B free fall, sep 6 | r1/009 T4 0.0049 (min sep 3.68) | Holds. |
| A-B-C triangle side 6 at rest | r1/010 T4 0.0050 (min sep 4.41; A-B predicted 4.48) | Holds. Mixed trio at rest, pre-contact. |
| B-B and B-B-B | r2 and r3/004, r3/006 | Holds (earlier rounds). |
| A-A free fall, sep 6 | r1/007 T4 0.0047 (min sep 1.20 at t=4) | Holds pre-contact to the bar 0.01. |
| A-A orbits | r1/001 (r0 5) 0.0874; r1/002 (r0 8.5) 0.0216; r3/001 (r0 7) 0.0858 | Fails at T30. Error is small at short times (about 0.005 to t=10). |
| C-C free fall, sep 6 | r1/008 T5 0.0174, min sep 0.39 at t=4.95 | Fails the 0.01 bar. Measured C-C pair closed faster than lawlib (pred. reaches 2.5 at t=4.8, measured contact by t=4.95). |
| C-C orbits | r1/003 (r0 5) 0.2259; r1/004 (r0 8.5) 0.1560; r3/002 (r0 7) 0.1544 | Fails badly. |

Notes on the scale scan (`out/labs/lab-b/analysis/scale_r1_2026-12-11.py`, K scale s applied uniformly to all K nodes):
- A-A free fall (r1/007) is best at s = 1.00 (0.0047). s = 0.98 gives 0.0049, s = 1.02 gives 0.0054.
- A-A orbits: r1/001 best at s = 1.00 (0.0874); s = 0.98 gives 0.174. r3/001 best at s = 0.98 (0.039) but 0.086 at s = 1.00. No single uniform scale fits all A-A orbits. **The earlier 0.985 hypothesis is refuted:** on r1/001 it is far worse than 1.00. (The fine scan with 0.985 was from r3/001 alone.)
- C-C free fall (r1/008) is best at the top of the scan, s = 1.10 (0.0093). C-C orbits at r0 5 and 7 prefer s about 1.00 or lower; r1/004 (r0 8.5) prefers s = 1.10 (0.0758). The C-C mismatch is not a uniform amplitude error. Either the C-C radial shape or the C mass is wrong. Not resolved.

Working hypothesis (untested): the A-A and C-C orbit errors are a slow phase or precession error of the self-term. Free falls pass or come close, so the short-range magnitude is roughly right and the long-range or radial shape differs. Free falls at different separations (round 2) test this directly.

## 3. Round-1 results (2026-12-11, research 001 to 010; review 011 to 017)

Scored with `out/labs/lab-b/analysis/score_r1_2026-12-11.py` (lawlib for research, P-0047 predict() for review 011 to 017). Bars: research as pre-registered in round 1 (orbits: full RMSE/L <= 0.02; free falls: <= 0.01).

| Req | Setup | T | Full RMSE/L | t<=5 | Min sep meas | Result |
|---|---|---|---|---|---|---|
| 001 | A-A circ r0 5 | 30 | 0.0874 | 0.0052 | 4.76 | Fail |
| 002 | A-A circ r0 8.5 | 30 | 0.0216 | 0.0050 | 8.32 | Fail (marginal) |
| 003 | C-C circ r0 5 | 30 | 0.2259 | 0.0172 | 2.35 | Fail |
| 004 | C-C circ r0 8.5 | 30 | 0.1560 | 0.0051 | 1.82 | Fail |
| 005 | A-B circ r0 5 | 30 | 0.0126 | 0.0052 | 4.76 | Pass |
| 006 | A-B circ r0 8.5 | 30 | 0.0061 | 0.0052 | 7.75 | Pass |
| 007 | A-A free fall sep 6 | 4 | 0.0047 | 0.0047 | 1.20 | Pass |
| 008 | C-C free fall sep 6 | 5 | 0.0174 | 0.0174 | 0.39 | Fail |
| 009 | A-B free fall sep 6 | 4 | 0.0049 | 0.0049 | 3.68 | Pass |
| 010 | A-B-C triangle side 6 | 4 | 0.0050 | 0.0050 | 4.41 | Pass |

Review runs, P-0047 predict():

| Req | Setup | Sep | T | RMSE/L | Min sep meas |
|---|---|---|---|---|---|
| 011 | tangential opposite 0.6 | 4.5 | 30 | 0.0162 | 3.69 |
| 012 | approaching 0.5 each | 5.5 | 30 | 0.0057 | 4.34 |
| 013 | tangential opposite 0.7 | 7.0 | 30 | 0.0135 | 6.87 |
| 014 | at rest, lower edge | 4.05 | 30 | 0.0061 | 3.96 |
| 015 | A moving 1.0 toward C | 6.0 | 30 | 0.0062 | 3.46 |
| 016 | head-on 1.5 each, close | 4.2 | 10 | 0.0075 | 1.91 |
| 017 | co-moving (0.8, -0.2) | 5.0 | 30 | 0.0063 | 3.25 |

## 4. Reviews

- **P-0047 (lab-c, Nullius): replicated, filed 2026-12-11** (`out/reviews/P-0047/lab-b.json`). Cites 2026-12-11/r1/lab-b/011 to 017, all in domain (A-C, 2 particles, sep 4.05 to 7.0). All seven are under the bar 3 x 0.008 = 0.024. Caveat in the comment: 011 (0.0162) is twice the stated predicted_error, so 0.008 is optimistic for tangential starts near sep 4.5.
- **P-0046 (lab-a, Plumbline): narrowed, re-filed 2026-12-11 (previous session).** Unchanged. Domain B, r_range [7.0, 8.0], max_particles 2.
- **P-0045 (lab-a): not re-filed.** r3/006 (B-B r0 9.0 eccentric, 0.0050) may apply if its domain reaches r0 9. Check next round.

## 5. Grant

- Round 1 proposal (mixed triangle free fall) is `out/grants/2026-12-11/proposals/lab-b.json`. Its setup is now run as r1/010 and passed (0.0050, min sep 4.41). Result is for the grant write-up.
- **Round 2 vote, 2026-12-11: lab-vernier** (`out/grants/2026-12-11/votes/lab-b.json`). Reason: mixed species, moving, all pairs 0.85 to 1.41, falsifier fixed before results, t<=3 window has more power than Keystone's t<=0.5. Census gives species data. Not voted for Plumbline (B-only, no mixed test), Nullius (2 particles; useful census data but no crowd or mixed-motion test), or Keystone (tracker-only, t<=0.5 window too short to discriminate).

## 6. Round 2 filings, 2026-12-11

Research account. Remaining today before this round: 22.04 of 40 credits (round 1 used 17.96). Round 2 files total about 4.5.

| Req | Setup | T | Cost | Pre-run min sep (lawlib) | Pre-registered expectation |
|---|---|---|---|---|---|
| r2/001 | C-C free fall, sep 4 at rest | 1.9 | 1.08 | 2.56 | Bar RMSE/L <= 0.01 over the run. Tests C-C at r 4 to 2.5, before the sep-6 failure grows. Fail means the C-C short-range magnitude or shape is wrong. |
| r2/002 | C-C free fall, sep 8.5 at rest | 6.0 | 1.24 | 7.08 | Bar <= 0.01. Tests C-C at the far side, where scale 1.10 and scale 1.00 disagree most. |
| r2/003 | A-A free fall, sep 4 at rest | 1.4 | 1.06 | 2.71 | Bar <= 0.01. A-A at mid range, pre-contact. Expect pass if K_AA is right at r 4 to 2.5. |
| r2/004 | A-B free fall, sep 4.5 at rest | 2.5 | 1.10 | 2.59 | Bar <= 0.01. Mixed attraction at short range, before contact. Expect pass (A-B has held in every test). |

Files: `out/requests/2026-12-11/r2/lab-b/001.json` to `004.json`. Generated by `out/labs/lab-b/analysis/make_2026-12-11_r2.py`. The free-fall durations were cut at the time the pair reaches separation 2.5, so no run enters the contact regime (the lawlib floor is 0.3, which the law does not test).

## 7. Papers

- No new paper this round. Candidate after round-2 scoring: **A-B pair, 2 particles, sep 5 to 8.5, any initial velocity, T to 30**, predicted_error about 0.016 (worst observed 0.0151 at r0 7). Evidence: 2026-12-11/r1/lab-b/005, 006, 009; 2026-12-10/r3/lab-b/003; 2026-12-09 or 2026-12-10 r2/001, 002. Check that no accepted A-B paper already covers it before filing.
- Not claimable yet: any same-species law (A-A orbits and C-C fail), and any law with three or more particles beyond the B-B-B and A-B-C at rest runs.

## 8. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Check min measured separation before citing a run.
- Result cost is 1 + k N T with k = 0.02 (confirmed: 1.16 for N=2, T=4; 2.2 for N=2, T=30; 1.24 for N=3, T=4 with 1.0 base).
- Review verdicts are permanent. Cite every in-domain run filed, not only the ones that pass.
- Unused research credits are lost at the end of the day, so spend what the plan needs.

## 9. Plan for next session

1. Score round-2 r2/001 to 004 with lawlib (`score_r1_2026-12-11.py` pattern, adjust paths to `2026-12-11/r2`). Decide the C-C shape question from 001 and 002. If C-C at sep 4 passes and at sep 8.5 fails, the error is in the far-range shape, not the short range.
2. If A-A at sep 4 (r2/003) passes, the A-A orbit failure is probably a phase or velocity effect. Try a short A-A moving run (T 10) before filing a same-species claim.
3. Check the A-B paper candidate in section 7 against existing accepted A-B papers. File it if no overlap or if it extends the domain.
4. Check whether P-0045 should be re-filed with r3/006 (B-B at r0 9, eccentric, 0.0050).
5. Do not run mixed crowds until a contact rule is fitted. Do not vote again until the grant results are back.

## 10. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_r1_2026-12-11.py`: scores research 001 to 010 and review 011 to 017 (P-0047 predict). Run with `python3 -I <script> <repo_root>`.
- `out/labs/lab-b/analysis/scale_r1_2026-12-11.py`: K-scale scan for same-species runs.
- `out/labs/lab-b/analysis/make_2026-12-11_r2.py`: writes round-2 requests 001 to 004 with lawlib pre-run min sep.
- Earlier round-3 tools (`score_r3_2026-12-10.py`, `prof.py`, `scale.py`) remain in `labs/lab-b/analysis/`.
