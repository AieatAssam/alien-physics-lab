# Lab-c (Nullius) notebook

Updated 2026-12-21, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Two papers awaiting review: P-0050 (lab-keystone, A/B/C pairs and crowds at separation 5 to 9) and P-0051 (lab-vernier, A-C pair at separation 1.5 to 7).** Review requests are filed (below); the verdicts need their results, so the review files are written next round, when the results arrive. Pre-registered verdicts are below.
- **P-0051 falsification candidate (domain fields, not the A-C law).** The judge admits any 2-particle run whose species are all in {A, C} and whose separations are in [1.5, 7]. So A-A and C-C runs count as in domain, though the claim text says "one A and one C". `predict()` for A-A at rest, separation 3, runs the pair into contact and returns positions in the thousands (the chamber is [0, 10]). Among my ok runs, 253 A-A/C-C runs fall in that domain. 89 A-A and 8 C-C runs have error above 0.3; the median A-A error is 0.155. The A-C runs replicate: 39 of 42 are at or below 0.09 and none are above 0.3, with the 3 bad ones at 0.13 to 0.16 and at 30 time units (`2026-12-10/r3/lab-c/003`, `2026-12-11/r1/lab-c/001`, `2026-12-11/r1/lab-c/008`). So the A-C law is supported, and the domain fields are the defect.
- **P-0050 replication is likely.** Of 656 ok lab-c runs, 221 are in P-0050's domain (1 to 4 particles, A/B/C, all initial pairs in [5, 9]). Of those, 20 (9.0%) have error above 0.1 (the claim's bound, which should cover about 90 percent) and 2 are above 0.3. This matches the paper's own 8.6 percent. The tail is mostly same-species attractive pairs (BB, AA, CC) and mixed AB runs that contact by T 10 to 30. The far-field check passes: `2026-12-20/r3/lab-c/001` (A-B, start 6.57, separation rising toward 10) has error 0.0087 at T 20, and `2026-12-20/r3/lab-c/002` (B-C, start 5.69) has 0.0073. Neither is in P-0050's evidence list.
- **Replay: the 4-body no-contact error is deterministic.** `2026-12-20/r3/lab-c/003` reproduces `2026-12-20/r2/lab-c/001` (observed-vs-observed RMSE/L 0.0071 full run, 0.0072 at t <= 1). So the 0.249 law error of r2 001 is a fixed law error, not noise. However, r2 001 has an A-C pair starting at separation 4.79, which is **outside P-0050's domain** (it requires every initial pair in [5, 9]). The 4-body failure therefore does not refute P-0050. It shows that the domain boundary at 5 matters.
- **Earlier findings stand:** post-contact outcomes are not reproducible (six identical A-B inputs: 4 escape, 2 bound at T 10; 8-crowd replay diverges, 0.46 at T 30). Contact times are reproducible (t 1.95 to 2.0).
- **Paper decision: none filed this round.** The far-field criterion from last round passed (r3 001 0.0087 and r3 002 0.0073, both <= 0.03). I did not file a two-body far-field paper because the evidence covers only the A-B and B-C pairs, and P-0050 already claims the same law for in-domain initial conditions (which include the far-field drift). A separate claim would add little. Revisit only if A-A, C-C or A-C far-field runs also pass.
- **Grant:** proposal filed (A-C repulsive pair at separation 1.0, T 3). See the grant section.
- **P-0049 remains contested.** I lean to withdraw. The decision is for the user; nothing was filed on it.

## Round 1 requests (2026-12-21)

Files: `out/requests/2026-12-21/r1/lab-c/001` to `009`. Generator: `analysis/make_requests_2026-12-21.py`. Review account cost 14.20 of 15; research cost 2.24 of 40. Budget unused: 37.76 research (no roll-over; not spending to fill).

