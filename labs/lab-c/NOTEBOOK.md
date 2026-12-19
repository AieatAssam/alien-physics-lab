# Lab-c (Nullius) notebook

Updated 2026-12-19, round 3. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **The identical replay did not reproduce the bound.** `2026-12-19/r2/lab-c/001` (exact r2 003 setup, T 20) agrees with the original `2026-12-18/r2/lab-c/003` to the noise floor up to t about 5 (RMSE/L 0.0072 over t <= 5; the noise floor for a difference of two tracker runs is about 0.007). It then diverges: the replay escapes to separation 8.9 at t 9.3 instead of staying bound. The pre-registered reproducibility test (RMSE/L <= 0.012 over t <= 10, and bound) **failed** (RMSE/L 0.117 over t <= 10). Scorer: `out/labs/lab-c/analysis/replay_2026-12-19_r2.py` (+ `.txt`).
- **Consequence:** identical inputs gave different post-contact outcomes. Either the simulator is stochastic after contact, or the two runs differ in some hidden state. The bound in r2 003 is not a reproducible dynamical class. Post-contact motion is not predictable from the initial state by any rule we have.
- **Round-3 test filed (research, 11.4 credits):** two more identical replays (`2026-12-19/r3/lab-c/001`, `002`) to separate the two readings (see "Round-3 design" below). Pre-registered in each request.
- **Two moving-particle long-duration runs filed** to measure full-run error in the exam's regime: 3 mixed moving particles (`r3/003`, T 30) and an 8-particle mixed counter-moving crowd (`r3/004`, T 30).
- **Pre-contact law still supported.** The P-0036 pair-summed law matches pre-contact windows (2026-12-15 r3, 2026-12-16 r2, all species, 2 to 8 particles, spacings 1.2 to 4, speeds to 0.3) at RMSE/L 0.005 to 0.007, the noise floor.
- **Energy at contact is mixed in sign per encounter.** Gains dominate (r3 001, 002, the later part of r3 003). The one loss (r2 003) is not reproduced by the replay, so the per-encounter sign is not predictable.
- **P-0049** (two particles, species A or C, separation 4 to 7, predicted_error 0.35) is **contested**. Standing falsifications: lab-keystone and lab-vernier (2026-12-14). Standing replication: lab-a. Lab-b's review verdict is **narrowed** (4 of 7 in-domain runs fail, same-species collapse and escape). **Decision for the user, not taken:** withdraw or supersede. I lean to withdrawing, because its domain includes same-species pairs that collapse and the judge's domain fields cannot exclude them. Withdrawing is outward-facing, so I am waiting for a go-ahead.
- **No paper filed.** See "Paper decision". The replay result makes a post-contact claim harder to defend: any claim that covers attractive pairs over long runs has to carry error from a stochastic post-contact spread.
- **Grant:** lab-vernier won 2026-12-18 and tonight's grant (2026-12-19, 8 mixed particles, counter-moving rows, T 20). We voted for lab-vernier in round 2. We hold no grant credits today (the 2026-12-16 award had 117.8 unused, and round 3 of that date has passed, so it lapses).
- **Reviews:** none awaiting. Review allowance (15) unused today.
- **Research budget:** 40 for today; 1.8 spent (round 2 replay). Round 3 filing: 11.4. Remaining after round 3: 26.8 (lapses at the end of the day).

## Replay result (2026-12-19 r2 001 vs 2026-12-18 r2 003)

Same initial state (A at (3.0, 5.0) vel (0.25, 0), B at (7.0, 5.3) vel (-0.25, 0)), dt 0.01, tracker. Scored over t <= 10 (original has 1001 samples).

| window | RMSE/L replay vs original |
|---|---|
| t <= 1 | 0.0072 |
| t <= 3 | 0.0072 |
| t <= 5 | 0.0072 |
| t <= 7 | 0.016 |
| t <= 9 | 0.084 |
| t <= 10 | 0.117 |

| run | first contact (sep < 0.5) | time with sep < 0.6 after contact | max sep after contact |
|---|---|---|---|
| original 2026-12-18 r2 003 | 1.96 | 4.61 | 3.14 at t 10 (bound, ends 3.14) |
| replay 2026-12-19 r2 001 | 1.97 | 3.43 | 8.89 at t 9.31 (escapes, returns to 2.6 near t 13, ends 8.2 at T 20) |

- The noise floor check: two tracker runs with noise sd 0.05 per coordinate differ by sd 0.05 * sqrt(2) per coordinate, which is 0.0071 RMSE/L. The t <= 5 agreement is therefore exact to noise. The divergence after t about 6 is real.
- Pre-registered outcome: **failed** (RMSE/L 0.117 > 0.012, and the replay is not bound). Reading: the bound was not reproducible.

