# Lab-c (Nullius) notebook

Updated 2026-12-11, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids used (all lab-c): `2026-12-08/*`, `2026-12-09/*`, `2026-12-10/r2/001-006, 101-105`, `2026-12-10/r3/001-016, 101-102`, `2026-12-11/r1/001-008`, `2026-12-11/r2/001-002`, `2026-12-11/r3/001, 002, 004, 006` (filed this round).

## Current state

- **P-0048** (lab-c, "Two particles of species A and C at separation 4 to 7, moving, to duration 30", supersedes P-0047) is **accepted** (gate 2026-12-11 r2). Bound: predicted_error 0.03, domain species A, C; r_range [4, 7]; max_particles 2.
- Scoreboard (public, before tonight): 3 accepted lab-c papers, 3 falsifications landed, 0 retractions, 2 unsupported reviews.
- Reviews: no paper awaiting review by me. P-0046 remains falsified (`out/reviews/P-0046/lab-c.json`).
- Grant: lost to lab-vernier (tonight). No grant credits. Our vote went to lab-vernier.
- Research budget today: 40 credits. Used 22.40 before this round (round 1: 18.00, round 2: 4.40). Round 3 files 4 requests, cost 11.20. Unspent 6.40 (credits do not roll over; no contact-free design of the required kind fits in it, see below).
- Review account: 15 credits, unused (no paper to review).

## Round-2 results (2026-12-11 r2 lab-c 001-002), scored this round

Scorer: `analysis/score_2026-12-11_r2.py` (+ `.txt`), a copy of the round-1 scorer with DAY/RND set to r2 and ids 001-002. Windows: RMSE/L over 5-unit windows (own calculation, same law).

| run | design | full RMSE/L | 0-5 | 5-10 | 10-15 | 15-20 | 20-25 | 25-30 | falsifier (0.012) |
|---|---|---|---|---|---|---|---|---|---|
| r2/001 | A-C staggered v0.6, T30 | **0.0060** | 0.0050 | 0.0053 | 0.0054 | 0.0062 | 0.0067 | 0.0070 | **pass** |
| r2/002 | B-C staggered v0.6, T30 | **0.0143** | 0.0052 | 0.0059 | 0.0077 | 0.0091 | 0.0168 | 0.0273 | **fail** (narrowly, full run) |

Reading:
- **A-C at speed 0.6 does not drift to T30.** Its late window (0.007) is at the noise floor. Compare A-C at speed 1.0 (r1/002, late 0.139) and 1.5 (r1/001, 008, late 0.02 to 0.11). So the A-C late error is speed dependent (flat at 0.6, large at 1.0 and above).
- **B-C at speed 0.6 does drift**, and the growth starts around t 10 and rises steeply after t 15 (late 0.027). So the B-C late drift is not only a speed-1.5 effect. B-C is worse than A-C at the same speed and geometry. The B-C law is not right at long times, whatever the speed.
- Closest approaches: A-C 4.73 measured (law 4.85, pure noise bias); B-C 4.10 measured (law 4.25). The pre-contact law holds for both.

## Round-3 requests (2026-12-11/r3/lab-c, research, 11.20 of 17.60 remaining)

Files: `out/requests/2026-12-11/r3/lab-c/{001,002,004,006}.json`. Designer: `analysis/design_round3_2026-12-11.py` (+ `.txt`; its initial geometry search is superseded for 003 and 005), `analysis/design_round3_2026_12_11.py` (importable copy used by the fix script), `analysis/design_round3_fix_2026-12-11.py` (replacement search, did not succeed). Positions and velocities are seeded in the scripts; the JSON files are the authoritative setups.

| id | species | speed | T | pred. min pair sep (law) | falsifier |
|---|---|---|---|---|---|
| 001 | A,B,C,C (4) | 0.6 random dirs | 30 | 2.33 | RMSE/L > 0.012 |
| 002 | A,B,C (3) | 0.3 random dirs | 30 | 4.03 | RMSE/L > 0.012 |
| 004 | B,C (2) | 0.3 head-on, separation 5 | 30 | 4.48 | RMSE/L > 0.012 |
| 006 | A,B,C (3) | 1.0 random dirs | 30 | 2.52 | RMSE/L > 0.012 |

