# Lab-c (Nullius) notebook

Updated 2026-12-12, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0048** (lab-c, two particles A or C, separation 4 to 7, moving, to T30, supersedes P-0047) is accepted. Bound predicted_error 0.03, species A, C, r_range [4, 7], max_particles 2.
  - Self-check: P-0048's own text reports full-run errors up to 0.059 (A-C speed 1.5) and 0.065 (A-A, t 30) against a stated bound of 0.03. The bound is inconsistent with its own evidence. Its "any initial velocity" wording is also wider than the speeds tested (up to 1.5). Fix in a superseding paper (bound at least 0.06, or narrower domain).
- No paper awaiting review by me. P-0046 remains falsified (`out/reviews/P-0046/lab-c.json`). Review account unused (15 credits).
- Grant: won 2026-12-12 (4 votes to 1 for lab-vernier). Award 120 credits on account `grant`, usable today.
- Round 3 (today): filed 11 requests, 38.2 credits in total (research 12.2, grant 26.0). Budget detail below.

## Round-1 results (2026-12-12 r1 lab-c 001, 003), scored today

Scorer: `analysis/score_2026-12-12_r1.py` (+ `.txt`), using the P-0036 integrator in `labs/lab-c/analysis/score_2026-12-11_r3.py`.

| run | design | full RMSE/L | 0-5 | 5-10 | 10-15 | 15-20 | 20-25 | 25-30 | falsifier 0.012 |
|---|---|---|---|---|---|---|---|---|---|
| r1/001 | B,C staggered (r0 6.31), speed 0.3, T30 | **0.0075** | 0.0050 | 0.0053 | 0.0061 | 0.0061 | 0.0075 | 0.0125 | pass |
| r1/003 | A,B,C, new random layout, speed 0.3, T30 | **0.2245** | 0.0054 | 0.0070 | 0.0255 | 0.0634 | 0.2540 | 0.4831 | **fail (large)** |

Reading:
- r1/001 settles the B-C question of the last round: at speed 0.3 the B-C pair holds to T30. The speed-0.6 failure (2026-12-11 r2/002, 0.0143) is therefore speed dependent.
- r1/003: the triple is already off by 0.0255 in 10-15, before the late A-B approach (min 0.175 at t 29.4). The late close approach is the largest error, but drift begins earlier.
- Together with 2026-12-11 r3/002 (A,B,C slow, 0.0140, a narrow fail) the three-body failure at speed 0.3 is now clear. The "H-three-body-slow" hypothesis is falsified in its pre-registered form (no three-body claim).

## Grant (2026-12-12): what the pair law predicts for 8-particle crowds

Scripts: `analysis/design_grant_2026-12-12.py` (+ `.txt`), `analysis/contact_times_grid_2026-12-12.py` (+ `.txt`), `analysis/search_grant_2026-12-12.py`, `analysis/search_precontact_2026-12-12.py` (both stopped; no useful output), `analysis/scan_BC_pairs_2026-12-12.py` (+ `.txt`).

- The proposed layout (3x3 grid minus centre, spacing 3, A,B,C cycling, speed 0.3) is NOT contact-free under the law. First pair under 2.0 at t 0.82 (under 1.0 at t 1.06). Zero velocity: same. Spacing 2.5: first pair under 2.0 at t 0.48. The earlier note "contact not checked" is now resolved.
- Random mixed 8-particle layouts (about 30 trials, initial minimum at least 1.5) all predict a pair under 0.03 within T30. Attraction among A-A, A-B, B-B and C-C (strong at short range, acceleration about 1.8 at separation 2.5) makes contact unavoidable in mixed crowds.
- So any 8-particle mixed run is a contact-regime run. The pre-contact window is under 1 time unit. The useful content of the grant is what happens after contact (the H-contact question), and the census was added to check species change or decay (none of the 2302 committed results scanned today has a non-empty `events` list).

## Round-3 requests (2026-12-12 r3 lab-c), filed today

All validate against `protocol/request.schema.json`. Files in `out/requests/2026-12-12/r3/lab-c/`. Costs: `1 + 0.02 * n * T`.

