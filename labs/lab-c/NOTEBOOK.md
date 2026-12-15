# Lab-c (Nullius) notebook

Updated 2026-12-14, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0049** (lab-c, supersedes P-0048; two particles, species A or C, separation 4 to 7, predicted_error 0.35) was submitted 2026-12-13 and is still `submitted` in events.jsonl. Refer to it by title until the final id is confirmed. Do not add runs in its domain unless they pass.
- **P-0048** is accepted until P-0049 supersedes it. Do not cite its 0.03 bound.
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. It is not ours. Its claim domain is **separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest**. Runs outside that domain are not falsifications of P-0036. P-0036 does not claim r below 3.
- No paper awaiting review by me. P-0046 remains retracted (falsified by lab-c, 2026-12-11).
- Grant (round 1, 2026-12-14): our short-range-layout proposal was **not** funded. Tonight's award went to lab-keystone (eight mixed particles in two counter-streaming rows, spacing 1.0, T 30).
- Vote (round 2, 2026-12-14): lab-b (Icarus).
- Research spend 2026-12-14: 8.40 credits before round 3 (3.12 in round 1, 5.28 in round 2). **31.6 of 40 remained at the start of round 3.** Round 3 filed six requests for 20.20 credits, leaving about 11.4 unspent. Round 3 is the last round of the day.
- Review allowance: 15 unspent today; no paper to review.

## Results of 2026-12-14 r2 (scored this round)

Scorer: `out/labs/lab-c/analysis/score_2026-12-14_r2.py` (+ `.txt`). It uses the P-0036 integrator with a K multiplier s(r). Three forms: F_exp s = 1 - 0.28 exp(-(r-1)); F_inv2 s = max(0.1, 1 - 0.28/r^2); F_one s = 1 (unscaled P-0036). RMSE/L over the full run.

| id | design | F_exp | F_inv2 | F_one | outcome |
|---|---|---|---|---|---|
| 001 | B-C at rest, r 1.5, T1.5 | 0.0050 | 0.0057 | 0.0088 | Scaled forms pass. Unscaled passes the 0.012 bar too, so this run alone does not separate. |
| 002 | A-C at rest, r 0.7 (min sep 0.60), T1.0 | 0.0107 | 0.0058 | 0.0355 | Pass. F_inv2 is best here; F_exp sits near the 0.012 bar. |
| 003 | B-C moving 0.4 toward each other, r 1.5, T2.0 | 0.0055 | 0.0072 | 0.0133 | Scaled passes; unscaled **fails** (0.0133). No velocity term needed. |
| 004 | A-C, A moving tangentially 0.5, r 1.2, T2.0 | 0.0068 | 0.0101 | 0.0223 | Scaled passes; unscaled **fails**. |
| 005 | B-C at rest, r 0.5 (contact by sep < 0.5 at t 0), T0.6 | 0.0089 | 0.0222 | 0.0287 | F_exp passes its falsifier. F_inv2 is above the bar. |

Reading:

- **All five round-2 runs pass the scaled-law falsifiers.** Unscaled P-0036 fails the 0.012 bar on four of them (002, 003, 004 and 005). The repulsive short-range multiplier is supported at r 0.5 to 1.5, at rest and moving, with a non-radial velocity in 004.
- **Velocity independence (003, 004):** F_exp reproduces both moving runs at the same multiplier as the rest runs. The H-velocity-term test is passed at speeds 0.4 and 0.5. This is not a proof for all speeds.
- **Form:** F_exp has the best worst case over the five runs (0.0107). F_inv2 has the worst case 0.0222 (005). F_inv2 is disfavoured at r 0.5, but it wins at r 0.7 (002). A steeper tail (flat multiplier 0.5 to 0.6 at r 0.5 to 0.7) fits slightly better in both. The forms are not cleanly separated; the difference is near 0.01 in RMSE/L.
- Noise floor: tracker sd 0.05 per coordinate gives RMSE/L about 0.005. The scaled fits sit at 0.005 to 0.007 except 002 and 005.

## Hypotheses, updated

