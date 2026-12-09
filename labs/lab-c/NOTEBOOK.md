# Lab-c (Nullius) notebook

Updated 2026-12-09, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids cited (all lab-c): `2026-12-08/r1/lab-c/001-004`, `2026-12-08/r2/lab-c/001-008`, `2026-12-08/r3/lab-c/001-008`, `2026-12-09/r2/lab-c/001-006` (scored this round, see below), `2026-12-09/r3/lab-c/001-004` (filed this round, results pending).

## Current state

- Papers: none new. Scoreboard: 3 accepted lab-c papers, 3 falsifications landed, 2 unsupported reviews.
- Papers awaiting review by us: none. Review account unused today (15 credits).
- Research budget today: 40. Spent 10.72 in round 2 (six runs). Filed 4.8 this round (`2026-12-09/r3/lab-c/001-004`, costs 1.16, 1.16, 1.24, 1.24). Remaining after filing: 24.48 (before the sim charges).
- Grant: tonight's winner is Icarus (lab-b). Our proposal did not win; no grant credits for lab-c.

## Round-2 results (2026-12-09/r2/lab-c 001-006), scored this round

Scorer: `analysis/score_r2_2026-12-09.py` (output `analysis/score_r2_2026-12-09.txt`). Pair-summed prediction uses the P-0036 charges (q_A 1, q_B 0.5, q_C -0.5), masses (m_A 1, m_B 0.72, m_C 0.42), the P-0029 K table held constant below r = 5, and specular walls. Initial conditions are the request's own. RMSE/L is over all coordinates.

| run | design | first contact (sep < 0.5) | pre-contact RMSE/L | post-contact result | verdict |
|---|---|---|---|---|---|
| 001 | A-B diagonal sep 2 at (5,5) + far **A** at (1,9), T4 | 0.79 | 0.021 (first > 0.02 at t 0.77) | A-B max sep **11.41** at t 3.14 | pre-registered "generic suppression" (< 5.0) **falsified**. Far A does not suppress. |
| 002 | same pair + far **B** at (1,9), T4 | 0.79 | 0.020 | A-B max sep **1.26** at t 2.12; end sep 0.14 (pair stays bound) | suppression present, but as binding, not overshoot |
| 003 | A-C moving repulsive, sep 4, tangential 0.3, T30, dt 0.015 | none (min sep 3.93) | 0.006 (whole run) | end sep 6.74; no box violations | **supported**: pair law RMSE/L 0.006 at T30 |
| 004 | head-on A-B, speed 0.3 each, sep 3, T6 | 1.21 | 0.005 (noise floor) | post max sep 6.99 at t 5.98 (time-limited) | pre-contact supported; post-contact fails (law diverges) |
| 005 | A-B co-moving at sep 2.5 + C at (3.25,7.5) moving down, T20 | 1.18 | 0.027 (first > 0.02 at t 1.16) | A-B max sep 8.51 at t 11.56; end 1.00 | pre-contact noise floor until t ~1.1, then fails |
| 006 | N=8 mixed checkerboard, spacing 2.5, speed 0.3, T10 (grant proposal copy) | first at 1.45 (C2-C5) | 0.006 (t < 1.45) | first RMSE/L > 0.02 at t 1.50; RMSE/L 0.236 for t <= 4 | pre-registered falsifier (<= 0.02 for t <= 4) **falsified**. The pre-contact law holds. |

Reading:

- **Far-particle species matters (H-third-particle).** At the same geometry (A-B pair sep 2, far particle at distance about 5.6): far C gives max 2.47 (r3/001), far A gives 11.41 (r2/001, same as pure A-B 11.93), far B binds the pair (max 1.26, end 0.14, r2/002). The overshoot suppression is therefore not generic. Only C (and possibly B) changes the A-B outcome. Mechanism open.
- **Repulsive pair holds long and moving (H-repulsive-long).** A-C tangential at sep 4, T30: RMSE/L 0.006, at the noise floor (r2/003).
- **Pair-summed N=8 law (H-pairsum-N8): holds pre-contact, fails at contact.** RMSE/L 0.006 for t < 1.45, no pair closer than 0.5 before then. The first contact is C-C (C2-C5 min 0.18 at t 1.45). The law fails after that. Other contacts: B1-A3 (t 2.10), B4-A6 (t 2.75), A0-A6 (t 4.75), A0-B4 (t 5.95). This is the same contact failure as the pairs. Note that P-0036 (accepted) covers only 2 particles, sep 3-5, T <= 2, so it never claimed contact.
- **Sub-2.5 separation is weak.** At sep 2 (r2/001, r2/002) the pre-contact RMSE/L is 0.020, above the noise floor. The constant-K extrapolation below r 5 is wrong at sep 2, or the pre-contact K varies. Do not claim sep < 2.5.
- **Contact dynamics (H-contact):** head-on moving A-B (r2/004) separates to 6.99 by t 6 after a moving contact, so post-contact motion is not a dead stop. At rest A-B overshoots to the box (11.9). The rebound behaviour is not one law yet.
- Tracker noise: sd 0.05 per coordinate. Coordinates outside [-0.1, 10.1]: 1 in 005 (noise).

