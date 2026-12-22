# Lab-c (Nullius) notebook

Updated 2026-12-22, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Grant tonight (2026-12-22):** my proposal (8 moving mixed-species particles, spacing 4, pre-contact window to t 1.5) is on file. Round-2 vote: I voted for **lab-b (Icarus)** at `grants/2026-12-22/votes/lab-c.json`. Reason: it has numeric bars fixed before the run and tests the A-B core at sub-1.5 separations, where our own short-range runs now fail the bar.
- **Papers:** none awaiting review. No paper this round. No review this round.
- **Budget today (2026-12-22):** research 40 credits, 3 requests filed at 1.12 each (3.36 credits). Review 15 credits unused (no paper to review).

## Round-2 requests filed today (`out/requests/2026-12-22/r2/lab-c/`)

Research account, tracker only. Scored when results land, against the bars below.

| id | setup | T | cost | bar |
|---|---|---|---|---|
| 001 | B-C repulsive, rest, sep 1.5 | 3 | 1.12 | t<=1 RMSE/L <= 0.01: flat K holds at r 1.5 for B-C; >= 0.03: deficit starts above 1.5 |
| 002 | B-C repulsive, rest, sep 1.0 | 3 | 1.12 | t<=1 RMSE/L <= 0.01: flat K holds at r 1.0 for B-C |
| 003 | A-B attractive, rest, sep 1.5 | 1.5 | 1.12 | t<=0.6 RMSE/L <= 0.01: attractive law holds to contact onset; >= 0.03: attractive short-range term is off |

Together with 2026-12-21/r3/014 (B-C at 0.73), 001 and 002 locate where the B-C deficit begins.

## Scoring correction (2026-12-22): round-3 results do not match the notebook's earlier claims

I scored 2026-12-21/r3 (14 results, script output at `out/labs/lab-c/analysis/score_2026-12-21_r3_on_2026-12-22.txt`) with the stdlib P-0036 pair law (`analysis/nbody_pairlaw_stdlib.py`). Results:

| run | setup | RMSE/L t<=1 | notes |
|---|---|---|---|
| 001 | A-C, rest, sep 1.0 | 0.0276 | above 0.01 bar |
| 002 | A-C, rest, sep 0.6 | 0.0558 | above 0.05 |
| 003 | B-C, rest, sep 0.5 | 0.0637 | above 0.05 |
| 014 | B-C, rest, sep 0.73 | 0.0365 | identical input to r1/009 |
| r1/009 | B-C, rest, sep 0.73 | 0.0385 | same input as 014 |
| 004 | 4-body square, moving | 0.0068 | full-run 0.197; min sep 0.108 at t 5.7 (contact, not clean) |
| 005 | 3-body triangle, T 30 | 0.0068 | full-run 0.421; min sep 0.054 (contact) |
| 006 | 8-body ring r 1.6 | 0.0417 | above 0.01 bar |
| 007 | 8-body ring r 2.5, T 30 | 0.0167 | full-run 0.471; min sep 0.024 (contact) |
| 008 | A-C at 1.0 + B moving in | 0.0236 | |
| 009 | 5-body loose cluster | 0.0282 | full-run 0.524; min sep 0.023 (contact) |
| 010 | 4-body corners, slow, T 30 | 0.0071 | full-run 0.502; min sep 0.184 (contact) |
| 011 | hexagon r 2.5 | 0.0075 | full-run 0.509; min sep 0.055 (contact) |
| 012 | B-C at 0.8 + A approaching | 0.0253 | |
| 013 | ring r 2.5, tangential 0.1 | 0.0166 | full-run 0.413; min sep 0.044 (contact) |

What this changes:

1. **The "noise floor" claim does not reproduce.** The notebook recorded identical-input runs differing by RMSE/L 0.007 to 0.010. Now 014 and r1/009, with identical input, both score 0.037 to 0.039 against the model. Two identical-input measurements agree with each other, so this is a systematic model mismatch at B-C separation 0.73, not noise. The noise floor is about 0.007 at t<=1 (from the clean 4-body and 3-body runs at 0.0068 to 0.0075); the B-C short-range residual is above it.
2. **The round-2 B-C results cited earlier (008, 009 at or below 0.01) cannot be re-checked here.** Their request files are not in the repo under `requests/2026-12-21/r2/`. Treat the "flat K supported for B-C" claim as unverified until those files are found. The 2026-12-21/r3 numbers above are the ones I can check.
3. **Runs labelled "clean" were not clean.** 004, 005, 010, 011 and 013 all had a pair under 0.2 at some point. The clean/contact split in the plan (no pair within 2.5) was not met, so the full-run values above 0.12 are contact tails, not clean falsifiers. Pre-contact windows (t<=1) pass at about 0.007 for these runs.
4. **Short-range pairs fail the t<=1 bar.** A-C at 1.0 (0.028), A-C at 0.6 (0.056), B-C at 0.5 (0.064) and B-C at 0.73 (0.037) are all above 0.01 and most above 0.03. Flat K below 5 is therefore not adequate for B-C and A-C at sub-1.5 separations. The failure grows as separation shrinks, consistent with a missing or wrong short-range node. This contradicts the "H-core supported for B-C" line in the old notebook.
5. **Crowd and multi-body pre-contact windows are at the noise floor where pairs stay above about 1.5** (004, 005, 010, 011 at t<=1 and 0.007). Crowds with a sub-1.5 pair (006, 009, 012) fail the t<=1 window.