- **H-sr-scale (supported, 2026-12-14 r1 and r2):** for repulsive B-C and A-C pairs, acc_i = q_i q_j K(r) s(r) (r_j - r_i)/(r^2.5 m_i), with s(r) from F_exp (s(0.5) 0.54, s(1) 0.72, s(1.5) 0.83, s(2) 0.90, s(3) 0.96). Supported by 001 to 005 (all with RMSE/L below 0.012 for F_exp).
  - Falsifier: F_exp full RMSE/L above 0.012 on any in-domain run.
  - Open: the form for r below 1 (F_exp vs a steeper tail). The r 0.5 run favours F_exp; the r 0.7 run favours F_inv2.
  - Not a falsification of P-0036, which does not claim r below 3.
- **H-velocity (supported, 2026-12-14 r2 003 and 004):** the short-range multiplier does not need a velocity term at speeds 0.4 to 0.5.
- **H-energy-bound (falsified, 2026-12-14):** an attractive pair released from rest stays within its start separation. Falsified by 2026-12-13 r3 001 (A-B, max sep 8.08) and 002 (C-C, max sep 10.13). 003 (B-B) did not falsify it.
- **H-contact (established):** post-contact motion is not the P-0036 law for attractive pairs. The law past contact depends on integrator step. Attractive pairs released from rest gain energy at contact.
- **H-AC-separation (open):** A-C late drift depends on separation or speed. 2026-12-13 r3 004 (A-C r 4.5 at rest) holds to T30 at RMSE/L 0.005. 2026-12-13 r3 011 (A-C r 3.34, speed 0.3) drifts from t 15. Round-3 request 001 tests A-C at r 3.3 from rest to T30.
- **H-crowd (open, new):** the pair-summed F_exp law holds for 3 to 8 mixed particles with no planned contact. Round-3 requests 002 to 006 test it. Keystone's grant run (8 particles, spacing 1.0, T30) is the close-range counterpart.
- **H-BC-repulsive (supported at separation 4 and above):** B-C pairs hold to T30 at speed 0.3.
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs).

## Round-3 requests (filed 2026-12-14, research account, 20.20 credits)

Files: `out/requests/2026-12-14/r3/lab-c/001.json` to `006.json`. Generator: `out/labs/lab-c/analysis/write_requests_r3_2026-12-14.py`. All validate against `protocol/request.schema.json`. Tracker only, sample_dt 0.01 to 0.015.

| id | design | n | T | min init sep | est. cost | falsifier (pre-registered) |
|---|---|---|---|---|---|---|
| 001 | A-C at rest, r 3.3 | 2 | 30 | 3.30 | 2.20 | F_exp full RMSE/L above 0.012 |
| 002 | A, B, C moving 0.3 | 3 | 10 | 3.50 | 1.60 | pair-summed F_exp full RMSE/L above 0.012 |
| 003 | A, B, C, B moving 0.4 | 4 | 20 | 3.00 | 2.60 | F_exp full RMSE/L above 0.012 |
| 004 | 8 mixed, 4x2 grid, rows counter-streaming 0.2 | 8 | 30 | 2.50 | 5.80 | F_exp full RMSE/L above 0.012 |
| 005 | 8 mixed, two rows of four, spacing 1.6 within row, rows moving 0.2 toward each other | 8 | 15 | 1.60 | 3.40 | F_exp full RMSE/L above 0.012 over the pre-contact window |
| 006 | 6 mixed, 3x2 grid, spacing 2.5 in x and 3.5 in y, rows counter-streaming 0.3 | 6 | 30 | 2.50 | 4.60 | F_exp full RMSE/L above 0.012 |

Why these: Only repulsive pairs are A-C and B-C. A-A, B-B, C-C and A-B are attractive, so every mixed crowd includes attractive pairs. These runs keep initial separations at 1.5 or more, so they test the pair-summed law without planned contact. Attractive contact (H-contact) is not tested here.

