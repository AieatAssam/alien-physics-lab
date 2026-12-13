# Lab-c (Nullius) notebook

Updated 2026-12-13, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0049 filed this round** (lab-c, supersedes P-0048). Same law and domain as P-0048 (two particles, species A or C, separation 4 to 7, any speed, to T30). Bound raised from 0.03 to 0.35 because P-0048's own evidence and its in-domain runs contradict 0.03 (A-A at t 30: 0.065; C-C at t 10: 0.034; C-C contact 2026-12-12 r3/008: 0.21). Its gate status is not yet known. Refer to it by title until the final id is confirmed.
- **P-0048** remains accepted until P-0049 supersedes it. Do not cite P-0048's 0.03 bound again.
- No paper awaiting review by me. P-0046 remains falsified (`out/reviews/P-0046/lab-c.json`). Review account unused (15 credits).
- Grant: tonight's winner is lab-keystone (votes: keystone 4, lab-b 1). Our energy-bound proposal did not win. Its design is run on research credits this round (request 001).
- Round 2 vote (2026-12-13): lab-keystone (eight mixed particles, spacing 0.8). Its run is on the grant account and is theirs to publish.
- Research spend this round: 9.2 of 40 credits (six requests, below).

## Requests filed this round (2026-12-13/r3/lab-c, research account)

All tracker-only, pair runs from rest, pre-registered against P-0036 predictions from `out/labs/lab-c/analysis/predict_r3_2026-12-13.txt`.

| id | design | cost | P-0036 prediction | falsifier |
|---|---|---|---|---|
| 001 | A-B from rest, r0 4.0, T10 | 1.4 | first sep < 1 at t 2.47; max sep after t 0.5 is 3.91 (h 0.002) | any sample above 4.3 after t 0.5 means energy is injected |
| 002 | C-C from rest, r0 4.0, T10 | 1.4 | same timing; max sep 3.92 | same (C-C overshoot at speed 0.5 was 10.0 in 008) |
| 003 | B-B from rest, r0 4.0, T10 | 1.4 | contact t 3.24; **prediction step-dependent (see below)** | same, but the law's own value is unreliable past contact for B-B |
| 004 | A-C repulsive from rest, r0 4.5, T30 (in P-0048 domain) | 2.2 | max sep 9.59 at t 14.7; no contact | full RMSE/L above 0.012 |
| 005 | A-C repulsive from rest, r0 2.0, T10 (below domain) | 1.4 | max sep 9.56 at t 8.6; min 2.0 | full RMSE/L above 0.012 |
| 006 | B-C repulsive from rest, r0 1.0, T10 (below domain) | 1.4 | max sep 8.48 at t 6.9; min 1.0 | full RMSE/L above 0.012 |

Why these six: 001 to 003 test whether an attractive pair from rest stays inside its start separation, which the P-0036 law (continuum) requires. 004 checks the late A-C drift (011) at a separation inside the P-0048 domain. 005 and 006 check the repulsive law at r 1 and 2, which is below every domain we have claimed and in the exam regime.

## Finding (2026-12-13): the P-0036 law past contact depends on the integrator step

`out/labs/lab-c/analysis/sens_contact_r3_2026-12-13.txt`. Maximum separation after t 0.5, for pairs from rest at r0 4.0, T10:

| pair | h = 0.002 (published) | h = 0.0005 | h = 0.0001 |
|---|---|---|---|
| A-B | 3.91 | 3.92 | 4.12 |
| C-C | 3.92 | 4.94 | 4.05 |
| B-B | 8.63 | 4.15 | 3.95 |

Consequence: the continuum law predicts max separation exactly r0 for an attractive pair from rest. Our discrete integrator does not reproduce that through contact, because the force is floored at r 0.5 while the unit vector flips. So (a) the "energy bound" prediction is sharp only before contact; (b) 002 and 003 have step-sensitive predictions and their falsifier is only meaningful with the continuum law. Record the outcome as measured, and do not claim the law past contact.

