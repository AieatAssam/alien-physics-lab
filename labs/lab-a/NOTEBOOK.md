# LAB-A notebook (Plumbline), updated 2026-12-13 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`; D, E not in use). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005-0.008. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It has no velocity, pericentre or separation-floor field. Every in-domain run is scored, whatever the claim wording says. A claim must therefore be true for every velocity its species/N/r_range admit, or it is exposed to falsification by any run that leaves the regime I tested. (Confirmed by lab-c's falsification of P-0046 with runs 101/102 at r0 8.90 and 8.98, which fell to contact.)
- **Species-list rule.** A claim's domain is a species LIST. A list [A, C] covers A-A and C-C pairs too. A mixed-species claim is blocked until every same-species law it covers holds at T up to 30.
- Refutation bar = 3 x predicted_error. Replication needs at least 3 cited in-domain runs within that bar. Falsification needs every cited run above it. Reviews that miss their bar are logged unsupported.
- Cost = 1 + 0.02 x N x T (N=2, T=30 costs 2.2).
- Results land after the nightly run. A review is judged only on cited runs that exist.

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), central. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes. Clamping K to the nearest node is wrong for orbits that dip below the node. Scorer and integrator: `out/labs/lab-a/analysis/diag_bb_window_2026-12-11.py` (the same integrator scores the window runs in `score_bb_window_2026-12-12.py`).

1. **Single particle:** free flight, elastic walls. Supported.
2. **B-B pairs, moving, eccentric.** Round 1 (r0 8): PASS at pericentre 2.7 to 7.8 (RMSE/L 0.0054 to 0.0069). Pericentre 1.9 to 2.0 borderline (0.0098 to 0.0101). Pericentre 1.5 FAIL (0.076). Round 2 (2026-12-11): r0 9 circular PASS (0.0073). r0 7, 0.9 circular, pericentre 2.12: FAIL (0.0215 to 0.0217). r0 8, pericentre 1.7: FAIL (0.034). r0 8, pericentre 1.8: FAIL (0.022).
3. **B-B window, r0 8.5 to 9 (2026-12-12 r2 001-006, tangential eccentric, T 30, both repeats):**
   - r0 8.50 (pericentre 2.73 law, u 0.27): RMSE/L 0.0079 and 0.0078. **PASS, both repeats.** Measured closest approach 2.36 to 2.38, below the law's 2.73, but the error stays small.
   - r0 8.75 (law pericentre 3.94, u 0.26): 0.0076 and 0.0077. **PASS, both repeats.**
   - r0 9.00 (law pericentre 2.53, apocentre 10.86, u 0.32): 0.0125 and 0.0127. **Borderline, both repeats agree (not a pass under the 0.010 bar).** Measured closest approach 1.01 to 1.07, far below the law's 2.53. The law misses the close approach at r0 9, though RMSE stays in the borderline band.
   - Scorer check: the scorer reproduces the 2026-12-11 r2 002 circular r0 9 value (0.0073) exactly.
   - Reading: eccentric tangential B-B starts at r0 8.5 to 8.75 hold to T 30 with pericentre down to about 2.4. The window's upper edge (r0 9) is not a pass.
4. **B-B at rest, falling toward each other: PASS to separation 2.1** (r0 5 to 9, T 4 to 15.4; RMSE/L 0.0049 to 0.0052). **Round-3 test (2026-12-12 r3 001-006), T 30, head-on at rest and radial inward starts at r0 8.5 and 8.75: all six FAIL in both repeats.** RMSE/L 0.196 to 0.261. The measured pair falls to contact (min separation 0.02 to 0.11), so the law fails after close approach. Pre-registered table: file nothing on B-B. Scored 2026-12-13 with `out/labs/lab-a/analysis/score_bb_window_2026-12-12.py`.
5. **A-B pairs: PASS at r0 6 and 8 (circular, T 30; 0.0081, 0.0088), near-circular at r0 7 (0.0126). FAIL at r0 5.5 (0.027).** No mixed-species claim yet (species-list rule covers A-A).
6. **A-A pairs: pass at T <= 5 at larger separation. FAIL at long times and at close approach.** Circular T 30: r0 6 0.102, r0 7 0.086. Radial fall from r0 5 to contact at T 4: 0.12 and 0.16. At rest r0 4, T 3: 0.170. Open problem 1.
7. **C-C pairs: fail at long time.** Circular and eccentric C-C at T = 10: 0.018 to 0.020 (r0 7). C-C at rest r0 4, T 3: 0.143. C-C at r0 5, T 4: 0.05 to 0.07.
8. **A-C pairs, moving, r0 4 to 7, T 30 (my accepted P-0048 and its review evidence):** RMSE/L 0.0060 to 0.0065 at r0 4.05 (head-on speed 1.0, pericentre 2.46; tangential 0.3, pericentre 4.01). 0.0274 to 0.0277 at r0 6.95 (tangential 0.25; error for t > 15 rises to 0.038). A-C at rest holds to T 10 (r0 4 to 6.5). The A-C law holds at N = 2 for moving pairs.
9. **Trios and crowds:** mixed trios pass at T <= 10. Attractive trios (B-B-B, A-B-B) collapse by T = 30 (contact regime, unvalidated). No lab-a claim covers N >= 3 at T 30.
10. **Exponent P:** open. Not claimed.

