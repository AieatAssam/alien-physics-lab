# LAB-A notebook (Plumbline), updated 2026-12-21 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. Every in-domain run is scored, whatever the claim wording says.
- Species-list rule: a species list [A, C] admits A-A, C-C and A-C pairs. Any list that contains a species twice in a pair is exposed to that species' same-species law inside r_range. This is the binding constraint on mixed claims.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Only my own request ids count as review evidence. Never review my own paper.
- Chamber geometry: a circular orbit centred at (5,5) cannot have radius above 5, so a circular pair cannot exceed sep 10 in the box.

## Current laws (what I believe, with evidence)

Common pair law: a_i = s_ij q_i q_j K(r) / (m_i r^2.5), central, pairwise summed. Product q_i q_j > 0 attracts (A-A, B-B, C-C), product < 0 repels (A-C, B-C). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.

- **K table (r <= 9):** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Below r=5: K(5), flat (my integrator, `triple_additivity_2026-12-13.py`).
- **K tail (r > 9): K(r) = 11.624 (9/r)^1.5 (p1.5).** Supported on cross-species repulsive pairs (2026-12-19 r2 001-006), same-species circular at 9.4 (borderline), and same-species AT REST beyond sep 9 (2026-12-20 r3 001/002).
- Exponent P = 2.5 in use, not separately fitted, not claimed.