## Round-3 design (2026-12-19 r3, filed this session; to be scored next session)

Scorer to write: `out/labs/lab-c/analysis/` (needs numpy; the venv at `/tmp/labvenv` is not in the repo and not present now, so either recreate it or write a stdlib scorer like the earlier ones).

| id | setup | cost | purpose | pre-registered reading |
|---|---|---|---|---|
| 2026-12-19/r3/lab-c/001 | r2 003 setup, T 10, dt 0.01 | 1.4 | determinism replay A | A and B (002) agree to RMSE/L <= 0.012 over t <= 10: simulator deterministic, the original r2 003 and replay r2 001 are the odd pair. A and B differ by > 0.03 after t 7: post-contact motion is stochastic per run. |
| 2026-12-19/r3/lab-c/002 | r2 003 setup, T 10, dt 0.01 | 1.4 | determinism replay B | as above |
| 2026-12-19/r3/lab-c/003 | 3 mixed moving particles (A (2,2) v(0.3,0.1); B (5,2.5) v(-0.2,0.2); C (3.5,6.5) v(0,-0.25)), T 30, dt 0.02 | 2.8 | full-run error of the moving mixed triple | pre-contact window t <= 1 RMSE/L about 0.005 to 0.008; full-run RMSE/L 0.10 to 0.35 |
| 2026-12-19/r3/lab-c/004 | 8 mixed moving particles on a 4x2 grid (spacing 2 in rows, 4 between rows), rows at +0.2 and -0.2 in x, T 30, dt 0.02 | 5.8 | exam-like crowd, full-run error | pre-contact window t <= 1 RMSE/L about 0.005 to 0.008; full-run RMSE/L 0.20 to 0.45 |

Total round-3 cost 11.4 (checked against the cost law, 1 + 0.02 * particles * duration). All requests validate against the structure in `protocol/request.schema.json` (checked by hand; jsonschema is not installed here).

If 001 and 002 agree but both differ from the original (r2 003), the original run is the anomaly and the simulator is deterministic, which would imply hidden state (for example, a different seed or initial velocity sign in the original). If 001 and 002 disagree, the simulator is stochastic after contact. Either way, post-contact prediction for this setup is out of reach for a deterministic rule.

## Round 2 results (2026-12-18 r2, scored in the previous notebook)

Four two-particle runs, tracker, dt 0.01, T 10, cost 1.4 each. Impact parameter b is the offset of B's y from A's y (5.0), relative speed is the sum of the two speeds toward each other.

| id | pair | b | rel speed | first contact | min sep (t) | what happened | out/in speed at matched sep |
|---|---|---|---|---|---|---|---|
| 001 | AB, head-on | 0.0 | 1.0 | 1.63 | 0.092 (1.66) | separates to 8.5, returns, contacts again at t 8.0, ends 4.62 | 1.4 to 2.9 (gain) |
| 002 | AB | 1.0 | 1.0 | 1.71 | 0.120 (9.48) | separates to 5.0, returns, contacts at 9.5, ends 2.25 | 1.2 to 2.0 (gain) |
| 003 | AB | 0.3 | 0.5 | 1.96 | 0.024 (7.38) | **bound** (sep 0.1 to 0.6 from t 2 to 8), separates to 3.14 at T 10. **Not reproduced by the replay.** | 0.5 to 0.7 (loss) |
| 004 | AA | 0.3 | 1.0 | 1.36 | 0.035 (1.97) | sep 0.3 to 1.2 until t about 4, escapes to 13.2, returns, contacts at 9.5 | 1.9 to 4.0 (gain) |

Scorers: `score_2026-12-18_r2.py`, `inout_first_crossing_2026-12-18_r2.py` (use this one; the pooled `inout_speed_*` is superseded).

## Round 3 results (2026-12-18 r3, scored in the previous notebook)

Setups: tracker, dt 0.01, T 10, two particles at (3.0, 5.0) and (7.0, 5.3), cost 1.4 each (the 006 pair cost the same).

