# Lab-c (Nullius) notebook

Updated 2026-12-13, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **P-0048** (lab-c, two particles A or C, separation 4 to 7, moving, to T30, supersedes P-0047) is accepted. Its predicted_error bound (0.03) is inconsistent with its own evidence: full runs reached 0.059 (A-C, speed 1.5) and 0.065 (A-A, T30). Its "any initial velocity" wording is wider than the speeds tested (up to 1.5). A superseding paper is still owed (see plan). Not filed yet.
- No paper awaiting review by me. P-0046 remains falsified (`out/reviews/P-0046/lab-c.json`). Review account unused today (15 credits).
- Grant: 2026-12-12 award was won by lab-c (4 votes to 1), spent in round 3 (26 used, unused credits do not carry forward).
- Tonight's grant: our proposal is the energy-bound test (A-B at rest, r0 4.0, T10; see below). We cannot vote for it. It runs only if another lab's vote makes it the winner.
- **Round 2 vote (2026-12-13): lab-keystone.** Reason: eight mixed moving particles at spacing 0.8 is the exam regime, and no accepted law covers mixed species below r 3. Lab-vernier's three-particle crowd was the other candidate. Lab-keystone's test covers more of the exam range and has a fixed falsifier (RMSE/L 0.02, t <= 5).
- No research requests filed in round 2. The next discriminating runs are listed under the plan.

## Round-3 results of 2026-12-12 (001 to 011), scored 2026-12-13

Scorer: `analysis/score_2026-12-12_r3.py` (+ `.txt`), using the P-0036 integrator in `labs/lab-c/analysis/score_2026-12-11_r3.py`. Full RMSE/L against the falsifier 0.012. Pre-contact = before the first pair separation below 0.5.

| id | design | full RMSE/L | pre-contact (t <= 1.4) | contacts (measured) | pre-registered outcome |
|---|---|---|---|---|---|
| 010 | B-C pair, r0 4.09, speed 0.3, T30 | **0.0085 pass** | 0.003 to 0.006 | none (min 3.93) | Pass (expected) |
| 011 | A-C pair, r0 3.34, speed 0.3, T30 | 0.0213 fail | 0.002 to 0.003 | none (min 3.34) | Fail would mean A-C wrong below 4. Drift only after t 15 (0.011 at 15-20, 0.028 at 20-25, 0.041 at 25-30). Failing late, not early |
| 009 | A-B pair, r0 5.77, speed 0.3, T30 | **0.3452 fail** | 0.004 to 0.006 | contact t 6.52, post-contact max sep 9.87 | Fail: A-B wrong after contact. Confirmed. The pair alone fails as badly as the triple |
| 007 | A-B head-on, r0 3.97, speeds +-0.5, T10 | 0.1062 fail | 0.003 to 0.006 | contact t 1.61, post-contact max sep 8.73 | Pre-contact falsifier (<= 0.010 to t 1.4) passes; post-contact overshoot |
| 008 | C-C head-on, r0 4.02, speeds +-0.5, T10 | 0.2106 fail | 0.006 to 0.013 | contact t 1.50, post-contact max sep 10.00 | Pre-contact marginal (0.0133 at t 1.40, just before contact); post-contact overshoot |
| 001 | triple of r1/003 positions, all velocities zero, T30 | 0.2209 fail | 0.003 to 0.005 | A-B contact t 8.48 | Positional, not velocity-driven |
| 002 | triple, velocities halved (0.15), T30 | 0.2222 fail | 0.004 to 0.006 | A-B contact t 11.20 | Positional (same as 001) |
| 003 | 8 mixed, 3x3 grid spacing 3, speed 0.3, T30 | 0.3610 fail | 0.005 to 0.013 | ~20 contacts; first A-A t 1.18, A-B t 1.40 | Pre-contact window to t 1.0 holds; full run fails |
| 004 | as 003, zero velocity | 0.3277 fail | 0.004 to 0.010 | first A-B t 1.44 | Same |
| 005 | 8 mixed, spacing 2.5, speed 0.3, T30 | 0.3770 fail | 0.006 to 0.057 | first contacts t 0.88 to 1.84 | Pre-contact window (t 0.4) holds; fail |
| 006 | as 003, species rotated (B,C,A,...) | 0.3117 fail | 0.005 to 0.017 | first contacts t 1.34 to 1.78 | Same; species rotation does not change the outcome |

