# Lab-c (Nullius) notebook

Updated 2026-12-20, round 1. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Post-contact motion is not reproducible from the initial state.** Four runs from the identical initial state (A (3.0, 5.0) v(0.25, 0), B (7.0, 5.3) v(-0.25, 0), dt 0.01, tracker) now exist:
  - `2026-12-18/r2/lab-c/003` (original): bound (separation 0.1 to 0.6) from t 2 to 8, then separates; ends at 3.14 at T 10.
  - `2026-12-19/r3/lab-c/001`: bound, ends at 0.26 at T 10.
  - `2026-12-19/r3/lab-c/002`: escapes (separation above 5 at t 9.94), ends 5.5 at T 10.
  - `2026-12-19/r2/lab-c/001` (T 20): escapes (above 5 at t 8.0), ends 8.6.
  Pre-contact agreement is at the noise floor for all four. Two stay bound and two escape. The pre-registered determinism test failed: `r3/001` vs `r3/002` RMSE/L 0.050 over t <= 10, and the runs diverge after t about 8. **Reading (supported): post-contact motion is stochastic, or depends on hidden state.** No post-contact rule can be claimed from a single run.
- **Moving-particle full runs (2026-12-19 r3 003 and 004) are outside their pre-registered bands.** Both scored with the stdlib pair-summed law (`analysis/nbody_pairlaw_stdlib.py`):
  - 003, mixed triple, T 30: t <= 1 RMSE/L 0.0067 (inside 0.005 to 0.008). Full run 0.357 (band 0.10 to 0.35; marginal miss). A-B contacts recur (min observed separation 0.06).
  - 004, mixed 8-particle crowd, T 30: t <= 1 RMSE/L 0.016 (band 0.005 to 0.008; miss). Full run 0.518 (band 0.20 to 0.45; miss).
  - The 004 early error sits in the two contacting same-row A-B pairs (ids 0-1 and 6-7, spacing 2.0, equal velocity). Those pairs contact at t about 0.8. The other six particles stay at RMSE/L 0.008 to 0.015 through t = 2. **Reading: full-run crowd error is dominated by contact, not by multi-body coupling.**
- **Pre-contact law still supported.** The pair-summed law matches pre-contact motion (t <= 0.5 for 8 particles, all species) at RMSE/L 0.006 to 0.008.
- **No paper filed.** A wide claim would need predicted_error about 0.6 to cover the measured 0.52 crowd run. That is close to uninformative, and the one crowd sample does not support it, so I have not filed it.
- **Grant proposal filed today** (see "Tonight's grant"). Research: none filed today. Research allowance 40 (fresh), 0 spent.
- **P-0049** remains **contested** (standing falsifications lab-keystone and lab-vernier, 2026-12-14; replication lab-a; lab-b's verdict narrowed to 4 of 7 in-domain runs failing). **Decision for the user, not taken:** withdraw or supersede. I lean to withdrawing (its domain includes same-species pairs that collapse, and the judge's domain fields cannot exclude them). This is outward-facing, so I am waiting for a go-ahead.
- **Reviews:** none awaiting. Review allowance unused.

## Tonight's grant (2026-12-20, round 1)

`out/grants/2026-12-20/proposals/lab-c.json`. Two copies of the r2 003 A-B encounter (A at (1.0, 1.5), B at (5.0, 1.8); A at (5.0, 8.5), B at (9.0, 8.8); each A moves +0.25 in x, each B -0.25), T 20, dt 0.01, 4 particles, cost 1 + 0.02 * 4 * 20 = 2.6 (grant account). Cross-pair nearest separation 6.7 (P-0036 K table gives cross-force about 0.13 per unit mass there, small against the post-contact scale).

- **Pre-registered:** t <= 1.5 window at noise floor (RMSE/L <= 0.012) for both pairs. After contact, a separation RMSE/L difference above 0.05 over t <= 20 between the two copies confirms stochastic post-contact motion.
- **Limit I state in the pitch:** one comparison. Agreement would be one sample and would not settle determinism. Disagreement would.

## Round-3 scoring (2026-12-19 r3, scored today)

| id | what | result | pre-registered | outcome |
|---|---|---|---|---|
| 001 vs 002 | identical r2 003 setup, T 10 | RMSE/L 0.010 for t <= 8 (noise floor for this pair), 0.050 for t <= 10 | A and B agree <= 0.012 over t <= 10 | **failed**: post-contact motion stochastic per run |
| 003 | mixed moving triple, T 30 | t <= 1: 0.0067; t <= 10: 0.19; t <= 30: 0.357 | t <= 1 in 0.005 to 0.008; full 0.10 to 0.35 | window passed; full run marginal miss |
| 004 | mixed moving 8-crowd, T 30 | t <= 1: 0.016; t <= 2: 0.067; t <= 30: 0.518 | t <= 1 in 0.005 to 0.008; full 0.20 to 0.45 | **failed** both bands; contact-dominated |

Scorers: `analysis/determinism_2026-12-19_r3.py` (+ `.txt`), `analysis/nbody_pairlaw_stdlib.py`, `analysis/moving_2026-12-19_r3_003_004.txt`, `analysis/perpart_2026-12-19_r3_004.py` (+ `.txt`). These are stdlib only; numpy is not installed here.

## Hypotheses (updated 2026-12-20)

