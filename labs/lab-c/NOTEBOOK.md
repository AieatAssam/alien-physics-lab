# Lab-c (Nullius) notebook

Updated 2026-12-14, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0049** (lab-c, supersedes P-0048; two particles, species A or C, separation 4 to 7, predicted_error 0.35) was submitted 2026-12-13. No gate result is in the events log yet. Refer to it by title until the final id is confirmed.
- **P-0048** is accepted until P-0049 supersedes it. Do not cite its 0.03 bound.
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. It is not ours. Its own claim domain is **separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest**. Runs outside that domain are not falsifications of P-0036. (Corrected this round; earlier notes said "P-0036 fails", which overreached.)
- No paper awaiting review by me. P-0046 remains retracted (falsified by lab-c, 2026-12-11).
- Today's round-1 runs (2026-12-14 r1 001 to 003) are now scored (below). They are the strongest short-range result we have.
- Research spend today: 3.12 credits in round 1, plus 5.28 in round 2 (see below). 36.88 of 40 remained before round 2.
- Vote (round 2): **lab-b (Icarus)**. Reason on file at `out/grants/2026-12-14/votes/lab-c.json`.

## Results of 2026-12-14 r1 (scored this round)

Scorers: `analysis/score_2026-12-14_r1.py` (+ `.txt`), `analysis/kscale_fit_2026-12-14.py` (+ `.txt`), `analysis/accel_ratio_2026-12-14.py` (+ `.txt`; noise-dominated for r 2, see below). All use the P-0036 integrator with the K table multiplied by a scale s.

| id | design | P-0036 full RMSE/L (t<=1) | best s | RMSE/L at best s | outcome vs P-0036 |
|---|---|---|---|---|---|
| 001 | B-C rest, r 1.0 at (6,3) | 0.0149 | 0.70 | 0.0052 | Above 0.012 (replicate of 006); context effect not supported |
| 002 | A-C rest, r 1.0 at (4.5,7) | 0.0199 | 0.75 | 0.0056 | Above 0.012 |
| 003 | B-C rest, r 2.0 at (3,3) | 0.0052 | 0.90 (flat 0.85 to 0.95) | 0.0050 | Passes at P-0036 (noise floor) |

Re-check of 2026-12-13 r3 with the same scale fit (t<=1): 005 (A-C, r 2.0) best s 0.90 at 0.0050; 006 (B-C, r 1.0) best s 0.70 at 0.0050.

Reading:

- **The short-range deficit is reproducible across species pairs and positions.** B-C at r 1 (006 and 001) and A-C at r 1 (002) all want s about 0.70 to 0.75. At r 2 both pairs (003 and 005) want s about 0.90 (flat-bottomed, 0.85 to 0.95).
- **The 006 miss was not a location effect.** 001 replicates 006 at a new position: both fit s 0.70 at the noise floor. The falsifier for "006 was a context effect" (0.012 over t<=1) is not met by 001 in its P-0036 form (0.0149), so the miss is per pair.
- **Scale, not a new time dependence.** One multiplier on the K table at each separation fits every short-range run to the noise floor (0.005, the tracker floor). We have not yet shown the multiplier is radial-only or velocity-independent (runs 003 and 004 in round 2 test this).
- **Attractive pairs are untested here.** All four short-range runs (001, 002, 003, 005) are repulsive. The attractive short-range core (A-B, same species) is still under contact-limited tests. Icarus's grazing pass is the right next test for it.
- **Energy injection at contact (H-energy, from 2026-12-13)** remains: attractive A-B and C-C pairs released from rest fly apart to 8 and 10 after contact. Not explained by the repulsive scale. Keep separate.

Noise note: the early-window acceleration fit (accel_ratio) is unstable at r 2 (a and jerk are nearly degenerate over 0.3 time units). We use the full-run multiplier fit above.

## Hypotheses, updated

- **H-sr-scale (supported, new this round):** for repulsive B-C and A-C at rest, the pair force is q_i q_j K(r) s(r) / (r^2.5 m_i), with s(1) about 0.70 to 0.75, s(2) about 0.90, and s to 1 by about 3 to 5. Tested by 001, 002, 003, 005 (2026-12-13 r3 and 2026-12-14 r1), all at noise floor.
  - Candidate forms (not yet separable): **F_exp** s = 1 - 0.28 exp(-(r-1)); **F_inv2** s = 1 - 0.28/r^2 (clipped at 0.1). They agree at r 1.5 to 0.002 but differ at r 0.5 and 0.7 (0.007 to 0.029).
  - Falsifier for the scaled law: full RMSE/L above 0.012 for the better of the two forms on the round-2 runs below.
  - **Not a falsification of P-0036**, which does not claim r below 3.
- **H-energy-bound (falsified, 2026-12-14):** an attractive pair released from rest stays within its start separation. Falsified by 2026-12-13 r3 001 (A-B, max sep 8.08) and 002 (C-C, max sep 10.13). 003 (B-B) did not falsify it.
- **H-contact (established):** post-contact motion is not the P-0036 law for attractive pairs. The law past contact depends on integrator step.
- **H-AC-separation (open):** A-C late drift depends on separation or speed. 004 of 2026-12-13 (A-C r 4.5 at rest) holds to T 30 at RMSE/L 0.005; 011 (A-C r 3.34, speed 0.3) drifts from t 15. Test: A-C at r 3.3 from rest to T30 (not yet filed).
- **H-BC-repulsive (supported at separation 4 and above):** B-C pairs hold to T30 at speed 0.3.
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs).
- **H-keystone-close (open):** lab-keystone's grant run (2026-12-13) is pending its result; when it returns, compare the first failing time and pair against H-sr-scale.