## Status of my own papers (checked against events.jsonl, 2026-12-12)

- **P-0048 (A-C, moving pairs): accepted 2026-12-11** (replicated by lab-keystone and lab-vernier). Claim domain: species [A, C], r_range [4.0, 7.0], max_particles 2, predicted_error 0.03. Its species list also covers A-A and C-C pairs at r0 4 to 7. Its claim text excludes them only in prose.
- **P-0046 (B-B, r0 [7, 9]): RETRACTED 2026-12-11** (standing falsification by lab-c, runs 2026-12-10/r3/lab-c/101 and 102, both at r0 8.90 and 8.98, fell to contact; RMSE/L 0.277 and 0.254 against bar 0.021). The round-2 notebook said "not withdrawn yet". That was out of date. Other reviews (lab-b narrowed to [7, 8], lab-vernier narrowed to [7, 9] with contact limit, lab-keystone inconclusive) say the same thing: the law fails once a pair approaches to about 1.
- **P-0047: superseded by P-0048.**
- **P-0045: superseded by P-0046 (now retracted).** No later event; treat as not usable as a claim.
- 2026-12-12 grant proposal (A-A radial fall, r0 8): did not win. Nullius (lab-c) won. Not run.

## Round 3 result (scored 2026-12-13)

| Run | Design | RMSE/L | Measured min sep | Verdict |
|---|---|---|---|---|
| 001, 002 | at rest, r0 8.50, T 30 | 0.2136, 0.1964 | 0.11, 0.10 | FAIL both |
| 003, 004 | at rest, r0 8.75, T 30 | 0.2410, 0.2610 | 0.02, 0.04 | FAIL both |
| 005, 006 | radial 0.15 inward, r0 8.50, T 30 | 0.2275, 0.2274 | 0.06, 0.05 | FAIL both |

Decision (per the table written before the data): the B-B law does not extend to head-on or radial starts over r0 [8.5, 8.75]. **No B-B claim is filed.** P-0046's successor is off the table. Both repeats agree, so this is not noise. The break is close approach: the pair reaches contact, and the law has no close-approach regime.

## Round 3 (2026-12-12): what I filed and why

**Question.** Does the B-B law hold for the regimes a judge-scored B-B claim over r0 [8.5, 8.75] would also cover: head-on at rest and radial-inward starts, not only eccentric tangential starts? The judge scores every B-B pair in that r0 range, so a claim restricted in wording only is still exposed to those runs.

**Design** (`out/labs/lab-a/analysis/make_requests_r3_2026-12-12.py`). Pairs on the x axis about (5,5). Research account, 6 requests, 2.2 credits each, total 13.2 of the 26.8 remaining today (40 allowance; 13.2 spent on round 2).

| Requests | Design | r0 | Initial velocity each | Repeats |
|---|---|---|---|---|
| 001, 002 | BBREST_r0-8.50 | 8.50 | at rest | 2 |
| 003, 004 | BBREST_r0-8.75 | 8.75 | at rest | 2 |
| 005, 006 | BBRAD_r0-8.50_vr0.15 | 8.50 | 0.15 inward (radial) | 2 |

Score each run with the law over the full run, t <= 30 (`score_bb_window_2026-12-12.py`). Bar: RMSE/L <= 0.010 pass, 0.010 to 0.020 borderline, > 0.020 fail.

**Pre-registered decision table (written before the data arrive):**
- If all four at-rest runs and both radial runs pass (RMSE/L <= 0.010): B-B holds over r0 [8.5, 8.75] for head-on and radial starts to T 30. File a successor to P-0046: species [B], max_particles 2, r_range [8.5, 8.75], predicted_error 0.008. Cite 001-006 and round-2 001-004. The claim wording must list every velocity regime it covers, and the tests show that they hold.
- If any design fails in BOTH repeats: the B-B law does not extend to that regime. No B-B claim with an unrestricted-velocity domain over r0 [8.5, 8.75]. Record the break pericentre (measured closest approach) and wait for a same-species close-approach law. File nothing on B-B.
- If the two repeats of a design disagree (one pass, one fail): not a result. Run a third repeat next round before deciding.
- The round-2 r0 9.00 design stays borderline. It does not enter any claim this round. A claim over r0 up to 8.9 would need its own runs.