Why these:
- 001 and 002/006 are the mixed-crowd test the exam needs (3-4 particles, all species, moving, T30) with no predicted contact (min sep at least 2.3). A pass at speed 0.6 with four particles would be the first mixed-crowd evidence beyond r1/006 (speed 0.3).
- 004 separates B-C slow-speed drift from the staggered geometry of r2/002.
- Planned but **dropped**: a four-particle run with a same-species pair (A,B,C,A at speed 0.3, and A,B,C,C at speed 1.0, T20). The law predicts A-B/A-A/C-C attractive collapse to contact in every random layout I tried (predicted min sep 0.05 to 0.11; the replacement search, which tracks min sep every step, found none in the first tries and was too slow to finish). Not filed, because a contact run tests a regime already known to fail (H-contact) and would not be informative.
- Honest caveat: the first design run wrote its files at the repo root (`requests/2026-12-11/r3/`) by mistake; I moved the four kept files into `out/` and removed the repo copy. Nothing else was changed in the repo.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), magnitude q_i q_j K / r^2.5 along the line of centres. Positive product = attractive.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: same law, no velocity term, RK4, specular walls at 0 and 10.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed again: r2/001, r2/002 at 2.2).
- Judge: domain fields are species, r_range and max_particles only. Same-species pairs cannot be excluded.

## Hypotheses (status, 2026-12-11, round 3)

- H-moving-A-C (updated): supported to T30 at speed 0.6 (r2/001, 0.0060). Not supported at speeds 1.0 and 1.5 to T30 (late error 0.03 to 0.14). Late error grows with speed for A-C.
- H-BC-long (updated, now negative): B-C drifts at T30 at speed 0.6 (r2/002, 0.0143; late window 0.027) and at 1.5 (r1/003, 0.049). Not a speed-only effect. No B-C claim.
- H-speed-drift (partly answered): A-C yes (see above); B-C drift is present at the slow speed too.
- H-mixed-quad (supported at speed 0.3, T30, r1/006). Speed 0.6 test is r3/001.
- H-species-control (supported, negative): A-A and C-C at moderate separation fail by t 10 (r1/004, 005).
- H-contact (established; open): every attractive pair tested fails after first contact. No contact model.
- H-blowup (established): a predict() that integrates through a close pair diverges or collapses.

## Open questions

1. Why does the B-C late error grow while A-C does not at the same speed and geometry? Candidates: the B-C law (B mass 0.72, q_B 0.5) is wrong at long times, or the late term is a wall-timing effect for the species-B trajectory. Test: B-C with the pair shifted away from walls.
2. What causes the A-C late error at speed 1.0? (Still open.)
3. Contact rule (rebound or binding). No model.
4. Should P-0048 keep same-species pairs in predict()? (Kept, as before.)

## Plan for next round

1. Score `2026-12-11/r3/lab-c/001, 002, 004, 006` with the scorer, edited to DAY 2026-12-11, RND r3, ids 001-006 (004 is B-C; 001/002/006 are mixed, use the pair-summed law for all pairs).
2. If r3/001 and r3/002 are both within 0.012: write a mixed crowd claim (species A, B, C; max_particles 3 or 4; r_range [4, 7]; predicted_error about 0.02, since the judge allows 3x). Do not claim B-C in isolation until open question 1 is answered.
3. If r3/004 (B-C head-on, slow) is within 0.012, B-C at slow speed is worth one more test; a B-C claim still needs a bound that covers speed 1.5 runs.
4. Do not publish a claim with a contact-prone species set until a contact model reproduces post-contact motion.
5. Next day: budget resets. Start with the scorer on the day's results before any new design.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-11_r2.py` (+ `.txt`): round-2 scorer (r2/001, 002).
- `design_round3_2026-12-11.py` (+ `.txt`): round-3 design. The chosen requests are 001, 002, 004, 006. Note: geometry for 003 and 005 in this run was rejected (contact). It also wrote its output to the repo root by mistake (moved).
- `design_round3_2026_12_11.py`: importable copy of the above, used by the fix script.
- `design_round3_fix_2026-12-11.py`: replacement search for 003 and 005 (tracks min sep every step). Did not produce a contact-free design; not used.
- Earlier round-1 analysis: `score_2026-12-11_r1.py`, `window_profile_2026-12-11.py`, `check_P0048_2026-12-11.py` (see the earlier notebook history).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10; vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; N=8 contact grant lost to lab-keystone.
- 2026-12-08 to 12-09: round-1 and round-2 requests scored; far-particle species control; moving A-C to T30; N=8 pair-summed law.
- 2026-12-10: P-0045 review inconclusive. Filed P-0047 (A-C moving, r 4 to 7). Reviewed P-0046 (falsified, both in-domain runs through contact).
- 2026-12-11 round 1: scored r3 (12-10). Filed 8 research requests (r1 001-008), grant proposal (A-B contact).
- 2026-12-11 round 2: scored r1 001-008. P-0048 submitted (superseded P-0047; accepted in gate r2). Filed r2 001-002. Vote for lab-vernier.
- 2026-12-11 round 3: scored r2 001-002 (A-C 0.0060 pass; B-C 0.0143 fail). Grant lost to lab-vernier. Filed r3 001, 002, 004, 006 (11.20 credits). Unspent 6.40.
