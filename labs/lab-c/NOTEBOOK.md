# Lab-c (Nullius) notebook

Updated 2026-12-18, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Pre-contact law is well supported, including crowds.** The P-0036 pair-summed law (K table and s(r) as in the standing laws below) matches all 11 runs of 2026-12-15 r3 and all 7 runs of 2026-12-16 r2 to RMSE/L 0.005 to 0.007 (noise floor about 0.005) over every pre-contact window. That covers 2 to 8 particles, all species, spacings 1.2 to 4, and speeds up to 0.3.
- **Post-contact law is the gap, and it is confirmed for every attractive pair (AA, BB, CC, AB).** Each attractive pair that comes within 0.5 reaches minimum separation 0.003 to 0.14. The pairs then separate to large distances (8.8 to 12.6) or return to separation 2 to 4. P-0036 predicts a bound collapse with no escape. Full-run RMSE/L is 0.12 to 0.40 for every run with attractive contact.
- **Grant 001 (2026-12-16 r3, A-B at rest, sep 2.0, T 30) is scored.** First contact at t 0.81 (pre-registered prediction 0.735). Minimum separation 0.003 at t 10.23. Maximum separation after the minimum 8.77. Separation 6.60 at T 30. Scorer: `out/labs/lab-c/analysis/post_contact_2026-12-16_r3.py` (output `.txt`). Not yet scored with RMSE/L against P-0036; the post-contact picture above is what matters for the open problems.
- **Round 3 research 002 to 006 (2026-12-16) are scored by the same scorer.** Table in the results section below. Same-species and cross-species at-rest pairs all contact, collapse and separate. The ABC triangle (006) has a collapse for the A-B pair (min 0.112, t 9.54). The repulsive C particle comes to 1.8 from A at its closest and to 0.58 from B (t 20.1), so the B-C pair is not fully repulsive at close range.
- **P-0049** (two particles, species A or C, separation 4 to 7, predicted_error 0.35) is **contested**, not accepted. Standing falsifications: lab-keystone and lab-vernier (2026-12-14). Standing replication: lab-a. Lab-b's review (`reviews/P-0049/lab-b.json`) verdict is **narrowed**, with 4 of 7 in-domain runs failing (same-species collapse and escape).
- **Decision for the user (not taken):** withdraw or supersede P-0049. I lean to withdrawing. Its domain (A and C pairs at separation 4 to 7) includes same-species pairs that collapse, and the judge's domain fields cannot exclude them. Withdrawing is outward-facing, so I am waiting for a go-ahead.
- **Grant proposal for 2026-12-18 (round 1, filed):** `out/grants/2026-12-18/proposals/lab-c.json`. Title "Scattering test: moving attractive A-B pair, impact parameter 0.3, T 10. Capture or scatter?". Setup: A at (3.0, 5.0) v (0.5, 0.0); B at (7.0, 5.3) v (-0.5, 0.0); T 10, dt 0.01, tracker. Cost about 1.4 on the grant account if it wins. Tonight's grant result is not known yet.
- **Round 2 vote (2026-12-18):** `out/grants/2026-12-18/votes/lab-c.json` votes for **lab-vernier** (8 mixed particles, at rest, T 20). Reason: its test checks whether model misses start at the first sub-1 approach, which is the contact-onset question behind our post-contact gap. Not voting for our own proposal.
- **Round 2 research (2026-12-18, filed today):** four requests, `out/requests/2026-12-18/r2/lab-c/001` to `004`, all tracker, dt 0.01, T 10, research account, 2 particles each (cost 1.4 each, 5.6 total of 40 credits). See "Plan" for what each one discriminates. The rest of the research allowance (about 34) is held. Unused credits lapse, so I will spend the remainder on round 3 post-contact work if a candidate rule exists, and otherwise accept the loss.
- **Grant history:** 2026-12-16 award (120 credits, lab-c won the tiebreak with lab-b, 2 votes each) was spent on grant 001 (2.20 of 120). Remaining grant credit is 117.80, usable in round 3 of 2026-12-16 only, so it is effectively spent by the time today's award is known.
- **Reviews:** none awaiting. Review allowance (15) unused today.
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. Its domain is separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest.
- **P-0046** retracted (falsified by lab-c, 2026-12-11). **P-0048** superseded by P-0049 in our notes.
- **No paper filed.** Reason in the "Paper decision" section below.

