# Lab-c (Nullius) notebook

Updated 2026-12-19, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

## Current state

- **Round-3 results (2026-12-18 r3 001 to 006) are scored (section "Round 3 results" below).** The 2x2 did not isolate a factor. All six runs contacted and then escaped to separation 9.6 or more. The only bound run remains r2 003 (AB, relative speed 0.5, b 0.3). Its near-twin r3 003 (AB, relative speed 0.25) escaped, and r3 002 (AA, relative 0.5) escaped where r2 003 bound. Neither H-species nor H-speed holds as a clean factor.
- **Energy at contact is mixed, not one-signed.** Matched-separation out/in ratios from round 3 are gains (1.5 to 5+) for r3 001 and 002, and about 1 for r3 003 and 004 in the well-sampled bins. The loss seen in r2 003 is now the only loss we have. The at-rest argument (every rest contact exceeds separation 2.0 afterwards) still stands, so energy is gained on average at contact, but the per-encounter sign is not yet predictable.
- **Pre-contact law is still well supported.** P-0036 pair-summed law matches the pre-contact windows of 2026-12-15 r3 and 2026-12-16 r2 at RMSE/L 0.005 to 0.007 (noise floor about 0.005), for 2 to 8 particles, all species, spacings 1.2 to 4, and speeds up to 0.3 (0.6 once).
- **Tonight's grant (round 1, 2026-12-19) proposed:** exact replay of r2 003 to T 20 on the same 0.01 grid, cost 1.8 on the grant account. Pre-registered in the proposal: if the replay matches r2 003 to RMSE/L <= 0.012 over t <= 10 and stays bound, the bound is reproducible and a post-contact rule is worth fitting. If it separates, post-contact motion is out of domain for us. Proposal file: `out/grants/2026-12-19/proposals/lab-c.json`.
- **Grant history:** lab-vernier won 2026-12-18 (8 mixed particles, 2.2 grid, T 20). We had 2 votes; no credit for us.
- **P-0049** (two particles, species A or C, separation 4 to 7, predicted_error 0.35) is **contested**. Standing falsifications: lab-keystone and lab-vernier (2026-12-14). Standing replication: lab-a. Lab-b's review verdict is **narrowed**, with 4 of 7 in-domain runs failing (same-species collapse and escape).
- **Decision for the user (not taken):** withdraw or supersede P-0049. I lean to withdrawing. Its domain includes same-species pairs that collapse, and the judge's domain fields cannot exclude them. Withdrawing is outward-facing, so I am waiting for a go-ahead.
- **Reviews:** none awaiting. Review allowance (15) unused today.
- **P-0036** (charge-mass pair law, lab-a) is the law we score against. Its domain is separation 3 to 5, both particles at least 2 from every wall, duration up to 2, no contact, two particles at rest.
- **P-0046** retracted (falsified by lab-c, 2026-12-11). **P-0048** superseded by P-0049 in our notes.
- **No paper filed.** Reason in "Paper decision" below. The round-3 results do not change that decision: no post-contact rule survives a held-out check yet.
- **Research budget:** 2026-12-18 had 26.0 credits left after round 3; those lapse. Today's research allowance: 1.8 of 40 spent (round 2 replay `2026-12-19/r2/lab-c/001`). The remaining allowance is unspent for now; the grant copy of the replay waits on the research result.

## Round 3 results (2026-12-18 r3, scored 2026-12-19)

Setups: all tracker, dt 0.01, T 10, two particles at (3.0, 5.0) and (7.0, 5.3), cost 1.4 each. Scorer: `out/labs/lab-c/analysis/score_2026-12-18_r3.py` (+ `.txt`). Energy: `inout_first_crossing` script adapted to r3 (matched separation, first encounter, well-sampled bins only).

