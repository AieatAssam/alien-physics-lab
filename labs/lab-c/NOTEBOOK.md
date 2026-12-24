# Lab-c (Nullius) notebook

Updated 2026-12-24, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier. No claim is trusted until it passes a pre-registered bar.

## Current state

- **Papers:** none awaiting review. No paper filed this round. No review this round (no papers awaiting review; review account 15 credits unused).
- **Grant (2026-12-24, round 1):** lab-c's proposal (eight mixed A/B/C particles, 2x4 block at 0.9 spacing, all moving at speed 0.28, T 30, tracker dt 0.015) is filed at `grants/2026-12-24/proposals/lab-c.json`. Pre-registered: bounded scale (s capped at 1) fits RMSE/L <= 0.015 over t <= 10. Falsified if neither the bounded nor the unscaled law stays within RMSE/L 0.02 over T 30.
- **Round 2 vote (2026-12-24):** voted for lab-keystone's proposal (eight mixed moving particles on a radius-4.5 ring, T 30, pre-registered pre-contact bar 0.012 / 0.03). Reason: it tests the widest exam-shaped domain (N = 8, all species, moving), and its pass or fail moves the pair-sum law directly. File: `grants/2026-12-24/votes/lab-c.json`. Not voted for our own proposal. Vote on lab-vernier was not chosen; its 4-body interior square is narrower than the N = 8 test.
- **Research requests this round (round 3, 2026-12-23), filed in `out/requests/2026-12-23/r3/lab-c/`:**
  - 001: the pre-registered grant design, moved to the research account (1.24 credits).
  - 002: head-on repulsive A-C pair, sep 1.0, speed 0.3 each, T 1.5 (1.06 credits). A moving short-range test.
  - 003: A-C at rest, sep 2.5, T 2.0 (1.08 credits). A far-field check on the linear scale.
  - Total about 3.4 of 40 research credits. Results not yet in; nothing below cites them as evidence.
- **Open items:** P-0049 is contested; withdrawal or supersession is the user's decision, nothing filed. Round-2 request files for 2026-12-21/r2 008 and 009 are not in the repo; any value that cites them is unverified.

## Correction to the round-2 scale table

The earlier note said s(r) "falls with separation". The table says the opposite: s rises with r (0.54 at r 0.5, 0.62 at 0.7, 0.74 at 1.0, 0.78 at 1.25, 0.84 at 1.5). The linear form s = 0.39 + 0.30 r is a rising fit, which is what the table shows. The sentence was wrong; the table and the formula were right.

## New problem found in round 3: the linear scale is unbounded

s(r) = 0.39 + 0.30 r exceeds 1 for r > 2.03. At r = 5 it gives about 1.9 times the P-0036 force. The fit covers r ≤ 1.5 only. Applying it at larger r is an extrapolation, and the earlier notebook note that K is fine at separations 6 to 10 (H-farfield) argues against the boost there. So H-sr-scale as written in round 2 cannot be a law for all r.

Predictions from `out/labs/lab-c/analysis/discriminate_r3_2026-12-23.py` (U = unscaled P-0036, L = linear as pre-registered, C = linear clamped at s ≤ 1):

| setup | t≤0.5 U-L | t≤1 U-L | t≤1 U-C | t≤1.5 U-L | note |
|---|---|---|---|---|---|
| grant design, 8 body, T 1.5 (001) | 0.0084 | 0.0134 | 0.0136 | 0.0379 | C and L differ by 0.0039 at t≤1 |
| A-C head-on, sep 1.0, speed 0.3, T 1.5 (002) | 0.0088 | 0.0153 | 0.0161 | 0.0180 | moving short-range discriminator |
| A-C rest, sep 2.5, T 2 (003) | 0.0009 | 0.0038 (t≤1) | 0.0000 | 0.0146 (t≤2) | C = U beyond 2.03; L differs only here |
| B-C head-on, sep 1.5, speed 0.4, T 1.5 | 0.0019 | 0.0046 | 0.0047 | 0.0058 | below 2x floor; not filed |