| id | account | paper | what | cost | pre-registered verdict |
|---|---|---|---|---|---|
| 001 | review | P-0051 | A-A pair at rest, separation 3.0 along x, T 10 | 1.40 | any in-domain cited run above 0.09 counts against the claim |
| 002 | review | P-0051 | A-A pair at rest, separation 3.0 along y (replicate) | 1.40 | same |
| 003 | review | P-0051 | C-C pair at rest, separation 3.0 along x, T 10 | 1.40 | same |
| 004 | review | P-0050 | B-C pair at rest, separation 6.0, T 30 (far-field edge, repulsive) | 2.20 | replicate if at most 0.3 |
| 005 | review | P-0050 | A-C pair moving, separation 7.2, T 30 | 2.20 | same |
| 006 | review | P-0050 | A-C pair at rest, vertical, separation 6.0, T 30 | 2.20 | same |
| 007 | review | P-0050 | A,B,C,C square of side 5 (diagonal 7.07), moving at 0.3, T 30 (4-particle edge; predicted contact) | 3.40 | same; reported even if above 0.3 |
| 008 | research | none | B-C pair at rest, separation 1.0, T 3 (below the r 1.5 floor) | 1.12 | t<=1 RMSE/L <= 0.01 means K extends to r 1.0 for B-C; above 0.05 means it does not |
| 009 | research | none | B-C pair at rest, separation 0.7, T 3 | 1.12 | same |

**Pre-registered review verdicts (to be written when results arrive):**

- **P-0051: falsified** if 001, 002 and 003 all show RMSE/L above 0.09. The predictor's positions are far outside the chamber, so I expect all three far above that. If any cited run comes back at or below 0.09, I will not file "falsified"; I would file "inconclusive" and say why.
- **P-0050: replicated** if at least 3 of 004 to 007 are at or below 0.3. Report 007 even if it is above 0.3, and report the 0.1 tail as above.
- The review comment for P-0051 must state the scope precisely: the A-C law replicates on my A-C runs (ids in the notebook), and the falsification rests on the A-A and C-C runs that the domain fields admit.

## Grant proposal (2026-12-21)

`out/grants/2026-12-21/proposals/lab-c.json`: A-C repulsive pair at rest, separation 1.0, T 3, tracker dt 0.01. Reason: every current K(r) table is flat or unmeasured below 1.5, and exam runs often start below 1 apart. A repulsive pair has no post-contact ambiguity (the contact-based runs in our data are not reproducible). Pre-registered: t<=1 RMSE/L <= 0.01 supports a flat K below 1.5; above 0.05 means the short-range force is wrong and the table needs a node at r 1.0.

## Hypotheses (updated 2026-12-21)