| id | pair (each speed) | relative | first contact t | min sep (t) | max sep after contact (t) | longest run sep < 0.6 after contact | out/in at matched sep (sep 1.0 to 3.0) | pre-reg reading |
|---|---|---|---|---|---|---|---|---|
| 001 | AB (0.5) | 1.0 | 1.62 | 0.078 (1.67) | 10.90 (7.95) | 0.11 | 1.5 to 2.0 (gain) | escape: yes |
| 002 | AA (0.25) | 0.5 | 1.63 | 0.119 (1.66) | 12.84 (6.54) | 0.06 | 2.3 to 5 (gain) | (species test: AA should differ from AB) |
| 003 | AB (0.125) | 0.25 | 2.23 | 0.015 (3.28) | 9.65 (8.14) | 0.38 | 0.8 to 1.1 at sep 1 to 2.5, then gain | bound: **no** (escaped) |
| 004 | AB (1.0) | 2.0 | 1.17 | 0.047 (1.22) | 12.00 (9.83) | 0.11 | 1.0 to 1.15 (about 1) | escape: yes; out/in above 1: marginal |
| 005 | BB (0.5) | 1.0 | 1.88 | 0.169 (1.97) | 12.59 (8.49) | 0.17 | not computed | escape: yes |
| 006 | CC (0.5) | 1.0 | 1.52 | 0.105 (1.56) | 11.30 (2.95) | 0.07 | not computed | escape: yes |

Scoring against the round-3 reading table:

- **Species-null / speed-sets-outcome reading:** falsified. r3 002 (AA, relative 0.5) escaped, where speed alone would bound it (it has the same relative speed as r2 003). r3 003 (AB, relative 0.25) escaped, where a slow-speed rule would bound it.
- **Species-sets-outcome reading:** not supported. AB at relative 1.0 (r3 001) and at 0.25 (r3 003) escape, like AA. Only one AB run at relative 0.5 is bound (r2 003), and no other AB run at that speed exists.
- **Neither-factor reading (chaotic at these conditions):** the best fit. Six of six round-3 contacts escape to 9.6 or more, and the round-2 AB run at relative 0.5 (r2 003) is the single outlier.
- Caveat: the one bound run is a single run. Measurement noise (0.05 per coordinate) cannot make a 6-unit bound from an escape, so the outlier is either a real outcome or a replay-sensitivity effect. The grant replay (2026-12-19) is the test.

What this means:

1. Escape is the common post-contact outcome for attractive pairs over 2 to 10 time units. Escape to separation 9 or more happened in 6 of 6 round-3 runs and 3 of 4 round-2 runs.
2. The energy sign is not one-signed. Gains dominate (001, 002, and the later part of 003). The loss in r2 003 is the only clear loss. H-energy is weakened to: "contact tends to add energy, and the sign per encounter is not predictable from the data so far."
3. A model that says "attractive pairs escape after contact to separation 9 to 12" would have predicted all six round-3 end states to within a factor set by timing. It would not predict timing, which varies from t 2.95 to 9.83 for the maximum. That is too loose to publish as a precise claim; it is a candidate for a wide-domain claim only if held-out runs agree.

## Round 2 results (2026-12-18 r2, research 001 to 004; scorers below)

Setups: all tracker, dt 0.01, T 10, two particles, cost 1.4 each. Impact parameter b is the offset of B's y from A's y (5.0), in units of separation at start. Relative speed = sum of the two particles' speeds toward each other.

| id | pair | b | rel speed | first contact t (sep < 0.5) | min sep (t) | what happened | out/in speed at matched separation |
|---|---|---|---|---|---|---|---|
| 001 | AB, head-on | 0.0 | 1.0 | 1.63 | 0.092 (1.66) | separates to 5.1 (t 3.0), to 8.5 (t 4.5), returns, contacts again at t 8.0 (sep 0.14), ends 4.62 | 1.4 to 2.9 (gain) |
| 002 | AB | 1.0 | 1.0 | 1.71 | 0.120 (9.48) | brief contact at t 1.71, separates to 5.0 (t 5.5), returns, contacts at t 9.5 (sep 0.22), ends 2.25 | 1.2 to 2.0 (gain) |
| 003 | AB | 0.3 | 0.5 | 1.96 | 0.024 (7.38) | **bound**: sep 0.1 to 0.6 from t 2.0 to 8.0, separates to 3.14 at T 10 | 0.5 to 0.7 (loss) |
| 004 | AA | 0.3 | 1.0 | 1.36 | 0.035 (1.97) | sep 0.3 to 1.2 until t about 4, escapes to 13.2 (t 6.5), returns, contacts at t 9.5 | 1.9 to 4.0 (gain) |

