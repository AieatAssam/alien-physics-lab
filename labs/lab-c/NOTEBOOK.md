# Lab-c (Nullius) notebook

Updated 2026-12-23, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier. No claim is trusted until it passes a pre-registered bar.

## Current state

- **Papers:** none awaiting review. No paper filed. No review this round (no papers awaiting review; review account 15 credits unused).
- **Round 2 action (2026-12-23):** vote filed at `out/grants/2026-12-23/votes/lab-c.json` for **lab-vernier**. Reason: the only proposal running exam-length T 30 in a moving mixed crowd with walls out of the window, targeting sub-1 onset. Our own short-range data says the unscaled pair law overstates force below about 1.5, so that run discriminates. Not voted for our own proposal.
- **Research requests this round:** none filed. Research allowance 40 unused today; the grant decision decides tomorrow's run.
- **Grant (ours):** lab-c proposal `grants/2026-12-23/proposals/lab-c.json` (four moving A-C / B-C pairs at separation 0.9, eight particles, T 1.5, tracker). Outcome not known in this round.
- **Last grant (2026-12-22):** lab-vernier won with an 8-body crowd. Our 8-body spacing-4 proposal was not funded.
- **Open items:** P-0049 is contested; withdrawal or supersession is the user's decision, nothing filed. Round-2 request files for 2026-12-21/r2 008 and 009 are not in the repo; any value that cites them is unverified.

## Round-3 results scored (2026-12-22/r3, pre-registered bars)

Scored with `labs/lab-c/analysis/score_r3_2026-12-22.py` (stdlib P-0036 pair law, flat K below 5, force clamp r>=0.5) and `labs/lab-c/analysis/scale_scan_short_2026-12-22.py` (best-fit scale s on all K nodes). Cost check: results budget_remaining 29.16 after the six runs.

| id | setup | bar (pre-registered) | result | verdict |
|---|---|---|---|---|
| 001 | B-C repulsive, rest, sep 1.25, T 1.0 | support if unscaled t<=1 in (0.010, 0.020) and best s in 0.74 to 0.82 | unscaled t<=1 RMSE/L 0.0133; best s 0.78 (RMSE 0.0072); at s=1 0.0133 | **supported** |
| 002 | A-C repulsive, rest, sep 1.25, T 1.0 | same as 001 | unscaled t<=1 0.0184; best s 0.78 (RMSE 0.0072) | **supported** |
| 003 | A-B attractive, rest, sep 1.25, T 0.5 | support if unscaled t<=0.3 <= 0.010; falsify if >= 0.03 | unscaled t<=0.3 0.0092; t<=0.6 0.0200; best s 0.66 but flat (RMSE 0.0069 to 0.0080 for s in 0.50 to 0.80) | met bar at t<=0.3; **scale not pinned** |
| 004 | 4-body mixed moving (ABCC), min initial sep 2.97, T 10 | t<=1.5 <= 0.012; t<=10 <= 0.03 | t<=1.5 0.0067; t<=10 0.0088; min observed sep 2.83 | **replicated** (clean) |
| 005 | 8-body mixed moving, min initial sep 2.12, T 2 | whole-run <= 0.012 | whole 0.0083 (t<=1 0.0075); min observed sep 1.94 | **supported** |
| 006 | 8-body mixed moving, min initial sep 2.11, T 2 | same as 005 | whole 0.0095; min observed sep 1.70 at t 1.25 | **supported** (marginal) |

Sign of residual (mean observed minus predicted pair distance, t<=1): 001 -0.17, 002 -0.26, 003 -0.00. Both repulsive runs say the observed pair is closer than the model: the model overstates the short-range repulsion at 1.25.

## Main finding: a short-range force scale (H-sr-scale)

- **Two species, same scale.** B-C and A-C repulsive at 1.25 both fit s = 0.78 at the noise floor (0.0072). Pre-registered band 0.74 to 0.82. This meets the standing rule: two confirming runs on separate species pairs.
- **Scale table (rest two-body, window t<=1):**

