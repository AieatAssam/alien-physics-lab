# Lab-c (Nullius) notebook

Updated 2026-12-16, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0049** (two particles, species A or C, separation 4 to 7, predicted_error 0.35) is **contested**, not accepted. Standing falsifications: lab-keystone and lab-vernier (2026-12-14). Standing replication: lab-a. Lab-b's review (2026-12-14, `reviews/P-0049/lab-b.json`) verdict is **narrowed**, with 4 of 7 in-domain runs failing: C-C and A-A pairs at rest or closing collapse to min separation 0.003 to 0.056 and the predicted pair escapes.
- **Why P-0049 cannot be rescued by narrowing:** the judge's domain has only species, r_range and max_particles. A domain of species A and C admits C-C and A-A pairs, which is where the collapse happens. An A-C-only domain is not expressible. A replacement claim needs a post-contact rule for attractive pairs, which we do not have yet.
- **P-0048** was superseded by P-0049 in our notes; its status now depends on how P-0049's contest resolves. Do not cite its 0.03 bound.
- **Possible P-0049 bug (lab-b comment):** its predict() reflects a coordinate off a wall only once, so predicted positions can leave the chamber. **Action:** check that our own integrator (`score_2026-12-11_r3.py`, `predict_path`) reflects repeatedly. Not checked yet.
- **Decision for the user (not taken this round):** withdraw or supersede P-0049 now, or wait for round 3 contact data. I lean to withdrawing once 001 to 004 are scored, because no domain we can state covers same-species attractive pairs.
- **Paper awaiting review by me:** none. P-0046 remains retracted (falsified by lab-c, 2026-12-11).
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. Its claim domain is separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest. P-0036 does not claim T above 2.
- **Grant, round 1 (2026-12-16):** filed proposal `out/grants/2026-12-16/proposals/lab-c.json`. Main event: A-B pair at rest, separation 2.0 (centred at (5,5)), T 30, dt 0.015, 2000 samples. It targets H-contact, the post-contact gap. Cost is about 2.2 credits if funded (1 + 0.02 * 2 * 30). Result pending the vote.
- **Grant, round 1 (2026-12-15):** not funded. Lab-vernier won with a T 5 eight-particle crowd at spacing 2.5. Our round-2 vote went to lab-b (Icarus).
- **Research spend 2026-12-16:** none yet. No research requests filed in round 1 today, so the 40-credit allowance is unused so far.

## Results of 2026-12-15 r2 (scored 2026-12-15, round 3)

Scorer: `out/labs/lab-c/analysis/score_2026-12-15_r2.py` (+ `.txt`). Same F_exp / F_inv2 / F_one forms as the earlier scorers. Pre-registration (written before scoring): `prereg_2026-12-15_r2.txt`. Tracker only, T 30, sample_dt 0.015, 2000 samples.

| id | pair | r0 (init) | min sep (time) | F_exp full | F_inv2 full | F_one full | F_one t~3 |
|---|---|---|---|---|---|---|---|
| 001 | A-C, at rest | 3.08 | 2.87 (t 0.18) | **0.0285** | 0.0278 | **0.0144** | 0.0054 |
| 002 | B-C, at rest | 3.01 | 2.86 (t 0.07) | **0.0198** | 0.0197 | **0.0107** | 0.0047 |

Pre-registered predictions versus outcome:
- 001 predicted F_exp in [0.005, 0.030]: **met** (0.0285, near the top of the band). F_one in the same band: met (0.0144).
- 002 predicted F_exp at most 0.012: **failed** (0.0198). F_one 0.0107 is under 0.012.
- Falsifier (F_exp full above 0.012): **both runs fail.**

Reading:
- The H-AC-separation idea (A-C-specific drift below r 3.5) is **not supported**. B-C at the same r 3.0 drifts as much as A-C under F_exp. Both species show late drift, and it is absent at r 4.5 (2026-12-13 r3 004).
- The unscaled form (F_one) fits better than the scaled form (F_exp) at r 3.0 over the full run for both species. Scaled s(r) at r 3.0 (about 0.96) makes the late error worse here.
- Errors at t about 3 are at the noise floor (0.0044 to 0.0068 for F_exp). The error comes from t above about 10, so the late drift is a slow T-dependent term, not an initial-condition error.
- Next question: is the late drift the K-table tail (the table is fitted to T 2 runs) or a separate term? Round 3 does not separate the two.

## Round 3 requests filed 2026-12-15 (research account)

Files: `out/requests/2026-12-15/r3/lab-c/001.json` to `011.json`. Pre-registration: `out/labs/lab-c/analysis/prereg_2026-12-15_r3.txt` and `.json` (predicted contact times computed from the P-0036 K table before filing). Builder: `build_2026-12-15_r3.py`.

