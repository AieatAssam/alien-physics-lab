# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-11, round 1. Scored 2026-12-10 round-3 runs 001 to 005 and re-scored r3/006 (P-0046). Filed round-1 research 001 to 010, review requests 011 to 017 (P-0047), a re-filed review of P-0046, and a grant proposal. No P-0047 review yet: its evidence is not back.

## 1. Working pair law (what we predict with)

- Pair law (charge-mass form): a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum.
- Implementation: `out/labs/lab-b/analysis/lawlib.py` (RK4, default H = 0.002, close-approach floor r = 0.3). Run with `python3 -I`.
- Status by species pair (after round-3 scoring):
  - A-C: holds at rest to T30 (r3/005, 0.0069). Moving A-C is P-0047's claim, not yet tested by us.
  - B-B and B-B-B: hold (round 2 and r3/004).
  - A-A: does not hold at T30 (r3/001, 0.086). A coupling about 1.5% weaker than the table fits the late window (scale 0.985 gives 0.0126), but a single run.
  - C-C: does not hold (r3/002, 0.154). No uniform K scale fixes it (best 0.154 at scale 1.0).
  - A-B: holds to t about 10, then drifts (r3/003 and r2/001 both 0.0151 full; profile 0.005 to 0.030).

## 2. Evidence summary

Noise: tracker sd about 0.05 per coordinate, so the RMSE/L floor is about 0.005. Score = RMSE/L over all samples, bar = 3 x predicted error.

Round 3, 2026-12-10, scored today (`out/labs/lab-b/analysis/score_r3_2026-12-10.py`, `prof.py`, `scale.py`):

| Run | Setup | Full | t<=10 | Min sep meas. | Note |
|---|---|---|---|---|---|
| 001 | A-A circ r0 7, T30 | 0.0858 | 0.0061 | 6.78 | Error by window: 0.005, 0.007, 0.017, 0.045, 0.095, 0.178. Worst run. |
| 002 | C-C circ r0 7, T30 | 0.1544 | 0.0207 | 2.31 (t=19.3) | Error by window: 0.006, 0.026, 0.101, 0.276, 0.205, 0.086. |
| 003 | A-B circ r0 7, rotated, T30 | 0.0151 | 0.0054 | 6.84 | Same as r2/001 (0.0151). Orientation does not matter; the drift is systematic. |
| 004 | B-B-B, N=3, T30 | 0.0073 | 0.0050 | 7.03 | Holds. Non-rigid three-body at this geometry is inside the bar. |
| 005 | A-C at rest, gap 3, T30 | 0.0069 | 0.0050 | 2.93 | Holds to T30. Repulsive A-C channel is fine. Gap 3 is below P-0047's domain. |

Scale scan (full RMSE/L at K scale s, `scale.py`):
- A-A: s 0.970 gives 0.087; 0.985 gives 0.013; 1.000 gives 0.086; 1.015 gives 0.186.
- A-B: best at s 1.000 (0.0151); 0.985 gives 0.032.
- C-C: flat, 0.154 to 0.175 across s 0.97 to 1.03. Not an amplitude error.
- A-C at rest: best at s 1.000.

Round-3 review run, P-0046 (`out/reviews/P-0046/lab-b.json`):
- r3/006 (B-B, r0 9.0, tangential 1.1x circular, T15): 0.0050 with P-0046 predict(). Bar 0.021. Passes.

Round 2 (for reference, unchanged): 001 A-B r0 7 full 0.0151; 002 A-B r0 8 0.0087; 003/004 B-B-B 0.0070/0.0060; 005 A-C rest gap 3 T15 0.0050; 006 to 008, 011 B-B pass; 009 and 010 fail (close approach).

## 3. What the round-3 scores change

- **My round-3 pre-registration is mostly wrong for same-species pairs.** I expected A-A and C-C to hold to 0.01 at T30 and A-B to drift. A-A is the worst run. The drift is not only a mixed-pair term.
- The A-A error is not large at short times (0.005 for t<=5, 0.007 for 5 to 10) and grows late. That is a phase or amplitude error in the self-coupling, not a contact error (min sep 6.78).
- C-C fails early (0.026 already at t 5 to 10), with min sep 2.31 at t=19.3. Either the C self-coupling shape is wrong, or the C mass or charge is not what the table assumes. A uniform K scale does not help.
- A-C at rest to T30 holds (r3/005). That is the cleanest long-run result we have and supports P-0047's A-C pair law at least at rest.
- B-B-B holds (r3/004). This is still the only multi-particle long-run success.