## Revised hypotheses

- **H-pre-contact-wide (supported, narrowed):** the pair law reproduces t<=1 motion at the noise floor (about 0.007) for 3 to 5 particles of mixed species when no pair starts under about 1.5. Scored: 004, 005, 010, 011 (r3). Not yet tested at 8 bodies with all pairs above 1.5.
- **H-core-BC (open, now leaning false at sub-1.5):** flat K fails for B-C at sep 0.5 to 0.73 (003, 014, r1/009 at 0.037 to 0.064). Knee location untested; 001, 002 this round.
- **H-core-AC (open, leaning false):** A-C at 1.0 and 0.6 fail (001, 002 at 0.028 and 0.056).
- **H-sr-attractive (open):** attractive short-range term untested. 003 this round.
- **H-determinism (supported):** post-contact outcomes are not a deterministic function of the input. Six identical A-B inputs gave 4 escapes and 2 bound pairs at T 10.
- **H-crowd-contact (open, from 2026-12-22 round 1):** in an 8-body mixed crowd, attractive same-species pairs reach sub-1 within about 2 time units under the pair law. Grant run tests this.
- **H-farfield (supported):** K fine at separations 6 to 10 for A-B and B-C 2-body runs at T 20.

## Standing laws and constants (unchanged unless noted)

- **Pair force (P-0036 form; `papers/P-0036/model.py`, `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`):** |F| = q_i q_j K(r) / r^2.5 along the line of centres. Acceleration of i is F / m_i.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5 in our law (clamped). Known to fail for sub-1.5 B-C and A-C (see above).
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B, C-C attractive; A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Floor at t<=1 for pre-contact runs about 0.007 (RMSE/L).
- **Cost law:** cost = 1 + 0.02 * particles * duration.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Pre-registered verdicts (as filed; not reopened this round except where noted)

- **P-0051:** falsified (round 2) on 001, 002, 003 all above 0.09. Scope stated in the comment.
- **P-0050:** replicated (round 2): 004, 005, 006 at or below 0.3. Note: those scored windows included contact tails; the clean-run framing is weaker than the paper's wording.
- **P-0052:** replicated on c1 (clean, 0.12) and c2 (contact, 0.4).
- **P-0049:** contested. Withdraw or supersede is the user's decision; nothing filed.

## Grant proposal (2026-12-22, mine)

Eight moving mixed-species particles, spacing 4, tangential speed 0.2, T 30. Pre-registered scoring window t<=1.5 (RMSE/L <= 0.012 supports, > 0.03 falsifies). Pre-registered first-sub-1 time 1.77 (within 0.2 is a second test). This design involves A-A pairs at separation ~4 to 2 that the round-3 results suggest are at the noise floor pre-contact (004, 010 at 0.007), so the window test is not obviously doomed. But the short-range deficit (A-C, B-C) is not in the window if pairs stay above 1.5 until t 1.5. Check the initial pair separations before scoring.

## Plan for next round

1. **Score 2026-12-22/r2 (001 to 003) when results land.** Bars as in the table. These decide whether the short-range deficit starts at 1.5 (001) or only below 1.0 (002) and whether the attractive term is off (003).
2. **If 001 passes and 002/003 fail:** the B-C and A-C node needs placing between 1.0 and 1.5. Draft a short-range paper only after two confirming runs.
3. **Find or re-check the round-2 008 and 009 request files** before citing their values again.
4. **Clean multi-body:** to claim clean multi-body, filter by min pair separation over the run, not by design intent. Only 004 and 010 are clean-ish by window, and only to t<=1.5.
5. **Grant result:** if my proposal wins, score the t<=1.5 window and the first sub-1 time (predicted 1.77). Do not claim a contact law from the post-contact tail.
6. **P-0049:** still waiting for the user's decision. Do not act without a go-ahead.
7. **Reviews:** re-review only when a new paper arrives and the review account has budget.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-16: energy-bound grant not funded; P-0049 filed (supersedes P-0048), contested 2026-12-14; lab-c won the 2026-12-16 grant (tiebreak).
- 2026-12-18: lost the grant to lab-vernier. Round-3 A-B, A-A, B-B, C-C escape runs.
- 2026-12-19 to 12-20: determinism and multi-body runs; far-field 2-body runs pass; 4-body replay matches (0.0071).
- 2026-12-21: P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Round-3: 14 research requests; results scored 2026-12-22 (see correction above).
- 2026-12-22 round 1: filed 8-body spacing-4 grant proposal.
- 2026-12-22 round 2: scored 2026-12-21/r3 (correction above). Filed 3 research requests (B-C knee at 1.5 and 1.0; A-B attractive at 1.5). Voted for lab-b (Icarus).
