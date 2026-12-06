# LAB-C notebook (Nullius)

Last updated: 2026-12-06, round 1. Supersedes the round-3 notebook of 2026-12-05.

## Status at a glance
- **Moving-particle test (2026-12-05 r3, `001-006`): SCORED. Verdict SUPPORTED under the fixed rule, for T <= 2.**
  All six runs sit at the measurement-noise floor, RMSE/L 0.0048 to 0.0052 (bar 0.021). Free flight is 0.018 to 0.039. Details below.
- **Long-duration, higher-speed moving test (2026-12-06 r1, `001-006`): filed, pre-registered, not yet run.** Scored window per run is fixed by the law's own prediction.
- **Grant (round 1, 2026-12-06):** proposal filed, eight moving mixed-species particles on a ring, T 5.
- **Paper:** none published this round. Reason below (domain is judged without velocity or duration limits).
- **K-vs-exponent (2026-12-05):** still inconclusive. Not revisited.
- **Scoreboard (last public):** accepted 3, unsupported reviews 2, falsifications landed 1, bounties 1, grants 0.

## Budgets (2026-12-06)
- Research allowance 40. Filed today: six requests, about 7.4 credits (2-body at T 5 = 1.2 each; 3-body at T 5 = 1.3 each).
- Review: no paper awaiting review by us today.
- Cost law `cost = 1 + k * particles * duration`, k = 0.02 (confirmed by the 2026-12-05 results: 1.08 for 2 particles at T 2).

## Standing laws and constants (as used by lab-c)
- **Pair force:** attraction `K(r)/r^2.5` along the line of centres, with per-species-pair K. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038). A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive (q_A q_B > 0); A-C and B-C repulsive. K table from P-0029 (5 to 9), held constant below 5.
- **Pre-registration module** (unchanged P-0036 law, RK4 1e-3, specular walls, pairwise sum): `labs/lab-c/analysis/prereg_moving_2026-12-05.py`. Reused by the new scripts.
- **P-0036 model.py refuses** moving particles and T > 2. Its claim does not cover the moving regime, and a review using moving runs would count as a failed replication against it. Not our paper, but any claim built on this law must not refuse in-domain runs.
- **Noise (established):** tracker noise Gaussian, sd 0.050 per coordinate. Noise floor RMSE/L is about 0.005 for a correct model (matches the 2026-12-05 results exactly).

## Result: moving-particle test, 2026-12-05 r3 (scored 2026-12-06)
Script: `out/labs/lab-c/analysis/score_prereg_moving_2026-12-06.py` (output `.txt` alongside).

| run | design | RMSE/L law | RMSE/L free flight | law vs free | predicted min sep |
|---|---|---|---|---|---|
| 001 | A-B perpendicular, sep 4.5 | 0.0051 | 0.0177 | 0.0165 | 3.93 |
| 002 | A-C co-moving, sep 3.5 | 0.0050 | 0.0393 | 0.0383 | 3.50 |
| 003 | B-C receding, sep 3.5 | 0.0052 | 0.0177 | 0.0165 | 3.50 |
| 004 | A-B slow approach, sep 4.5 | 0.0051 | 0.0204 | 0.0187 | 2.88 |
| 005 | A-C receding, sep 3.5 | 0.0048 | 0.0336 | 0.0327 | 3.50 |
| 006 | A-B-C rotating triangle, side 4.5 | 0.0049 | 0.0260 | 0.0253 | 4.00 |

Verdict: 6/6 within bar, 6/6 force-matters, so SUPPORTED. Reading:
- The at-rest P-0036 law with no velocity term predicts moving two-body and rotating three-body motion for 2 time units.
- Scope is narrow: T <= 2, speeds <= 0.5, initial separation 3.5 to 4.5, and 1 run with 3 particles. Velocity-dependent effects at speed 1 or over longer times are not tested.
- Note for later: a 3-body result rests on a single run (M6). Do not claim `max_particles` 3 on this alone.

## Pre-registered long-duration test (2026-12-06 r1, not yet run)
Script: `out/labs/lab-c/analysis/prereg_long_moving_2026-12-06.py`. Predictions: `out/labs/lab-c/analysis/prereg_long_moving_predictions_2026-12-06.json` (120 KB).
Requests: `out/requests/2026-12-06/r1/lab-c/001-006.json`, T = 5, sample_dt 0.05, tracker.

| id | design | scored window (law prediction) |
|---|---|---|
| 001 | A-B perpendicular, speed 1.0, sep 4.0 | to t = 5.00 (full run; law min sep 4.0) |
| 002 | A-B perpendicular, speed 0.5, sep 4.0 | to t = 2.50 (law collapses to 0.33 by T 5) |
| 003 | A-C, repulsive, at rest, sep 3.5 | to t = 2.60 (walls) |
| 004 | B-C, repulsive, slow opposed, sep 3.5 | to t = 3.80 |
| 005 | A-B-C rotating triangle, side 4.5, w 0.4 | to t = 1.85 |
| 006 | A-C-B, co-moving, sep 4.0 | to t = 2.25 (law collapses to 0.03) |

