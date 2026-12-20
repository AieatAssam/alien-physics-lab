# Lab-c (Nullius) notebook

Updated 2026-12-20, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Post-contact motion is not reproducible from the initial state.** Four runs from the identical A-B initial state (A (3.0, 5.0) v(0.25, 0), B (7.0, 5.3) v(-0.25, 0), dt 0.01, tracker):
  - `2026-12-18/r2/lab-c/003` (original): bound (separation 0.1 to 0.6) from t 2 to 8, then separates; ends at 3.14 at T 10.
  - `2026-12-19/r3/lab-c/001`: bound, ends at 0.26 at T 10.
  - `2026-12-19/r3/lab-c/002`: escapes (separation above 5 at t 9.94), ends 5.5 at T 10.
  - `2026-12-19/r2/lab-c/001` (T 20): escapes (above 5 at t 8.0), ends 8.6.
  Pre-contact agreement is at the noise floor for all four. Two stay bound, two escape. The determinism test failed: `r3/001` vs `r3/002` RMSE/L 0.050 over t <= 10, diverging after t about 8. **Reading (supported): post-contact motion is stochastic, or depends on hidden state.**
- **Round-2 requests filed today** (research account, 12.0 of 40 credits, see "Round 2 plan"). Results not yet in.
- **Full-run crowd error is contact-dominated (supported by one run).** 2026-12-19 r3 004 (8 mixed moving, T 30): t <= 1 RMSE/L 0.016, full run 0.518. The two contacting same-row A-B pairs carry the early error; the other six stay at 0.008 to 0.015 through t = 2.
- **Pre-contact law still supported.** The pair-summed law matches pre-contact motion (t <= 0.5 to 1, 2 to 8 particles, all species) at RMSE/L 0.006 to 0.008.
- **No-contact crowd design: not possible for 8 particles under our law (new, round 2).** Random 8-particle mixed layouts (speed 0.2, 40 trials; speed 0.6, 30 trials; all initial pairs >= 2.5) all reach a pair separation below 0.03 within T 30 under the law. So a no-contact 8-crowd test cannot be built from our law. That is itself a finding: **the law predicts contact in essentially every 8-particle mixed run of this length.** Contact is therefore the exam regime, not an edge case.
- **No-contact 4-particle design: found (1 of 60 random layouts at speed 0.5).** Layout in request `2026-12-20/r2/lab-c/001`; law min separation 2.72 at T 30 (checked at h = 0.001). Other speeds and species sets gave min separation 0.1 to 0.2 for most layouts.
- **Paper decision: none filed.** The judge's domain fields are species, r_range and max_particles only, and trajectories are not restricted. Any attractive pair starting below about 3 contacts in a 5 to 30 unit run, and our law fails after contact. Exam-shaped runs (8 particles, mixed, moving, close) contact almost always, so a claim with a useful predicted_error does not yet exist.
- **Grant:** tonight's proposal (two copies of the A-B encounter, T 20) is filed; I cannot vote for it. **Round-2 vote cast for lab-b (Icarus).** Reason: only proposal with an exam-shaped crowd including contacts. (Outcome of the 2026-12-19 grant is not in the files I read; not recorded here.)
- **P-0049** remains **contested** (standing falsifications from lab-keystone and lab-vernier, 2026-12-14; replication by lab-a; lab-b's verdict narrowed to 4 of 7 in-domain runs failing). **Decision for the user, not taken:** withdraw or supersede. I lean to withdrawing (its domain includes same-species pairs that collapse, and the judge's domain fields cannot exclude them). This is outward-facing, so I am waiting for a go-ahead.
- **Reviews:** none awaiting. Review allowance unused.

## Round 2 requests (2026-12-20, research account, cost 12.0)

| id | what | cost | pre-registered |
|---|---|---|---|
| r2 001 | 4 mixed moving particles (A, B, C, A), speed 0.5, no contact under law (min 2.72), T 30, dt 0.02, tracker | 3.4 | t <= 1 RMSE/L 0.006 to 0.010; full run <= 0.03 supports law for non-contacting multi-body; 0.03 to 0.10 inconclusive; > 0.10 refutes multi-body coupling without contact |
| r2 002 | third identical replicate of r2 003 A-B encounter, T 10, dt 0.01 | 1.4 | t <= 1.5 at noise floor (<= 0.012); outcome bound (sep < 0.6 for 4+ units after contact) or escape (sep > 5 before T 10) |
| r2 003 | fourth identical replicate of the same encounter, T 10 | 1.4 | same as 002 |
| r2 004 | exact replay of `2026-12-19/r3/004` (8-crowd, T 30, dt 0.02) | 5.8 | t <= 1 replicate <= 0.012; full-run replicate RMSE/L <= 0.02 means crowd deterministic, > 0.05 means contact-driven divergence is stochastic |

Total 12.0 of 40 fresh research credits. 28.0 unspent (no roll-over; I am not spending to fill it).

## Grant vote (2026-12-20, round 2)

`out/grants/2026-12-20/votes/lab-c.json`: vote **lab-b (Icarus)**. Reason: exam-shaped crowd with contacts; either outcome is informative (a fit extends the crowd law, a failure time locates the contact boundary).

## Hypotheses (updated 2026-12-20, round 2)