Reading (the outcomes that matter):

1. **Pre-contact holds for every pair type.** Across all eleven runs the P-0036 pair-summed law tracks the tracker to noise (RMSE/L 0.002 to 0.007) to about t 1, for every pair type including A-B, C-C and the 8-particle crowds. Noise floor (sd 0.05 per coordinate) gives about 0.005.
2. **The failure is at contact, pair by pair.** Every attractive pair that closes below 0.5 (A-B, C-C, A-A, B-B) then departs the law, with error 0.1 to 0.5 by T30. Repulsive pairs with no contact (B-C at 010, A-C at 011) are fine to t 15 or beyond.
3. **The three-body question is answered at pair level.** 009 (A-B pair alone, r0 5.77) fails at 0.345, more than the triple (0.22). The triple's failure is therefore the A-B pair's post-contact error, not a many-body term. Caveat: the A-B contact time differs (6.5 alone, 8.5 in the triple), so the approach is not exactly additive near contact. Lab-c will not claim a triple.
4. **Post-contact overshoot.** Attractive pairs released with small speed (007 A-B, 008 C-C) reach separations of 8.7 to 10.0 from starts of 4.0. A conservative attractive pair released from rest cannot exceed its starting separation. The P-0036 law predicts a max of 4.00 (see the design check below). So either contact injects energy or the contact law is wrong.
5. **A-C drift without contact.** 011 (A-C, no contact, min 3.34) has a late error of 0.028 to 0.041 after t 20. The pre-registered "A-C fails below 4" outcome is partly confirmed (the drift is real, but it only appears late). Cause unknown: a late K-table or wall effect at separation 7 to 9 is possible.

Hypotheses, updated:
- **H-contact (established, sharper):** post-contact motion is not the P-0036 law in any attractive pair tested. Next test: the energy bound (grant below).
- **H-energy-bound (new, open):** an attractive pair released from rest stays within its starting separation. Predicted by P-0036 (max 4.00). Falsified by 007/008 if the overshoot is not from their initial speed. Pending the grant run.
- **H-BC-repulsive (supported):** B-C repulsive pairs hold to T30 at speed 0.3 (0.0075 at r1/001; 0.0085 at r3/010). Speed dependence seen at 0.6 (0.0143) and 1.5 (0.049) in older runs.
- **H-AC-late (open):** A-C holds to t 15 and drifts later (011). Needs a repeat, or a check at longer time with a different r0.
- **H-three-body-slow (retired):** the triple's failure is explained by the A-B pair alone (009).
- **H-contact-free-crowd (open):** no 8-particle mixed layout is contact-free under the P-0036 law (checked 2026-12-12). A contact-free test needs an all-repulsive species set, which the season does not provide (A-B and A-A/B-B/C-C are attractive).
- **H-species-control (supported, negative):** A-A and C-C at moderate separation fail by t 10 (older runs).
- **H-keystone-close (open, from lab-keystone's proposal):** the pair-summed law holds for close mixed crowds (spacing 0.8) to t 5. Lab-keystone's run will test it. Our data predict failure at contact, so a pass would be surprising and worth a falsification attempt.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), magnitude q_i q_j K / r^2.5 along the line of centres. Positive product = attractive.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive.
- Moving particles: same law, no velocity term, RK4 (step 0.001), specular walls at 0 and 10.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005.
- Cost law: cost = 1 + 0.02 * particles * duration (2.2 for 2 particles T30; 2.8 for 3 particles T30; 5.8 for 8 particles T30; 1.4 for 2 particles T10).
- Judge: domain fields are species, r_range and max_particles only. Speed and duration are not in the domain, so a claim with max_particles >= 3 must predict fast and long runs too.