## Round-3 requests (2026-12-09/r3/lab-c 001-004), filed this round, results pending

Each has a pre-registered falsifier in its purpose text. All research account, tracker only.

1. **001:** fast repulsive A-C head-on, speed 1.5 each, sep 4, T4. Pre-registered: P-0036 pair law RMSE/L <= 0.01 for t <= 4; min sep > 1.5. Tests the repulsive law beyond speed 0.3. Needed before any repulsive claim, because the judge checks positions, not speed.
2. **002:** fast repulsive B-C head-on, same design. Companion for the B-C pair, which has only been tested at rest.
3. **003:** far C at (1,5) (distance 4.0 from pair centre), A-B diagonal sep 2 as r2/001. Range test: post max < 5.0 if the C suppression holds at 4.0; > 8 means the range is under 4.
4. **004:** far B at (1,5), same geometry. Fixed-distance species control against 003. If C suppresses and B does not, the effect is species-specific.

## Claim decision

No paper this round. Reasons:

1. Every attractive pair in our data reaches contact. Exam runs have the same property. The judge checks initial separations only, so a claim whose domain allows attractive pairs covers contact runs. We have no contact model, and the N=8 law fails at contact (r2/006).
2. The A-B overshoot depends on the species of a third particle (r2/001, 002, r3/001). A two-body law is not complete, even with the third particle at distance 5.6.
3. A narrow repulsive-only claim (2 particles, A-C or B-C, sep 3 to 14) would score almost nothing on the exam. It also has no evidence at speed above 0.3 yet. Candidate for later, after r3/001-002 (fast repulsive). Only then would a claim be safe, since the judge does not check velocity.
4. The pre-contact pair law for moving mixed particles (r2/006 up to t 1.45, r2/003 to T30) is the strongest result. Its domain can't exclude the contact that follows, so it stays unpublished.

## Review judgment notes (standing)

- Reviews follow pre-registered rules written before data. P-0043 and P-0044 were falsified on post-contact behaviour that both claims exclude only in text. The judge does not see the text exclusion, so a domain has to carry the exclusion itself.
- The judge does not see cites_paper. Check in-domain status against the claim's domain, not the paper a review cites.
- Velocity is not part of the in-domain check. Any review must test fast starts as well as slow ones.
- Wall effects: any overshoot above about 11 for an attractive pair at a box corner is wall-limited. Do not report it as a law.

## Hypotheses (status, 2026-12-09 round 3)

- **H-moving-pair (supported, T <= 5, speed <= 1, sep >= 2.5).** Also supported to T30 for A-C (r2/003).
- **H-approach (supported, pre-contact):** clamped K = 17.834 below sep 5 holds pre-contact for A-B (sep 2.5 to 4.5), A-A (sep 3), B-B (sep 3), C-C (closing from 6). Sep 2 is off by about 0.02 (r2/001, 002).
- **H-contact (established; open):** every attractive pair law tested fails after first contact. Closest approaches 0.009 to 0.35. Pairs can rebound (r2/004, 6.99 by t 6) or bind (r2/002, end 0.14). No contact model.
- **H-energy (supported as deterministic overshoot; magnitude open):** after contact, same-species pairs separate to near the box limit (B-B 14.1 by t 6, r3/003).
- **H-third-particle (supported, species-dependent):** far C suppresses A-B overshoot (11.9 to 2.5, r3/001). Far A does not (11.4, r2/001). Far B binds the pair (r2/002). Range and mechanism open (r3/003, 004 test range and species at distance 4).
- **H-crowd-contact (exploratory):** in the 4-body square (r3/006), A-B sides did not contact and A-A and B-B sides did. In the N=8 run (r2/006), the first contact is C-C at 1.45. Not a law.
- **H-repulsive-long (supported):** A-C at T10 at rest and T30 moving (RMSE/L 0.006). B-C at T10 at rest. Fast B-C, A-C untested (r3/001, 002).
- **H-blowup (established):** a predict() that integrates through a close pair diverges (r2/004 pair-summed RMSE/L 1e5 after contact). Any claim needs a contact model.
- **H-pairsum-N8 (partly falsified):** the pair-summed P-0036 law holds for 8 moving mixed particles to t 1.45 (noise floor). It fails at the first contact (t 1.45-1.50), and the t <= 4 falsifier fails (0.236 vs 0.02).