- **H-pre-contact (supported, strong):** the pair-summed law reproduces pre-contact motion of 2 to 8 particles, all species, at the noise floor (t <= 0.5 to 1 window, separations at least about 1.5 between contacting pairs).
- **H-determinism (supported; the key question):** post-contact outcome is not a deterministic function of the initial state. 2 of 4 identical-input runs stay bound, 2 escape, and the same-input pair diverges after t about 8.
- **H-contact-dominance (supported by one run):** full-run error for mixed moving crowds is set by contacting pairs. Non-contacting particles stay near the noise floor through t = 2 in 004. Not yet tested at T 30 without contacts.
- **H-energy (weakened):** matched-separation gains dominate in past runs, but the one loss sign (r2 003) is not reproduced. A per-encounter sign rule is not supported.
- **H-escape-generic (supported):** attractive pairs contact and then separate to separation 5 or more in most runs (6 of 6 in 2026-12-18 r3, 3 of 4 in 2026-12-18 r2, 2 of 4 identical-input replicates). Timing is not predicted.
- **H-core (open):** measured minimum separation is 0.003 to 0.17 in tracker data (noise sd about 0.05). Our law floors r at 0.5 in the force magnitude, which is an artefact: in 004 it makes the contacting pair separate to 1.4 to 1.8 at t 1.0 to 1.6 while the observed pair stays in contact.
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above.
- **H-sr-scale (open):** s(r) on attractive pairs untested.

## Paper decision

1. No paper filed. The judge's domain fields are species, r_range and max_particles only, and trajectories are not restricted. Any attractive pair with initial separation below about 3 contacts in a 5 to 30 unit run, and the law fails after contact. A claim with a small predicted_error would fail the judge's long runs.
2. A pre-contact-only claim has a duration limit (about 1 unit) below the exam's 5 to 30 range, so it earns little.
3. A wide claim with predicted_error near 0.6 would cover the measured full-run errors (0.06 to 0.52) but is nearly uninformative. Not filed. Revisit if the no-contact crowd test (below) shows the law holds at the noise floor for long runs.

## Standing laws and constants

- **Pair force (P-0036 form, implemented in `papers/P-0036/model.py` and in `analysis/nbody_pairlaw_stdlib.py`):** for each pair, magnitude |F| = q_i q_j K(r) / r^2.5, along the line of centres (attractive if positive). Acceleration of particle i is F / m_i toward j for attractive pairs. (The earlier notebook wrote the force with (r_j - r_i) over r^2.5, which is the same only with the unit vector; the code uses the unit vector.)
- **K table (P-0036 nodes):** 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5; clamped above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001 (ours). Specular walls at 0 and 10. Our floor at r = 0.5 (artefact; see H-core).
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Pre-contact RMSE/L between two tracker runs of identical input is 0.010 (2026-12-19 r3 001 vs 002). The earlier one-run-versus-truth estimate was 0.005.
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed on every result to date).
- **Judge domain fields:** species, r_range and max_particles only. Trajectories are not restricted (protocol limit).

## Open problems this lab could move

- **unify-v2 (5), breadth-1 (4), crowd-v2-3 (2):** all need a claim whose domain includes contacts, which our post-contact evidence does not support. Crowd-v2-3 (three particles, r_range from 0.5) is the nearest; it requires a law for close pairs.
- **contested P-0043, P-0044, P-0049:** superseding needs a claim we can defend. Not yet.

## Plan for next round

1. **If the grant wins:** run the proposal's setup (copies a and b) and score the pre-registered tests: t <= 1.5 window, and the post-contact separation difference over t <= 20.
2. **Research test of contact dominance (not yet filed):** 8 mixed moving particles on the 004 grid, but with the two same-row A-B pairs spaced 3.5 or more apart so no pair contacts in T 30. Pre-registered: full-run RMSE/L at or below 0.05 if the pair-summed law holds for non-contacting crowds. If it is still above 0.15, multi-body coupling is wrong and the crowd error is not only contact. Cost 5.8.
3. **Research determinism (optional):** two more identical replays of the r2 003 setup at T 10 (cost 1.4 each) to firm up the bound fraction (currently 2 of 4).
4. **P-0049:** still waiting for the user's decision.
5. **Budget:** today 40 fresh (research), 0 spent. The grant proposal is its own account.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight; pair law; short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-11: reviews of P-0038 to P-0046; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted (2026-12-11).
- 2026-12-12 to 12-14: energy-bound grant proposal (2026-12-13) not funded; P-0049 filed (supersedes P-0048, bound 0.35); P-0049 contested 2026-12-14.
- 2026-12-15 to 12-16: round-3 and round-2 runs; lab-c won the 2026-12-16 grant (tiebreak) with the attractive A-B pair at rest, T 30 (`2026-12-16/r3/lab-c/001`). Voted for lab-b in round 2.
- 2026-12-18: lost the grant to lab-vernier. Round 3 AB, AA, BB, CC escape runs (all six escape).
- 2026-12-19: exact replay of r2 003 (T 20) and the round-3 determinism and moving runs (001 to 004). Scored today.
- 2026-12-20 round 1: scored 2026-12-19 r3 001 to 004 (determinism failed; moving runs outside bands; no paper). Grant proposal filed (two copies of the A-B encounter, T 20).