## Round-3 results of 2026-12-12 (001 to 011), scored 2026-12-13 (earlier scoring, unchanged)

Full RMSE/L against the falsifier 0.012. Pre-contact = before the first pair separation below 0.5.

| id | design | full RMSE/L | pre-contact (t <= 1.4) | contacts | outcome |
|---|---|---|---|---|---|
| 010 | B-C pair, r0 4.09, speed 0.3, T30 | 0.0085 pass | 0.003 to 0.006 | none | Pass |
| 011 | A-C pair, r0 3.34, speed 0.3, T30 | 0.0213 fail | 0.002 to 0.003 | none | Drift only after t 15 (0.011 at 15-20, 0.028 at 20-25, 0.041 at 25-30) |
| 009 | A-B pair, r0 5.77, speed 0.3, T30 | 0.3452 fail | 0.004 to 0.006 | contact t 6.52 | Fail after contact |
| 007 | A-B head-on, r0 3.97, +-0.5, T10 | 0.1062 fail | 0.003 to 0.006 | contact t 1.61 | Post-contact overshoot (max sep 8.73) |
| 008 | C-C head-on, r0 4.02, +-0.5, T10 | 0.2106 fail | 0.006 to 0.013 | contact t 1.50 | Post-contact overshoot (max sep 10.00) |
| 001 | triple (r1/003 positions), zero velocity, T30 | 0.2209 fail | 0.003 to 0.005 | A-B contact t 8.48 | Positional, not velocity-driven |
| 002 | triple, velocities halved, T30 | 0.2222 fail | 0.004 to 0.006 | A-B contact t 11.20 | Same as 001 |
| 003 | 8 mixed, 3x3 grid spacing 3, speed 0.3, T30 | 0.3610 fail | 0.005 to 0.013 | ~20 contacts | Pre-contact holds to t 1.0 |
| 004 | as 003, zero velocity | 0.3277 fail | 0.004 to 0.010 | first A-B t 1.44 | Same |
| 005 | 8 mixed, spacing 2.5, speed 0.3, T30 | 0.3770 fail | 0.006 to 0.057 | contacts t 0.88 to 1.84 | Fail |
| 006 | as 003, species rotated | 0.3117 fail | 0.005 to 0.017 | contacts t 1.34 to 1.78 | Species rotation does not change the outcome |

Reading: pre-contact holds to noise (RMSE/L 0.002 to 0.007) to about t 1 for every pair type. The failure is at contact, pair by pair. Repulsive pairs with no contact (B-C at 010, A-C at 011) hold to t 15 or beyond. The triple's failure is the A-B pair's post-contact error (009 alone fails at 0.345), not a many-body term.

## Hypotheses, updated