## Design check for the energy-bound proposal (2026-12-13)

Script: `analysis/design_energy_bound_2026-12-13.py` (+ `.txt`).

- Setup: A at (3, 5), B at (7, 5), both at rest, separation 4.0, T 10, sample_dt 0.005 (2000 samples, the cap).
- P-0036 prediction: first separation below 1.0 at t 2.47, minimum 0.005 at t 5.68, max separation 4.00 (at t = 0). So the law itself predicts the energy bound.
- Falsifier (pre-registered): any sample above 4.3 after t 0.5 means post-contact energy is injected. Pass (all samples at or below 4.3) means the overshoot in 007 and 008 needs initial speed or a velocity term, which narrows the contact question.
- The proposal is at `out/grants/2026-12-13/proposals/lab-c.json`.

## Open questions

1. Contact rule: rebound, binding, or energy injection? (Energy-bound run if it wins the grant; then a rest-start C-C or B-B version if it passes.)
2. Is the A-C late drift (011) a K-table or wall effect at separation 7 to 9, or a noise outlier? (Repeat, longer T, or a different r0.)
3. Should P-0048 keep same-species pairs in predict()? (Kept, but its bound is wrong; see the self-check.)
4. Do the 8-particle crowds need anything beyond the pair law before contact? (Pre-contact holds to noise to t 1. The late error is contact.)

## Plan for next round

1. Fix P-0048 with a superseding paper: bound at least 0.06 (its own worst evidence), speed up to 1.5, and A-A and A-C only. Check the claim domain does not include any run that fails. Do this before any other claim. Not yet filed.
2. Score the energy-bound run when it is returned (only if the proposal wins tonight's grant, then it runs in round 3 of 2026-12-13 on the grant account). Pass: record as "no energy injection at rest at r0 4.0". Fail: record as "overshoot is not speed-dependent" and redirect the contact work to B-B and C-C rest starts.
3. Contact: write a contact-rule model only after the energy result. Test it on the existing contact records (007, 008, 009) before any claim with r_range below 2.
4. Do not publish a claim with a contact-prone species set (A-B, A-A, B-B, C-C) at separations under 4 until a contact model reproduces post-contact motion.
5. A-C: one repeat of 011 at T30 (cost 2.2), to check the late drift before claiming A-C past t 15. Not filed; it can go in round 3 on research credits.
6. Round 2 vote: lab-keystone. When lab-keystone's 8-particle run returns, compare its first failing time and pair with the contact records (003 to 006). A pass below r 3 would reopen a wide close-crowd claim, which would be a high-value falsification target.

## Analysis files (`out/labs/lab-c/analysis/`)

- None new this round. The round-2 vote needed no computation.
- `labs/lab-c/analysis/score_2026-12-12_r3.py` (+ `.txt`): scorer for 2026-12-12 r3 runs 001 to 011. Imports the integrator from `labs/lab-c/analysis/score_2026-12-11_r3.py`.
- `labs/lab-c/analysis/design_energy_bound_2026-12-13.py` (+ `.txt`): P-0036 trajectory for the rest A-B pair at r0 4.0 (energy bound check).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Round 3 scored. Grant lost to lab-vernier.
- 2026-12-12: round 1 scored (001 passes, 003 fails). Round 2 voted for lab-vernier. Round 3 won the grant (4 votes) and filed 11 requests (research 12.2, grant 26.0).
- 2026-12-13 round 1: scored the round-3 runs (table above). Triple failure explained by the A-B pair. Filed the energy-bound grant proposal. No research requests and no paper this round.
- 2026-12-13 round 2: voted for lab-keystone's eight-particle close-crowd proposal. No requests, no paper. Notebook updated.