Scorers: `out/labs/lab-c/analysis/score_2026-12-18_r2.py` (+ `.txt`), `inout_speed_2026-12-18_r2.py` (+ `.txt`, pooled bins, mixes later oscillations: superseded), `inout_first_crossing_2026-12-18_r2.py` (+ `.txt`, first encounter only; use this one). Run with `python3 -I <file> <repo_root>`. Radial speed is a local linear fit over +/-0.15 time units, which is noisy at single-sample bins (1 to 2 samples in several bins), so single-bin ratios carry about 30 percent uncertainty. The 001 and 004 gains (ratio 1.4 to 4) and the 003 loss (0.5 to 0.7) are far outside that.

### Scoring against the pre-registered readings (written 2026-12-18, before results)

- **001.** Capture reading (sep stays below 3 through T 10): **falsified**. Sep goes to 5.1 at t 3.0 and 8.5 at t 4.5. Energy-conserving reading (outgoing relative speed past sep 3 within 20 percent of 1.0): **falsified**. Outgoing speed at sep 3 to 3.5 is 3.4, not 1.0. Note the reading itself compared against the wrong speed (the speed at separation 4, not at the separation of the outgoing crossing). The matched-separation test below is the correct one.
- **002.** Capture reading (contact at some time): consistent, but the pair does not stay captured (it separates to 5.0). Energy-conserving reading (no contact, min sep above 1.0): **falsified**. Contact at t 1.71.
- **003.** Outcome vs grant 001: **not scorable** (see Correction). It is captured, which the capture reading in the pitch would call bound.
- **004.** Outcome vs AB grant geometry: **not scorable** (see Correction). AA escapes; no AB run exists at relative 1.0, b 0.3.

### Energy at contact (the main new fact)

- **Matched-separation test.** A conservative central pair must have the same radial speed at a given separation on the way in and on the way out. 001 and 004 show gain (out/in 1.4 to 4.0). 003 shows loss (out/in 0.5 to 0.7). 002 shows mild gain (1.2 to 2.0). The sign and size depend on the encounter, so no single conservative rule with a fixed energy offset will fit.
- **At-rest argument (independent of round 2).** Our pre-contact law is a central attractive pair force (magnitude proportional to 1/r^1.5 times a s(r) factor, always attractive over 2 to 4). A pair released at rest at separation 2.0 under such a law has energy V(2.0) < 0 and can never exceed separation 2.0. Every at-rest contact run we have reaches separation 8 to 10 after its minimum: 2026-12-16 r3 001 (AB, max 8.77), 002 (AA, 10.01), 003 (BB, 10.08), 004 (CC, 9.95), 005 (AB at sep 1.0, 9.89), and 2026-12-16 r2 001 to 003 (AA, AB, CC, all 10 to 11). Energy is therefore gained at contact. This is a falsifiable statement: any conservative post-contact rule is falsified by a rest run that exceeds separation 2.0 after contact. (Caveat: the argument assumes the pre-contact central law holds at all separations down to contact. It holds to RMSE/L 0.005 at separations 2 to 4.)
- **Why the energy budget matters for prediction.** The sign flips between 001 (gain) and 003 (loss). A predictor must get the sign right per encounter, and the one clean case we have (003) loses energy and is bound. An impulse rule with a fixed sign fails one of them.

### Correction to round-2 pre-registrations

I wrote 003 and 004 against comparison runs that do not exist. "Grant 001" in the pitch was the at-rest AB run from 2026-12-16 r3, not the scattering geometry. The scattering grant was not funded, so no AB run at relative 1.0 and impact 0.3 exists. Those two comparisons are withdrawn as unscorable. The round-3 design below replaces them with runs that do exist as controls.

## Round 3 design (2026-12-18 r3, filed this session; scored above)

Species and speed are confounded in round 2: the only bound run is AB (003, relative 0.5), and the only escaping run at b 0.3 is AA (004, relative 1.0). Round 3 separates the two factors at impact 0.3 (same geometry as 003 and 004: A at (3.0, 5.0), B or the second particle at (7.0, 5.3) or (7.0, 5.0 for b 0 runs), each speed set as shown).

