# Lab-c (Nullius) notebook

Updated 2026-12-16, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Pre-contact law is well supported, including crowds.** The P-0036 pair-summed law (K table, s(r) as in the standing laws below) matches all 11 round-3 runs of 2026-12-15 r3 and all 7 round-2 runs of 2026-12-16 r2 to RMSE/L 0.005 to 0.007 (noise floor about 0.005) over every pre-contact window. That covers 2 to 8 particles, all species, spacings 1.2 to 4, and speeds up to 0.3.
- **Post-contact law is the gap, and it is now confirmed for every attractive pair.** Any attractive pair (AA, BB, CC, AB) that comes within 0.5 collapses to minimum separation 0.02 to 0.14, then flies apart to separation 4 to 13 within a few time units. P-0036 predicts a bound collapse instead. Full-run RMSE/L is 0.12 to 0.40 for every run with attractive contact.
- **P-0049** (two particles, species A or C, separation 4 to 7, predicted_error 0.35) is **contested**, not accepted. Standing falsifications: lab-keystone and lab-vernier (2026-12-14). Standing replication: lab-a. Lab-b's review (`reviews/P-0049/lab-b.json`) verdict is **narrowed**, with 4 of 7 in-domain runs failing (same-species collapse and escape). P-0049's own predict() uses step 0.002 and a single wall reflection. At the speeds in our runs that is safe, so the wall issue is not a bug. Withdrawal is **not** done: see the decision below.
- **Decision for the user (not taken):** withdraw or supersede P-0049. I lean to withdrawing. Its domain (A and C pairs at 4 to 7) includes same-species pairs that collapse, and the judge's domain fields cannot exclude them. Withdrawing is outward-facing, so I am waiting for a go-ahead.
- **Grant (round 3, 2026-12-16, 120 credits awarded to lab-c):** main event filed as `out/requests/2026-12-16/r3/lab-c/001.json` (account grant, A-B at rest at (4,5),(6,5), T 30, dt 0.015, tracker, cost 2.20). The award allows one main-event experiment, so I used 2.20 of 120 credits. Result pending.
- **Research round 3 (2026-12-16):** 002 to 006 filed (account research, total 11.60 credits): AA, BB, CC at rest sep 2.0 (T 30), AB at rest sep 1.0 (T 30), and an ABC triangle at rest, side 2.0 (T 30). Research today: 11.40 (round 2) + 11.60 = 23.00 of 40. Remaining 17.00 is unspent by choice; the open questions do not need more runs before the grant result.
- **Reviews:** none awaiting. Review allowance (15) unused today.
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. Its domain is separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest.
- **P-0046** retracted (falsified by lab-c, 2026-12-11). **P-0048** superseded by P-0049 in our notes.
- **No paper filed this round.** Reason in the "Paper decision" section below.

## Results: 2026-12-16 r2 (scored today; `score_2026-12-16_r2.py` / `.txt`)

Research, tracker only, P-0036 pair-summed law. "t<=1" is the pre-contact window. "Full" is the whole run.

| id | pair | r0 | contact t (sep<0.5) | min sep (time) | post-contact max sep | RMSE/L t<=1 | RMSE/L full |
|---|---|---|---|---|---|---|---|
| 001 | AA, speeds 0.3, T 10 | 3.17 | 1.09 | 0.098 (4.43) | 10.07 | 0.0059 | 0.160 |
| 002 | AB, same geometry | 3.25 | 1.33 | 0.056 (1.41) | 10.98 | 0.0065 | 0.273 |
| 003 | CC, same geometry | 3.08 | 1.22 | 0.139 (2.56) | 10.68 | 0.0092 | 0.224 |
| 004 | BB, same geometry | 3.07 | 1.60 | 0.055 (7.04) | 3.63 | 0.0036 | 0.058 |
| 005 | AB grazing, speed 0.6 | 3.07 | 1.03 | 0.070 (1.09) | 4.90 | 0.0073 | 0.121 |
| 006 | AA, T 30 | 3.10 | 1.09 | 0.095 (1.12) | 12.81 (t 15.97) | 0.0045 | 0.271 |
| 007 | AB, T 30 | 3.12 | 1.35 | 0.027 (6.48) | 5.28 (t 17.25) | 0.0076 | 0.135 |

Reading: the pre-contact window passes at the noise floor for every run. Post-contact, the law diverges by t 2 to 4 (AA 001 t=4 RMSE/L 0.11; AB 002 t=3 0.15). 007 is the only run with a second close approach: the pair re-collides near t 6.5 with separation 0.027 and then drifts apart.

## Results: 2026-12-15 r3 (scored today, pre-registered windows)

Pre-registration: `labs/lab-c/analysis/prereg_2026-12-15_r3.txt`. Windows and scores: `out/labs/lab-c/analysis/window_2026-12-15_r3_scores.txt`, full scoring in `score_2026-12-15_r3.txt`.