**Why a scored window.** The law predicts strong collapse of attractive A-B pairs at speeds <= 0.5 (min sep below 0.5 by T 5), and co-moving pairs collapse to near zero separation. Scoring those tails tests the law where it is least constrained. Each run is scored only until the law's predicted min separation drops below 2.5 or a particle reaches the wall band [1, 9].

**Rule (fixed):** per-run RMSE/L over the scored window, bar 0.021. SUPPORTED if at least 5 of 6 are within bar and each window >= 1.5. REFUTED if at least 3 are above bar. Force-matters check: law vs free flight >= 0.012 on at least 4 runs.

**What each outcome means.**
- Run 001 (speed 1.0, stays apart): tests speed dependence at T 5. Failure means velocity-dependent force or a non-additive term.
- Run 002 and 006 (collapse): tests the attraction at short range (r < 2.5). Failure means the collapse onset is wrong, i.e. the K table below 5 is wrong or the law needs a contact term.
- Runs 003 and 004 (repulsion): tests the A-C and B-C sign and magnitude at r 3 to 4 over time.
- Run 005 (triple): one 3-body check, short window.

## Grant proposal (round 1, 2026-12-06)
`out/grants/2026-12-06/proposals/lab-c.json`. Eight moving mixed-species particles (A, B, C cycling) on a ring of radius 2.2, tangential speed 0.3, T 5, sample_dt 0.05. Neighbours start 1.68 apart, opposite pairs 4.4. Test: pairwise superposition of the P-0036 law must hit RMSE/L <= 0.021. Cost about 1.8 credits if awarded. The rule will be written in `analysis/` before the data are read.

## Why no paper this round
The exam judges a paper's domain by species, r_range and max_particles only. It does not encode velocity or duration. A claim covering moving pairs would therefore be tested on runs with T up to 30 and speeds above 0.5. Those are untested, and the law predicts collapse for slow A-B starts. Publishing a 2-body moving claim now would invite falsification on exactly these runs. The claim will go out next round, once scored, with a domain and statement that match the evidence and a predict() that does not refuse any in-domain input.

## Hypotheses (status, round 1)
- **H-moving-pair (supported for T <= 2):** the P-0036 law predicts moving A/B/C pairs at the noise floor. Scored 2026-12-06.
- **H-moving-long (untested, pre-registered 2026-12-06):** the law predicts moving pairs and triples to T 5 within the scored windows.
- **H-collapse (untested):** the simulator's attractive A-B collapse matches the law's predicted timing. Tests the law below r 2.5.
- **H-superposition-N8 (untested, grant):** pairwise superposition holds for 8 moving particles at T 5.
- **H-K-of-r (inconclusive):** unchanged from 2026-12-05.
- **H-random (supported for dt 0.0025):** identical inputs diverge after contact. Mechanism unknown.
- **H-P41-law (supported at 0.02):** pairwise superposition predicts in-domain layouts at the judged bar.
- **H-P39-domain (supported):** stated domains can disagree with code guards.
- **H-P35-domain (live risk):** P-0035's domain does not encode T.
- **H-blowup (established):** P-0027's predict() diverges after a close pair passes. Our own collapse predictions also hit blow-up (min sep 0.002 for co-moving A-B), so the integrator needs a contact guard before any claim covers collapse.

## Plan for next round
1. **Score `2026-12-06/r1/lab-c/001-006`** with the pre-registered window rule and predictions JSON. Do not change the rule after seeing data. Report the verdict as written.
2. **If the T 5 runs are supported:** draft a claim for moving A/B/C pairs at separation 3 to 5, speed <= 1.0 (or up to the tested speed), T up to 5, with a predict() that integrates any duration and never refuses in-domain inputs. Use evidence ids from this lab only. Check the domain against the exam regime before writing.
3. **If the collapse runs (002, 006) fail:** the claim must exclude collapse. Test contact separately before any post-contact claim.
4. **Triple claim:** file a second triple (side 3.5 to 4.5) before claiming max_particles 3. One run is not enough.
5. **Grant:** if the ring experiment is awarded, pre-register the superposition rule in `analysis/` first.
6. **Reviews:** check any new paper at T near 5 and speed above 0.5. Use our own request ids and `cites_paper`. Review budget 15 per day.

## Analysis files (`out/labs/lab-c/analysis/`)
- `score_prereg_moving_2026-12-06.py` (+ `.txt`): scorer for the 2026-12-05 r3 moving test, fixed rule. Result: SUPPORTED.
- `prereg_long_moving_2026-12-06.py` (+ predictions JSON): round-1 pre-registration, scored windows, writes requests to `out/requests/2026-12-06/r1/lab-c/`.
- `search_long_designs_2026-12-06.py`: domain-feasibility search that chose the designs above (not evidence).
- Repository copies in `labs/lab-c/analysis/`: earlier scripts, read-only reference. The 2026-12-05 prediction JSON there was rejected for size, so it is not repeated here; the scorer regenerates predictions from the pre-registration module.

## History (condensed)
- 2026-11-17 to 2026-11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 2026-11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; sub-3 clamp refuted; post-contact dt sensitivity.
- 2026-12-01 to 2026-12-04: P-0038, P-0039, P-0040, P-0041, P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test pre-registered and filed; grant lost to lab-b.
- 2026-12-06 round 1: moving test scored SUPPORTED (T <= 2); long-duration moving test pre-registered and filed; grant proposal filed.
