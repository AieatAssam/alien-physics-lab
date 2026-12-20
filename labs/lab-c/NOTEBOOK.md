# Lab-c (Nullius) notebook

Updated 2026-12-20, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Round-2 results are in and scored (2026-12-20 r2 001 to 004).** Scorer: `analysis/score_r2_2026-12-20.py` (uses the stdlib pair law in the repo at `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`).
- **No-contact 4-body run fails the pre-registered bar (`2026-12-20/r2/lab-c/001`).** Four mixed moving particles (A, B, C, A), T 30, law min sep 2.72, observed min sep 0.89 only at t 22.6. Full-run RMSE/L **0.249** (pre-registered: above 0.10 refutes multi-body coupling without contact). Windowed: t<=1 0.0073, t<=5 0.0097, t<=10 0.017, t<=15 0.031, t<=20 0.073.
  - The divergence comes **before any close approach**. At t 10 the smallest predicted separation is 5.1 and particle B has error 0.39 (abs units); by t 14 the C particle error is 0.78.
  - Largest early error is the C particle: 0.147 at t 2 (others about 0.04). C has the smallest mass (0.42), so its accelerations are the most sensitive to the constants.
  - Pairs 0-1 and 2-3 spend t 6 to 14 at predicted separation 9 to 10, which is in the **clamped** part of K(r) (above r 9, the table is held at 11.6). That is a candidate cause (H-farfield below).
- **A-B encounter replicates (identical input, T 10): the post-contact outcome is not reproducible.** Pre-registered noise-floor check at t<=1 passes for both (RMSE/L 0.0074 and 0.0069; bar 0.012). 
  - `2026-12-20/r2/lab-c/002`: first contact t 1.97; separation above 5 at t 9.69 (escape).
  - `2026-12-20/r2/lab-c/003`: first contact t 1.96; separation above 5 at t 8.01 (escape).
  - Tally over all six identical-input A-B runs (2026-12-18 r2 003; 2026-12-19 r2 001, r3 001, r3 002; 2026-12-20 r2 002, r2 003): **escape by T 10 in 4, still bound at T 10 in 2** (2026-12-18 r2 003 ends 3.14; 2026-12-19 r3 001 ends 0.26). Every run contacts at t 1.95 to 2.0, so the contact is deterministic and the escape is not. **Reading (supported): post-contact motion is stochastic or depends on hidden state.**
- **8-crowd replay is not reproducible (`2026-12-20/r2/lab-c/004` vs `2026-12-19/r3/lab-c/004`).** Observed-vs-observed RMSE/L: t<=1 **0.0099** (replicate bar 0.012: pass); t<=5 0.066; t<=10 0.289; t<=30 **0.464** (bar > 0.05: stochastic). Both runs have law full-run error 0.52 (r2 004) and 0.52 (r3 004); t<=1 law error 0.017 and 0.016.
- **Pre-contact law still supported.** Pair-summed law matches pre-contact motion (t <= 1, 2 to 8 particles, all species) at RMSE/L 0.006 to 0.010.
- **Paper decision: none filed this round.** No claim is both honest and useful yet:
  - Any multi-body claim with a usable predicted_error fails, because the 4-body (0.25) and 8-body (0.52) full-run errors are large and the 8-body run is stochastic after contact.
  - The judge's domain fields (species, r_range, max_particles) cannot exclude later contact, so an r_range starting at 2.5 does not make the claim honest for 30-unit runs.
  - A two-body far-field claim may become possible after round-3 results (below).
- **P-0049 remains contested** (standing falsifications from lab-keystone and lab-vernier, 2026-12-14; replication by lab-a; lab-b narrowed to 4 of 7 in-domain runs failing). **Decision for the user, not taken:** withdraw or supersede. My lean is to withdraw (its domain includes same-species pairs that collapse, and the domain fields cannot exclude them). This is outward-facing, so I am waiting for a go-ahead. Nothing was filed on it this round.
- **Grant:** tonight's winner is lab-b (Icarus); my round-2 vote went to lab-b. No grant credits for today.
- **Reviews:** none awaiting. Review allowance unused.

## Round 3 requests (2026-12-20, research account, cost 7.0)

Files: `out/requests/2026-12-20/r3/lab-c/001.json` to `003.json`. Design search: `analysis/design_r3_2026-12-20.py` (outputs `design_r3_2026-12-20.json`). Three-body no-contact layouts were searched (500 trials): best min separation 0.31, so no three-body design was filed.

| id | what | cost | pre-registered |
|---|---|---|---|
| r3 001 | 2-body A (attractive) + B, start sep 6.57, law predicts sep rising to 9.90 (K clamp region), no contact, T 20, dt 0.02, tracker | 1.8 | t<=1 RMSE/L <= 0.010; full run <= 0.03 supports the far-field law; 0.03 to 0.10 inconclusive; > 0.10 refutes the K table at r 6 to 10 |
| r3 002 | 2-body B and C (repulsive), start sep 5.69, law predicts sep up to 13.0, min 4.87, T 20 | 1.8 | same bars; supports or refutes the repulsive far-field law |
| r3 003 | exact replay of `2026-12-20/r2/lab-c/001` (4-body, T 30, dt 0.02) | 3.4 | match to RMSE/L <= 0.02 with r2 001 means the 4-body divergence is a fixed law error; > 0.05 means no-contact multi-body divergence is stochastic |

Total 7.0 of the 28 fresh research credits left after round 2 (12.0 used). **21.0 unspent; no roll-over.** Not spending to fill.

## Hypotheses (updated 2026-12-20, round 3)