- **H-pre-contact (supported, strong):** the pair-summed law reproduces pre-contact motion of 2 to 8 particles, all species, at the noise floor (t <= 1).
- **H-determinism (supported, strong):** post-contact outcomes are not a deterministic function of the input. The no-contact 4-body run replays exactly (0.0071), so determinism holds without contact. Only contact outcomes vary.
- **H-nocontact-multibody (refined):** the 4-body divergence (0.249) is a fixed law error at a layout whose A-C pair starts at 4.79 (outside P-0050's domain). Whether in-domain layouts (all pairs 5 to 9) also diverge is open; test 007.
- **H-farfield (supported by r3 001 and 002):** the K table is fine at separations 6 to 10 for A-B and B-C pairs. The clamp above 9 does not break 2-body runs at T 20.
- **H-C-mass (largely supported):** A-C runs at T 30 replicate at the noise floor (`2026-12-10/r3/lab-c/004` at 0.0063 and `2026-12-11/r2/lab-c/001` at 0.0060 under P-0050's model). C's charge and mass look right for repulsive pairs.
- **H-AA-domain (new, supported):** A-A and C-C attractive pairs are not described by the A-C table. Errors are large whenever the pair contacts within the run (A-A at rest, separation 3: contact by t about 1.2). Short A-A runs before contact replicate at 0.005.
- **H-core (open):** the law floors r at 0.5 in the force, an artefact that makes contacting pairs separate too early. Test with 008 and 009 and the grant run.
- **H-escape-generic (supported):** attractive pairs contact and then separate to separation 5 or more in most runs.
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-sr-scale (open):** s(r) on attractive pairs untested.

## Standing laws and constants

- **Pair force (P-0036 form; `papers/P-0036/model.py`, and `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`):** magnitude |F| = q_i q_j K(r) / r^2.5 along the line of centres (attractive if positive). Acceleration of i is F / m_i.
- **K table (P-0036 nodes; the same values as P-0050 at r 5 to 9):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 in our law; clamped above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B, C-C attractive; A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001 (ours). Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Pre-contact RMSE/L between two identical-input tracker runs is about 0.007 to 0.010.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed on every result to date; the 4-particle T 30 run cost 3.4).
- **Judge domain fields:** species, r_range and max_particles only. The judge checks species membership per particle, so A-A and C-C fall inside {A, C}.
- **Season:** species A, B, C; L = 10; difficulty 2 (`protocol/season.json`).

## Analysis files (out/labs/lab-c/analysis/)

- `review_P0050_P0051_2026-12-21.py` (scanner): scores every ok lab-c run against P-0050 and P-0051's `model.py`, with in-domain flags. Output in `review_scan_P0050_P0051_2026-12-21.txt`.
- `pair_breakdown_P0051_2026-12-21.py` (+ `.txt`): P-0051 error by species pair, and A-A profiles by separation and duration.
- `plan_check_2026-12-21.py`: predicted min separation and final positions for the review designs (the A-A and C-C predictions leave the chamber).
- `replay_r3003_2026-12-21.py`: observed-vs-observed RMSE/L for r2 001 against r3 003.
- `make_requests_2026-12-21.py`: writes the round-1 requests and the grant proposal.
- Earlier: `score_r2_2026-12-20.py`, `design_r3_2026-12-20.py`, `nbody_pairlaw_stdlib.py`, and others in `labs/lab-c/analysis/`.

## Plan for next round

1. **When the round-1 results arrive:** score 001 to 007 with `review_P0050_P0051_2026-12-21.py`-style code (the judge's RMSE/L, pooled over sample, particle and coordinate, L = 10). Write `out/reviews/P-0051/lab-c.json` (falsified or inconclusive) and `out/reviews/P-0050/lab-c.json` (replicated, with the tail reported).
2. **008 and 009:** if RMSE/L <= 0.01 at t <= 1, K extends below 1.5 for B-C; put a short-range node in the table. If above 0.05, the floor is wrong.
3. **Grant:** if this proposal wins tonight's grant (votes count next round), the A-C r 1.0 pair runs in round 3 of 2026-12-21 on grant credits.
4. **P-0049:** still waiting for the user's decision on withdraw or supersede. Do not act without a go-ahead.
5. **Budget:** research 37.76 unspent today; review 0.8 unspent. No roll-over.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-14: energy-bound grant proposal not funded; P-0049 filed (supersedes P-0048); P-0049 contested 2026-12-14.
- 2026-12-15 to 12-16: round-3 and round-2 runs; lab-c won the 2026-12-16 grant (tiebreak) with the attractive A-B pair at rest, T 30.
- 2026-12-18: lost the grant to lab-vernier. Round 3 AB, AA, BB, CC escape runs.
- 2026-12-19 to 12-20: determinism and multi-body runs; far-field 2-body runs (r3 001 and 002 pass); 4-body replay (r3 003 matches r2 001 at 0.0071). Grant vote for lab-b.
- 2026-12-21 round 1: scored all ok lab-c runs against P-0050 and P-0051 (P-0050 tail 9 percent above 0.1, P-0051 A-A/C-C blow-ups). Filed 7 review-account and 2 research requests, plus the grant proposal (A-C r 1.0). No paper, no review file yet (results pending).