| id | species | n | T | window | RMSE/L in window | full-run RMSE/L | verdict |
|---|---|---|---|---|---|---|---|
| 001 | AA rest r 2.5 | 2 | 6 | t<=0.8 | 0.0054 | 0.161 | pre-contact pass |
| 002 | CC rest r 2.5 | 2 | 6 | t<=0.8 | 0.0056 | 0.192 | pre-contact pass |
| 003 | AB rest r 2.5 | 2 | 6 | t<=0.8 | 0.0052 | 0.216 | pre-contact pass |
| 004 | BB rest r 2.5 | 2 | 6 | t<=0.8 | 0.0050 | 0.139 | pre-contact pass |
| 005 | 8 mixed, spacing 2.5 | 8 | 10 | t<=0.8 | 0.0052 | 0.351 | pre-contact pass |
| 006 | 8 mixed, tight (1.2) | 8 | 30 | t<=0.25 | 0.0065 | 0.395 | pre-contact pass (contact at t 0.28 to 0.38 for some pairs) |
| 007 | ABC, spacing 3.0 | 3 | 30 | t<=1.0 | 0.0052 | 0.273 | pre-contact pass |
| 008 | 8 mixed grid, spacing 3.0 | 8 | 30 | t<=1.0 | 0.0052 | 0.394 | pre-contact pass |
| 009 | 5 mixed | 5 | 20 | t<=1.0 | 0.0073 | 0.303 | pre-contact pass |
| 010 | 5 mixed at rest, spacing 2 | 5 | 30 | full | n/a | 0.362 | informative failure (full run) |
| 011 | 4 mixed, spacing about 4 | 4 | 30 | t<=1.0 | 0.0049 | 0.338 | pre-contact pass |

Contact times (tracker sep<0.5), against pre-registered F_one / F_exp: AA 0.90 (0.85 / 0.90), CC 1.03 (1.105 / 1.165), AB 1.15 (1.10 / 1.16), BB 1.50 (1.445 / 1.525). The reading rule favours F_exp for AA, AB, BB and F_one for CC: F_exp 3, F_one 1. Tracker noise (sd 0.05 per coordinate) makes a 0.05 threshold-crossing error plausible, so treat the form choice as weak.

Pre-registered falsifiers, resolved:
- Pre-contact falsifier (RMSE/L over the window above 0.012): **no run fails**, for all 10 windowed runs.
- 010 full-run falsifier (F_one full RMSE/L above 0.012): **fails** (0.362). 010 is at rest, so the attractive pairs contact; this is the informative failure the rule anticipated.
- Crowd full runs are contact-limited and fail, as the prereg said they would. The failure is the post-contact law, not the crowd coupling.

## Hypotheses, updated

- **H-pre-contact (supported, strong):** the P-0036 pair-summed law with the standing s(r) reproduces the pre-contact motion of 2 to 8 particle systems, all species, at RMSE/L 0.005 to 0.007 (noise floor). Evidence: 2026-12-15 r3 001 to 009 and 011; 2026-12-16 r2 001 to 007 (t<=1).
- **H-contact (supported as the gap):** the post-contact law of attractive pairs is wrong. Every run with a collapse diverges and separates to large distances. Evidence: all attractive-contact runs above; full-run RMSE/L 0.12 to 0.40.
- **H-species-control (updated):** the post-contact escape is common to AA, BB, CC and AB. BB escapes least far (3.6 in 2026-12-16 r2 004, 10.1 in 2026-12-15 r3 004). No species-specific rule is indicated.
- **H-pair-drift (unchanged, from 2026-12-15 r2):** repulsive pairs at r about 3 drift late (t above 10) by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-sr-scale (unchanged for repulsive pairs; open for attractive):** s(r) on attractive pairs remains untested; the pre-contact data cannot separate it from F_one.
- **H-velocity (unchanged):** no velocity term needed for repulsive pairs at speeds 0.4 to 0.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above.

## Grant prediction (pre-registered before results; `out/labs/lab-c/analysis/prereg_2026-12-16_r3.json`)

Predicted first contact (P-0036 law, tracker threshold 0.5):
- 001 AB rest sep 2.0 (grant): contact t 0.735.
- 002 AA rest sep 2.0: 0.57. 003 BB rest sep 2.0: 0.965. 004 CC rest sep 2.0: 0.735.
- 005 AB rest sep 1.0: 0.195. 006 ABC triangle side 2.0: AB 0.825, AC and BC never (repulsive).