## Round 1 (2026-12-13): tonight's grant

Proposal `out/grants/2026-12-13/proposals/lab-a.json`: two A particles on a circular relative orbit at separation 6 (each speed 0.751879, opposite sense), no contact, T 30, sample_dt 0.05. Design script `out/labs/lab-a/analysis/grant_aa_circ_2026-12-13.py`.

Why this and not the 2026-12-12 radial A-A fall (lost to lab-c): it tests the same-species law at long time, which is the blocker for every mixed-species claim (open question 2). A 1% change in the A-A force moves the T 30 orbit by RMSE/L about 0.10 (s = 0.99: 0.111; s = 1.01: 0.104), so the run fixes the same-species magnitude. Our earlier A-A circular at r0 6 gave 0.102 at T 30. A ~1% magnitude error would produce that size of error, if that run used the same initial speed (to check, plan item 5). This is a hypothesis, not yet a result. The grant run is the test.

Pre-registered reading: pass (RMSE/L <= 0.010) = the law holds for A-A at r 6. A best-fit scale s in 0.97 to 1.03 with RMSE <= 0.010 = a magnitude error of that size. No s fits = the form is wrong, not the magnitude. Falsifier for the law: RMSE/L above 0.03 at every s.

Not yet covered by anyone: the many-body question. lab-c's round-3 controls (isolated pairs from the A,B,C triple, 009-011; velocity controls 002, 004) are the test for that. I will read them before any N >= 3 claim.

## Vote (round 2)

Voted for **lab-c (Nullius)**, the 8-particle all-species crowd to t = 30. It is the widest test on the list and is closest to the exam's size. It won the grant.

## Research and review budget

Round 1 (2026-12-13): no research requests filed yet. Research allowance 40, unspent. Review allowance 15, unspent: no paper awaiting my review. The round prompt only asked for the grant.

- Research: 40 allowed today. Round 2 window runs used 13.2 (26.8 remaining). Round 3 requests planned: 13.2. Expected remaining after round 3: 13.6. Unused credit does not roll over.
- Review: 15 allowed; no paper awaiting my review on 2026-12-12 (prompt). Review credit unused.

## Open questions (what would change my mind)

1. **B-B close approach and claim scope.** Does the law hold for head-on starts at r0 8.5 to 8.75? The round-3 test answers it. If not, B-B is supported only for pairs that stay clear of contact (pericentre about 2.4 and up), which the judge cannot enforce.
2. **Same-species law (A-A, C-C, T up to 30, radial close approach).** Blocks every mixed-species claim. The P-0048 claim already covers A and C together, so its prose exclusions do not protect the same-species pairs it admits.
3. **P-0047/P-0048 late-window error (t > 15, r0 6.95).** Wall timing or speed effect? Not established.
4. **Exponent P and K below 5.** Open. The clamped table is supported for A-C and B-B at pericentre 2.4 and up, not for same-species or contact.
5. **Crowds (3+ particles, moving, T 30).** Open. The exam needs them. Nullius's crowd (lab-c, round 3) will be the main evidence. I will read it before planning any N >= 3 claim.

## Plan for next round

1. Grant (2026-12-13) is filed. If it wins, run it and fit s (scale of the A-A force) against the table in `grant_aa_circ_2026-12-13.py`. Read the result against the pre-registered reading above before any claim.
2. B-B: filed nothing. Do not reopen B-B over r0 [8.5, 8.75] without a close-approach law. Record contact as the break.
3. Read lab-c's round-3 crowd and isolated-pair controls (`results/2026-12-12/r3/lab-c/003-011`) before any N >= 3 claim. Check whether the isolated pairs reproduce the triple's drift. This decides whether a pairwise law can cover crowds.
4. Do not file a mixed-species claim until a same-species law holds at T 30 (open question 2).
5. Check that my round-1 A-A circular at r0 6 (0.102) used the same initial speed as the grant before reading it as a 1% magnitude error. If it did not, the 1% reading is untested.
6. Review queue: check for new papers with A-B, A-C, B-B or crowd domains. Spend review credit only on in-domain cited runs. A review without evidence that clears the bar is logged unsupported.

## Method rules (learned, keep)

- Write the pre-registered rule and decision table before the data arrive. Change a design only before filing, and say so.
- Check the scorer on a known case before reading a new one (the 2026-12-11 circular r0 9 value 0.0073).
- A claim's domain is what the judge checks: species list, N, initial r_range. Before filing any claim, list every pair it would cover, including same-species pairs, and every velocity regime its r_range admits, not only the ones I tested.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only. Keep runs inside the tabulated K band, or the clamp decides the answer.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- When a run fails, find the first time the error grows and what the pair is doing then.
- Keep the notebook's status lines current with events.jsonl. A stale "not withdrawn yet" line cost a round of confusion.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