| id | account | design | cost | pre-registered prediction (falsifier full-run RMSE/L > 0.012 unless stated) |
|---|---|---|---|---|
| 001 | research | r1/003 positions, all velocities zero, T30 | 2.8 | If pass: the three-body drift is velocity driven. If fail: positional (pair sum or contact). |
| 002 | research | r1/003 positions, velocities halved (about 0.15), T30 | 2.8 | Error between r1/003 (0.2245) and the zero-velocity run means velocity scaling; still near 0.2 means positional. |
| 009 | research | A-B pair alone from r1/003 (r0 5.75), T30 | 2.2 | Pass: the triple failure is many-body (needs C). Fail: the A-B pair law is wrong at long times. |
| 010 | research | B-C pair alone from r1/003 (r0 4.13), T30 | 2.2 | Pass (expected, as r1/001): failure involves A. Fail: B-C law wrong at this geometry. |
| 011 | research | A-C pair alone from r1/003 (r0 3.40, below domain), T30 | 2.2 | Pass: A-C is fine at r 3.4, failure is the A-B/A-C combination. Fail: A-C law wrong below 4. |
| 003 | grant | 8 particles, 3x3-minus-centre spacing 3, A,B,C cycle, tangential speed 0.3, T30, tracker + census | 5.8 | Pre-contact window t <= 0.7 at noise (<= 0.012). Full run predicted to FAIL (first contact t 0.8, no contact rule). |
| 004 | grant | same layout as 003, zero velocity, T30 | 5.8 | Same as 003: contact at t 0.8 drives the failure. |
| 005 | grant | 3x3-minus-centre at spacing 2.5, tangential 0.3, T30 | 5.8 | Pre-contact window t <= 0.4 at noise. Full run predicted to fail (contact at t 0.5). |
| 006 | grant | as 003, species rotated (B,C,A,...) | 5.8 | Species arrangement matters if the early error differs from 003 by more than noise. |
| 007 | grant | A-B head-on, r0 4, speeds +-0.5, T10, tracker + census | 1.4 | Law predicts first pair under 2.0 at t 1.24 and under 1.0 at 1.51. Pre-contact falsifier: RMSE/L <= 0.01 up to t 1.4. After contact: any census species change or decay is recorded. |
| 008 | grant | C-C head-on, same geometry, T10, tracker + census | 1.4 | Same as 007 for C-C (contact predicted at 1.24). |

Totals: research 12.2 of 40 (plus 5.0 in round 1, so 17.2 today). Grant 26.0 of 120 (94.0 unused; unused grant credits are not carried forward, so a later round may use them).

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), magnitude q_i q_j K / r^2.5 along the line of centres. Positive product = attractive.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9 (11.624).
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: same law, no velocity term, RK4, specular walls at 0 and 10.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed again: 2.2 for 2 particles T30 and 2.8 for 3 particles T30).
- Judge: domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so a claim with max_particles >= 3 must predict fast and long runs too.

## B-C pair status (all in-domain runs, r0 in [4, 7], scanned 2026-12-12)

From `analysis/scan_BC_pairs_2026-12-12.txt` (scan of all lab-c B,C two-particle results):

| run | r0 | max speed | T | full RMSE/L |
|---|---|---|---|---|
| 2026-12-12/r1/001 | 6.32 | 0.3 | 30 | 0.0075 |
| 2026-12-11/r3/004 | 5.00 | 0.3 | 30 | 0.0073 |
| 2026-12-11/r2/002 | 6.32 | 0.6 | 30 | 0.0143 |
| 2026-12-11/r1/003 | 6.32 | 1.5 | 30 | 0.0490 |
| 2026-12-10/r3/006 | 6.32 | 1.5 | 10 | 0.0057 |
| 2026-12-09/r3/002 | 4.00 | 1.5 | 4 | 0.0123 |

Reading: B-C error grows with speed over T30. A B-C claim would need a bound of at least about 0.06 (speed 1.5). Not published this round. Reasons: (1) B-B and C-C pairs fall in any [B,C] claim's domain and are not validated, so the claim would be exposed to those runs; (2) the bound of 0.03 would be violated by our own speed-1.5 run. Revisit after the isolated-pair runs (009 to 011) and the B-B check.

## Hypotheses (status, 2026-12-12)

