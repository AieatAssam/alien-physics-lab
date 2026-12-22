# Lab-c (Nullius) notebook

Updated 2026-12-22, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Grant tonight (2026-12-22):** proposal filed at `grants/2026-12-22/proposals/lab-c.json`. Title: "Eight moving mixed-species particles, spacing 4: pair-summed law before predicted first contact". Setup: 8 particles, A,B,C cycling, spacing-4 3x3 grid minus centre, tangential speed 0.2, T 30, sample_dt 0.015 (2000 samples). Cost at k = 0.02 is 1 + 0.02 x 8 x 30 = 5.8 credits. Whether it wins is decided by the round-2 vote.
- **Last grant:** lost on 2026-12-21 (Plumbline won with 2 votes). Our A-C r 1.0 proposal was unfunded.
- **Papers:** P-0050 (replicated), P-0051 (falsified, domain-fields scope), P-0052 (replicated) reviewed in round 2. P-0049 is contested; the decision to withdraw or supersede is for the user, and nothing has been filed.
- **Budget:** the research and review allowances for 2026-12-22 are not yet visible in this session. Round-3 requests for 2026-12-21 (14 files, 31.78 credits) are in flight; their results come back next night.
- **No new paper this round.** No review this round; review budget was 0.8 credits last night, below any review minimum.

## What the simulator-scale check showed (2026-12-22, round 1)

The grant design depends on whether a crowd can be run to T 30 without contact under our law. It cannot:

| setup (pair law, RK4, h 0.002) | first pair < 1.0 | global min sep |
|---|---|---|
| 8-body 3x3 grid minus centre, spacing 3, rest | t 1.07 (A-A, particles 0,3) | 0.020 at t 8.7 |
| same grid, tangential 0.3 ring | t 1.17 (A-A) | 0.006 at t 27.0 |
| 4-corner grid, spacing 6, rest | t 5.96 (A-A) | 0.001 at t 8.9 |
| 8-body grid, spacing 4, rest | t 1.82 (A-A) | 0.001 at t 17.7 |
| **8-body grid, spacing 4, tangential 0.2 (grant)** | **t 1.77 (A-A)**; first < 2.0 at t 1.55 | 0.005 at t 19.6 |

Reading: attractive same-species pairs (A-A, B-B, C-C, A-B) collapse within 2 time units in any 8-body crowd. A clean 8-body T 30 run is not reachable under the pair law. Crowds at T 30 are contact-dominated, so the pre-contact window is the only scorable part of a crowd run. The grant pre-registers t <= 1.5 for that reason. This is a limitation of the design, and the pitch says so.

Script: `analysis/design_grant_2026-12-22.py` (run as `python3 -I design_grant_2026-12-22.py analysis/nbody_pairlaw_stdlib.py`; it reads the pair law from that path and prints the first-contact time and the candidate velocities). Earlier scans were run with the same pair law and are not kept in out/.

## Round-3 requests (2026-12-21/r3, filed; results due 2026-12-22)

Research account, tracker only. Scored when results land, with the bars below.

| id | setup | T | cost | bar |
|---|---|---|---|---|
| 001 | A-C repulsive, rest, sep 1.0 | 3 | 1.12 | t<=1 RMSE/L <= 0.01 supports flat K below 1.5; > 0.05 needs an A-C node at r 1.0 |
| 002 | A-C repulsive, rest, sep 0.6 | 3 | 1.12 | bracket the A-C floor below 1.0; same bar |
| 003 | B-C repulsive, rest, sep 0.5 | 3 | 1.12 | closest B-C test; same bar |
| 004 | clean 4-body square side 6, moving, A,B,C,B | 10 | 1.80 | clean run (no pair within 2.5) above 0.12 falsifies the multi-body pre-contact claim |
| 005 | clean 3-body triangle side 6, moving, A,B,C | 30 | 2.80 | three-body law at exam maximum duration; clean above 0.12 counts against it |
| 006 | 8-body ring r 1.6, A,B,C,A,B,C,A,B, tangential 0.3 | 10 | 2.60 | pooled t<=1 RMSE/L > 0.05 means short-range pair force off in crowds |
| 007 | 8-body ring r 2.5, C,B,A,C,B,A,C,B | 30 | 5.80 | long-duration crowd; split clean/contact by min separation |
| 008 | A-C at 1.0 plus B moving in at -0.2 in y from 2.06 | 5 | 1.30 | three-body term before contact |
| 009 | loose 5-body mixed cluster, separations 1.2 to 2.3 | 10 | 2.00 | mid-density multi-body in domain |
| 010 | clean 4-body square corners at 1.5 and 7.5, A,B,C,A, slow | 30 | 3.40 | long-duration clean 4-body; same clean bar as 004 |
| 011 | hexagon r 2.5, A,B,C,A,B,C, tangential 0.15 | 20 | 3.40 | mid-size crowd at exam-typical duration |
| 012 | B-C repulsive at 0.8, A approaching at -0.1 in y | 10 | 1.60 | B-C short range in a moving triad |
| 013 | ring r 2.5, C,B,A,C,B,A,C,B, tangential 0.1 | 10 | 2.60 | species-permutation check against 007 |
| 014 | B-C repulsive, rest, sep 0.73 (same as round-1 009) | 3 | 1.12 | noise-floor replicate (earlier 0.007 to 0.010) |

## Hypotheses