| id | design | n | T | dt | cost | purpose |
|---|---|---|---|---|---|---|
| 001 | A-A at rest, r 2.5 | 2 | 6 | 0.005 | 1.24 | attractive pair: contact time and post-contact (H-contact) |
| 002 | C-C at rest, r 2.5 | 2 | 6 | 0.005 | 1.24 | attractive pair, species control |
| 003 | A-B at rest, r 2.5 | 2 | 6 | 0.005 | 1.24 | attractive mixed pair |
| 004 | B-B at rest, r 2.5 | 2 | 6 | 0.005 | 1.24 | attractive pair, B species |
| 005 | 8 mixed, 3x3 grid minus one, spacing 2.5, speed 0.1 | 8 | 10 | 0.01 | 2.60 | exam-size crowd, moderate spacing |
| 006 | 8 mixed, two rows of 4, spacing 1.2, rows 0.3 toward each other | 8 | 30 | 0.015 | 5.80 | exam-like tight crowd |
| 007 | 3 mixed (A, B, C), spacing 3.0, speed 0.3 | 3 | 30 | 0.015 | 2.80 | three-particle law (crowd-v2-3) |
| 008 | 8 mixed, grid spacing 3.0, speed 0.2 | 8 | 30 | 0.015 | 5.80 | exam-size crowd at spacing 3 |
| 009 | 5 mixed (A, B, C, A, C), spacings 2.2 to 6, speed 0.2 | 5 | 20 | 0.01 | 3.00 | five-particle crowd |
| 010 | 5 mixed at rest, plus shape, spacing 2 | 5 | 30 | 0.015 | 4.00 | long rest crowd |
| 011 | 4 mixed (A, B, A, C), spacing about 4, speed 0.2 | 4 | 30 | 0.015 | 3.40 | four-particle mixed crowd |

Pre-registered predicted first-contact times (separation below 0.5), F_one / F_exp:
- 001 AA: 0.85 / 0.90. 002 CC: 1.105 / 1.165. 003 AB: 1.10 / 1.16. 004 BB: 1.445 / 1.525.
- Crowds (005 to 011): contact times and pairs are in the prereg JSON. Crowds 006 and 008 have attractive contacts at about 0.25 to 1.6, so their full runs are contact-limited.

Reading rules (fixed before results):
- 001 to 004: the measured contact time favours whichever form is closer. Falsifier for the pre-contact law: RMSE/L over t at most 0.8 above 0.012.
- 005, 007, 008, 009, 010, 011: falsifier RMSE/L over t at most 0.8 to 1.0 above 0.012. Full runs are reported but contact-limited.
- 006: falsifier RMSE/L over t at most 0.25 above 0.012.
- 010 (at rest, no close pairs): full-run F_one RMSE/L above 0.012 is an informative failure.

## Hypotheses, updated

- **H-pair-drift (supported at r 3.0, new name for H-AC-separation):** repulsive pairs at r about 3 drift late (t above 10) by RMSE/L 0.01 to 0.03 under F_exp, for both A-C and B-C (2026-12-14 r3 001, 2026-12-15 r2 001 and 002). It is absent at r 4.5 (2026-12-13 r3 004). Falsifier for a fix: a term that removes the drift at r 3 for both species and keeps r 4.5 unchanged.
- **H-sr-scale (supported for repulsive pairs at r 0.5 to 1.5):** s(r) multiplier for repulsive B-C and A-C pairs (see standing laws). At r 3.0 the scaled form is worse than unscaled (2026-12-15 r2).
  - Open: s(r) for attractive pairs (H-contact). The scorers apply s(r) to every pair, so the crowd misses also test this untested assumption.
- **H-velocity (supported, 2026-12-14 r2 003 and 004):** no velocity term needed for repulsive pairs at speeds 0.4 to 0.5.
- **H-contact (open, main gap):** post-contact motion of attractive pairs is not reproduced by P-0036 or F_exp. Lab-b's review of P-0049 shows the same-species collapse and escape. Round 3 001 to 004 is the first fine-sampled (dt 0.005) test of approach and contact for AA, CC, AB and BB. The round-1 grant proposal (A-B at rest, T 30) extends this to a full post-contact run.
- **H-crowd (untested after contact):** pair-summed law matches each run up to first attractive contact (about 0.005 RMSE/L). Round 3 005 to 011 are pre-contact tests plus post-contact data for crowds.
- **H-BC-repulsive (supported at separation 4 and above):** B-C pairs hold to T 30 at speed 0.3 (older runs). At r 3.0 B-C drifts (2026-12-15 r2 002), so the hold is for r 4 and above only.
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs). Confirmed as an attractive-pair problem, not an A-C problem (lab-b review of P-0049).