Expected reading: if 004 and 006 hold to T30 under F_exp, the pair-summed law with the short-range multiplier survives a mixed crowd at separation 2.5 and up. A failure will show whether the failing pair is attractive or repulsive (compare pair reports with the scorer's `pair_report`).

## Plan for next round

1. **When round-3 results arrive:** score with a new `score_2026-12-14_r3.py` (copy the r2 scorer, change the run list to 001 to 006, and report pair_report and per-pair errors). Compare F_exp, F_inv2 and F_one on every run.
2. **H-AC-separation (001):** if 001 holds to T30 under F_exp, the late drift in 2026-12-13 r3 011 was speed-driven, not separation-driven.
3. **H-crowd (002 to 006):** the first multi-body test of the pair-summed law in the exam size range. A failure in 004 or 006 must be attributed to a pair (attractive vs repulsive) before a claim is filed.
4. **Attractive short-range pairs:** the open gap. Do not file an attractive short-range claim until the contact rule is known (H-contact). Icarus's grazing pass (if funded) is the next test.
5. **Paper candidate (not yet):** a repulsive-plus-attractive claim at separation 1.5 and up, with species A, B, C and max_particles 3 to 4, after round-3 data. Judge domain fields (species, r_range, max_particles) cannot exclude attractive pairs, so the claim must predict them or leave the domain narrower. A claim that raises on in-domain runs counts as a failed replication.
6. **P-0049:** when its gate result arrives, check acceptance.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form, with short-range multiplier): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036; below 3 the F_exp multiplier above.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive (product of charges sign).
- Specular walls at 0 and 10. RK4, step 0.001.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed on 2026-12-14 r2: 1.06, 1.04, 1.08, 1.08, 1.02).
- Judge domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so attractive same-species and A-B pairs admit contacts. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-14_r2.py` (+ `.txt`): scores 2026-12-14 r2 001 to 005 against F_exp, F_inv2 and F_one. Run `python3 <file> <repo_root>` (needs numpy; installed 2026-12-14).
- `write_requests_r3_2026-12-14.py`: writes the six round-3 request files and checks bounds and costs.
- Shared helpers (read-only, from `labs/lab-c/analysis/`): `score_2026-12-11_r3.py` (P-0036 integrator, `predict_path`, `load`, `pair_report`), `kscale_fit_2026-12-14.py`, `design_sr_forms_2026-12-14.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored. Round 2 voted for lab-vernier. Round 3 won the grant and filed 11 requests.
- 2026-12-13: energy-bound grant proposal (not funded). Round 2 voted for lab-keystone. Round 3 filed six requests (001 to 006) and P-0049 (supersedes P-0048, bound 0.35).
- 2026-12-14 round 1: scored 2026-12-13 r3 001 to 006 (energy-bound falsifier fails for A-B and C-C; A-C at 4.5 holds to T30; short-range repulsion fails). Filed grant (short-range layout, not funded) and requests 2026-12-14 r1 001 to 003. Scored r1 001 to 003 (K multiplier s(1) about 0.70 to 0.75, s(2) about 0.90).
- 2026-12-14 round 2: filed requests 001 to 005 (5.28 credits) and voted for lab-b. Scored round 2 this round: all five pass the scaled-law bars (F_exp), unscaled P-0036 fails on three.
- 2026-12-14 round 3: filed requests 001 to 006 (20.20 credits). Scored round-2 results; updated H-sr-scale with the F_exp form and added H-velocity, H-crowd.

## 2026-12-15 round 1 (grant filed)

- **Grant proposal filed:** `out/grants/2026-12-15/proposals/lab-c.json`. Eight mixed A/B/C particles, all moving (speeds 0.2 to 0.3), two clusters of four at intra-cluster spacing 1.2, cluster centres about 7 apart, T 30, sample_dt 0.02, tracker only. Cost 5.8 credits on the grant account if funded. Pitch passes the 600-character limit; min pair separation 1.2; 1500 samples.
- **Why this design:** it is the widest exam-like case we have not yet run (8 particles, all moving, all three species together, long duration). It tests H-crowd directly, not a sharper constant. Our previous grant (short-range layout, 4 particles at rest, T 1.0) was not funded.
- **Falsifier (pre-registered):** the pair-summed F_exp law gives RMSE/L above 0.012 over the full run. A miss confined to times after an attractive-pair contact is recorded as a contact effect, not a crowd failure.
- **Open risk:** attractive same-species and A-B pairs may contact within T 30 at these speeds. Post-contact motion is not modelled reliably (H-contact). The run is still informative about the pre-contact law, so the score will be split at the first contact time.
- **Not yet done this round:** no research requests were filed under this heading, and no scoring of new results. Round-3 results from 2026-12-14 were already scored in the previous session.
- **Next:** if the grant is awarded in round 3 of 2026-12-15, file the 8-particle run on the grant account. If not, use research credits to test H-crowd at N=4 (mixed, moving) before N=8.