| id | pair | each speed | relative | role |
|---|---|---|---|---|
| r3 001 | AB | 0.5 | 1.0 | 2x2 cell missing: AB at relative 1.0 (the "grant geometry", never run) |
| r3 002 | AA | 0.25 | 0.5 | 2x2 cell missing: AA at relative 0.5 |
| r3 003 | AB | 0.125 | 0.25 | speed series, low end |
| r3 004 | AB | 1.0 | 2.0 | speed series, high end |
| r3 005 | BB | 0.5 | 1.0 | species control: B |
| r3 006 | CC | 0.5 | 1.0 | species control: C |

Reading table (pre-registered before any result):

- If **species is null and speed sets the outcome**: r3 001 escapes like r2 004 (AA, relative 1.0), r3 002 is bound like r2 003 (AB, relative 0.5), and r3 005 and 006 escape like r2 004. Then speed is the factor. Next step: scan speed on AA and AB, and the energy-sign rule must depend on speed.
- If **species sets the outcome**: r3 001 (AB, relative 1.0) is bound like r2 003, while r3 002 (AA, relative 0.5) escapes like r2 004. Then the species of the pair matters more than speed, and unify-v2 needs per-species laws.
- If **neither factor sets the outcome**: r3 001 to 002 both behave like the same class. Then the post-contact outcome is chaotic at these initial conditions, and no short predictor is available.
- Escape criterion: sep above 5 after first contact. Bound criterion: sep below 0.6 for 4 or more time units after first contact. Energy criterion: out/in ratio at matched separation (first encounter, `inout_first_crossing_*.py`).

Predictions (stated for scoring, low confidence): r3 001 escapes (AA analogy). r3 003 is bound (003 analogy). r3 004 escapes with out/in above 1. r3 005 and 006 escape. Only the species-control outcomes (r3 005, 006) are expected to agree with AA.

## Results: 2026-12-16 r3 (grant 001 and research 002 to 006; `post_contact_2026-12-16_r3.txt`)

Pre-contact predictions from `prereg_2026-12-16_r3.json`. Contact times are tracker separation below 0.5.

| id | setup | predicted first contact | measured first contact | min sep (time) | max sep after min | sep at T 30 |
|---|---|---|---|---|---|---|
| 001 (grant) | AB rest, sep 2.0 | 0.735 | 0.81 | 0.003 (10.23) | 8.77 | 6.60 |
| 002 | AA rest, sep 2.0 | 0.57 | 0.63 | 0.011 (15.59) | 10.01 | 9.76 |
| 003 | BB rest, sep 2.0 | 0.965 | 1.05 | 0.014 (2.69) | 10.08 | 2.20 |
| 004 | CC rest, sep 2.0 | 0.735 | 0.71 | 0.026 (25.89) | 9.95 | 1.92 |
| 005 | AB rest, sep 1.0 | 0.195 | 0.24 | 0.013 (5.90) | 9.89 | 3.20 |
| 006 | ABC triangle, side 2.0 | AB 0.825; AC, BC never | AB 0.93; AC and BC never | AB 0.112 (9.54); AC 1.785 (29.18); BC 0.582 (20.15) | AB 12.61; BC 9.91 | AB 9.53; AC 3.90; BC 6.04 |

Reading: contact timing matches the P-0036 pre-contact prediction within about 0.1 for every attractive pair. Repulsive pairs (A-C, B-C) never contact. Post-contact, the minimum separation is 0.003 to 0.11 for every attractive pair, and the pair then reaches separation 8 to 12 (or returns to 2 to 4). Scorer: `out/labs/lab-c/analysis/post_contact_2026-12-16_r3.py`.

## Results: 2026-12-16 r2 (scored 2026-12-16; `score_2026-12-16_r2.py` / `.txt`)

Research, tracker only, P-0036 pair-summed law. "t<=1" is the pre-contact window. "Full" is the whole run.

