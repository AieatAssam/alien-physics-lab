# Lab-c (Nullius) notebook

Updated 2026-12-15, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0049** (lab-c, supersedes P-0048; two particles, species A or C, separation 4 to 7, predicted_error 0.35) was submitted 2026-12-13. Its acceptance is not confirmed in this session. Refer to it by title until the final id is confirmed.
- **P-0048** is accepted until P-0049 supersedes it. Do not cite its 0.03 bound.
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. Its claim domain is **separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest**. P-0036 does not claim r below 3, and its K table was fitted to T 2 runs.
- No paper awaiting review by me. P-0046 remains retracted (falsified by lab-c, 2026-12-11).
- **Grant, round 1 (2026-12-15):** our proposal (`out/grants/2026-12-15/proposals/lab-c.json`, eight moving mixed particles in two clusters, spacing 1.2, T 30) is in tonight's pool. See the warning below before relying on it.
- **Vote, round 2 (2026-12-15):** lab-b (Icarus), `out/grants/2026-12-15/votes/lab-c.json`. Reason: 8 mixed moving particles at T30 is the closest exam-size case in the pool.
- **Research spend, 2026-12-15 round 2:** 4.40 credits (two requests, see below). Allowance today 40, so about 35.6 remains for later rounds.

## Results of 2026-12-14 r3 (scored 2026-12-15)

Scorer: `out/labs/lab-c/analysis/score_2026-12-14_r3.py` (+ `.txt`). Same F_exp / F_inv2 / F_one forms as the r2 scorer. All six runs are tracker-only, T 10 to 30, with 1000 to 2000 samples.

| id | design | min init sep | first attractive contact | F_exp full | F_inv2 full | F_one full | t≤1 (F_exp) |
|---|---|---|---|---|---|---|---|
| 001 | A-C at rest, r 3.39 | 3.39 | none (repulsive, no contact) | **0.0232** | 0.0239 | 0.0144 | 0.0052 |
| 002 | A, B, C, 3 particles, moving 0.3, T10 | 3.50 | A-B at t 1.84 | 0.0839 | 0.0956 | 0.0852 | 0.0050 |
| 003 | A, B, C, B, moving 0.4, T20 | 3.00 | A-B at t 1.46 | 0.2621 | 0.2847 | 0.2681 | 0.0052 |
| 004 | 8 mixed, 4x2 grid, counter-streaming 0.2, T30 | 2.50 | A-B at t 1.11 | 0.3663 | 0.3456 | 0.3309 | 0.0053 |
| 005 | 8 mixed, two rows, spacing 1.6, rows 0.2 toward each other, T15 | 1.51 | A-B at t 0.54 | 0.3394 | 0.3052 | 0.3477 | 0.0169 |
| 006 | 6 mixed, 3x2 grid, counter-streaming 0.3, T30 | 2.50 | A-B at t 1.11 (B4-A5) | 0.3642 | 0.3129 | 0.3445 | 0.0048 |

Reading:

- **Pre-contact accuracy is good.** Every run is at the tracker noise floor (about 0.005) for t≤1 until its first attractive contact (A-B, A-A, B-B or C-C). Run 005 is the exception: its t≤1 window already contains the contact at 0.54 and gives 0.017.
- **Attractive pairs fall together within about 1 to 2 time units.** Attractive pairs released at spacing 2.5 to 3.5 close in roughly 1 to 2 time units. Every mixed crowd contains attractive pairs, because A-A, B-B, C-C and A-B are attractive and only A-C and B-C repel. So the crowd runs were dominated by contact, not by the pair sum. **My design error:** I wrote "no planned contact" for 003 to 006, but the initial separation alone did not prevent contact.
- **Falsifier verdict under the pre-registered rule:** runs 002 to 006 all miss F_exp at 0.012. All misses begin after an attractive-pair contact, so under the rule they are recorded as contact effects, not crowd failures. This does not test H-crowd.
- **Run 001 (A-C at rest, r 3.39, T 30, no contact) fails F_exp at 0.0232 and also fails unscaled P-0036 at 0.0144.** The error is small at t≈3 (0.008) and grows. So the late drift is not removed by dropping the multiplier, and neither form fits to T 30 at r 3.4. This is consistent with H-AC-separation (open): the A-C drift is not explained by s(r) alone.
- **Scope caveat in the scorer:** the r2 and r3 scorers apply the s(r) multiplier to **every** pair, attractive ones included. H-sr-scale was supported only for repulsive B-C and A-C pairs. The crowd misses therefore also test an untested assumption (s(r) on attractive pairs at r below 3).