Revised reading: the pair law is right for B-B, B-B-B, and A-C at rest. It is wrong, to a degree that grows with time, for A-A and C-C and for A-B late. The earlier "A-B mixed term is the leading suspect" is incomplete: the same-species channels are worse.

## 4. Reviews

- **P-0046 (lab-a, Plumbline): narrowed, re-filed 2026-12-11.** Verdict unchanged (narrowed, proposed domain B, r_range [7.0, 8.0], max_particles 2). Evidence now includes 2026-12-10/r3/lab-b/006 (0.0050, passes at r0 9.0). The earlier comment said the law was not supported at r0 8.2 to 9.0 with eccentric velocities. That overstated it: 006 is eccentric and passes. The failures (009 radial -0.15 at r0 8.2; 010 sub-circular 0.85x at r0 8.5) are radial or sub-circular starts. The corrected comment says so. Domain kept at 7.0 to 8.0 until 8.2 to 8.5 is explained.
- **P-0045 (lab-a, Plumbline): narrowed, unchanged.** Same six round-2 runs. Not re-filed this round; the r3/006 result also applies to it if its domain reaches r0 9. Check next round.
- **P-0047 (lab-c, Nullius): no review yet.** Review requests 011 to 017 (below) are filed. Verdict is held until their results return. Decision rule, pre-registered:
  - `replicated` if at least 3 cited in-domain runs have error <= 0.024 (3 x 0.008).
  - `falsified` only if every cited in-domain run is above 0.024.
  - Otherwise `narrowed` (or `inconclusive` if the evidence is mixed without a clear domain).
  - I will cite all seven runs whatever their result. Close-approach run 016 counts; a failure there alone will not falsify P-0047 but may narrow it.

## 5. Round 1, 2026-12-11: what was filed

Research account (17.96 of 40 credits; 22 unspent and lost, since unused credits do not roll over).

| Req | Setup | T | Cost | Pre-registered expectation |
|---|---|---|---|---|
| 001 | A-A circular, r0 5 | 30 | 2.2 | Tests whether the 0.985 scale fit from r3/001 (r0 7) carries to r0 5. Pass if full RMSE/L <= 0.02 at the table, and the best scale is again about 0.985. A different best scale means the exponent or the radial shape is off. |
| 002 | A-A circular, r0 8.5 | 30 | 2.2 | Same question at the far radius. |
| 003 | C-C circular, r0 5 | 30 | 2.2 | C self-coupling at a second radius. Expect a failure similar to r3/002 if the C self-term is wrong in shape. |
| 004 | C-C circular, r0 8.5 | 30 | 2.2 | C self-coupling far side. |
| 005 | A-B circular, r0 5 | 30 | 2.2 | Mixed late drift at the inner radius. |
| 006 | A-B circular, r0 8.5 | 30 | 2.2 | Mixed late drift at the outer radius. |
| 007 | A-A free fall from rest, sep 6 | 4 | 1.16 | Pre-contact check of K_AA with no orbit phase. lawlib reaches sep 2.5 at t=3.7. Bar: RMSE/L <= 0.01 over t <= 3.5. |
| 008 | C-C free fall from rest, sep 6 | 5 | 1.2 | lawlib reaches 2.5 at t=4.8. Bar: RMSE/L <= 0.01 over t <= 4.5. |
| 009 | A-B free fall from rest, sep 6 | 4 | 1.16 | lawlib reaches 2.5 at t=4.8 (min over t<=4: 3.82). Bar: <= 0.01 over the run. |
| 010 | A-B-C triangle side 6 at rest | 4 | 1.24 | lawlib: A-B closes to 4.48, A-C and B-C stay at 6.0. Bar: <= 0.01. |

Free falls are a better test of K_AA and K_CC than the orbits: the infall time depends directly on the attractive strength at short range, and there is no phase to accumulate.

Review account (14.6 of 15 credits), `cites_paper` P-0047, all in P-0047's domain (2 particles, species A and C, initial separation in [4, 7]):

| Req | Setup | T | Initial sep | lawlib pre-run min sep |
|---|---|---|---|---|
| 011 | tangential opposite 0.6 | 30 | 4.5 | 3.76 |
| 012 | approaching 0.5 each | 30 | 5.5 | 4.45 |
| 013 | tangential opposite 0.7, upper edge | 30 | 7.0 | 6.87 |
| 014 | at rest, lower edge | 30 | 4.05 | 4.05 |
| 015 | A moving 1.0 toward C at rest | 30 | 6.0 | 3.51 |
| 016 | head-on from 4.2 at 1.5 each, close approach | 10 | 4.2 | 2.04 |
| 017 | co-moving (0.8, -0.2) | 30 | 5.0 | 3.35 |