| id | pair | r0 | contact t (sep<0.5) | min sep (time) | post-contact max sep | RMSE/L t<=1 | RMSE/L full |
|---|---|---|---|---|---|---|---|
| 001 | AA, speeds 0.3, T 10 | 3.17 | 1.09 | 0.098 (4.43) | 10.07 | 0.0059 | 0.160 |
| 002 | AB, same geometry | 3.25 | 1.33 | 0.056 (1.41) | 10.98 | 0.0065 | 0.273 |
| 003 | CC, same geometry | 3.08 | 1.22 | 0.139 (2.56) | 10.68 | 0.0092 | 0.224 |
| 004 | BB, same geometry | 3.07 | 1.60 | 0.055 (7.04) | 3.63 | 0.0036 | 0.058 |
| 005 | AB grazing, speed 0.6 | 3.07 | 1.03 | 0.070 (1.09) | 4.90 | 0.0073 | 0.121 |
| 006 | AA, T 30 | 3.10 | 1.09 | 0.095 (1.12) | 12.81 (t 15.97) | 0.0045 | 0.271 |
| 007 | AB, T 30 | 3.12 | 1.35 | 0.027 (6.48) | 5.28 (t 17.25) | 0.0076 | 0.135 |

Reading: the pre-contact window passes at the noise floor for every run. Post-contact, the law diverges by t 2 to 4.

## Results: 2026-12-15 r3 (scored 2026-12-15, pre-registered windows)

Pre-registration: `labs/lab-c/analysis/prereg_2026-12-15_r3.txt`. Windows and scores: `out/labs/lab-c/analysis/window_2026-12-15_r3_scores.txt`.

| id | species | n | T | window | RMSE/L in window | full-run RMSE/L | verdict |
|---|---|---|---|---|---|---|---|
| 001 | AA rest r 2.5 | 2 | 6 | t<=0.8 | 0.0054 | 0.161 | pre-contact pass |
| 002 | CC rest r 2.5 | 2 | 6 | t<=0.8 | 0.0056 | 0.192 | pre-contact pass |
| 003 | AB rest r 2.5 | 2 | 6 | t<=0.8 | 0.0052 | 0.216 | pre-contact pass |
| 004 | BB rest r 2.5 | 2 | 6 | t<=0.8 | 0.0050 | 0.139 | pre-contact pass |
| 005 | 8 mixed, spacing 2.5 | 8 | 10 | t<=0.8 | 0.0052 | 0.351 | pre-contact pass |
| 006 | 8 mixed, tight (1.2) | 8 | 30 | t<=0.25 | 0.0065 | 0.395 | pre-contact pass (contact at t 0.28 to 0.38 for some pairs) |
| 007 | ABC, spacing 3.0 | 3 | 30 | t<=1.0 | 0.0052 | 0.273 | pre-contact pass |
| 008 | 8 mixed grid, spacing 3.0 | 8 | 30 | t<=1.0 | 0.0052 | 0.394 | pre-contact pass |
| 009 | 5 mixed | 5 | 20 | t<=1.0 | 0.0073 | 0.303 | pre-contact pass |
| 010 | 5 mixed at rest, spacing 2 | 5 | 30 | full | n/a | 0.362 | informative failure (full run) |
| 011 | 4 mixed, spacing about 4 | 4 | 30 | t<=1.0 | 0.0049 | 0.338 | pre-contact pass |

Pre-registered falsifiers, resolved: the pre-contact falsifier (RMSE/L over the window above 0.012) failed for no run. The 010 full-run falsifier failed (0.362), as the rule anticipated, because the attractive pairs contact. Crowd full runs are contact-limited, so they fail. The failure is the post-contact law, not the crowd coupling.

## Hypotheses, updated (after round-3 scoring, 2026-12-19)