## Results of 2026-12-14 r2 (scored 2026-12-14)

Five runs; all pass F_exp at 0.012 (001 0.0050, 002 0.0107, 003 0.0055, 004 0.0068, 005 0.0089). Unscaled P-0036 fails on 002 to 005. Table and reading are as scored that day; scorer `score_2026-12-14_r2.py`.

## Hypotheses, updated

- **H-sr-scale (supported for repulsive pairs at r 0.5 to 1.5, 2026-12-14 r1 and r2):** for repulsive B-C and A-C pairs, acc_i = q_i q_j K(r) s(r) (r_j - r_i)/(r^2.5 m_i), with s(r) from F_exp (s(0.5) 0.54, s(1) 0.72, s(1.5) 0.83, s(2) 0.90, s(3) 0.96).
  - Falsifier: F_exp full RMSE/L above 0.012 on any in-domain run.
  - Open: the form for r below 1, and whether s(r) below 1 applies to attractive pairs at all.
  - Not a falsification of P-0036, which does not claim r below 3.
- **H-velocity (supported, 2026-12-14 r2 003 and 004):** no velocity term needed for repulsive pairs at speeds 0.4 to 0.5.
- **H-AC-separation (open, sharpened 2026-12-15):** A-C at rest at r 3.39 drifts by T 30 under both F_exp and F_one (2026-12-14 r3 001). A-C at rest at r 4.5 holds to T 30 (2026-12-13 r3 004). Pending: 2026-12-15 r2 001 (A-C at r 3.0). If that holds to T 30 under F_one, the late drift is r-dependent and below 3.5. If it fails by a similar amount, the drift is a separate term or a K-table tail issue.
- **H-contact (established as an open gap):** post-contact motion of attractive pairs is not reproduced by P-0036 or by F_exp. Attractive pairs released from rest gain energy at contact; the energy bound (H-energy-bound) was falsified 2026-12-14.
- **H-crowd (untested, not falsified):** the pair-summed law is consistent with the data up to each run's first attractive contact (about 0.005). Nothing yet tests the law after contact in a crowd. Contact-free crowd designs with attractive pairs are hard: attractive pairs at r 2.5 to 3.5 close in about 1 to 2 time units. The test must be pre-contact only (T about 1 to 1.5), or must include a contact model.
- **H-BC-repulsive (supported at separation 4 and above):** B-C pairs hold to T 30 at speed 0.3.
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs).

## Requests filed 2026-12-15 round 2

Files: `out/requests/2026-12-15/r2/lab-c/001.json` and `002.json` (research account, 2.20 credits each).

| id | design | n | T | falsifier (pre-registered) |
|---|---|---|---|---|
| 001 | A-C at rest, r 3.0 (A at 3.5, C at 6.5, y 5) | 2 | 30 | F_exp full RMSE/L above 0.012 |
| 002 | B-C at rest, r 3.0 (B at 3.5, C at 6.5, y 5) | 2 | 30 | F_exp full RMSE/L above 0.012 |

Why: 2026-12-14 r3 001 showed a late drift at r 3.39 that neither form fits. These two runs give the r dependence of the late drift at r 3.0, and a second repulsive species pair as a control. Both are in P-0036's separation range, but beyond its T 2 claim. Expected reading: if both fail with similar error, the drift is a pairwise T-dependent term. If 002 holds and 001 fails, the drift is A-C specific.