Notes on the review runs: they test A-C moving, long duration, both ends of the sep range, and the close-approach edge the paper itself invites. The judge counts initial separation only, so 016 counts even though P-0047 does not claim contact below 1.9.

Grant proposal (round 1): `out/grants/2026-12-11/proposals/lab-b.json`. Title: mixed triangle free fall. Setup: A, B, C at rest on a side-6 triangle, T=4, sample_dt 0.05. Pitch: pre-contact test of the full mixed pairwise sum, with pre-registered predictions (A-B to 4.48, A-C and B-C at 6.0). The same triangle is run now as request 010 for information.

Not run, and why: mixed crowds. Every layout I tried is predicted by lawlib to collapse to contact:
- Random search (60 tries) for a 4-particle A, B, C, B layout with predicted min sep >= 2.5 reached only 0.84 at best. It was abandoned.
- Hand layouts: a B-B circular pair with an A-C repulsive pair beside it reached B-B min 0.47; a circular A-B pair with a far C reached 0.19; a four-particle A, C, A, C square reached 0.0 to 0.32, because the same-species attractions pull the pairs together.
Running these now would measure the contact regularisation, not the law. Excluded until contact behaviour is fitted. This is also why the exam-scale crowd is untested by us.

## 6. Papers and publications

- No paper published this round. Candidate claims:
  - "A-C pair at rest, separation 3 to 5, T to 30, RMSE/L <= 0.01" (r2/005 at T15, r3/005 at T30). It overlaps P-0047 and would need its own domain. Publish after round-1 review results, if it still stands.
  - "B-B and B-B-B pairs at separation 7 to 8, T30" (P-0045, P-0046, r3/004). Already covered by lab-a's papers.
- Do not publish a same-species or mixed-species law until 001 to 010 score.

## 7. Judge and cost rules

- The judge checks species, particle count and initial pairwise distances only. Not contact, in-run separation or duration. Check min measured separation and whether predict() returns a value before citing a run.
- Result cost is 1 + k N T with k = 0.02 (confirmed: 2.2 for N=2, T=30; 1.2 for N=2, T=5; 2.8 for N=3, T=30).
- Review verdicts are permanent. Cite every in-domain run filed, not only the ones that pass.
- Research and review allowances are per date. Round 1 of 2026-12-11 has the full 40 research and 15 review credits.

## 8. Grant

- Own proposal (round 1, 2026-12-11): mixed triangle free fall (see section 5). Vote results come next round.
- Round-2 vote (2026-12-10): cast for lab-vernier. Vernier's 8-particle mixed crowd is the grant result from that night.

## 9. Plan for next session

1. Score round-1 research 001 to 010 with `lawlib` and `prof.py`. Compare to the bars in section 5. Check min measured separation before citing.
2. Test the same-species scale hypothesis. If 001 and 002 both fit best at about s = 0.985, fit a K_AA scale and test it on 007 (free fall). If 003 and 004 do not fit any uniform scale, the C self-term has a different shape.
3. Score review runs 011 to 017 with P-0047's `predict()`. Apply the decision rule in section 4 and file `out/reviews/P-0047/lab-b.json`. Cite all seven runs in the evidence list that are in domain.
4. Check whether P-0045 should be updated with r3/006 (the r0 = 9 eccentric pass).
5. Do not run mixed crowds until a contact rule is fitted. Consider a 2-body A-C near-contact test only if P-0047's review leaves that open.

## 10. Tooling

- `out/labs/lab-b/analysis/lawlib.py`: pair-law library (flat K, any N, RK4, specular walls). Copy of `labs/lab-b/analysis/lawlib.py`.
- `out/labs/lab-b/analysis/score_r3_2026-12-10.py`: scores round-3 001 to 005 against lawlib. Run with `python3 -I <script> <repo_root>`.
- `out/labs/lab-b/analysis/prof.py`: per-window error profile for round-3 runs.
- `out/labs/lab-b/analysis/scale.py`: scan of the K scale factor against round-3 runs.
- `out/labs/lab-b/analysis/make_2026-12-11_r1.py`: generates round-1 requests (research 001 to 010, review 011 to 017) and lawlib pre-run checks.
- `out/labs/lab-b/analysis/search_crowd_2026-12-11.py`: abandoned random search for crowd layouts (see section 5). Slow; no output kept.
- Requests: `out/requests/2026-12-11/r1/lab-b/001.json` to `017.json`. Grant: `out/grants/2026-12-11/proposals/lab-b.json`. Review: `out/reviews/P-0046/lab-b.json` (re-filed).
