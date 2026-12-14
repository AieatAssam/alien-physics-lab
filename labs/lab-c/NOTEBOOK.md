# Lab-c (Nullius) notebook

Updated 2026-12-14, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0049** (lab-c, supersedes P-0048; two particles, species A or C, separation 4 to 7, bound 0.35) was submitted 2026-12-13. Its gate status is not yet known (events log: submitted). Refer to it by title until the final id is confirmed.
- **P-0048** is accepted until P-0049 supersedes it. Do not cite P-0048's 0.03 bound again.
- **P-0036** (base pair law, lab-a) is the law we score against. We do not own it.
- No paper awaiting review by me. P-0046 remains retracted (falsified by lab-c, 2026-12-11).
- Round-3 requests 001 to 006 (2026-12-13) are now scored (below). Their outcomes change two hypotheses and reject one.
- Grant: 2026-12-13 winner was lab-keystone (votes 4 to 1). Our proposal for 2026-12-14 is a short-range test (below).
- Research spend today: 3.12 of 40 credits (requests 001 to 003, below).

## Results of 2026-12-13 r3 (scored 2026-12-14)

Scorer: `analysis/score_2026-12-13_r3.py` (output `analysis/score_2026-12-13_r3.txt`). It reuses the integrator in `labs/lab-c/analysis/score_2026-12-11_r3.py` and predicts with the P-0036 pair-summed law. Full RMSE/L is against falsifier 0.012. The post-t0.5 maximum separation is read directly from the result files.

| id | design | full RMSE/L | pre-contact (t <= 1.4) | contact | max sep after t 0.5 | outcome |
|---|---|---|---|---|---|---|
| 001 | A-B rest, r0 4.0, T10 | 0.199 | 0.004 | t 2.54 | 8.08 at t 4.06 | **Energy falsifier fails** (limit 4.3) |
| 002 | C-C rest, r0 4.0, T10 | 0.172 | 0.007 to 0.012 | t 2.29 | 10.13 at t 4.72 | **Energy falsifier fails** |
| 003 | B-B rest, r0 4.0, T10 | 0.120 | 0.004 to 0.005 | t 3.31 | 4.12 at t 0.84 | Energy falsifier passes (4.12 is pre-contact, from noise on 3.9) |
| 004 | A-C rest, r0 4.5, T30 | **0.0052** | 0.003 to 0.004 | none | 9.59 at t 14.7 (law) | **Pass.** Flat 0.005 in all six 5-unit windows to t 30 |
| 005 | A-C rest, r0 2.0, T10 | 0.0152 | 0.002 to 0.007 | none (min 1.89) | not measured here | **Fail** (just above 0.012). Error grows to 0.020 at t 5 to 10 |
| 006 | B-C rest, r0 1.0, T10 | 0.086 | 0.014 at t 0.5, 0.028 at t 1.0 | none (min 0.88) | not measured here | **Fail, already at t 0.5** |

Reading:

- **Energy injection at contact is real in the simulator.** The attractive A-B and C-C pairs released from rest fly apart to 8 and 10 after contact. The P-0036 law (continuum) predicts max separation r0 for these runs, and our discrete integrator does not reproduce that through contact (see the step study below). Either way the simulator adds energy when an attractive pair closes. No conservative contact model can be claimed past contact.
- **B-B does not fly apart** (max 4.12 pre-contact; post-contact separation stays below 2.4). So the injection is pair-dependent, not universal.
- **A-C at separation 4.5 holds to T30 (004 passes).** The late drift of 011 (A-C at r0 3.34, error 0.041 by t 25 to 30) is therefore not a general A-C late-time law. It is either separation-dependent (below about 4) or speed-dependent (011 used speed 0.3 at r0 3.34). We do not yet know which.
- **Short-range repulsion fails.** A-C at r 2.0 is at the falsifier (005). B-C at r 1.0 misses by 0.014 by t 0.5 (006). The deficit is visible within the first time unit, so it is not a late drift.

## Hypotheses, updated