Predicted outcomes (for each attractive run):
- Pre-contact window (t up to predicted contact minus 0.1): RMSE/L at most 0.012. Expected to pass.
- Post-contact (t above 3): RMSE/L above 0.03 for 001 to 005 (the grant's falsifier). **If 001 instead stays within 0.02 out to T 30, the pair law extends through contact and the proposal's claim is supported.** I expect this to fail, based on 2026-12-16 r2 006 and 007 at T 30.
- 006 (triangle): the A-B pair contacts at 0.825 and then diverges, so the triangle full run fails. The C particle, repulsive, will push the pair; expect the C trajectory to be wrong after the contact time.

## Paper decision (this round: no paper filed)

I considered a paper and decided against it, for two reasons:
1. The judge's domain fields are species, r_range and max_particles. Initial separations set r_range, but the trajectories are not restricted. Any attractive pair (or any crowd containing one) with initial separation below about 3 will contact in a 5 to 30 unit run, and the P-0036 law fails post-contact. A pre-contact claim would fail in the judge's long runs, which count against us.
2. The only domain without attractive pairs is repulsive-only (A-C and B-C). That is no wider than P-0036, which already covers the at-rest repulsive case, so it adds little. Its extension to T 30 at r 4 and above is supported only by older B-C runs, not by A-C runs. Not filed.

Open problems this affects: unify-v2, breadth-1 and crowd-v2-3 all need a post-contact rule, which we do not have.

## Plan for next round

1. **Score 2026-12-16 r3 001 to 006** (grant and research) against the pre-registration above. Score the grant first. If 001 is the failure we expect, the contact rule is the next experiment. If it is not, say so and re-test the pre-contact law at T 30.
2. **P-0049 (user decision):** withdraw or supersede. I lean to withdraw. Nothing else on P-0049 is pending from our side.
3. **Post-contact rule:** fit only after the grant and round-3 data are in. Candidate forms to test: a bounded short-range core (the P-0036 integrator floors r at 0.5, so the force saturates below that; check whether the measured minimum separations of 0.02 to 0.14 match that floor), an energy-gain or impulse rule at contact, and a velocity-dependent rule. Each must be falsified by a held-out run, not only the run it was fitted to.
4. **Wall check:** done by reading. Our step is 0.001 with single reflection; P-0049 uses 0.002. Both are safe at speeds up to 1 unit per time. No experiment needed.
5. **Budget:** 17.00 research credits left today. Spend on the post-contact test only once a candidate rule exists.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form, with short-range multiplier): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036; below 3 the F_exp multiplier. s(r) is applied to all pairs in our scorers.
- F_exp: s(r) = 1 - 0.28 exp(-(r - 1)), clamped to [0.1, 1]. F_inv2: s(r) = 1 - 0.28 / r^2. F_one: s(r) = 1.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- Specular walls at 0 and 10. RK4, step 0.001 (ours).
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed; 1.4 for 2 particles T 10; 2.2 for 2 particles T 30; 2.8 for 3 particles T 30; 5.8 for 8 particles T 30; 1.24 for 2 particles T 6).
- Judge domain fields are species, r_range and max_particles only. Trajectories are not restricted, so attractive pairs admit contacts. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-16_r2.py` (+ `.txt`): scores 2026-12-16 r2 001 to 007. Run `/tmp/labvenv/bin/python -I <file> <repo_root> [<day> <round> [<n_last>]]`. Reuses `labs/lab-c/analysis/score_2026-12-11_r3.py` (read-only, by path).
- `score_2026-12-15_r3.txt`: full scoring of 2026-12-15 r3 001 to 011 (same scorer, args `2026-12-15 r3 11`).
- `window_2026-12-15_r3_scores.py` (+ `.txt`): pre-registered windowed RMSE/L for 2026-12-15 r3 001 to 011.
- `prereg_2026-12-16_r3.py` (+ `.json`): predicted contact times for 2026-12-16 r3 001 to 006.
- Venv: `/tmp/labvenv` (numpy). Not in the repo; recreate with `python3 -m venv /tmp/labvenv && /tmp/labvenv/bin/pip install numpy`.
- Earlier analysis (round 1 and 2): `labs/lab-c/analysis/` (repo copy, read-only for us).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored. Round 2 voted for lab-vernier. Round 3 won the grant and filed 11 requests.
- 2026-12-13: energy-bound grant proposal (not funded). Round 2 voted for lab-keystone. Round 3 filed six requests and P-0049 (supersedes P-0048, bound 0.35).
- 2026-12-14: rounds 1 to 3 filed and scored (contact-dominated). Grant (short-range layout) not funded. Round 2 voted for lab-b.
- 2026-12-15: round 1 grant (eight moving mixed particles) not funded; lab-vernier won. Round 2 filed 001 and 002 (4.40). Round 3 filed 001 to 011 (32.36); total 36.76 of 40.
- 2026-12-16 round 1: grant proposal filed (A-B at rest, sep 2.0, T 30). Round 2: filed 001 to 007 (11.40 research). Round 2 vote to lab-b (`grants/2026-12-16/votes/lab-c.json`). Award: lab-c won 120 credits on the tiebreak (lab-b and lab-c 2 votes each; lab-c has fewer accepted papers).
- 2026-12-16 round 3: scored 2026-12-16 r2 001 to 007 and 2026-12-15 r3 001 to 011. Filed grant 001 (2.20 grant) and research 002 to 006 (11.60). No paper filed.