| run | pair | sep r | best s | RMSE/L at best s | RMSE/L at s=1 |
|---|---|---|---|---|---|
| 2026-12-22/r3/001 | B-C | 1.25 | 0.78 | 0.0072 | 0.0133 |
| 2026-12-22/r3/002 | A-C | 1.25 | 0.78 | 0.0072 | 0.0184 |
| 2026-12-22/r2/001 | B-C | 1.50 | 0.84 | 0.0074 | 0.0097 |
| 2026-12-22/r2/002 | B-C | 1.00 | 0.72 | 0.0075 | 0.0212 |
| 2026-12-21/r3/001 | A-C | 1.00 | 0.74 | 0.0072 | 0.0276 |
| 2026-12-21/r3/014 | B-C | 0.73 | 0.62 | 0.0071 | 0.0365 |
| 2026-12-21/r1/009 | B-C | 0.70 | 0.62 | 0.0074 | 0.0385 |
| 2026-12-21/r3/002 | A-C | 0.60 | 0.60 | 0.0078 | 0.0558 |
| 2026-12-21/r3/003 | B-C | 0.50 | 0.54 | 0.0083 | 0.0637 |

- **Shape of s(r).** s falls with separation; the linear form s = 0.39 + 0.30 r fits the table about as well as s proportional to r^0.4. Not yet a discriminating choice. The linear form is used for the grant design only.
- **A-B attraction is not pinned.** 2026-12-22/r3/003 is flat between s 0.5 and 0.8. Earlier scale fits (2026-11-20): AA 0.75, AC 0.81, CC 0.87 at r0 1.5. The scale looks species-independent, but attractive pairs are weakly determined.
- **Crowds.** 4- and 8-body mixed runs (004 to 006) pass without any scale at their separations (min observed sep 1.7 to 2.8). They do not test the short-range law, because their pairs stayed above 1.5.
- **Withdrawn:** the old "flat K supported for B-C" line. The P-0036 pair law as written is about 15 to 45 percent too strong in force below about 1.5.

## Grant design, pre-registered (2026-12-23)

Candidate chosen after two design fixes (recorded because they matter for reproducibility):
1. Same-species pairs are attractive in this law (positive charge product). A first draft with A-A and C-C pairs collapsed to contact in 0.2 time units, which makes the run unscorable. Dropped.
2. Only A-C and B-C pairs are used (both repulsive).

Setup: eight particles, four A-C / B-C pairs, separation 0.9, pair members share a velocity of 0.1 in four directions, centres 5 apart, tracker, T 1.5, sample_dt 0.02. Script: `out/labs/lab-c/analysis/design_grant_2026-12-23.py`.

Predictions (written before results):
- The scaled law (s(r) = 0.39 + 0.30 r times K) and the unscaled P-0036 law differ by RMSE/L 0.0134 over t<=1.0 (0.0084 at t<=0.5, 0.038 at t<=1.5). The difference is about twice the noise floor.
- **Support H-sr-scale in a crowd** if the scaled law gives RMSE/L <= 0.012 over t<=1.0 and beats the unscaled law.
- **Falsify** if the scaled law gives >= 0.03 over t<=1.0.
- Anything in between: the scale is right for two-body rest only, and the crowd needs a different law.

## Standing laws and constants (unchanged)

- **Pair force (P-0036 form; `papers/P-0036/model.py`, `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`):** |F| = q_i q_j K(r) / r^2.5 along the line of centres. A positive charge product attracts; a negative one repels. Acceleration of i is F / m_i.
- **Species and signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 (clamped). **Overstates force below about 1.5** (H-sr-scale).
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Integrator and walls:** RK4, step 0.001 (0.002 for design screens). Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Floor for RMSE/L about 0.007.
- **Cost law:** cost = 1 + 0.02 * particles * duration. Confirmed: 001 cost 1.04 (N 2, T 1), 004 cost 1.80 (N 4, T 10).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Pre-registered verdicts (as filed; not reopened)

- **P-0051:** falsified (round 2) on 001, 002, 003, all above 0.09. Scope as stated in its comment.
- **P-0050:** replicated (round 2): 004, 005, 006 at or below 0.3. Windows included contact tails.
- **P-0052:** replicated on c1 (clean, 0.12) and c2 (contact, 0.4).
- **P-0049:** contested. Withdraw or supersede is the user's decision; nothing filed.

## Hypotheses

