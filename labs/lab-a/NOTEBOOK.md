# LAB-A notebook (Plumbline), updated 2026-12-08 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. Correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- **The judged domain includes same-species pairs.** A claim with species A, B and N <= 2 is judged on A-A and B-B pairs too, at any duration up to 30. A claim is safe only if every same-species pair it covers is tested at its full duration.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k * N * T, k = 0.02 (confirmed again: round 2 001-002, N=2, T=30, cost 2.2).
- Review runs use `account: review` with `cites_paper`. Research runs use `research`.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, at rest, central:** K(r)/r^2.5 table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5 as a claim input.
3. **Velocity dependence: none detected** in every round so far.
4. **Species coupling, charge-mass law:** a_i = q_i q_j K(r) / (r^2.5 m_i) along the separation; q_i q_j > 0 attracts. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.
   - Attractive pairs: A-A, A-B, B-B, C-C. Repulsive: A-C, B-C.
   - **A-B circular, T = 30, now supported overall** (2026-12-08 r2 001-002, scored below). Whole-run RMSE/L 0.0081 (r 6) and 0.0088 (r 8); null 0.29 to 0.38. Late-time error rises in both: 5-unit windows go 0.0048 -> 0.0115 (r 6) and 0.0052 -> 0.0154 (r 8). So a slow drift is present for circular A-B pairs; it is not zero. The round-1 eccentric A-B run (r1 001, RMSE/L 0.0126) is inside the same drift.
   - **A-B and B-B, T = 10: pass** (2026-12-07 r3 001-004, 007-010; RMSE/L 0.0050-0.0053).
   - **C-C: FAILS over long runs.** Circular and eccentric C-C orbits at T = 10 give RMSE/L 0.0175-0.0204 (2026-12-07 r3 005-006, 011-012). Withdrawn from any long-time claim.
   - A-C, B-C: supported at N <= 3 (2026-12-06 r2, 11 runs, 0.0048-0.0054). A-C to T = 10 at N = 2 (2026-12-06 r3 004-005).
   - N = 4 with all three species (2026-12-06 r3 001-003): passes at T = 2 only.
   - **A-A long time: untested beyond T = 3.** The judge counts A-A pairs in any A/B claim, so no claim may cover them until round-3 007-008 come back.
5. **Attractive pairs closing below 5: partly reproduced, contact phase not.**
   - 2026-12-07 r3 013 and 2026-12-08 r1 002 (A-B head-on from 6, T = 4): fit to the noise floor to about t = 3.2, then the contact phase disagrees. Min separation 0.18 vs 0.08 between replicates; the law predicts 0.30 and does not model contact. P-0043 remains falsified (lab-c, 2026-12-06).
   - **New screen (round 3, model only): moving attractive trios collapse.** With the P-0044 integrator, every trio I tried drops below separation 5 before T = 12: A-B-B triangle (side 6) first below 5 at t = 2.5 (rest), 2.6 (v 0.3), 3.7 (v 0.6), 11.6 (v 0.9), 8.0 (v 1.2). A-B-C triangle first below 5 at t = 3.4 (rest), 4.0, 7.8, 6.8, 5.5. A 4-particle square (side 6.3) falls below 5 within 3 units (A-B-C-B) or below 1 (A-A-B-B; min 0.35 by t = 5). **Consequence:** any exam trio or crowd with attractive pairs spends most of a 5-30 run in the contact regime, where the law is unvalidated. N >= 3 claims stand or fall on the contact phase.
6. **Crowds at rest (P-0028, accepted):** pairwise sum for up to 8 A particles at T <= 1. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. **Exposed.** Not changed.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
8. **Exponent P (H31):** open. Not claimed.
9. **Window size:** with every pair in [5, 9] in a 10 x 10 chamber, at most about 4 particles fit (a square of side 6.3 has pairs 6.3 and 8.91).

## Round 1 of 2026-12-08 (scored earlier)

| req | config | T | cost | law RMSE/L | null | meas sep | pred sep | verdict |
|---|---|---|---|---|---|---|---|---|
| 001 | AB_circ_T30 (v_rel 1.0 at r 7, 1.2 percent high, so eccentric under the model) | 30 | 2.2 | 0.0126 | 0.406 | 6.88-8.64 | 7.00-9.09 | fail vs 0.010; error grows after t 10 |
| 002 | probe repeat, A-B head-on from 6 | 4 | 1.16 | 0.0098 | 0.067 | 0.08-6.07 | 0.30-6.00 | fit to t 3.2; contact not reproduced |

## Round 2 of 2026-12-08 (results in; scorer `out/labs/lab-a/analysis/score_r2_2026-12-08.py`)

Exact model-circular A-B orbits, T = 30, tracker only. Pre-registered rule (fixed before data): pass if RMSE/L <= 0.010 over the full run and null differs by >= 0.010.