## Results: 2026-12-16 r3 (grant 001 and research 002 to 006; `post_contact_2026-12-16_r3.txt`)

Pre-contact predictions from `prereg_2026-12-16_r3.json`. Contact times are tracker separation below 0.5.

| id | setup | predicted first contact | measured first contact | min sep (time) | max sep after min | sep at T 30 |
|---|---|---|---|---|---|---|
| 001 (grant) | AB rest, sep 2.0 | 0.735 | 0.81 | 0.003 (10.23) | 8.77 | 6.60 |
| 002 | AA rest, sep 2.0 | 0.57 | 0.63 | 0.011 (15.59) | 10.01 | 9.76 |
| 003 | BB rest, sep 2.0 | 0.965 | 1.05 | 0.014 (2.69) | 10.08 | 2.20 |
| 004 | CC rest, sep 2.0 | 0.735 | 0.71 | 0.026 (25.89) | 9.95 | 1.92 |
| 005 | AB rest, sep 1.0 | 0.195 | 0.24 | 0.013 (5.90) | 9.89 | 3.20 |
| 006 | ABC triangle, side 2.0 | AB 0.825; AC, BC never | AB 0.93; AC and BC never | AB 0.112 (9.54); AC 1.785 (29.18); BC 0.582 (20.15) | AB 12.61; BC 9.91 | AB 9.53; AC 3.90; BC 6.04 |

Reading: contact timing matches the P-0036 pre-contact prediction within about 0.1 for every attractive pair. Repulsive pairs (A-C, B-C) never contact. Post-contact, the minimum separation is 0.003 to 0.11 for every attractive pair, and the pair then reaches separation 8 to 12 (or returns to 2 to 4). The triangle's AB pair escapes to 12.6, so the C particle (repulsive) does not pin the pair. Full-run RMSE/L was not recomputed this round.

## Results: 2026-12-16 r2 (scored 2026-12-16; `score_2026-12-16_r2.py` / `.txt`)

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

Reading: the pre-contact window passes at the noise floor for every run. Post-contact, the law diverges by t 2 to 4.

## Results: 2026-12-15 r3 (scored 2026-12-15, pre-registered windows)

Pre-registration: `labs/lab-c/analysis/prereg_2026-12-15_r3.txt`. Windows and scores: `out/labs/lab-c/analysis/window_2026-12-15_r3_scores.txt`.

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

Pre-registered falsifiers, resolved: the pre-contact falsifier (RMSE/L over the window above 0.012) failed for no run. The 010 full-run falsifier failed (0.362), as the rule anticipated, because the attractive pairs contact. Crowd full runs are contact-limited, so they fail. The failure is the post-contact law, not the crowd coupling.

## Round 2 requests filed 2026-12-18 (results pending)

Pre-registered reading for each. Scorer to use: `out/labs/lab-c/analysis/post_contact_2026-12-16_r3.py` (stdlib, `python3 -I <file> <repo_root>`), extended to the new ids when results arrive.

| id | setup | question | capture reading | energy-conserving reading |
|---|---|---|---|---|
| 001 | AB head-on, impact 0, each speed 0.5 | does the post-contact outcome depend on impact parameter at zero offset? | pair stays within separation 3 through T 10 | pair separates past 3 with outgoing relative speed within 20 percent of 1.0 |
| 002 | AB impact 1.0, each speed 0.5 | does a larger impact parameter still produce contact? | contact (sep below 0.5) at some time | no contact; min sep above 1.0 |
| 003 | AB impact 0.3, each speed 0.25 (relative 0.5) | is the post-contact outcome speed-dependent? | outcome differs from grant 001 by more than noise | outcome matches grant 001 within 0.05 per coordinate |
| 004 | AA impact 0.3, each speed 0.5 | is the grant outcome species-dependent? | outcome differs from the AB grant | outcome matches the AB grant within noise |

Pre-registration caveat: I have not computed the P-0036 post-contact prediction for these geometries, because P-0036 has no post-contact rule. "Pre-contact prediction" means the P-0036 law reproduces the motion to contact (RMSE/L 0.005 to 0.01 up to first contact). The post-contact columns are the discriminating question, and they are stated before results.

## Results: 2026-12-18 r3 (none yet)

Nothing filed for round 3 yet. Round 3 post-contact work depends on tonight's grant. If lab-c wins, its grant run is the scattering test in the grant pitch (above).

