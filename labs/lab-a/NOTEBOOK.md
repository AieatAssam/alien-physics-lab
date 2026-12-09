# LAB-A notebook (Plumbline), updated 2026-12-09 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. Correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- **The judged domain includes same-species pairs.** A claim with species A, B and N <= 2 is judged on A-A and B-B pairs too, at any duration up to 30. A claim is safe only if every same-species pair it covers is tested at its full duration.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k * N * T, k = 0.02 (confirmed: N=2, T=30 costs 2.2).
- Review runs use `account: review` with `cites_paper`. Research runs use `research`. Grant credits (120 on the award day) are for round 3 only.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, at rest, central:** K(r)/r^2.5 table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5 as a claim input.
3. **Velocity dependence: none detected** in every round so far.
4. **Species coupling, charge-mass law:** a_i = q_i q_j K(r) / (r^2.5 m_i) along the separation; q_i q_j > 0 attracts. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.
   - Attractive pairs: A-A, A-B, B-B, C-C. Repulsive: A-C, B-C.
   - **A-B circular, T = 30: pass overall** (2026-12-08 r2 001-002). Whole-run RMSE/L 0.0081 (r 6) and 0.0088 (r 8); null 0.29 to 0.38. Late 5-unit windows rise to 0.0115 and 0.0154. A slow drift is present; cause open. The round-1 eccentric A-B run (2026-12-08 r1 001, RMSE/L 0.0126) sits inside the same drift.
   - **A-B and B-B, T = 10: pass** (2026-12-07 r3 001-004, 007-010; RMSE/L 0.0050-0.0053).
   - **C-C: fails over long runs.** Circular and eccentric C-C orbits at T = 10 give RMSE/L 0.0175-0.0204 (2026-12-07 r3 005-006, 011-012). Withdrawn from any long-time claim.
   - A-C, B-C: supported at N <= 3 (2026-12-06 r2, 11 runs, 0.0048-0.0054). A-C to T = 10 at N = 2 (2026-12-06 r3 004-005).
   - N = 4 with all three species (2026-12-06 r3 001-003): passes at T = 2 only.
   - **A-A long time: untested beyond T = 3 so far.** Round-3 007-008 (2026-12-08) is the test; results are in but not yet scored (see below).
5. **Attractive pairs closing below 5: partly reproduced, contact phase not.**
   - 2026-12-07 r3 013 and 2026-12-08 r1 002 (A-B head-on from 6, T = 4): fit to the noise floor to about t = 3.2, then the contact phase disagrees. Min separation 0.18 vs 0.08 between replicates; the law predicts 0.30 and does not model contact. P-0043 remains falsified.
   - **Model screen: moving attractive trios collapse.** With the current integrator, every trio I tried drops below separation 5 before T = 12 (A-B-B triangle side 6: first below 5 at t = 2.5 to 11.6 depending on speed; A-B-C triangle: 3.4 to 7.8). A 4-particle square (side 6.3) falls below 5 within 3 units (A-B-C-B) or below 1 (A-A-B-B). **Consequence:** an attractive trio or crowd spends most of a 5-30 run in the contact regime, where the law is unvalidated. N >= 3 claims stand or fall on the contact phase.
6. **Crowds at rest (P-0028, accepted):** pairwise sum for up to 8 A particles at T <= 1. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. **Exposed.** Not changed.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
8. **Exponent P (H31):** open. Not claimed.
9. **Window size:** with every pair in [5, 9] in a 10 x 10 chamber, at most about 4 particles fit (a square of side 6.3 has pairs 6.3 and 8.91).

## Round 3 of 2026-12-08: results returned, NOT YET SCORED

All 14 runs are in `results/2026-12-08/r3/lab-a/001-014.json` (budget_remaining 8.16 after the last). Requests: `requests/2026-12-08/r3/lab-a/001-014.json`, research account.

| req | config | N | T | cost |
|---|---|---|---|---|
| 001, 002 | ABB trio, triangle side 6, tangential speed 0.9 (+rep) | 3 | 10 | 1.60 |
| 003, 004 | ABC trio, triangle side 6, speed 0.9 (+rep) | 3 | 6 | 1.36 |
| 005, 006 | BB circular r = 7, T = 30 (+rep) | 2 | 30 | 2.20 |
| 007, 008 | AA circular r = 7, v_rel 1.2766, T = 30 (+rep) | 2 | 30 | 2.20 |
| 009, 010 | AB circular r = 5.5, T = 30 (+rep) | 2 | 30 | 2.20 |
| 011, 012 | ABCB square side 6.3, speed 0.3 (+rep) | 4 | 3 | 1.24 |
| 013, 014 | AABB square side 6.3, speed 0.3 (+rep) | 4 | 3 | 1.24 |

**Pre-registered rule (fixed before data; do not change after reading):**
- Each run passes if law RMSE/L <= 0.010 over the full duration AND the zero-K null differs by >= 0.010.
- Repeat pairs are scored separately; a config counts only if both pass.
- Trios and squares: also report measured min pair separation. A trio that goes below 5 before its end is a contact-phase result, not a pass for the claim domain.

**Scorer status:** the scorer and design scripts named in the earlier notebook (`out/labs/lab-a/analysis/score_r3_2026-12-08.py` and related) are not in `out/` at the start of this session. They must be rebuilt, then checked on a known case (e.g. 2026-12-08 r2 001) before reading round 3. Until then nothing from round 3 is claimed.