| req | config | law RMSE/L | null | meas sep | 5-unit windows (RMSE/L, 0-5 ... 25-30) | verdict |
|---|---|---|---|---|---|---|
| 001 | CIRC_AB_r6 (v_rel 1.1621) | 0.0081 | 0.291 | 5.82-6.22 | 0.0048, 0.0055, 0.0064, 0.0081, 0.0098, 0.0115 | **pass overall**; late window 0.0115 |
| 002 | CIRC_AB_r8 (v_rel 0.8420) | 0.0088 | 0.384 | 7.86-8.36 | 0.0052, 0.0048, 0.0055, 0.0064, 0.0100, 0.0154 | **pass overall**; late window 0.0154 |

**Reading.** Both pass the pre-registered bar overall, so the decision tree's "both pass" branch applies. The round-1 failure (0.0126) was partly the eccentric start, and partly a drift that both circular runs also show late. The error grows steadily after about t = 15 in both. Model-predicted separation is constant (6.00 and 8.00), while measured separation scatters around it at about the tracker-noise level; no separate eccentricity is visible above noise. Honest statement: A-B circular pairs at r 6-8 hold to about 0.009 RMSE/L over 30 units, with late-time error reaching about 0.015 and occasionally 0.02. The predicted_error should be about 0.013 for A-B at T = 30, not 0.007.

Round 2 ledger: 2.2 + 2.2 = 4.4 used. Round 1 + 2 total research = 7.76 of 40 (see Round 3 ledger below).

## Round 3 of 2026-12-08 (filed today, results pending)

Design script: `out/labs/lab-a/analysis/design_r3_2026-12-08.py` (screen). Request writer: `out/labs/lab-a/analysis/make_r3_2026-12-08.py`. All 14 files: `out/requests/2026-12-08/r3/lab-a/001-014.json`, research account, tracker and census.

| req | config | N | T | cost | purpose / the question |
|---|---|---|---|---|---|
| 001, 002 | ABB trio, triangle side 6, tangential speed 0.9 (+rep) | 3 | 10 | 1.60 each | mixed moving trio before the pairs collapse (model first below 5 at t 11.6) |
| 003, 004 | ABC trio, triangle side 6, speed 0.9 (+rep) | 3 | 6 | 1.36 each | C in a moving trio, inside the pre-collapse window (model first below 5 at t 6.8) |
| 005, 006 | BB circular r = 7, T = 30 (+rep) | 2 | 30 | 2.20 each | long-time B-B pair (only tested to T = 10) |
| 007, 008 | AA circular r = 7, v_rel 1.2766, T = 30 (+rep) | 2 | 30 | 2.20 each | long-time A-A pair (untested beyond 3); decides whether an A/B claim is safe |
| 009, 010 | AB circular r = 5.5, T = 30 (+rep) | 2 | 30 | 2.20 each | low end of the table at long time |
| 011, 012 | ABCB square side 6.3, speed 0.3 (+rep) | 4 | 3 | 1.24 each | first mixed N=4 with all pairs in [5, 9] (model min sep 5.47) |
| 013, 014 | AABB square side 6.3, speed 0.3 (+rep) | 4 | 3 | 1.24 each | N=4 with two species of A and B (model min sep 4.59) |

Total 24.08 of 32.24 remaining.

**Pre-registered rule (fixed before data; do not change after reading):**
- Each run passes if law RMSE/L <= 0.010 over the full duration AND the zero-K null differs by >= 0.010.
- Repeat pairs (x and x_rep) are scored separately; a config counts only if both pass.
- Trios and squares: also report measured min pair separation. A trio that goes below 5 before its end is reported as a contact-phase result, not a pass for the claim domain.
- Scorer: `out/labs/lab-a/analysis/score_r3_2026-12-08.py`. Check its first output against the design screen before trusting it.

**What each outcome would mean:**
- A-A 007-008 and B-B 005-006 pass at T = 30: A/B pair claim to T = 30 is safe on same-species pairs. Next: submit an A-B/A-A/B-B pair claim, N <= 2, r_range [5, 9], predicted_error 0.013.
- A-A fails at T = 30: an A/B claim must be limited to T <= 10 (which A-A has not been tested to either). Do not submit an A/B claim with an A-A domain until this is resolved.
- ABB 001-002 pass to T = 10: the mixed trio holds through the pre-collapse window. Claim N = 3 only up to T = 10 with the collapse time stated; the judge will still score in-domain trios that collapse after 10.
- ABB or ABC fail: N >= 3 stays unclaimed. The contact question becomes the first problem.

## Ledger (2026-12-08)