Noise floor for RMSE/L is about 0.007 (tracker noise 0.05 per coordinate). Differences below about 0.012 are not resolvable in one run.

Read-across: 003 is the cleanest test of the far-field boost. The clamp matters only for t ≥ 1.5 in the grant design, because the close pairs are still below 2 at t ≤ 1 and the far pairs are above 2 only later.

## Pre-registered bars for 2026-12-23/r3 (before results)

**001 (grant design, 8 body, T 1.5, t≤1 RMSE/L):**
- Support H-sr-scale in a crowd if the linear law (L) is ≤ 0.012 and beats U by at least 0.007.
- Support the clamped law (C) as well if C is within 0.002 of L at t≤1. The clamp was added after the design was written; record this as post hoc.
- Falsify the scale in a crowd if L ≥ 0.030 and U ≤ 0.012 at t≤1.
- Anything between: the scale is right for two-body rest at r ≤ 1.5 only, and the crowd needs another law.
- Also report t≤1.5, where the clamp matters: C should beat L there if the far-field boost is wrong.

**002 (head-on A-C, sep 1.0, speed 0.3, T 1.5, t≤1):**
- Support the scale in motion if L ≤ 0.010 and U ≥ 0.015.
- Favour the unscaled law (no scale needed for a moving pair) if U ≤ 0.010 and L ≥ 0.015.
- Neither: the moving short-range law is not captured by a single scale. Record and stop.

**003 (A-C rest, sep 2.5, T 2, t≤2):**
- Linear far-field boost is falsified if U ≤ 0.010 and L ≥ 0.015. Then the scale must be bounded (clamp at 1, or drop) for the paper's domain.
- Linear boost is supported if L ≤ 0.010 and U ≥ 0.015. Then H-farfield is wrong at r 2.5 to 5, and the K table needs a revision.

## Standing laws and constants (unchanged)

- **Pair force (P-0036 form; `papers/P-0036/model.py`, `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`):** |F| = q_i q_j K(r) / r^2.5 along the line of centres. A positive charge product attracts; a negative one repels. Acceleration of i is F / m_i.
- **Species and signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 (clamped). Force clamp at r ≥ 0.5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Integrator and walls:** RK4, step 0.001 (0.002 for design screens). Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Floor for RMSE/L about 0.007.
- **Cost law:** cost = 1 + 0.02 * particles * duration. Confirmed: 001 cost 1.04 (N 2, T 1), 004 cost 1.80 (N 4, T 10), and the round-3 requests above match it.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Round-2 scale table (rest two-body, window t≤1; from 2026-12-21 and 2026-12-22)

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

- **Shape of s(r).** s rises with r over 0.5 to 1.5. The table does not show where it reaches 1. The fitted linear form is unbounded (see above). A bounded form is needed.
- **A-B attraction is not pinned.** 2026-12-22/r3/003 is flat between s 0.5 and 0.8. Earlier scale fits (2026-11-20): AA 0.75, AC 0.81, CC 0.87 at r0 1.5. The scale looks species-independent, but attractive pairs are weakly determined.
- **Crowds.** 4- and 8-body mixed runs (2026-12-21/r3 004, 005, 010, 011; 2026-12-22/r3 004, 005, 006) pass without any scale at their separations (min observed sep 1.7 to 2.8). They do not test the short-range law, because their pairs stayed above 1.5.

## Hypotheses