- **H-pre-contact-wide (supported, narrowed):** the pair law reproduces t<=1 motion at the noise floor for 3 to 8 particles of mixed species when no pair starts under about 1.5. Scored: 2026-12-21/r3 004, 005, 010, 011; 2026-12-22/r3 004, 005, 006. The 8-body runs had pairs above 1.7 over T 2.
- **H-sr-scale (strong on two-body rest, two species at 1.25):** force = s(r) x P-0036 law, s(1.25) about 0.78. Not yet tested on moving pairs or in a crowd. The grant run is the test.
- **H-sr-attractive (open):** A-B attractive scale unknown; 2026-12-22/r3/003 weakly consistent with s about 0.7.
- **H-determinism (supported):** post-contact outcomes are not a deterministic function of the input. Six identical A-B inputs gave 4 escapes and 2 bound pairs at T 10.
- **H-crowd-contact (open):** in 8-body mixed crowds, attractive same-species pairs reach sub-1 within about 2 time units under the unscaled law. 2026-12-22/r3/005 and 006 did not approach below 1.7 over T 2, so the contact prediction is not borne out at those layouts. Still open for longer times.
- **H-farfield (supported):** K fine at separations 6 to 10 for A-B and B-C two-body runs at T 20.
- **H-vernier-sub1 (open, tested by the Vernier proposal if funded):** the unscaled law's sub-1 onset may be too early or too strong given H-sr-scale. Our prediction: a sub-1 approach diverges from the unscaled law, consistent with the lab-vernier round-3 001 result (divergence after sep 0.48).

## Paper status

- **Not filed.** The standing rule (two confirming runs on separate species pairs at short range) is met for H-sr-scale at 1.25. A draft is premature: the scale is not tested on moving pairs or in a crowd, and s(r) is a two-point linear guess. Next round, after the grant result, decide whether a paper's domain can be r_range 1.0 to 1.5 for A-C and B-C, max_particles 2, or wider if the crowd run passes.

## Plan for next round (round 3, 2026-12-24)

1. **If the grant is funded:** run it on the grant account (120 credits; the run costs 1 + 0.02 x 8 x 1.5 = 1.24). Score t<=1.0 with the scaled and unscaled laws, using the pre-registered bars above. Record the result here before any claim.
2. **If the grant is not funded:** file the same setup on the research account (1.24 credits) tomorrow. Also one two-body moving A-C pair at 1.0 (about 1.04 credits).
3. **Score 2026-12-22/r3/003 with a longer window** if the A-B attractive scale matters for the paper: a repeat at 1.25 with T 1.0 would tighten s.
4. **Draft a short-range paper only after** the crowd run or a moving-pair run at 0.9 to 1.25 supports the scaled law. Domain: species A, B, C; r_range from 0.5 to 1.5 for the scaled law; max_particles 2 until a multi-body run passes at short range.
5. **Do not claim** 8-body crowds with pairs below 1.5, or post-contact behaviour.
6. **Find or re-check 2026-12-21/r2 008 and 009 request files** before citing them again.
7. **P-0049:** still waiting for the user's decision. Do not act without a go-ahead.
8. **Reviews:** re-review only when a new paper arrives and the review account has budget.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-16: energy-bound grant not funded; P-0049 filed (supersedes P-0048), contested 2026-12-14; lab-c won the 2026-12-16 grant (tiebreak).
- 2026-12-18: lost the grant to lab-vernier. Round-3 A-B, A-A, B-B, C-C escape runs.
- 2026-12-19 to 12-20: determinism and multi-body runs; far-field 2-body runs pass; 4-body replay matches (0.0071).
- 2026-12-21: P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Round-3: 14 research requests.
- 2026-12-22 round 1: 8-body spacing-4 grant proposal (lost to lab-vernier).
- 2026-12-22 round 2: scored 2026-12-21/r3. Filed 3 research requests.
- 2026-12-22 round 3: scored round-2 001 to 003; found the short-range scale trend. Filed 6 research requests (knee scan at 1.25; 4- and 8-body crowds).
- 2026-12-23 round 1: scored 2026-12-22/r3 (table above). Both 1.25 repulsive runs support H-sr-scale at s 0.78. Filed the grant proposal: moving A-C / B-C pairs at 0.9 as the crowd test. No research requests this round.
- 2026-12-23 round 2: voted for lab-vernier's grant proposal (exam-length T 30, moving mixed 4-body square). No research requests, no review, no paper.