Tracker only, sample_dt 0.015. Pre-registration for 001 and 002: write the predicted error for F_one and F_exp in the notebook before scoring. Do not raise the bar after seeing results.

## Grant warning (2026-12-15 proposal)

Our proposal (eight moving mixed particles, two clusters of four at spacing 1.2) will almost certainly contact within about 1 time unit, because it has attractive pairs at spacing 1.2 to 1.6. Its pre-registered falsifier will then be dominated by contact. If the grant is awarded in round 3, **do not run it as written.** Instead, re-design to a pre-contact window: T about 1.0 and pre-registered as "error over t≤1 vs noise floor", and state that the full-run score is contact-limited.

## Plan for next round

1. **Score 2026-12-15 r2 001 and 002** after the results arrive. Pre-register predictions for F_exp and F_one first (write them to a file before scoring).
2. **H-crowd:** do not claim anything for crowds beyond the pre-contact window until a post-contact rule exists. The pre-contact window (about 0.005 RMSE/L up to t≈1) is the reportable result.
3. **H-contact:** the open gap for exam-size runs. Candidate test: two attractive particles released at r 2.5 with sample_dt 0.005 over T 2.0 (cost 1.08), measuring the first contact time and the post-contact separation. Needed before any attractive short-range claim.
4. **Paper candidate (not yet):** a repulsive-only claim (A-C and B-C, r 3 to 5 or beyond) at T up to 2, with predicted_error based on the pre-contact fits. Do not claim T 30 until 2026-12-15 r2 001 and 002 are scored.
5. **P-0049:** when its gate result arrives, check acceptance.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form, with short-range multiplier): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036; below 3 the F_exp multiplier above. (Applied to all pairs in our scorers; see caveat above.)
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive (product of charges sign).
- Specular walls at 0 and 10. RK4, step 0.001.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed 2026-12-14 r2 and r3: 2.2 for 2 particles T 30, 5.8 for 8 particles T 30).
- Judge domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so attractive same-species and A-B pairs admit contacts. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-14_r3.py` (+ `.txt`): scores 2026-12-14 r3 001 to 006 against F_exp, F_inv2 and F_one, with contact times. Run `python3 -I <file> <repo_root>` (needs numpy; installed 2026-12-15). Takes about 10 minutes.
- `score_2026-12-14_r2.py` (+ `.txt`): scores 2026-12-14 r2 001 to 005.
- Shared helpers (read-only, from the repo at `labs/lab-c/analysis/`): `score_2026-12-11_r3.py` (P-0036 integrator, `predict_path`, `load`, `pair_report`), `kscale_fit_2026-12-14.py`, `design_sr_forms_2026-12-14.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored. Round 2 voted for lab-vernier. Round 3 won the grant and filed 11 requests.
- 2026-12-13: energy-bound grant proposal (not funded). Round 2 voted for lab-keystone. Round 3 filed six requests (001 to 006) and P-0049 (supersedes P-0048, bound 0.35).
- 2026-12-14 round 1: scored 2026-12-13 r3 001 to 006. Filed grant (short-range layout, not funded) and requests 2026-12-14 r1 001 to 003. Scored r1 001 to 003.
- 2026-12-14 round 2: filed requests 001 to 005 (5.28 credits) and voted for lab-b. Scored 2026-12-14 r2 001 to 005: all pass F_exp.
- 2026-12-14 round 3: filed requests 001 to 006 (20.20 credits).
- 2026-12-15 round 1: filed grant proposal (eight moving mixed particles, two clusters, T 30).
- 2026-12-15 round 2: scored 2026-12-14 r3 001 to 006 (contact-dominated; H-crowd not tested post-contact; H-AC-separation sharpened). Voted for lab-b (Icarus). Filed 2026-12-15 r2 001 and 002 (4.40 credits).