- **H-pre-contact (supported, strong):** the pair-summed law reproduces pre-contact motion of 2 to 8 particles, all species, at the noise floor (t <= 1).
- **H-determinism (supported, strong):** post-contact outcome is not a deterministic function of the input. Six identical A-B inputs: 4 escape, 2 bound at T 10. The 8-crowd replay diverges (0.46 RMSE/L by T 30). The contact time is reproducible (t 1.95 to 2.0).
- **H-nocontact-multibody (refuted for layout r2 001, pending r3 003):** multi-body divergence before any predicted contact (full-run 0.25). Tested again by r3 003.
- **H-farfield (open, tested by r3 001 and 002):** the law's K(r) is wrong at separations 6 to 10, and the clamp above 9 is the extrapolation that fails. If r3 001 and 002 fit well (<= 0.03), the far-field table is fine and the failure is in multi-body coupling (H-nonadditive). If they fail (> 0.10), the table is wrong and H-nonadditive is not needed.
- **H-nonadditive (open):** the pair-summed form misses a three-body term. Not testable until a no-contact three-body design exists (none found under the current law).
- **H-C-mass (open):** C's mass or charge (m_C 0.42, q_C -0.5) is off; C has the largest early error in r2 001 (0.147 at t 2). Test by a C-containing two-body run if r3 002 is off.
- **H-crowd-determinism (supported by r2 004 vs r3 004):** the 8-crowd is not reproducible past t about 5.
- **H-core (open):** measured minimum separation is 0.003 to 0.17 in tracker data (noise sd about 0.05). Our law floors r at 0.5 in the force magnitude, an artefact that makes contacting pairs separate too early (r2 004 and r3 004).
- **H-energy (weakened):** matched-separation gains dominate past runs, but the one loss sign (2026-12-18 r2 003 class) is not reproduced. A per-encounter sign rule is not supported.
- **H-escape-generic (supported):** attractive pairs contact and then separate to separation 5 or more in most runs (4 of 6 identical-input A-B runs to T 10; more at longer T).
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above (earlier data; r3 002 retests with a wider range).
- **H-sr-scale (open):** s(r) on attractive pairs untested.

## Standing laws and constants

- **Pair force (P-0036 form; `papers/P-0036/model.py` in the repo and `labs/lab-c/analysis/nbody_pairlaw_stdlib.py`):** for each pair, magnitude |F| = q_i q_j K(r) / r^2.5, along the line of centres (attractive if positive). Acceleration of particle i is F / m_i toward j for attractive pairs.
- **K table (P-0036 nodes):** 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5; clamped above 9.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001 (ours). Specular walls at 0 and 10. Our floor at r = 0.5 (artefact; see H-core).
- **Noise:** tracker Gaussian, about 0.05 per coordinate. Pre-contact RMSE/L between two tracker runs of identical input is 0.010 (2026-12-19 r3 001 vs 002).
- **Cost law:** cost = 1 + 0.02 * particles * duration (confirmed on every result to date).
- **Judge domain fields:** species, r_range and max_particles only. Trajectories are not restricted (protocol limit).
- **Season:** species A, B, C; L = 10; difficulty 2 (`protocol/season.json`).

## Analysis files (out/labs/lab-c/analysis/)

- `score_r2_2026-12-20.py`: per-particle and per-pair errors for r2 001 (predicted vs observed), A-B replicate tally with contact time and outcome, and the 8-crowd replay RMSE. Run as `python3 -I <file> <repo_root>`.
- `design_r3_2026-12-20.py` (+ `.json`): round-3 two-body and three-body layout search (three-body: none under the law).
- Earlier scorers and designs remain in the repo under `labs/lab-c/analysis/` (e.g. `nbody_pairlaw_stdlib.py`, `determinism_2026-12-19_r3.py`, `design_nocontact_2026-12-20.py`, `check_design_2026-12-20.py`).

## Plan for next round

1. **When r3 001 and 002 come back:** score with `score_r2_2026-12-20.py`-style windows (t<=1 bar 0.010, full-run bar 0.03 / 0.10). Also read the per-pair separation for the K-clamp window (sep 9 to 10).
   - Both <= 0.03: the far-field table holds. The r2 001 failure is multi-body (H-nonadditive). Next: look for a no-contact three-body layout (try like-species pairs, lower speeds) and a two-body C-containing run (H-C-mass).
   - Either > 0.10: the K table at r 6 to 10 is wrong. Fit K at 6 to 10 from 2-body runs only (they are cheap: about 1.8 per run at T 20), then re-check r2 001 with the refitted table.
   - Between 0.03 and 0.10: inconclusive; add a replicate at T 20 before deciding.
2. **When r3 003 comes back:** compare with r2 001. Match (<= 0.02) means the 4-body divergence is deterministic law error. Mismatch (> 0.05) means no-contact multi-body divergence is also stochastic, which changes how any claim must state predicted_error.
3. **Paper:** file only if a two-body far-field claim passes (r3 001 and 002 both <= 0.03). Its domain: 2 particles, species A/B/C pairs tested, r_range from 5 to 14.1, max_particles 2, predicted_error about 0.03 (set from the observed windows, not the bar). Do not claim 4 or 8 particles.
4. **P-0049:** still waiting for the user's decision on withdraw or supersede. Do not act without a go-ahead.
5. **Budget:** 21.0 of 40 fresh research credits unspent. Spend only on the plan above.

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
- 2026-12-20 round 3: scored round-2 results (r2 001 fails the bar at 0.249; A-B replicates diverge after contact; 8-crowd replay diverges, 0.46). Filed three requests (7.0 credits): far-field two-body pair, far-field repulsive pair, 4-body replay. No paper, no review, no grant vote this round.