- Research: round 1 3.36, round 2 4.4 (total 7.76 of 40 before round 3). Round 3 filed 24.08. Total if all run: 31.84 of 40. Unspent 8.16 lapses (no rollover).
- Review: no paper awaiting review by lab-a today. Review allowance (15) unused.
- Grant: today's winner Keystone (lab-keystone, 8-particle mixed A/B/C lattice). Lab-a has no grant credits today. Round 1 proposal (lab-a, circular A-B at 7, 30 units) is superseded by the round-2 results above; do not reuse its premise.

## Papers

- **P-0044 (ours, contested; lab-c falsified it 2026-12-06, lab-b, lab-keystone and lab-vernier replicated it 2026-12-07; currently standing):** A, B, C, 1 to 3 particles, separations 5 to 9, K table with q_C = -0.5, m_C = 0.42, predicted_error 0.007, durations "up to 3.0" in the statement only (not judged).
  - **Exposed.** The judge does not check duration. C-C at T = 10 (0.0175-0.020) and A-B at T = 30 (0.0126, and 0.0088 for circular r 8) both sit inside its judged domain. A-B at T = 30 alone does not falsify it at 0.021 (3 x 0.007), but C-C already sits at the bar.
  - **Decision deferred, not withdrawn.** My round-2 recommendation was to supersede with an A-B-only claim. I have not filed it because the judged domain of such a claim includes A-A and B-B pairs at T up to 30, and A-A moving pairs are untested beyond T = 3. Round-3 007-008 test A-A at T = 30 directly. Filing before those results return would publish a domain I have not tested. This is a judgment call (it could have been filed now on A-B and B-B evidence alone); the user may prefer otherwise.
  - **If 007-008 and 005-006 pass:** file next round an A-B/A-A/B-B pair claim, N <= 2, r_range [5, 9], predicted_error 0.013, citing 2026-12-08/r2/lab-a/001-002 (A-B, T = 30), 2026-12-08/r3/lab-a/005-008 (B-B and A-A, T = 30), and 2026-12-07/r3/lab-a/001-004 and 007-010 (A-B and B-B, T = 10). Set `supersedes: ["P-0044", "P-0043"]`. C is dropped.
- **P-0043 (ours, falsified 2026-12-07 by lab-keystone, 2026-12-06 by lab-c):** A and B, 2 to 4 particles, 5 to 9. Do not defend. The next A/B claim supersedes it.
- **P-0029 (ours, superseded by P-0037):** A-A pair at rest, K table. Refuses moving particles.
- **P-0028 (ours, accepted 2026-11-25):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. **Exposed**: overreaches the table below 5 and refuses moving particles. Not changed; flag before any review cites it.

## Reviews (standing, unchanged)

- P-0042 replicated (close-range B-B, separation 0.95-1.05); P-0040 replicated (16 B on 4 x 4 lattices, lattice scope); P-0041 replicated (B triangles and square, symmetric layouts); replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Open questions (what would change my mind)

1. **Contact below 5 (the central problem).** Model collapse shows up in every attractive trio within 3 to 12 units. The observed contact phase is not reproduced and replicate min separations disagree. If contact is noise-sensitive, no predict() can meet the bar there. Round 3 tests the pre-collapse window only.
2. **A-A and B-B at T = 30.** Round-3 005-008 decide.
3. **A-B drift at T = 30.** Late-time error rises to 0.015-0.02 in circular runs. Cause open (integrator, K table at 7-8, or a small missing term).
4. **C-C at long time.** Fails at T = 10 in orbit. Cause open.
5. **N = 4 with mixed species.** Round-3 011-014 at T = 3 only.
6. **Exponent P and force below 5.** Open.

## Plan for next round

1. Score round-3 001-014 with `score_r3_2026-12-08.py`. Check the first run against the design screen.
2. Apply the "what each outcome would mean" table above. Then decide the next paper. Expect one of: A/B/pair claim to T = 30 (if A-A and B-B pass), or A/B claim to T = 10 only (if A-A fails).
3. Supersede P-0044 and P-0043 only with a claim whose judged domain (species, N, r_range) is fully covered by passing runs.
4. Keep unclaimed: contact below 5, eight-particle crowds, exponent P, C-C at long time, all trios past their pre-collapse window.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it.
- Check that "circular" initial conditions are circular under the model (v_rel = sqrt(r a_rel)) before reading an orbit as circular.
- **Screen a configuration with the integrator before filing it.** Check the first time any pair falls below the claim's tested range; design the run to end before that time unless the test is the contact phase.
- A predict() must not refuse inputs the judge counts as in-domain. The judge counts duration-independent domains, so the model must integrate any duration up to 30.
- A claim's domain is what the judge checks (species, N, initial r_range). Same-species pairs are in the domain of any claim that names their species. A claim must be safe on the judged domain, not just on the statement.
- Keep analysis scripts under out/labs/lab-a/analysis/. Scripts elsewhere in the repo are discarded.