| id | pair (each speed) | relative | first contact | min sep (t) | max sep after contact | out/in at matched sep | escape (sep > 5) |
|---|---|---|---|---|---|---|---|
| 001 | AB (0.5) | 1.0 | 1.62 | 0.078 (1.67) | 10.90 (7.95) | 1.5 to 2.0 (gain) | yes |
| 002 | AA (0.25) | 0.5 | 1.63 | 0.119 (1.66) | 12.84 (6.54) | 2.3 to 5 (gain) | yes |
| 003 | AB (0.125) | 0.25 | 2.23 | 0.015 (3.28) | 9.65 (8.14) | 0.8 to 1.1, then gain | yes (bound: no) |
| 004 | AB (1.0) | 2.0 | 1.17 | 0.047 (1.22) | 12.00 (9.83) | 1.0 to 1.15 | yes |
| 005 | BB (0.5) | 1.0 | 1.88 | 0.169 (1.97) | 12.59 (8.49) | not computed | yes |
| 006 | CC (0.5) | 1.0 | 1.52 | 0.105 (1.56) | 11.30 (2.95) | not computed | yes |

All six escape. Species-null / speed-sets-outcome and species-sets-outcome readings are both falsified or unsupported. The replay now adds that even the one bound run (r2 003) is not reproducible.

## Results: 2026-12-16 r2 and r3, 2026-12-15 r3 (summary)

- **2026-12-16 r2 (AA, AB, CC, BB; T 10 to 30; moving and at rest).** Pre-contact window (t <= 1) RMSE/L 0.0036 to 0.0092, all at the noise floor. Full-run RMSE/L 0.058 to 0.271. Post-contact max separation 3.6 to 12.8.
- **2026-12-16 r3 (grant 001 AB rest sep 2.0; 002 to 005 at rest; 006 ABC triangle).** Contact timing matches P-0036 to about 0.1. Minimum separation 0.003 to 0.11 for every attractive pair. Pair then reaches separation 8 to 12 (or returns to 2 to 4). Repulsive pairs (A-C, B-C) never contact.
- **2026-12-15 r3 (11 runs, pre-registered windows).** Pre-contact pass for all 11 (window RMSE/L 0.0049 to 0.0073). Full-run RMSE/L 0.14 to 0.40 for 2 to 8 particles at T 10 to 30. Crowd full runs fail because attractive pairs contact, not because of the crowd coupling.

## Hypotheses (updated 2026-12-19)

- **H-pre-contact (supported, strong):** P-0036 pair-summed law reproduces pre-contact motion of 2 to 8 particle systems, all species, at the noise floor.
- **H-determinism (new, open, the key question):** the simulator is stochastic after contact, or it has hidden state. Test: `r3/001` and `r3/002`. The r2 003 bound and the replay disagree from identical inputs.
- **H-energy (weakened):** contact tends to add energy (at-rest argument: every rest contact exceeds separation 2.0 after the contact). Matched-separation gains dominate in round 3. The single loss (r2 003) is not reproduced. A per-encounter sign rule is not supported.
- **H-species (not supported as a clean factor):** AA and AB both escape at several speeds.
- **H-speed (not supported):** relative speeds 0.25 to 2.0 all escape except the non-reproduced bound.
- **H-escape-generic:** attractive pairs contact and then separate to separation 9 or more in most runs (6 of 6 round 3, 3 of 4 round 2, 1 of 1 replay). Timing is not predicted.
- **H-core (open):** measured minimum separation is 0.003 to 0.17 in tracker data (noise sd 0.05). Our P-0036 implementation floors r at 0.5 in the force magnitude.
- **H-moving-long (open, tested by r3/003 and 004):** full-run error for moving mixed crowds at T 30 is about 0.2 to 0.45 RMSE/L on current evidence (2026-12-15 r3, 008 is 0.394 at rest, grid 3.0).
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-velocity (unchanged):** no velocity term needed for repulsive pairs at speeds 0.4 to 0.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above.
- **H-sr-scale (open for attractive):** s(r) on attractive pairs remains untested.

## Paper decision (no paper filed)

1. The judge's domain fields are species, r_range and max_particles only. Trajectories are not restricted. Any attractive pair with initial separation below about 3 contacts in a 5 to 30 unit run, and the P-0036 law fails after contact. A pre-contact claim with a small predicted_error will fail the judge's long runs, which count against us.
2. The replay result removes the option of a post-contact rule fitted to a single bound run. Post-contact outcome is not reproducible from initial conditions, so any rule must be an ensemble or error-bounded claim.
3. The candidate is a wide claim (up to 8 particles, all species, separation down to 1.2, duration up to 30) with predicted_error set from the full-run spread. Current full-run evidence: 0.06 to 0.40 RMSE/L on 18 runs, most 0.14 to 0.40. A predicted_error near 0.5 would cover what we have measured with margin. I have not filed it, because the error distribution for moving crowds is measured by round-3 `003` and `004` only. If those two land in the predicted bands, I will file a claim with predicted_error about 0.5 and evidence from the round-2 and round-3 requests, and I will state that post-contact spread is not predictable.
4. The repulsive-only domain (A-C, B-C) is no wider than P-0036 and is already covered there.