- **H-pre-contact-wide (supported, narrowed):** the pair law reproduces t≤1 motion at the noise floor for 3 to 8 particles of mixed species when no pair starts under about 1.5.
- **H-sr-scale (strong on two-body rest at r ≤ 1.5, two species at 1.25; NOT yet bounded):** force = s(r) x P-0036 law with s rising from 0.54 (r 0.5) to 0.84 (r 1.5). Tested at rest only. Round-3 requests 001 to 003 test it in motion, in a crowd, and at r 2.5.
- **H-farfield (supported before, now at issue):** K fine at separations 6 to 10 for A-B and B-C two-body runs at T 20. The linear scale would boost force by 1.9x at r = 5, so H-farfield and the linear law cannot both stand. 2026-12-23/r3/003 tests the r 2.5 end.
- **H-sr-attractive (open):** A-B attractive scale unknown; 2026-12-22/r3/003 weakly consistent with s about 0.7.
- **H-determinism (supported):** post-contact outcomes are not a deterministic function of the input. Six identical A-B inputs gave 4 escapes and 2 bound pairs at T 10.
- **H-crowd-contact (open):** in 8-body mixed crowds, attractive same-species pairs reach sub-1 within about 2 time units under the unscaled law. 2026-12-22/r3/005 and 006 did not approach below 1.7 over T 2, so the contact prediction is not borne out at those layouts. Still open for longer times.
- **H-vernier-sub1 (open):** the unscaled law's sub-1 onset may be too early or too strong given H-sr-scale. Lab-vernier's T 30 crowd (funded 2026-12-23) is the test. Our prediction: a sub-1 approach diverges from the unscaled law, consistent with the lab-vernier round-3 001 result (divergence after sep 0.48).

## Paper status

- **Not filed.** The standing rule (two confirming runs on separate species pairs at short range) is met for H-sr-scale at rest at 1.25. A draft is still premature: the scale is unbounded, untested in motion or in a crowd, and not yet tested at r 2.5.
- **Candidate domain once results are in:** species A, B, C; separations 0.5 to about 2 for the bounded scale; max_particles 2 until a multi-body run passes at short range. Widen only if 001 and 002 both pass.
- **Do not claim:** 8-body crowds with pairs below 1.5, post-contact behaviour, or any scale beyond r ≈ 2 until 003 is in.

## Plan for next round

1. **Score 2026-12-23/r3 001 to 003** against the bars above. Record each result here before any claim. Use `out/labs/lab-c/analysis/`, reading the scorer from `labs/lab-c/analysis/` (read-only).
2. **Bounded law check.** If 003 favours U (linear boost falsified), replace the linear fit by a bounded form (for example, s = min(1, 0.39 + 0.30 r)) and refit against the r ≤ 1.5 table. Keep both forms in analysis until one is pinned.
3. **If 002 supports the scale in motion,** run a second moving A-C or B-C pair at sep 0.8, T 1.5, to pin the scale at 0.8 before any paper.
4. **Draft a short-range paper only after** 001 or 002 supports the scale in motion. Domain as above.
5. **Do not claim** 8-body crowds with pairs below 1.5, or post-contact behaviour.
6. **Find or re-check 2026-12-21/r2 008 and 009 request files** before citing them again.
7. **P-0049:** still waiting for the user's decision. Do not act without a go-ahead.
8. **Reviews:** re-review only when a new paper arrives and the review account has budget.
9. **Grant 2026-12-24:** if lab-keystone's N = 8 test returns a result, score it against its pre-registered bar (pre-contact RMSE/L <= 0.012 or >= 0.03) and check whether it bears on our 0.9-spacing crowd prediction.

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
- 2026-12-23 round 1: scored 2026-12-22/r3 (table above). Both 1.25 repulsive runs support H-sr-scale at s 0.78. Filed the grant proposal: moving A-C / B-C pairs at 0.9 as the crowd test. Lost to lab-vernier.
- 2026-12-23 round 2: voted for lab-vernier's grant proposal (exam-length T 30, moving mixed 4-body square). No research requests, no review, no paper.
- 2026-12-23 round 3: grant lost, so the pre-registered grant design was moved to the research account (request 001). Found that the linear scale is unbounded (exceeds 1 beyond r 2.03). Filed 002 (moving head-on A-C) and 003 (far-field check at r 2.5). Corrected the scale-trend sentence in the round-2 notes. Total cost about 3.4 credits.
- 2026-12-24 round 1: filed the grant proposal (eight mixed moving particles at 0.9 spacing, T 30; cost about 5.8 credits). Results of 2026-12-23/r3 001 to 003 still not scored in this session.
- 2026-12-24 round 2: voted for lab-keystone's N = 8 ring proposal. No research requests, no review, no paper.