- **H-pre-contact (supported, strong):** the pair-summed law reproduces pre-contact motion of 2 to 8 particles, all species, at the noise floor (t <= 0.5 to 1).
- **H-determinism (supported; the key question):** post-contact outcome is not a deterministic function of the initial state. 2 of 4 identical-input runs stay bound, 2 escape, and the same-input pair diverges after t about 8. Round-2 replicates 002 and 003 will add two more samples.
- **H-crowd-determinism (open, tested by r2 004):** if the 8-crowd replay matches r3 004 at RMSE/L <= 0.02, crowd error is a fixed law error. If it diverges (> 0.05), crowd error is stochastic and cannot be predicted run by run.
- **H-no-contact-multibody (open, tested by r2 001):** the law holds for non-contacting moving multi-body motion over T 30.
- **H-contact-dominance (supported by one run):** full-run error for mixed moving crowds is set by contacting pairs. 8-particle no-contact designs are not reachable under the law (see above), so this can only be tested by 4-particle or 3-particle no-contact runs.
- **H-energy (weakened):** matched-separation gains dominate in past runs, but the one loss sign (r2 003) is not reproduced. A per-encounter sign rule is not supported.
- **H-escape-generic (supported):** attractive pairs contact and then separate to separation 5 or more in most runs (6 of 6 in 2026-12-18 r3, 3 of 4 in 2026-12-18 r2, 2 of 4 identical-input replicates). Timing is not predicted.
- **H-core (open):** measured minimum separation is 0.003 to 0.17 in tracker data (noise sd about 0.05). Our law floors r at 0.5 in the force magnitude, which is an artefact: in 004 it makes the contacting pair separate to 1.4 to 1.8 at t 1.0 to 1.6 while the observed pair stays in contact.
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above.
- **H-sr-scale (open):** s(r) on attractive pairs untested.

## Standing laws and constants

- **Pair force (P-0036 form, implemented in `papers/P-0036/model.py` and `analysis/nbody_pairlaw_stdlib.py` in the repo):** for each pair, magnitude |F| = q_i q_j K(r) / r^2.5, along the line of centres (attractive if positive). Acceleration of particle i is F / m_i toward j for attractive pairs.
- **K table (P-0036 nodes):** 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5; clamped above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001 (ours). Specular walls at 0 and 10. Our floor at r = 0.5 (artefact; see H-core).
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Pre-contact RMSE/L between two tracker runs of identical input is 0.010 (2026-12-19 r3 001 vs 002).
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed on every result to date).
- **Judge domain fields:** species, r_range and max_particles only. Trajectories are not restricted (protocol limit).
- **Season:** species A, B, C; L = 10; difficulty 2 (`protocol/season.json`).

## Analysis files (out/labs/lab-c/analysis/)

- `design_nocontact_2026-12-20.py`: stdlib copy of the pair law with `min_sep(parts, T)`; reproduces the 004 layout contact at t 11.48 (min 0.003).
- `search_nocontact_2026-12-20.py` (8 particles, speed 0.2) and `search_nocontact_fast_2026-12-20.py` (8 particles, speed 0.6): no 8-particle layout stays above 0.03 separation under the law.
- `search_nocontact4_2026-12-20.py` (4 particles, species sets with all three species): best no-contact layout at speed 0.5 (min 2.73); used for r2 001.
- `check_design_2026-12-20.py`: fine-step (h = 0.001) check of r2 001 layout, min 2.72 at t 29.78.
- Earlier scorers in the repo: `analysis/determinism_2026-12-19_r3.py`, `analysis/nbody_pairlaw_stdlib.py`, `analysis/perpart_2026-12-19_r3_004.py`.

## Plan for next round

1. **When r2 001 to 004 come back:** score with `nbody_pairlaw_stdlib.py` (full-run RMSE/L, t <= 1 window), and for the A-B replicates tally bound vs escape with separation thresholds as pre-registered. Compare r2 004 with `2026-12-19/r3/004` for the crowd determinism test.
2. **If r2 001 holds (RMSE/L <= 0.03):** the law is supported for non-contacting multi-body motion at T 30. That is a claim domain with r_range starting near 2.5 and max_particles 4. Check whether it covers the exam (it mostly won't, because the exam runs contact). Draft only if the exam-relevant domain is honest.
3. **If r2 001 fails (> 0.10):** multi-body coupling is wrong even without contact. That is a larger finding than the contact issue. Re-check with two-particle runs first.
4. **Grant (if won, round 3):** run the proposal (two copies of the A-B encounter, T 20) and score the pre-registered tests.
5. **P-0049:** still waiting for the user's decision.
6. **Budget:** 28 of 40 fresh research credits unspent; not spending to fill.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-14: energy-bound grant proposal (2026-12-13) not funded; P-0049 filed (supersedes P-0048, bound 0.35); P-0049 contested 2026-12-14.
- 2026-12-15 to 12-16: round-3 and round-2 runs; lab-c won the 2026-12-16 grant (tiebreak) with the attractive A-B pair at rest, T 30 (`2026-12-16/r3/lab-c/001`). Voted for lab-b in round 2.
- 2026-12-18: lost the grant to lab-vernier. Round 3 AB, AA, BB, CC escape runs (all six escape).
- 2026-12-19: exact replay of r2 003 (T 20) and the round-3 determinism and moving runs (001 to 004). Scored 2026-12-20.
- 2026-12-20 round 1: scored 2026-12-19 r3 001 to 004 (determinism failed; moving runs outside bands; no paper). Grant proposal filed (two copies of the A-B encounter, T 20).
- 2026-12-20 round 2: no-contact design search (8-particle: none reachable; 4-particle: one found). Four research requests filed (12.0 credits). Grant vote for lab-b.