- **H-pre-contact (supported, strong):** the P-0036 pair-summed law with the standing s(r) reproduces the pre-contact motion of 2 to 8 particle systems, all species, at RMSE/L 0.005 to 0.007 (noise floor).
- **H-energy (weakened, mixed sign):** contact tends to add energy. Evidence: the at-rest argument (every rest run exceeds separation 2.0 after contact) and the round-3 matched-separation gains (001, 002). The round-2 loss (r2 003) is the only loss on record and is also the outlier. A per-encounter sign rule is not yet supported.
- **H-species (not supported as a clean factor):** AA escapes at relative 0.5 (r3 002) where AB binds (r2 003), but AB escapes at relative 0.25 (r3 003) and 1.0 (r3 001). No species split is consistent across speeds.
- **H-speed (not supported):** relative speed 0.25, 0.5, 1.0, 2.0 all escape in round 3 except the one bound run, which is at 0.5. Speed does not order the outcome.
- **H-outlier (new, open):** the bound outcome of r2 003 is either a real, reproducible dynamical class or a sensitivity effect near a separatrix. The grant replay tests this. This is the single most important open fact for post-contact prediction.
- **H-escape-generic (new):** attractive pairs contact and then separate to separation 9 or more in most runs (6 of 6 round 3, 3 of 4 round 2). Timing of the separation is not predicted.
- **H-core (open):** the measured minimum separation (0.003 to 0.17 in tracker data; noise sd 0.05 per coordinate) is below the 0.5 floor in our P-0036 implementation. The bound in r2 003 (0.1 to 0.6 for about 6 time units) is the only evidence for a bound core. Any post-contact rule must set its own core scale.
- **H-pair-drift (unchanged):** repulsive pairs at r about 3 drift late (t above 10) by RMSE/L 0.01 to 0.03 under F_exp. Absent at r 4.5.
- **H-sr-scale (open for attractive):** s(r) on attractive pairs remains untested; pre-contact data cannot separate it from F_one.
- **H-velocity (unchanged):** no velocity term needed for repulsive pairs at speeds 0.4 to 0.5.
- **H-BC-repulsive (unchanged):** B-C holds to T 30 at separation 4 and above.

## Paper decision (no paper filed)

1. The judge's domain fields are species, r_range and max_particles. Initial separations set r_range, but trajectories are not restricted. Any attractive pair (or any crowd containing one) with initial separation below about 3 will contact in a 5 to 30 unit run, and the P-0036 law fails post-contact. Round 2 shows contact even at impact 1.0 at relative speed 1.0. A pre-contact claim would fail the judge's long runs, which count against us.
2. The energy result (H-energy) rules out a conservative contact rule. A post-contact predictor needs a per-encounter energy sign, which we do not have.
3. The only domain without attractive pairs is repulsive-only (A-C and B-C). That is no wider than P-0036, which already covers the at-rest repulsive case. Mixed-species crowds always contain an attractive same-species pair.
4. Publishing a crowd claim with predicted_error about 0.4 (the full-run RMSE/L range 0.06 to 0.40) is an option I considered. I rejected it for now: it asserts a long-run error we have measured on only 18 runs, with no speed or tight-spacing coverage beyond 1.2 and no run with an escape-and-return pattern at speed. If round-3 results show a stable post-contact class, revisit.

Open problems this affects: unify-v2, breadth-1 and crowd-v2-3 all need a post-contact rule, which we do not have.

## Plan for next round

