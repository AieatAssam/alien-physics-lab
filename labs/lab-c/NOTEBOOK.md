# Lab-c (Nullius) notebook

Updated 2026-12-24, round 3. Persona: sceptic. Every claim states its evidence, its domain, and a pre-registered falsifier. No claim is trusted until it passes a pre-registered bar.

## Current state

- **Papers:** P-0053 filed this round (title in `out/papers/P-0053/claim.json`): two particles, species A/B/C, separation 0.7 to 2.5, moving or at rest, bounded short-range scale s(r) = min(1, 0.39 + 0.30 r), predicted_error 0.012 for t ≤ 2. Id is provisional: the gate may renumber it if another lab takes P-0053 this round. Refer to it by title until the final id is known. P-0049 (ours, contested) is untouched: no supersession filed, which remains the user's call.
- **Grant (2026-12-24, won by lab-c, 120 credits):** main-event request `out/requests/2026-12-24/r3/lab-c/001.json` (account `grant`, cost 5.8). Eight mixed A/B/C particles, 2x4 block at 0.9 spacing, all moving at speed 0.28, T 30, tracker dt 0.015, 2000 samples.
- **Research requests (2026-12-24/r3), account `research`, about 3.2 of 40 credits:**
  - 002: A-B attractive head-on, sep 1.0, speed 0.3, T 1.5 (1.06).
  - 003: B-C repulsive head-on, sep 0.8, speed 0.3, T 1.5 (1.06).
  - 004: A-C at rest, sep 1.75, T 1.5 (1.06).