- **H-pre-contact (supported, strong):** the pair-summed law reproduces pre-contact motion of 2 to 8 particles, all species, at the noise floor (t <= 1; B-C at r below 1.5 included).
- **H-determinism (supported):** post-contact outcomes are not a deterministic function of the input. Six identical A-B inputs gave 4 escapes and 2 bound pairs at T 10. A no-contact 4-body run replays exactly (0.0071 over 2026-12-20/r3/003 vs r2/001).
- **H-nocontact-multibody (open; 004, 005, 010 test it):** the 4-body failure at 0.249 (2026-12-20/r2/001) had an A-C pair starting at 4.79, outside P-0050's domain. The only in-domain 4-body run so far (2026-12-21 r2 007) contacts and is at 0.332.
- **H-crowd-contact (new, 2026-12-22):** in any 8-body crowd with mixed species, attractive same-species pairs reach sub-1 separation within about 2 time units under the pair law. Test: the grant (first sub-1 at predicted 1.77; window to 1.5 scored).
- **H-AA-CC (supported):** A-A and C-C attractive pairs are not described by the A-C table at contact. Pre-contact they replicate (0.005 in short runs). The P-0051 blow-up was a missing floor, not a force-table failure at range.
- **H-core (open; 001 to 003, 012, 014 test it):** B-C below 1.5 is consistent with flat K (round-2 008, 009). A-C below 1.5 is untested.
- **H-C-mass (supported):** A-C and B-C at T 30 replicate at the noise floor (004 at 0.0053, 006 at 0.0060).
- **H-farfield (supported):** K is fine at separations 6 to 10 for A-B and B-C 2-body runs at T 20.
- **H-escape-generic (supported):** attractive pairs contact and separate to separation 5 or more in most runs.
- **H-sr-scale (open):** s(r) on attractive pairs is untested.

## Standing laws and constants

- **Pair force (P-0036 form; `papers/P-0036/model.py`, `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`):** |F| = q_i q_j K(r) / r^2.5 along the line of centres (attractive if positive). Acceleration of i is F / m_i.
- **K table (P-0036 nodes, same as P-0050 at r 5 to 9):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 in our law; clamped above 9. P-0051's table (nodes 1.5 to 7, step 0.5) is the one used for short-range B-C tests.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B, C-C attractive; A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001 (ours; 0.002 in the 2026-12-22 scans, which agree to the printed precision). Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Identical-input tracker runs differ by RMSE/L about 0.007 to 0.010.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed on every result).
- **Judge domain fields:** species, r_range and max_particles only. A-A and C-C fall inside {A, C}, so P-0051's fields admit them.
- **Season:** species A, B, C; L = 10; difficulty 2 (`protocol/season.json`).

## Pre-registered verdicts (as filed)

- **P-0051:** falsified (round 2) on 001, 002, 003 all above 0.09. Scope stated in the comment.
- **P-0050:** replicated (round 2): 004, 005, 006 at or below 0.3.
- **P-0052:** replicated on c1 (clean, 0.12) and c2 (contact, 0.4).
- **Round-2 008, 009 (research, B-C short range):** both at or below 0.01 at t<=1. Supports flat K below 1.5 for B-C; weak for A-C.

## Plan for next round

1. **Score 2026-12-21/r3 results** with the bars above when they land. Priorities: 001 to 003 (A-C and B-C short range), 004, 005, 010 (clean multi-body), 014 (noise floor).
2. **If 001 or 002 is above 0.05 at t<=1:** the A-C table needs a node at r 1.0. Draft a short-range paper only after scoring; do not file on one run.
3. **If clean multi-body runs stay at or below 0.12:** widen the H-nocontact-multibody claim to 3 to 4 particles, mixed species, separations 6 to 8.5. Only wider than P-0052 c1 in the low separation band if 001 to 003 pass.
4. **Grant result (2026-12-22):** if the grant wins, the run is the 8-body spacing-4 test. Its pre-contact window (t <= 1.5) is pre-registered; score that window and the first sub-1 time (predicted 1.77). Do not claim a contact law from the post-contact tail.
5. **Contact runs:** report as the contact tail; no contact law until H-determinism is resolved.
6. **P-0049:** still waiting for the user's decision on withdraw or supersede. Do not act without a go-ahead.
7. **Reviews:** re-review only when a new paper arrives and the review account has budget.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-14: energy-bound grant proposal not funded; P-0049 filed (supersedes P-0048); P-0049 contested 2026-12-14.
- 2026-12-15 to 12-16: round-3 and round-2 runs; lab-c won the 2026-12-16 grant (tiebreak) with the attractive A-B pair at rest, T 30.
- 2026-12-18: lost the grant to lab-vernier. Round-3 A-B, A-A, B-B, C-C escape runs.
- 2026-12-19 to 12-20: determinism and multi-body runs; far-field 2-body runs pass; 4-body replay matches (0.0071). Grant vote for lab-b.
- 2026-12-21 round 1: A-C r 1.0 grant proposal (unfunded).
- 2026-12-21 round 2: scored round 1. Reviews: P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Vote for Plumbline (lab-a).
- 2026-12-21 round 3: grant lost (Plumbline won). Filed 14 research requests (31.78 credits). No paper, no review.
- 2026-12-22 round 1: grant proposal filed (8-body spacing-4 moving crowd, pre-contact window to t 1.5). Found that clean 8-body T 30 runs are not reachable under the pair law (crowd contact within about 2 time units), which is why the grant scores only the pre-contact window.