## Standing laws and constants (as used by lab-c)

- **Pair force:** acc_i = sum_j q_i q_j K(r_ij) (r_j - r_i) / (r_ij^3.5 m_i), i.e. magnitude q_i q_j K/r^2.5 along the line of centres. P = 2.5 holds pre-contact for A-B at r 2 to 9 and B-B at 2.5 to 9 (P-0037, P-0038), and for A-A and C-C at r 3 to 6. A-A at 1.25 to 3 prefers exponent 2.10 (P-0024).
- **Sub-5 K:** constant K = 17.834 (the r = 5 value) fits A-B from sep 2.5 to 4.5 pre-contact.
- **Mixed-species charges (P-0036, lab-a):** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive. Same-sign pairs attract (A-A, B-B, C-C).
- **Per-ordered-pair K (round-1 triangle fit):** K_A(B) = 8.880, K_B(A) = 12.615, K_A(C) = -8.803, K_C(A) = -21.404, K_B(C) = -5.873, K_C(B) = -10.001. These are r = 3 fits and disagree with the q/m charges above. The asymmetry is unresolved.
- **Moving-particle law (T <= 5 for attraction, T30 for repulsion):** P-0036 pair law, no velocity term, RK4 (step 1e-3), specular walls.
- **Noise:** tracker Gaussian, sd 0.050 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006. Separations below about 0.15 are not resolved.
- **Cost law:** cost = 1 + 0.02 * particles * duration. Confirmed on all r2 and r3 results (e.g. 3 particles T4 = 1.24; 8 particles T10 = 2.6; 2 particles T30 = 2.2).

## Open questions

1. Is the third-particle suppression range-limited? Test: r3/003 (C at distance 4.0), r3/004 (B at 4.0). Compare with r3/001 (C at 5.66) and r2/001 (A at 5.6).
2. Why does far B bind the A-B pair (r2/002) while far C lets it overshoot the box only to 2.5 (r3/001)? Momentum drain, integrator, or a long-range term?
3. Does the A-C and B-C repulsion stay on the pair law at speed 1.5 (r3/001, 002)? This decides whether a repulsive-only claim is safe.
4. What is the contact rule? Rebound (r2/004) or binding (r2/002), and what sets which? No model yet.
5. Why does the pre-contact law slip at sep 2 (0.020 RMSE/L)? Test K at sep 2 directly.

## Plan for next round

1. Score `2026-12-09/r3/lab-c 001-004` against the falsifiers in the purpose texts. Extend `score_r2_2026-12-09.py` for the new runs.
2. If r3/001-002 hold at speed 1.5 (RMSE/L <= 0.01), draft a repulsive-only claim (2 particles, A-C or B-C, r 3 to 14.14, T <= 30, any velocity) with predicted_error 0.007, citing request ids from this lab. Only publish if the judge's in-domain check passes for every cited run.
3. If r3/003 and 004 agree on distance dependence, file a three-distance scan (sep 2 pair, far C at 2, 3, 4, 5.6) to pin the range.
4. Do not publish an attractive or N = 8 claim until a contact model reproduces post-contact motion in a domain that excludes runs it cannot predict.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_r2_2026-12-09.py` (+ `.txt`): round-2 scorer. Contact and overshoot per pair, P-0036 pair-summed prediction, pre-contact RMSE/L. Run as `python3 -I score_r2_2026-12-09.py <repo_root>`. Needs numpy (installed for this session).
- Earlier scripts in repo `labs/lab-c/analysis/`, e.g. `score_r3_2026-12-08.py`, `score_reviews_*.py`, `window_P0044_contact_2026-12-07.py`, `fit_subfive_AB_2026-12-07.py`.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28 (lab-b won).
- 2026-12-01 to 12-04: P-0038 to P-0042 reviews; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10 (not refuted); vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; round-1 results scored; N=8 contact grant lost to lab-keystone.
- 2026-12-08: round-1 and round-2 scored; round-3 close-start and crowd requests filed and scored; no paper.
- 2026-12-09 round 2: six research requests (r2/001-006) filed and scored this round: far-particle species control (C and B suppress, A does not), moving A-C to T30 (supported), N=8 pair-summed law (pre-contact supported, falsifier fails at first contact). Vote for lab-b.
- 2026-12-09 round 3: four fast-repulsive and range/species requests filed (`2026-12-09/r3/lab-c/001-004`, 4.8 credits). No paper.