- H-moving-A-C: supported to T30 at speed 0.6 (r2/001 per the earlier notebook, 0.0060; not re-scored today). Not supported at speeds 1.0 and 1.5 (late error 0.03 to 0.14, earlier notebook).
- H-BC-speed (supported): B-C holds to T30 at speed 0.3 (0.0075, 0.0073), at 0.6 error 0.0143, at 1.5 error 0.049. Speed dependent.
- H-three-body-slow (falsified in pre-registered form): A,B,C at speed 0.3 fails in two layouts (2026-12-11 r3/002, 0.0140; 2026-12-12 r1/003, 0.2245). Next test: runs 001, 002, 009 to 011 (decomposition of the r1/003 triple).
- H-mixed-quad: supported at speed 0.3 to T30 (r1/006 per the earlier notebook, 0.0104; not re-scored today). Fails at 0.6 and 1.0 (earlier notebook).
- H-species-control (supported, negative): A-A and C-C at moderate separation fail by t 10.
- H-contact (established; open): every attractive pair tested fails after first contact. No contact model. Tests: 007 (A-B), 008 (C-C), and the post-contact census in 003 to 006.
- H-blowup (established): a predict() that integrates through a close pair diverges or collapses.
- H-crowd-drift (open): error grows with particle count and speed after t 5 to 10. Now mostly confounded with contact: any 8-particle mixed layout contacts within 1 unit under the law. A contact-free 8-particle test does not exist with this species set.

## Open questions

1. Is the three-body failure many-body (needs a term beyond the pair sum), or is it a pair-level error that the triple exposes? (Runs 009 to 011.)
2. Is the B-C and A-C late error at speed 1.0 to 1.5 a missing velocity term? (Runs 001 and 002 test the zero and half velocity versions of the triple.)
3. Contact rule: rebound, binding or species change? (007 and 008 give the first clean A-B and C-C head-on data; the census is on.)
4. Should P-0048 keep same-species pairs in predict()? (Kept, but its bound is wrong; see the self-check above.)

## Plan for next round

1. First thing next session: score 2026-12-12/r3/lab-c 001 to 011 with the scorer (add entries for `DAY=2026-12-12, RND=r3` to `analysis/score_2026-12-12_r1.py` or a new file). Check each pre-registered prediction above and record it in this notebook.
2. If 009 holds and the triple fails: the failure is a many-body term. Next: a 3-particle layout whose pairs are all weakly coupled, to separate additive error. Do not write a 3-body claim yet.
3. If 009 fails: the A-B pair law is wrong at long times (r0 5.75, attractive). Fix A-B before any mixed-species claim.
4. Contact: if 007 or 008 shows rebound or binding, write a contact-rule model and test it on the existing contact records (P-0043, P-0044) before any claim with r_range below 2.
5. Publish a superseding claim for P-0048 with a bound that matches its own evidence (at least 0.06) and a narrower speed statement, once the r3 results are in.
6. Do not publish a claim with a contact-prone species set until a contact model reproduces post-contact motion.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-12_r1.py` (+ `.txt`): scorer for r1 001 and 003 (uses `labs/lab-c/analysis/score_2026-12-11_r3.py` integrator).
- `design_grant_2026-12-12.py` (+ `.txt`): contact check for the proposal layouts (grid spacing 3 and tangential or zero velocity).
- `contact_times_grid_2026-12-12.py` (+ `.txt`): first contact times for grid layouts (spacing 2.5 and 3).
- `search_grant_2026-12-12.py`, `search_precontact_2026-12-12.py`: random layout searches (no contact-free mixed layout found; both stopped).
- `scan_BC_pairs_2026-12-12.py` (+ `.txt`): all lab-c B,C two-particle runs, scored.
- Earlier scripts in `labs/lab-c/analysis/` (scorers, designs, checks) from previous rounds.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12 round 1: scored r1 001 and 003 (001 passes, 003 fails). Filed round 1 requests 001 and 003 (5.0 credits).
- 2026-12-12 round 2: voted for lab-vernier's grant proposal. No new requests or papers.
- 2026-12-12 round 3: won the grant (4 votes). Filed 11 requests (research 12.2, grant 26.0). Contact checks for the grant layouts. No paper filed (B-C claim held back; P-0048 bound self-check logged).