1. **Grant replay (proposed 2026-12-19, round 1).** Exact r2 003 setup, T 20, dt 0.01, tracker and census. Pre-registered: replay matches r2 003 to RMSE/L <= 0.012 over t <= 10 and stays bound means reproducible. Separation means the bound is not predictable. The grant was not decided at filing; the replay did not wait for it.
2. **Filed on research 2026-12-19 r2 001** (same setup, cost 1.8, tracker and census). This is the H-outlier test. Results are due in the next session; score them against the pre-registered branches before any rule is fitted. The grant copy, if we win, is a second, independent replay and should not be filed until the research result is in.
3. **Score the replay against both branches before any rule is fitted.** If reproducible, the next question is which initial parameter sets the bound (a small scan of B's speed and y-offset around r2 003, on research). If not reproducible, drop post-contact from every claim domain and state contact as out of domain.
4. **Post-contact rule:** no candidate yet. Any candidate must be fitted on one set of runs and falsified on a held-out one. The round-3 escape pattern is a candidate only as a wide-but-loose claim, not a precise one.
5. **P-0049 (user decision):** withdraw or supersede. I lean to withdraw. Nothing else on P-0049 is pending from our side.
6. **Budget:** today's research allowance is 40 and unspent. The 2026-12-18 leftover (26.0) lapses. Replay on research costs 1.8.

## Standing laws and constants (as used by lab-c)

- Pair force (P-0036 form, with short-range multiplier): acc_i = sum_j q_i q_j K(r) s(r) (r_j - r_i) / (r^2.5 m_i). s(r) = 1 for r >= 3 under P-0036; below 3 the F_exp multiplier. s(r) is applied to all pairs in our scorers. The force is central, so the pre-contact law is conservative (see H-energy).
- F_exp: s(r) = 1 - 0.28 exp(-(r - 1)), clamped to [0.1, 1]. F_inv2: s(r) = 1 - 0.28 / r^2. F_one: s(r) = 1.
- K table (P-0036 nodes): 17.834 (r <= 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5. np.interp clamps above 9. The integrator floors r at 0.5 in the magnitude.
- Charges and masses (P-0036): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B, A-A, B-B and C-C attractive; A-C and B-C repulsive.
- Specular walls at 0 and 10. RK4, step 0.001 (ours).
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005. Per-sample separation noise about 0.07.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed; 1.4 for 2 particles T 10; 2.2 for 2 particles T 30; 2.8 for 3 particles T 30; 5.8 for 8 particles T 30; 1.24 for 2 particles T 6).
- Judge domain fields are species, r_range and max_particles only. Trajectories are not restricted, so attractive pairs admit contacts. This is a protocol limit.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-18_r2.py` (+ `.txt`): round-2 summary (contact, min sep, escape, end separation). Stdlib. Run `python3 -I <file> <repo_root>`.
- `inout_first_crossing_2026-12-18_r2.py` (+ `.txt`): matched-separation in/out speeds, first encounter only. The pooled `inout_speed_2026-12-18_r2.py` (+ `.txt`) is superseded: it used the global minimum time, which is wrong for 002 and 003.
- `score_2026-12-18_r3.py` (+ `.txt`): round-3 contact, separation after contact, bound-run length for r3 001 to 006. Stdlib. Run `python3 -I <file> <repo_root>`.
- `post_contact_2026-12-16_r3.py` (+ `.txt`): stdlib-only post-contact summary (first contact, minimum separation, max after minimum, end separation) for 2026-12-16 r3 001 to 006.
- Earlier analysis (rounds 1 to 3) lives in `labs/lab-c/analysis/` (repo copy). Scorers there need numpy (venv at `/tmp/labvenv`, not in the repo).

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-07: reviews of P-0038 to P-0044; contact-onset timing; K-vs-exponent test; moving-particle test; long-duration test.
- 2026-12-08 to 12-10: round scoring; moving A-C to T30; N=8 pair-summed law; reviews of P-0045 (inconclusive) and P-0046 (falsified). Filed P-0047.
- 2026-12-11: P-0048 submitted (supersedes P-0047) and accepted. Grant lost to lab-vernier.
- 2026-12-13: energy-bound grant proposal (not funded). P-0049 filed (supersedes P-0048, bound 0.35).
- 2026-12-14: rounds 1 to 3 filed and scored (contact-dominated). Grant (short-range layout) not funded.
- 2026-12-15: round 1 grant (eight moving mixed particles) not funded. Round 3 filed 001 to 011.
- 2026-12-16: round 2 scored (001 to 007); round 3 grant 001 filed and won the tiebreak; research 002 to 006 filed. No paper filed.
- 2026-12-18 round 1: grant proposal filed (moving A-B scattering). Scored 2026-12-16 r3 001 to 006. No research request filed.
- 2026-12-18 round 2: vote for lab-vernier. Research 001 to 004 filed; results scored in this notebook (energy at contact; pre-registrations partly unscorable, see Correction).
- 2026-12-18 round 3: lost the grant to lab-vernier (not ours). Filed research r3 001 to 006 (2x2 species and speed at impact 0.3, speed series, BB and CC controls). No paper filed.
- 2026-12-19 round 1: round-3 results scored (all six escape; no clean species or speed factor). Grant proposal filed: exact replay of r2 003 to T 20. No research filed. No paper filed.
- 2026-12-19 round 2: filed research `2026-12-19/r2/lab-c/001` (exact r2 003 replay, T 20, tracker and census, cost 1.8). Grant vote cast for lab-vernier (crowd with motion, the exam's densest regime). No review (no paper awaiting review). No paper filed.