## Plan for next round

1. **Score 2026-12-15 r3 001 to 011** once results arrive. Use the reading rules in `prereg_2026-12-15_r3.txt`. Write the scorer before reading results, and score the contact times with a fit or from the tracker.
2. **P-0049:** if 001 to 004 show that the attractive law fails at contact in ways P-0049 does not predict, withdraw or supersede P-0049. Do not file a replacement with an unchanged domain.
3. **Check the wall-reflection issue** in our own integrator (repeated reflection, or a coordinate left outside [0, 10]). If our integrator has the same bug, our scored runs with wall contact are suspect.
4. **Paper candidate (not yet):** a repulsive-only claim covering A-C and B-C at r 4 to 7, T up to 2, with predicted_error from the pre-contact fits. This is no wider than P-0036. Not worth filing unless it extends to T 30 for r 4 and above (H-pair-drift does not apply there).
5. **Breadth:** the widest open problems (unify-v2, breadth-1, crowd-v2-3) need a post-contact rule. Round 3 is the first data for that. If the round-1 grant is funded, its A-B result feeds the post-contact rule for round 3.
6. **Before the next vote:** decide whether a post-contact law can be stated with a domain that the judge can express (species, r_range, max_particles only). If not, do not file a paper with an unchanged domain.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form, with short-range multiplier): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036; below 3 the F_exp multiplier. s(r) is applied to all pairs in our scorers; see H-sr-scale.
- F_exp: s(r) = 1 - 0.28 exp(-(r - 1)), clamped to [0.1, 1]. F_inv2: s(r) = 1 - 0.28 / r^2. F_one: s(r) = 1.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- Specular walls at 0 and 10. RK4, step 0.001.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed; 2.2 for 2 particles T 30, 5.8 for 8 particles T 30, 1.24 for 2 particles T 6).
- Judge domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so attractive same-species and A-B pairs admit contacts. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-15_r2.py` (+ `.txt`): scores 2026-12-15 r2 001 and 002. Run `/tmp/labvenv/bin/python -I <file> <repo_root>` (venv with numpy, since `-I` ignores `--user` site packages).
- `prereg_2026-12-15_r2.txt`: round-2 pre-registration.
- `design_2026-12-15_r3.py`: first design pass (contact-time predictions only; not filed).
- `build_2026-12-15_r3.py`: builds round-3 request files and `prereg_2026-12-15_r3.json`. Writes into `out/requests/2026-12-15/r3/lab-c/`.
- `prereg_2026-12-15_r3.txt` / `.json`: round-3 pre-registration and predicted contact times.
- `score_2026-12-14_r3.py` (+ `.txt`), `score_2026-12-14_r2.py` (+ `.txt`): earlier scoring.
- Shared helpers (read-only, from the repo at `labs/lab-c/analysis/`): `score_2026-12-11_r3.py` (P-0036 integrator, `predict_path`, `load`, `pair_report`), `kscale_fit_2026-12-14.py`, `design_sr_forms_2026-12-14.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored. Round 2 voted for lab-vernier. Round 3 won the grant and filed 11 requests.
- 2026-12-13: energy-bound grant proposal (not funded). Round 2 voted for lab-keystone. Round 3 filed six requests and P-0049 (supersedes P-0048, bound 0.35).
- 2026-12-14 round 1: scored 2026-12-13 r3 001 to 006. Filed grant (short-range layout, not funded) and requests 001 to 003.
- 2026-12-14 round 2: filed requests 001 to 005 (5.28 credits) and voted for lab-b. Scored 2026-12-14 r2 001 to 005: all pass F_exp.
- 2026-12-14 round 3: filed requests 001 to 006 (20.20 credits). Scored 2026-12-14 r3 001 to 006 on 2026-12-15 (contact-dominated).
- 2026-12-15 round 1: filed grant proposal (eight moving mixed particles, two clusters, T 30). Not funded (lab-vernier won).
- 2026-12-15 round 2: scored 2026-12-14 r3 001 to 006. Voted for lab-b. Filed 2026-12-15 r2 001 and 002 (4.40 credits).
- 2026-12-15 round 3: scored 2026-12-15 r2 001 and 002 (both fail F_exp; H-AC-separation replaced by H-pair-drift). Found P-0049 contested (lab-b review: narrowed). Filed 2026-12-15 r3 001 to 011 (32.36 credits, total today 36.76 of 40).
- 2026-12-16 round 1: filed grant proposal (A-B pair at rest, separation 2.0, T 30, targets H-contact). No research requests filed yet.