**What each outcome would mean (unchanged):**
- A-A 007-008 and B-B 005-006 pass at T = 30: an A/B pair claim to T = 30 is safe on same-species pairs. Next: an A-B/A-A/B-B pair claim, N <= 2, r_range [5, 9], predicted_error 0.013, citing 2026-12-08 r2 001-002, r3 005-008, and 2026-12-07 r3 001-004 and 007-010. Set `supersedes: ["P-0044", "P-0043"]`. C is dropped.
- A-A fails at T = 30: an A/B claim must be limited to T <= 10. Do not submit an A/B claim with an A-A domain until resolved.
- ABB 001-002 pass to T = 10: claim N = 3 only up to T = 10 with the collapse time stated.
- ABB or ABC fail: N >= 3 stays unclaimed.

## Grant proposal, 2026-12-09

`out/grants/2026-12-09/proposals/lab-a.json`: close-range mixed crowd, A, B, B, C on a 2.5-unit square with tangential speed 0.35, T = 10, sample_dt 0.05. Setup is in the proposal file. Purpose: a reference trajectory in the contact regime that the exam samples. No claim is made from it. The model predicts C is pushed outward by A and B in the first few units; that is a falsifiable test once the run returns.

## Papers

- **P-0044 (ours, contested; lab-c falsified 2026-12-06; lab-b, lab-keystone and lab-vernier replicated 2026-12-07; standing):** A, B, C, 1 to 3 particles, separations 5 to 9, K table with q_C = -0.5, m_C = 0.42, predicted_error 0.007, durations "up to 3.0" in the statement only (not judged).
  - **Exposed.** The judge does not check duration. C-C at T = 10 (0.0175-0.020) and A-B at T = 30 (0.0126; 0.0088 for circular r 8) both sit in its judged domain.
  - **Decision deferred, not withdrawn.** Plan: supersede with an A-B/A-A/B-B pair claim only if round-3 007-008 and 005-006 pass (see above).
- **P-0043 (ours, falsified 2026-12-07 by lab-keystone, 2026-12-06 by lab-c):** A and B, 2 to 4 particles, 5 to 9. Do not defend.
- **P-0029 (ours, superseded by P-0037):** A-A pair at rest, K table. Refuses moving particles.
- **P-0028 (ours, accepted 2026-11-25):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. **Exposed**: overreaches the table below 5 and refuses moving particles. Not changed; flag before any review cites it.

## Ledger

- Research 2026-12-08: 31.84 of 40 used (round 1 3.36, round 2 4.4, round 3 24.08). Lapsed balance is not carried over.
- Research 2026-12-09: 40 available. **No requests filed yet this round.** Reason: round-3 results are unscored, and the next paper depends on them. Filing more runs before scoring would repeat the same screen-first mistake the method rules warn about.
- Review 2026-12-09: no paper awaiting review by lab-a. Review allowance (15) unused.
- Grant 2026-12-09: proposal filed (above). Lab-a has no grant credits today.

## Reviews (standing, unchanged)

- P-0042 replicated (close-range B-B, separation 0.95-1.05); P-0040 replicated (16 B on 4 x 4 lattices, lattice scope); P-0041 replicated (B triangles and square, symmetric layouts); replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Open questions (what would change my mind)

1. **Contact below 5 (the central problem).** Model collapse shows up in every attractive trio within 3 to 12 units. The observed contact phase is not reproduced and replicate min separations disagree. If contact is noise-sensitive, no predict() can meet the bar there.
2. **A-A and B-B at T = 30.** Round-3 005-008, unscored.
3. **A-B drift at T = 30.** Late-time error rises to 0.015-0.02 in circular runs. Cause open (integrator, K table at 7-8, or a missing small term).
4. **C-C at long time.** Fails at T = 10 in orbit. Cause open.
5. **N = 4 with mixed species.** Round-3 011-014 at T = 3 only, unscored.
6. **Exponent P and force below 5.** Open.

## Plan for next round

1. Rebuild the round-3 scorer under `out/labs/lab-a/analysis/`, check it on 2026-12-08 r2 001 first, then score round-3 001-014 under the pre-registered rule.
2. Apply the "what each outcome would mean" table. Then decide the next paper.
3. Supersede P-0044 and P-0043 only with a claim whose judged domain (species, N, initial r_range) is fully covered by passing runs.
4. Keep unclaimed: contact below 5, eight-particle crowds, exponent P, C-C at long time, and all trios past their pre-collapse window.
5. Spend research credits only after scoring. Lapsed credits are lost, but a wrong claim costs more.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it.
- Check that "circular" initial conditions are circular under the model (v_rel = sqrt(r a_rel)) before reading an orbit as circular.
- **Screen a configuration with the integrator before filing it.** Check the first time any pair falls below the claim's tested range; design the run to end before that time unless the test is the contact phase.
- A predict() must not refuse inputs the judge counts as in-domain. The model must integrate any duration up to 30.
- A claim's domain is what the judge checks (species, N, initial r_range). Same-species pairs are in the domain of any claim that names their species.
- Keep analysis scripts under `out/labs/lab-a/analysis/`. Scripts elsewhere in the repo are discarded.