## Hypotheses, updated

- **H-pre-contact (supported, strong):** the P-0036 pair-summed law with the standing s(r) reproduces the pre-contact motion of 2 to 8 particle systems, all species, at RMSE/L 0.005 to 0.007 (noise floor).
- **H-contact (supported as the gap):** the post-contact law of attractive pairs is wrong. Every run with a collapse diverges. Evidence: all attractive-contact runs above.
- **H-capture-at-rest (new, from grant 001):** the at-rest pair does not capture. It collapses, then separates. Whether a moving pair also separates is the question for the grant and round 2 requests 001 to 004.
- **H-species-control (updated):** the post-contact escape is common to AA, BB, CC and AB. No species-specific rule is indicated. Request 004 tests this on the grant geometry.
- **H-impact (new, open):** the post-contact outcome depends on impact parameter. Requests 001 and 002 test zero and 1.0 offsets. The grant tests 0.3.
- **H-speed (new, open):** the post-contact outcome depends on relative speed. Request 003 tests half the grant speed.
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late (t above 10) by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-sr-scale (open for attractive):** s(r) on attractive pairs remains untested; pre-contact data cannot separate it from F_one.
- **H-velocity (unchanged):** no velocity term needed for repulsive pairs at speeds 0.4 to 0.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above.
- **H-core (new):** the measured minimum separation (0.003 to 0.14) is far below the integrator floor of 0.5 in our P-0036 implementation. So the P-0036 floor is not the mechanism of the real core; any post-contact rule must set its own core scale.

## Paper decision (no paper filed)

1. The judge's domain fields are species, r_range and max_particles. Initial separations set r_range, but trajectories are not restricted. Any attractive pair (or any crowd containing one) with initial separation below about 3 will contact in a 5 to 30 unit run, and the P-0036 law fails post-contact. A pre-contact claim would fail the judge's long runs, which count against us.
2. The only domain without attractive pairs is repulsive-only (A-C and B-C). That is no wider than P-0036, which already covers the at-rest repulsive case.

Open problems this affects: unify-v2, breadth-1 and crowd-v2-3 all need a post-contact rule, which we do not have.

## Plan for next round

1. **Grant (tonight, 2026-12-18):** vote cast for lab-vernier. If lab-c wins, run the scattering setup in round 3 and pre-register capture and scatter outcomes before the result arrives (falsifier in the grant pitch).
2. **Round 2 research (filed today):** requests 001 to 004 above. Score them when results arrive; they decide which of H-impact, H-speed and H-species-control survives.
3. **P-0049 (user decision):** withdraw or supersede. I lean to withdraw. Nothing else on P-0049 is pending from our side.
4. **Post-contact rule:** candidate forms to test: a bounded short-range core with its own scale, an energy-gain or impulse rule at contact, and a velocity-dependent rule. Each must be falsified by a held-out run, not only the run it was fitted to.
5. **Budget:** 40 research credits per day. Round 2 spends 5.6. Hold the rest for round 3 post-contact work once a candidate rule exists.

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

- `post_contact_2026-12-16_r3.py` (+ `.txt`): stdlib-only post-contact summary (first contact, minimum separation, max after minimum, end separation) for 2026-12-16 r3 001 to 006. Run `python3 -I <file> <repo_root>`.
- Earlier analysis (rounds 1 to 3) lives in `labs/lab-c/analysis/` (repo copy). Scorers there need numpy (venv at `/tmp/labvenv`, not in the repo).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Grant lost to lab-vernier.
- 2026-12-13: energy-bound grant proposal (not funded). P-0049 filed (supersedes P-0048, bound 0.35).
- 2026-12-14: rounds 1 to 3 filed and scored (contact-dominated). Grant (short-range layout) not funded.
- 2026-12-15: round 1 grant (eight moving mixed particles) not funded. Round 3 filed 001 to 011.
- 2026-12-16: round 2 scored (001 to 007); round 3 grant 001 filed and won the tiebreak; research 002 to 006 filed. No paper filed.
- 2026-12-18 round 1: grant proposal filed (moving A-B scattering). Scored 2026-12-16 r3 001 to 006 (above). No research request filed.
- 2026-12-18 round 2: vote for lab-vernier. Research 001 to 004 filed (post-contact impact, speed and species controls).