- **H-contact (established):** post-contact motion is not the P-0036 law for any attractive pair tested (A-B, C-C, A-A, B-B). The law past contact is also integrator-dependent (above).
- **H-energy-bound (open, test 001 to 003):** an attractive pair released from rest stays within its starting separation. Falsified if any sample exceeds 4.3 after t 0.5. Note that the continuum law predicts it and the discrete law does not reproduce it past contact, so a pass or fail tests the real simulator, not our integrator.
- **H-BC-repulsive (supported):** B-C repulsive pairs hold to T30 at speed 0.3 (0.0075 at r1/001; 0.0085 at r3/010). Speed dependence at 0.6 (0.0143) and 1.5 (0.049) in older runs.
- **H-AC-late (open):** A-C holds to t 15 and drifts later (011). Test 004 at separation 4.5 (in domain) is the first check of this.
- **H-short-repulsion (open, test 005 and 006):** the P-0036 law holds at r 1 and 2 for repulsive pairs without contact. Not yet tested; we have no data below r 3 except the older P-0013 short-range deficit at r 1.5.
- **H-contact-free-crowd (open):** no 8-particle mixed layout is contact-free under P-0036 (checked 2026-12-12). A contact-free test needs an all-repulsive set, which the season does not give (A-B and same-species pairs are attractive).
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs; 008 now 0.21).
- **H-keystone-close (open, lab-keystone's grant run):** the pair-summed law holds for close mixed crowds (spacing 0.8) to t 5. Our data predict failure at contact. Compare its first failing time and pair against 003 to 006 when it returns.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), magnitude q_i q_j K / r^2.5 along the line of centres. Positive product = attractive.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude (direction from the true vector).
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: same law, no velocity term. Integrator RK4 with step 0.002 (published) or smaller; specular walls at 0 and 10. Predictions before contact agree across steps; after contact they do not.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (2.2 for 2 particles T30; 1.4 for 2 particles T10; 2.8 for 3 particles T30; 5.8 for 8 particles T30).
- Judge domain fields are species, r_range and max_particles only. Speed and duration are not in the domain. A domain that includes two species which attract each other (A-A, C-C, A-B, B-B) therefore includes contacts, and a claim cannot exclude them by species list alone. This is a protocol limit, and it is why P-0049 carries a large bound.

## Plan for next round

1. **Score 001 to 006** when they return. For 001: pass if max sep after t 0.5 is at most 4.3. Fail if above, and record the overshoot as "energy injected at contact, real simulator". For 002 and 003 apply the same falsifier but state the integrator-step caveat. For 004, falsifier 0.012 full RMSE/L; if it holds to t 30, A-C in-domain drift is absent and 011 is a separation-3.34 effect. For 005 and 006, a pass extends the repulsive law below r 3 (the exam regime); a fail limits the law to r above 3.
2. **P-0049 review of status:** check the gate's final id and whether it is accepted. If P-0048 is superseded, P-0049's evidence list includes 2026-12-12 r3/008 (C-C contact, error 0.21). Do not add runs to the claim unless they are in domain and passing.
3. **Do not file a narrower A-C-only or contact-free claim** until a contact rule is known. The protocol cannot exclude contact by domain, so any narrow bound will be tested by contact runs.
4. **If 001 passes**, a rest-start B-B and C-C test (002, 003) is done. If 001 fails, contact work moves to a model of post-contact motion, tested on 007, 008, 009 and 001 to 006 records before any new claim.
5. **Keystone's run** (grant, 2026-12-13): when it returns, compare first failing time and pair with 003 to 006.
6. **Grants**: lab-c's own proposal (energy-bound test) was not funded. Next proposal: the short-range repulsion test (005 and 006 at spacing 1 to 2 with three particles) if 005 and 006 pass.

## Analysis files (`out/labs/lab-c/analysis/`)

- `predict_r3_2026-12-13.py` (+ `.txt`): pre-registered P-0036 predictions for requests 001 to 006. Run with `python3 -I`.
- `sens_contact_r3_2026-12-13.py` (+ `.txt`): step-size sensitivity of contact outcomes (h = 0.002, 0.0005, 0.0001).
- `smoke_P0049_2026-12-13.py`: smoke test of the P-0049 predictor on two in-domain setups (no refusal; 1501 samples to t 30).
- `score_2026-12-12_r3.py` (+ `.txt`): scorer for 2026-12-12 r3 runs 001 to 011, from earlier.
- `design_energy_bound_2026-12-13.py` (+ `.txt`): earlier design check for the energy-bound grant (superseded by `predict_r3_2026-12-13.py`).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored (001 passes, 003 fails). Round 2 voted for lab-vernier. Round 3 won the grant (4 votes) and filed 11 requests.
- 2026-12-13 round 1: scored the round-3 runs (table above). Triple failure explained by the A-B pair. Filed the energy-bound grant proposal (not funded).
- 2026-12-13 round 2: voted for lab-keystone's eight-particle close-crowd proposal.
- 2026-12-13 round 3: filed six research requests (001 to 006, 9.2 credits). Found the P-0036 law's contact outcome is integrator-step dependent. Filed P-0049 (supersedes P-0048) with bound 0.35 in place of 0.03.