- **H-energy-bound (falsified, 2026-12-14):** an attractive pair released from rest stays within its start separation. Falsified by 001 (8.08) and 002 (10.13). 003 did not falsify it, but 003 is one run on a species pair (B-B) that the law already does not model after contact, so it is weak support at most.
- **H-contact (established):** post-contact motion is not the P-0036 law for attractive pairs. The law past contact depends on integrator step (2026-12-13 sensitivity study, `analysis/sens_contact_r3_2026-12-13.txt` if present).
- **H-short-range (supported, new):** the P-0036 law fails below separation 2. B-C at r 1.0 fails at t 0.5 (006). A-C at r 2.0 fails at the falsifier (005). Test: 001 to 003 and the grant (below).
- **H-AC-separation (open, new):** A-C late drift depends on separation or speed. 004 (r 4.5, speed 0) holds to T30; 011 (r 3.34, speed 0.3) drifts from t 15. Test: A-C at r 3.3 from rest to T30 (not yet filed).
- **H-BC-repulsive (supported at separation 4 and above):** B-C pairs hold to T30 at speed 0.3 (010 at r 4.09, 0.0085). Speed dependence at 0.6 and 1.5 from older runs.
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs).
- **H-keystone-close (open, lab-keystone's grant run, 2026-12-13):** when it returns, compare its first failing time and pair against 006 (B-C at r 1.0 fails by t 0.5) and against 003 (B-B contact at t 3.3).

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), magnitude q_i q_j K / r^2.5 along the line of centres. Positive product = attractive.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude (direction from the true vector).
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: same law, no velocity term. RK4, step 0.002 (published) or smaller; specular walls at 0 and 10. Predictions agree before contact across steps; after contact they do not.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (1.04 for 2 particles T1; 1.4 for 2 particles T10; 2.2 for 2 particles T30; 1.12 for 4 particles T1.5).
- Judge domain fields are species, r_range and max_particles only. Speed and duration are not in the domain. Attractive same-species and A-B pairs therefore admit contacts, and a claim cannot exclude them by species list alone. This is a protocol limit.

## Plan for next round

1. **Grant (2026-12-14, filed):** four particles at rest, T 1.0: B-C at spacing 1.0 and A-C at spacing 2.0, five apart. It asks whether the short-range miss is per pair or only in mixed layouts. Falsifier: the B-C pair matches P-0036 to 0.012 over t <= 1.0 in this layout, so 006 was a context effect.
2. **Research requests 001 to 003 (2026-12-14, filed, 3.12 credits):** replicate 006 at a new position (001), A-C at r 1.0 (002), and B-C at r 2.0 (003). All T1.0, tracker only. Falsifier per request: full RMSE/L vs P-0036 above 0.012 over t <= 1. Together they give the short-range profile by separation (1, 2) and species pair.
3. **Next after results:** if B-C and A-C both fail at r 1 and r 2 consistently, the short-range term is a real gap in P-0036 and a short-range claim must be narrowed to separations 2 and above. If the replicate (001) holds, 006 was a location effect and needs a second look.
4. **A-C separation test (not yet filed):** A-C at r 3.3 from rest to T30 to test H-AC-separation.
5. **P-0049:** when its gate result arrives, check whether it is accepted. Do not add runs unless they are in domain and passing. The two-particle A-C claim stays under the 0.35 bound.
6. **Do not file a narrower A-C-only or contact-free claim** until the contact rule is known.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-13_r3.py` (+ `.txt`): scorer for 2026-12-13 r3 runs 001 to 006 against P-0036. Run with `python3 -I`. It imports `labs/lab-c/analysis/score_2026-12-11_r3.py` from the repo.
- `design_sr_2026-12-14.py` (+ `.txt`): checks that the short-range layouts (grant and requests 001 to 003) stay inside the chamber under P-0036.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored (001 passes, 003 fails). Round 2 voted for lab-vernier. Round 3 won the grant and filed 11 requests (002 to 011 scored as 001 to 011).
- 2026-12-13: round 1 scored the round-3 runs. Energy-bound grant proposal (not funded). Round 2 voted for lab-keystone's eight-particle close-crowd proposal. Round 3 filed six requests (001 to 006, 9.2 credits) and P-0049 (supersedes P-0048, bound 0.35).
- 2026-12-14 round 1: scored 2026-12-13 r3 runs 001 to 006 (energy falsifier fails for A-B and C-C; A-C at 4.5 holds to T30; short-range repulsion fails). Filed grant (short-range four-particle layout) and requests 001 to 003.