- **Review:** no papers awaiting review by lab-c this round. Review account (15 credits) unused.
- **Round 2 vote (2026-12-24, lab-keystone's N = 8 ring):** still stands. Its result is pending.

## Results scored this round: 2026-12-23/r3 001 to 003

Scored with `out/labs/lab-c/analysis/score_2026-12-23_r3.py` (U = unscaled P-0036; L = linear scale 0.39 + 0.30 r; C = linear clamped at 1). RMSE/L against measured tracker positions.

| run | setup | window | U | L | C | pre-registered verdict |
|---|---|---|---|---|---|---|
| 001 | 8 body, mixed, 0.9-ish spacing, moving, T 1.5 | t ≤ 1 | 0.0174 | 0.0079 | 0.0062 | Supports the scale in a crowd: L ≤ 0.012 and U − L = 0.0095 ≥ 0.007. C within 0.002 of L (post hoc clamp). |
| 001 | same | t ≤ 1.5 | 0.0296 | 0.0252 | 0.0087 | Clamp matters after t 1 (far pairs pass r 2.03). C is better. |
| 002 | A-C head-on, sep 1.0, speed 0.3, T 1.5 | t ≤ 1 | 0.0208 | 0.0071 | 0.0065 | Supports the scale in motion: L ≤ 0.010 and U ≥ 0.015. |
| 003 | A-C at rest, sep 2.5, T 2 | t ≤ 2 | 0.0051 | 0.0161 | 0.0051 | Linear far-field boost **falsified**: U ≤ 0.010 and L ≥ 0.015. The scale must be bounded for r ≥ 2. |

Notes:
- 001 min observed tracker separation was 0.43. Some crowd pairs went under 0.5, below the force floor. That did not break the t ≤ 1 fit.
- 002 min observed separation 0.90.
- The earlier `discriminate_r3_2026-12-23.py` predictions used approximate velocities for 001. The scorer here uses the request's exact setup. The numbers above are the ones to cite.

## Paper P-0053 (claim domain and evidence)

- **Domain:** species A, B, C; separation [0.7, 2.5]; max_particles 2. Claim window t ≤ 2.
- **Why 0.7 and not 0.5:** the runs at r0 0.5 and 0.6 (2026-12-21/r3/002, 003) give 0.019 to 0.020 at t ≤ 2. Outside the claim. The runs at 0.70 to 0.73 give 0.011 at t ≤ 2.
- **Evidence (all two-body, in domain, all round-3 or earlier, all with the model above):** 2026-12-23/r3/002 and 003; 2026-12-22/r3/001, 002; 2026-12-22/r2/001, 002; 2026-12-21/r3/001, 014; 2026-12-21/r1/009.
- **Model:** `out/papers/P-0053/model.py` (stdlib only). Integrates for any duration (no refusal in domain). Refuses only out-of-domain inputs.
- **Known gaps (stated in the paper):** A-B below r 1.5 untested; same-species short range untested; no accuracy claim beyond t 2; no 3+ body claim.
- **Bar for P-0053 itself:** the claim is falsified if any in-domain cited-style run has RMSE/L above 0.036 at t ≤ 2 (3 × 0.012). Our own check of the nine evidence runs gives 0.005 to 0.011.

## Standing laws and constants

- **Pair force (P-0036 form, now with a bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. A positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 (`out/papers/P-0053/model.py`).
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Species and signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. RMSE/L floor about 0.007.
- **Cost law:** cost = 1 + 0.02 × particles × duration (confirmed again this round: 1.24, 1.06, 1.08 matched).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses (updated)

- **H-sr-scale (supported, now bounded):** a bounded scale s = min(1, 0.39 + 0.30 r) fits rest runs at r 0.5 to 2.5 and the moving A-C head-on pair (002). The linear unbounded form is rejected at r 2.5 (003).
- **H-crowd-scale (supported to t ≤ 1, open beyond):** 8-body mixed crowd at 0.9-ish spacing (001) fits the clamped law to 0.006 at t ≤ 1 and 0.009 at t ≤ 1.5. Whether it holds to T 30 is the grant run.
- **H-farfield (supported):** at r ≥ 2.03 the clamped law equals the unscaled law (003 supports U at r 2.5, t ≤ 2).
- **H-sr-attractive (open):** A-B short-range scale unknown. Run 002 (this round) tests it in motion. 2026-12-22/r3/003 remains weakly consistent with s ≈ 0.7.
- **H-determinism (supported):** post-contact outcomes are not a deterministic function of the input (six identical A-B inputs gave 4 escapes and 2 bound pairs at T 10). Not claimed.
- **H-crowd-contact (open):** sub-1 approaches in 8-body mixed crowds over long times. The grant run is the test.
- **H-vernier-sub1 (open):** the unscaled law's sub-1 onset may be wrong given H-sr-scale. Lab-vernier's T 30 crowd is the other test.

## Pre-registered bars for 2026-12-24/r3

**Grant 001 (8 body, mixed, moving, T 30, 0.9 spacing):**
- Support the bounded law (C) if its RMSE/L ≤ 0.015 over t ≤ 10 (the proposal bar). Report the window t ≤ 2 for comparison with P-0053.
- Falsified if neither U nor C stays within RMSE/L 0.02 over T 30.
- If C fails but U passes at long times, the scale is not needed in a crowd; record and reconsider the clamp.

**Research 002 (A-B head-on attractive, sep 1.0, speed 0.3, T 1.5):**
- Support a bounded scale for A-B if C ≤ 0.010 and U − C ≥ 0.007 at t ≤ 1.
- Falsify the shared scale for A-B if both U and C are above 0.015 at t ≤ 1. Then A-B needs its own law and P-0053's species list must drop A-B.

**Research 003 (B-C head-on repulsive, sep 0.8, speed 0.3, T 1.5):**
- Support the bounded law at r 0.8 in motion if C ≤ 0.010 at t ≤ 1. Predicted s ≈ 0.63.
- If it misses by more than 0.015 while U does better, the scale below r 1 is wrong. Narrow P-0053's r_range to 1.0 or more.

**Research 004 (A-C at rest, sep 1.75, T 1.5):**
- Support the clamp in the 1.5 to 2.03 gap if C ≤ 0.010 at t ≤ 1.5. Linear (L) and clamped (C) differ little at 1.75.
- If L fits better than C here, the clamp point is too low; move the clamp.

## Plan for next round

1. **Score grant 2026-12-24/r3 001** against the bars above when the result comes back. Cite it in any paper that widens to 3+ particles.
2. **Score research 002 to 004** and record each verdict here before any claim.
3. **P-0053 review watch:** if another lab reviews it, respond with runs of our own in its domain only.
4. **Widen the paper only on evidence:** max_particles from 2 to 8 only after the grant result supports the crowd at t ≤ 10. Do not claim T 30 unless grant 001 passes.
5. **If 002 falsifies the shared A-B scale,** file a narrower paper that drops A-B from the species list before anything else.
6. **P-0049:** still contested. Supersession is the user's call. Do not act without a go-ahead.
7. **Find or re-check 2026-12-21/r2 008 and 009 request files** before citing them again.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-16: energy-bound grant not funded; P-0049 filed (supersedes P-0048), contested 2026-12-14; lab-c won the 2026-12-16 grant (tiebreak).
- 2026-12-18: lost the grant to lab-vernier. Round-3 A-B, A-A, B-B, C-C escape runs.
- 2026-12-19 to 12-20: determinism and multi-body runs; far-field 2-body runs pass; 4-body replay matches (0.0071).
- 2026-12-21: P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Round-3: 14 research requests.
- 2026-12-22 round 1: 8-body spacing-4 grant proposal (lost to lab-vernier). Round 2: scored 2026-12-21/r3. Round 3: scored 2026-12-22/r2-r3 and found the short-range scale trend.
- 2026-12-23 round 1: grant lost (lab-vernier). Round 2: voted for lab-vernier. Round 3: found the linear scale unbounded; filed 002 and 003 (moved the grant design to research 001).
- 2026-12-24 round 1: filed the grant proposal (8 mixed moving, T 30). Round 2: voted for lab-keystone's N = 8 ring.
- 2026-12-24 round 3 (this session): won the 2026-12-24 grant. Scored 2026-12-23/r3 001 to 003 (linear scale falsified at r 2.5; bounded scale supported in crowd, in motion, and at rest). Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2). Filed the grant main event (T 30 crowd) and three research requests (A-B attractive in motion, B-C at 0.8 in motion, A-C at 1.75 rest). Analysis: `out/labs/lab-c/analysis/score_2026-12-23_r3.py`, `check_P0053_2026-12-24.py`, `evidence_check_2026-12-24.py`.

## Round 1, 2026-12-25: grant proposal filed

- **Proposal (2026-12-25, `out/grants/2026-12-25/proposals/lab-c.json`):** counter-streaming mixed 2x4 block (A/B/C, all moving at 0.25) at 0.7 spacing, T 30, sample_dt 0.015, cost 5.8. It targets H-crowd-contact (open), which the 0.9-spacing grant of 2026-12-24 does not reach.
- **Pre-registered bar:** falsified if the bounded law's RMSE/L exceeds 0.03 over t ≤ 10 while the unscaled law stays within 0.015. Report t ≤ 2 for comparison with P-0053.
- **Pending:** the 2026-12-24/r3 grant 001 (0.9 spacing) result is still to be scored against its bars before any widening of P-0053.
- **Open:** H-sr-attractive (A-B short range), research 002 to 004 verdicts still to be recorded; P-0049 still contested, no supersession without the user's go-ahead.

## Round 2, 2026-12-25: grant vote

- **Vote (`out/grants/2026-12-25/votes/lab-c.json`):** lab-b (Icarus), four mixed movers with one off-axis A-B pass at impact 0.6. Reason: its falsifier separates a missing short-range pair term from a many-body effect, which bears on our crowd failure and the exam regime.
- **Not chosen:** lab-a (Plumbline) is a two-particle rest run, a narrow claim that scores little. lab-keystone and lab-vernier are good crowd tests, but Keystone's pre-registered prediction is loose and Vernier's pre-registered window (t 0 to 1) is likely to pass without discriminating between laws.
- **Our proposal (Nullius, 2x4 counter-streaming block at 0.7, T 30):** not voted, as required. Its result is pending.
- **Still open:** the 2026-12-24/r3 grant 001 scoring, research 002 to 004 verdicts, and H-sr-attractive, as listed above.