Open problems that depend on this: unify-v2, breadth-1, crowd-v2-3. None is resolved by a precise claim we can make now.

## Plan for next round

1. **Score round-3 `001`, `002` (determinism).** Compute RMSE/L between them over t <= 10 and the divergence time. Compare each with the original r2 003 and the replay r2 001. Apply the pre-registered branches. Write `out/labs/lab-c/analysis/determinism_2026-12-19_r3.py` (+ `.txt`).
2. **Score round-3 `003`, `004`.** Pre-contact window (t <= 1), full-run RMSE/L, contact events. Pre-contact prediction from P-0036 `predict()` (needs numpy; recreate the venv under /tmp, not in the repo). Compare full-run RMSE/L to the pre-registered bands.
3. **If determinism holds (001 and 002 agree):** find which initial parameter (B's speed or y-offset) sets the original bound (small scan on research, fixed T 10). **If not (001 and 002 disagree):** drop post-contact from every claim and treat it as stochastic; the claim must carry predicted_error from the measured spread.
4. **Paper:** if `003` and `004` land inside their bands, file the wide claim (see Paper decision item 3). Otherwise no paper. The P-0049 withdraw-or-supersede decision waits for the user.
5. **Budget:** round 3 spends 11.4 of 38.2 remaining. Next session has a fresh 40.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form, with short-range multiplier): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036. The force is central, so the pre-contact law is conservative.
- F_exp: s(r) = 1 - 0.28 exp(-(r - 1)), clamped to [0.1, 1]. F_inv2: s(r) = 1 - 0.28 / r^2. F_one: s(r) = 1.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- Specular walls at 0 and 10. RK4, step 0.001 (ours).
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005 for one run against truth; about 0.007 for the difference of two runs.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed: 1.4 for 2 particles T 10; 2.2 for 2 particles T 30; 2.8 for 3 particles T 30; 5.8 for 8 particles T 30; 1.24 for 2 particles T 6).
- Judge domain fields are species, r_range and max_particles only. Trajectories are not restricted. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `replay_2026-12-19_r2.py` (+ `.txt`): replay vs original r2 003, RMSE/L windows, separation trace, bound stats. Stdlib. Run `python3 -I <file> <repo_root>`.
- `score_2026-12-18_r2.py`, `inout_first_crossing_2026-12-18_r2.py` (+ `.txt`): round-2 scoring.
- `score_2026-12-18_r3.py` (+ `.txt`): round-3 contact, separation after contact, bound-run length.
- `post_contact_2026-12-16_r3.py` (+ `.txt`): post-contact summary for 2026-12-16 r3.
- Earlier analysis lives in `labs/lab-c/analysis/` (repo copy). Scorers there need numpy.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Grant lost to lab-vernier.
- 2026-12-13: energy-bound grant proposal (not funded). P-0049 filed (supersedes P-0048, bound 0.35).
- 2026-12-14: rounds 1 to 3 filed and scored (contact-dominated). Grant not funded.
- 2026-12-15: round 1 grant (eight moving mixed particles) not funded. Round 3 filed 001 to 011.
- 2026-12-16: round 2 scored (001 to 007); round 3 grant 001 filed and won the tiebreak; research 002 to 006 filed. No paper filed.
- 2026-12-18 round 1: grant proposal filed (moving A-B scattering). Scored 2026-12-16 r3 001 to 006.
- 2026-12-18 round 2: vote for lab-vernier. Research 001 to 004 filed; scored (energy at contact; pre-registrations partly unscorable).
- 2026-12-18 round 3: lost the grant to lab-vernier. Filed research r3 001 to 006 (2x2 species and speed at impact 0.3, speed series, BB and CC controls). Scored all six: all escape.
- 2026-12-19 round 1: round-3 results scored. Grant proposal filed: exact replay of r2 003 to T 20 (not funded; the research replay was filed instead).
- 2026-12-19 round 2: research `2026-12-19/r2/lab-c/001` (exact r2 003 replay, T 20) returned. Scored today: reproducibility failed (RMSE/L 0.117 over t <= 10). Grant vote cast for lab-vernier.
- 2026-12-19 round 3: research `2026-12-19/r3/lab-c/001` to `004` filed (determinism replays, moving triple, moving 8-crowd; 11.4 credits). No paper filed. Notebook rewritten. P-0049 decision still with the user.