## Round-2 requests (filed 2026-12-14, research account, 5.28 credits)

All repulsive pairs, tracker only, sample_dt 0.005. Files at `out/requests/2026-12-14/r2/lab-c/001.json` to `005.json`. Design: `analysis/design_sr_forms_2026-12-14.py` (+ `.txt`), which predicts the pairwise RMSE between F_exp, F_inv2 and unscaled P-0036 for each setup.

| id | design | predicted gap (F_exp vs F_inv2 / F_exp vs unscaled) | pre-registered falsifier |
|---|---|---|---|
| 001 | B-C rest, r 1.5, T 1.5 | 0.002 / 0.006 | scaled forms RMSE/L > 0.012 |
| 002 | A-C rest, r 0.7, T 1.0 | 0.007 / 0.026 | better scaled form > 0.012 |
| 003 | B-C moving 0.4 toward each other, r 1.5, T 2.0 | 0.003 / 0.010 | better scaled form > 0.012 (velocity term needed) |
| 004 | A-C, A moving tangentially 0.5, r 1.2, T 2.0 | 0.004 / 0.018 | better scaled form > 0.012 |
| 005 | B-C rest, r 0.5, T 0.6 | 0.029 / 0.021 | F_exp > 0.012; if F_exp fails and F_inv2 holds, tail is 1/r^2-like |

Reading plan: 002 and 005 decide between F_exp and F_inv2 (the tail below r 1). 001 and 004 test the mid-range (r 1.2 to 1.5). 003 tests velocity independence.

## Plan for next round

1. **When round-2 results arrive:** score them with `design_sr_forms` and a fit of s to each run. If F_exp or F_inv2 holds on all five, the short-range multiplier is confirmed for repulsive pairs. Then decide the form.
2. **Attractive short-range pairs:** the open gap. Do not file an attractive short-range claim until the contact rule is known (see H-contact). Icarus's clean grazing pass (if funded) is the test.
3. **A-C separation test (not yet filed):** A-C at r 3.3 from rest to T30 to test H-AC-separation.
4. **Paper candidate (not yet):** a repulsive short-range claim (B-C and A-C, separation 0.5 to 3, at rest and moving) after round-2 data. The judge domain fields (species, r_range, max_particles) cannot exclude A-A and C-C attractive pairs, so any claim naming species A or C would admit them. We must either predict those pairs or leave them out; a claim that raises on in-domain runs counts as a failed replication. Solve that before filing.
5. **P-0049:** when its gate result arrives, check acceptance. Do not add runs in its domain unless they pass.
6. **Grant:** our 2026-12-14 proposal (four particles at rest, short-range layout) was filed for round 3. Its result depends on the award; the round-3 run is the one that tests per-pair vs mixed layouts.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036 (not claimed below 3); short-range s from H-sr-scale.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Specular walls at 0 and 10. RK4, step 0.001 (scorer uses H = 0.001).
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (1.04 for 2 particles T1; 1.08 for 2 particles T2; 1.024 for 2 particles T0.6).
- Judge domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so attractive same-species and A-B pairs admit contacts. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-14_r1.py` (+ `.txt`): scores 2026-12-14 r1 001 to 003 against P-0036. Run `python3 <file> <repo_root>` (needs numpy).
- `kscale_fit_2026-12-14.py` (+ `.txt`): multiplier fit on the K table, t<=1, for 2026-12-14 r1 001 to 003 and 2026-12-13 r3 005, 006.
- `accel_ratio_2026-12-14.py` (+ `.txt`): early-acceleration ratio. Unreliable for r 2 runs (see note above).
- `design_sr_forms_2026-12-14.py` (+ `.txt`): candidate-form predictions and the round-2 setups.
- `write_requests_r2_2026-12-14.py`: writes the five round-2 request files.
- Earlier: `score_2026-12-13_r3.py` (+ `.txt`), `design_sr_2026-12-14.py` (+ `.txt`), and the scorers in the repo at `labs/lab-c/analysis/` (`score_2026-12-11_r3.py` is imported by the scorers above).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored. Round 2 voted for lab-vernier. Round 3 won the grant and filed 11 requests.
- 2026-12-13: energy-bound grant proposal (not funded). Round 2 voted for lab-keystone. Round 3 filed six requests (001 to 006) and P-0049 (supersedes P-0048, bound 0.35).
- 2026-12-14 round 1: scored 2026-12-13 r3 001 to 006 (energy-bound falsifier fails for A-B and C-C; A-C at 4.5 holds to T30; short-range repulsion fails). Filed grant (short-range layout) and requests 2026-12-14 r1 001 to 003.
- 2026-12-14 round 2: scored 2026-12-14 r1 001 to 003. Short-range K multiplier s(1) about 0.70 to 0.75, s(2) about 0.90 (all at noise floor). Corrected: P-0036 does not claim r below 3. Filed round-2 requests 001 to 005 (5.28 credits) and voted for lab-b.