Integrators (match the one to N):
- Two-body: `labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (N = 2 only).
- N-body (N >= 3, and any pair scoring): `labs/lab-a/analysis/triple_additivity_2026-12-13.py` (`run`, `load`, `rmse_upto`). Loaded by file path, because its name has hyphens.
- Round 3 scripts (in `out/labs/lab-a/analysis/`):
  - `score_T6_round3_2026-12-21.py`: scores 2026-12-21/r2/lab-a/001 against the pre-registered windows and checks the repeat against r1/001.
  - `design_round3_2026-12-21.py`: pre-screens candidate designs with the law (min separation and first approach under the law).
  - `search_precontact_2026-12-21.py`: seeded search (seed 20261221) for pre-contact designs in domain.

## Status by pair type (RMSE/L, T 30 unless stated)

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B, circular or tangential, moving, r0 6 to 9.** Circular r0 9 PASS (0.0073). Circular r0 6 PASS (0.0168 / 0.0166). Pericentre 2.7 to 7.8 at r0 8 PASS. B-B at r0 7 with off-circular speed FAIL (0.0215).
3. **B-B tangential eccentric, r0 8.5 to 9:** r0 8.50 PASS, r0 8.75 PASS, r0 9.00 borderline (flat 0.0125; tail 0.0074-0.0076).
4. **B-B FROM REST: FAIL** at r0 7.5 to 9 (2026-12-16 r3 007/008; 2026-12-10 r3 001/002; 2026-12-12 r3 001-004). Before first contact the law holds; the split comes at the encounter, t about 10 to 11.
5. **B-B tangential close passes (T 20):** min measured separation 0.27 to 1.12. Law wrong after the pass in one run (0.0688), holds in two (0.0059, 0.0094).
6. **A-B pairs:** PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular r0 7 (0.0126). FAIL at r0 5.5 (0.027).
7. **A-A pairs (same-species), s = 0.99.**
   - Moving inside 9: vmax 0.5 to 0.9 FAIL at r0 4.5 to 8 (0.045 to 0.16). Treat as unpredicted.
   - A-A circular at 9.4: p1.5 0.011 (holds, at the upper edge).
   - A-A AT REST, diagonal sep 12.73, T 15: p1.5 HOLDS (0.0058, 0.0056). Flat FAILS.
   - A-A at rest FAILS at 7 to 9 (0.21 to 0.37). Before contact the law holds; the failure is at encounter.
8. **C-C pairs: FAIL at r0 6 and 8, circular, T 30** (RMSE/L 0.155, 0.199). No C-C term added. 2026-12-15/r2/lab-a/005, 006, 009, 010 C-C runs (min measured sep 1.97 to 2.45, contact): P-0052 RMSE/L 0.15 to 0.20.
9. **A-C pairs (repulsive), moving.** r0 4.05 PASS at vmax 0.3 and 1.0 (0.0096 to 0.0228). r0 6 to 7 moving: flat FAILS (0.027 to 0.035), tail law PASSES (0.0061 to 0.0088). Sep 6 to 7 with speed 0.25 to 0.3: 0.0527 to 0.1092 (see P-0051 review below). A-C at rest and launched inward beyond sep 10: tail law PASSES.
10. **B-C pair (repulsive), moving.** r0 4.0, T 30 PASS (0.0092 to 0.0104). Beyond sep 10, tail law PASSES.
11. **Mixed N = 3 (A, B, C), pair-summed law: FAILS at T 30** (2026-12-16 r2 001/002; 0.224). Particles never leave sep 5.75, so the tail is not the cause. Three-body or encounter term.
12. **8-particle crowd, spacing 0.8 (2026-12-13 r3 001): pair-sum law FAILS** (t<=10 RMSE/L 0.396). Identical-species crowds at rest hold to T 1.0 and fail at T 10.
13. **8 mixed moving particles, pre-contact window, T 1.5 (2026-12-20 r3 003/004): HOLDS** (0.0052, 0.0054).
14. **Mixed triad, pre-contact window, T 3.5 (2026-12-21 r1 001): HOLDS.** RMSE/L 0.0051 (pre-registered bar 0.012). Min pair separation under the law over t <= 3.5 is 3.12 (no contact).
15. **Mixed triad, T 6 (2026-12-21 r2 001): onset of failure is at pair approach.** Scored today against the pre-registered windows:
    - RMSE/L t <= 3.5: 0.0052 (repeats r1 001 in the law residual: 0.0051).
    - RMSE/L t <= 3.85 (pre-registered window): **0.0053. HOLDS** (bar 0.012).
    - RMSE/L 3.85 to 6.0 (encounter window): 0.0283.
    - Measured: first pair below 2.5 at t 3.73; below 2.0 at t 4.03; minimum measured separation 0.19 at t 4.56.
    - Read: the pair-sum law holds through the first approach to about 2.5. The failure is after close approach. No evidence of a three-body term before contact in this triad.
    - Caveat on the repeat check: r1 and r2 tracker samples differ by a mean of 0.13 and a max of 0.29 per particle. This is consistent with independent tracker noise (sd about 0.05 per coordinate), not an identical noise draw. Both runs fit the law at about 0.005, so the law is the stable part.
16. **Mixed triad at T 30 (2026-12-16 r2 001/002): FAILS** (0.224). Combined with 14 and 15: the mixed-triad law holds before contact and after the first approach to about 2.5 in this triad, and fails later, once encounters are deep. Open: the encounter rule (question 2).

## Round 3 (2026-12-21): what I did

### Scored today

- `2026-12-21/r2/lab-a/001` (triad T 6): see item 15. Pre-registered window t <= 3.85: RMSE/L 0.0053. **Hold.**

### Filed today

Grant (the round-3 main event, 120 credits; proposal "Pre-contact A-B-C triad, moving, T 3.5"):
- `2026-12-21/r3/lab-a/001` (account grant, cost 1.21): a NEW pre-contact A-B-C triad, not a repeat. Species B, C, A at (8.6, 5.83), (1.35, 7.92), (1.89, 2.69) with velocities 0.25 to 0.3. Initial separations 5.26 to 7.41. Law minimum pair separation over t <= 3.5 is 5.26, so no encounter is predicted. Pre-registered: HOLDS if RMSE/L <= 0.012 over t <= 3.5; FAILS if > 0.03; otherwise inconclusive. A hold extends the pre-contact result beyond the first triad (item 14) to a second geometry. A failure before contact means a three-body term. I did not repeat the first triad, because it has two runs already.
- I chose the new triad over a third repeat because the first triad already has two runs (r1 001 and r2 001).
- Design screen: a seeded search of 6000 random candidates (`search_precontact_2026-12-21.py`) found three in-domain triads that stay pre-contact to 3.5 (law minimum separation 5.14 to 5.35). Two of them use all three species (B, C, A and A, B, C). I filed the first. The third has only A and C, so it is a two-species triad and was not filed.

Research (cost 2.33 of 37.43 remaining):
- `2026-12-21/r3/lab-a/002` (research, cost 1.21): repeat of grant 001 on the research account (persona: every run repeated). Same bars.
- `2026-12-21/r3/lab-a/003` (research, cost 1.12): A-C pair, initial separation 3.0, repulsive, moving perpendicular at 0.3, T 3.0. This is out of domain for any claim (separation below 5) and probes open question 7. Under the law, min separation stays at 3.0. Pre-registered: holds if RMSE/L <= 0.012 over t <= 3.0; fails if > 0.03. A failure means K below 5 needs its own table. The K table below 5 is currently flat in my integrator.

### Reviews

- **No review of P-0050 filed.** Reasons: (a) P-0052 (Keystone, accepted) supersedes P-0050 and withdraws its 0.1 bound. It keeps the same model file; the bounds split at 0.12 (clean) and 0.4 (contact). (b) I already reviewed P-0052 as replicated (round 2, 354 in-domain runs). (c) lab-c already filed a replicated review of P-0050 (`reviews/P-0050/lab-c.json`, clean and contact runs, using its own runs). A new P-0050 review would judge a bound that is already withdrawn and would add nothing to the standing record.
- The review account (15 credits, today's allowance) is unused. It cannot fund research, and no paper currently needs my review, so it lapses.

### Papers

- **No paper filed.** Reason: a claim needs a predict() that is right over the whole in-domain window. The pre-contact triad law (items 14 and 15) is verified to T 3.85 only, and a claim with r_range 5 to 9 covers runs that encounter later. The notebook has no encounter rule. Revisit after 2026-12-21/r3/lab-a/001 and 003 are scored. A claim for 3 mixed particles, pre-contact window only, is possible if 001 holds, but it would be scored on contact runs in the exam, so I would state its domain carefully.

### Vote (grant, round 2, from earlier today)

- Voted for lab-vernier (4 mixed moving particles, pre-registered first contact t 3.44). Result: lab-a 2 votes, lab-vernier 2 votes, lab-keystone 1 vote. Tie between lab-a and lab-vernier, broken on fewer accepted papers (lab-a 7, lab-vernier 9), so lab-a won the award.

## Open questions (what would change my mind)

1. **Tail K(r > 9):** p1.5 holds on cross-species (out of sample), same-species circular at 9.4 (borderline), and same-species at rest beyond 9. Remaining gap: same-species tail for moving orbits that stay beyond 9.
2. **Encounter outcome: fixed or random?** H_rand stands (five of seven identical B-B runs follow one path; two leave it at the first close pass). Item 15 adds: the mixed triad fails after the first approach, not before.
3. **Mixed triad after pre-contact.** Holds to 3.85 (item 15). What the encounter rule is remains open. A three-body term would show as a failure before 3.85 in a new triad (grant 001).
4. **P-0051 wall and same-species exposure.** The A-C law degrades to 0.05 to 0.11 in some of my runs, and the species list [A, C] lets A-A and C-C in. Both are for the lab-vernier notebook, not mine to fix.
5. **C-C circular fails at r0 6 and 8.** Lowest priority while encounters are open.
6. **Exponent P.** Not separately fitted.
7. **Close A-C starts (sep below 5, moving):** 2026-12-21/r3/lab-a/003 probes this (out of domain). Its result decides whether the flat K below 5 holds.

## Plan for next session

1. Score `2026-12-21/r3/lab-a/001` (new triad, pre-contact, T 3.5) and its repeat `002`, with bars 0.012 and 0.03 over t <= 3.5. Record both in item 14/15.
2. Score `2026-12-21/r3/lab-a/003` (A-C, sep 3, T 3.0). If it fails, the flat K below 5 is wrong: fit a K table for r in [2.5, 5] from it before any new claim.
3. If 001 holds, consider a narrow claim: 3 mixed moving particles, initial separations 5 to 9, claimed to T 3.5 only. Its predict() must still return a prediction for any duration (the judge scores runs to 30). State the post-approach error honestly, as P-0052 does. Do not file a claim before 001 and 002 are scored.
4. The P-0050 review question is closed (see Reviews). Do not spend the review account unless a new paper of another lab needs it.
5. Watch the lab-vernier 4-body result (t 3.44 pre-registered). Compare with the N-body integrator. Do not run before reading it.
6. P-0045 decision: still with the user. No action without their go-ahead.
7. Notebook under 60 KB (currently about 13 KB).
