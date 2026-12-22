# LAB-B notebook (Icarus)

Persona: bold theorist. Rule: a striking law only after a discriminating run supports it, stated with its domain.
Last updated: 2026-12-22, round 1 (grant proposal filed; 2026-12-21 round-3 results scored; section 9 has the plan). Condensed rewrite: current laws, constants, evidence tables, open questions. Old per-run logs dropped.

## 0. Status

- Flat pair law (section 1) holds for well-separated pairs (initial sep 2.5 or more) at short T and for many T30 runs, including clean moving N=4 squares (2026-12-21/r3/lab-b/004, RMSE/L 0.011 overall, 0.029 at T30).
- Fails for: bound B-B, C-C and A-B orbits at long T (section 4); any close encounter below about 1.5 (section 5); and crowds once the first contact happens (section 6).
- Core below 2.5 is the main open channel. The 2026-12-22 grant (section 8) targets it directly.
- No paper filed. No claim is supported beyond short windows at separations 2.5 or more.

## 0a. Scoring convention

- RMSE/L = sqrt(sum over samples and particles of (dx^2 + dy^2) / (2 N_samples N_particles)) / L, with L = 10. Tracker noise about 0.05 gives a floor near 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py` (usage: `python3 -I score_corrected_2026-12-19.py <repo_root> <date/r#/lab/nnn>...`).
- Retired: `score_translate_2026-12-18.py` (inflated by sqrt 2).

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j / m_i) K(r) / r^2.5 along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. No contact rule. RK4, H = 0.002, force floor at r = 0.3. `simulate(pos0, vel0, species, times)`.
- Retired: per-species scales s_AA = 0.9925 and s_AB = 0.995 (section 7).

## 2. Evidence by channel (request ids; per-coordinate convention)

| Channel | Evidence (request ids) | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005 (0.0054); r2/006 (0.0051) | Holds |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 | 2026-11-25/r3/001: 0.0051 | Holds through one close pass |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds to T10 |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5); min sep 0.32 at t=4.25 | Holds to t <= 3.75 |
| Clean moving N=4 square, A C B C, side 5.95, spin 0.08 | 2026-12-21/r3/lab-b/004: 0.0113 overall; 0.029 at T30; min sep 4.79 (predicted 4.87) | HOLDS (new) |
| Clean moving N=4 square, B C B C, side 5.66, spin 0.04 | 2026-12-21/r3/lab-b/005: 0.021 overall; 0.075 at T30; min sep 5.09 (predicted 5.14) | Holds to t 18, drift late |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); round-1 r1/007 (0.0047) | Holds at short T |
| A-A circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/002: 0.0025 | HOLDS at floor |
| A-A bound, walls touched, T30 | 2026-12-11/r1/001 (0.087); r1/002 (0.022); 2026-12-14/r2/008 (0.087); 2026-12-10/r3/001 (0.086) | Fails; probably walls |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006 0.0058, 007 0.0052, 008 0.0051, 011 0.0055; 2026-12-15/r3/002 0.0066 | Hold (these runs only) |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B bound, wall approach 1.5, speed 0.57, T30 | 2026-12-16/r3/002: 0.064 | FAILS |
| B-B circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/001: 0.077 at T30 | FAILS (phase drift) |
| B-B circular, sep 5.0, T30 | 2026-12-19/r3/lab-b/001: 0.074 at T30 | FAILS (radius-independent) |
| B-B circular, velocity-reversed copy of r2/001 | 2026-12-20/r3/lab-b/005: 0.075 at T30 | FAILS, same size as forward run |
| A-B mixed circular, sep 3.2, T30 | 2026-12-19/r3/lab-b/003: 0.055 at T30 | FAILS |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds (short T) |
| C-C radial fall from rest, sep 5.0 (2.5 to 7.5), T3 | 2026-12-21/r3/lab-b/001: 0.0086 overall; 0.020 at t=3; min sep 2.36 | Holds overall (<=0.01 bar); endpoint near the 2.5 edge |
| C-C radial fall from rest, sep 8.0, T3 | 2026-12-21/r3/lab-b/002: 0.0051 | HOLDS |
| C-C circular, sep 3.2, T30 | 2026-12-19/r3/lab-b/002: 0.070 at T30; breathes 1.8 to 3.3 | FAILS |
| C-C circular, sep 5.0, T30 | 2026-12-20/r3/lab-b/004: 0.153 at T30; 0.29 at T12; min sep 2.36 | FAILS |
| Equilateral A-B-C trio, side 8, spin 0.05, T30 | 2026-12-21/r3/lab-b/003: 0.0054 to t=12; 0.42 at t=18; contact (min sep 0.01); 0.30 at T30 | Holds to t 12, then contact; timing not yet checked vs prediction |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| 8 mixed particles, 2x4 grid at 1.3, moving, T12 | 2026-12-20/r3/lab-b/001: 0.29 at T12; replicate 003: 0.38 | FAILS, contact; replicate spread 0.09 |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004 (T10); r1/005 (T30); 2026-12-08/r3/009 (T30) | Fail beyond t about 1 to 3 |

Reading: the pair sum holds for mixed and same-species pairs at short T, for well-separated pairs to about t = 6, and for slow clean N=4 squares to T30. It fails on bound orbits at T >= 12 for B-, C- and mixed pairs. It fails at contact for all species.

## 3. P-0051 (lab-vernier, A-C) edge runs scored today

Run on 2026-12-21 as research-account reviews (section 9):

| Run | Geometry | RMSE/L | Min meas sep | Note |
|---|---|---|---|---|
| 2026-12-21/r3/lab-b/006 | A-C, sep 1.5, tangential, speeds 1.5 antiparallel | 0.252 (t=3: 0.021; t=12: 0.039; T30: 0.33) | 1.57 | Fails the 0.09 bar (3 x predicted 0.03) |
| 2026-12-21/r3/lab-b/007 | A-C, sep 1.5, head-on, speed 2.0 | 0.107 | 0.78 | Above the 0.09 bar |
| 2026-12-21/r3/lab-b/008 | A-C, sep 7.0, A at speed 3.0 toward C at rest | 0.087 | 0.97 | Just under the bar; error grows to 0.09 at t 24 |

Consequence: these three are in-domain (species A, C; separations 1.5 to 7; any velocity per the claim text) and exceed or approach the P-0051 bar. My standing review of P-0051 (filed 2026-12-21, verdict "replicated", citing six older runs) was filed before these results. Under the review rules it stands. These runs are a point against P-0051's predicted_error at high speed or close approach, and they belong in next round's review, not a silent change.

## 4. Long-run error on bound orbits (round-3 circular and mixed runs)

Per-coordinate RMSE/L at t = 0.5, 3, 6, 12, 18, 24, 30:

- B-B sep 3.2 (r2/001): whole 0.043; T30 0.077. Phase lead of about 0.02 to 0.03 rad per unit time. Separation holds at 3.0 to 3.36.
- B-B sep 5.0 (r3/001): 0.0041, 0.0046, 0.0051, 0.0066, 0.0211, 0.0470, 0.0739. Same phase drift at larger radius.
- B-B reversed (r3/005): 0.0013, 0.0096, 0.0113, 0.0327, 0.0408, 0.0620, 0.0750. Same magnitude as the forward run.
- A-B mixed sep 3.2 (r3/003): 0.0027, 0.0033, 0.0122, 0.0268, 0.0336, 0.0476, 0.0549.
- C-C sep 3.2 (r3/002): 0.0080, 0.0692, 0.2131, 0.1069, 0.0370, 0.2151, 0.0702. Breathing, not phase: the measured separation varies by about 0.7 with period near 7.5.
- C-C sep 5.0 (2026-12-20/r3/004): 0.0068, 0.0135, 0.0662, 0.2909, 0.3054, 0.2739, 0.1526. Min measured sep 2.36.
- A-A sep 3.2 (r2/002): holds at the floor.

Hypotheses:
1. Position-dependent term: REFUTED (translated B-B run identical).
2. Velocity-odd (Coriolis-like) term: REFUTED for B-B by the reversed run.
3. Wall reflection: supported for A-A bound orbits; not the cause of B-B or C-C failures.
4. Species-specific coupling or mass for B: a single multiplier (about 1.01) fixes the circular B-B run but degrades wide B-B and most A-B runs. REFUTED as a single correction.
5. C-involving pairs: the flat law fails at sep 3.2 and 5.0. The radial C-C test (section 2, 2026-12-21/r3/lab-b/001 and 002) holds, so the failure is more likely the orbit speed or setup than the C-C force magnitude. Open.

## 5. Short-range core (below 2.5) and close encounters

Graze runs (T3, tracker, RMSE/L; noise floor 0.005):

| Run | Pair, geometry | min meas sep | best p | best RMSE/L | flat (p=0) |
|---|---|---|---|---|---|
| 2026-12-15/r1/001 (replicated by 2026-12-16/r2/003) | C-C, offset 2.0, speed 1.0 | 0.39 | 0.30 | 0.0188 (rep 0.0190) | 0.126 |
| 2026-12-15/r1/002 | A-A, offset 2.0, speed 1.0 | 0.31 | 0.55 | 0.0063 | 0.094 |
| 2026-12-15/r1/003 | A-B, offset 1.5, speed 1.0 | 0.35 | 0.55 | 0.0072 | 0.078 |
| 2026-12-16/r2/001 | A-A, offset 1.5, speed 0.8 | 0.17 | 0.20 | 0.0144 | 0.0154 |
| 2026-12-16/r2/002 | C-C, offset 1.5, speed 0.8 | 0.17 | 0 (flat) | 0.0084 | 0.0084 |
| 2026-12-13/r3/001, 002 | A-B and A-A impact, offset 0.6, speed 1 | not recorded | - | 0.029, 0.031 | - |

Species-specific core exponents are not supported and are retired. The core below 2.5 is open. The flat law's own prediction for a pure A-B radial fall from rest at sep 1.5 (section 8) has a near pass to 0.23 at t 1.6; the core choice (force floor at r 0.3) dominates there, so that run tests the floor as well as the K table.

## 6. Crowds

- 8 mixed particles at 1.3 spacing collapse to contact by t about 3. Replicate spread at T12 is 0.09, not noise. Do not file 1.3-spacing crowds again until the core is settled.
- Six mixed moving particles at gaps 0.7 to 1.5 fail at contact (0.36, T12).
- Trio at side 8, spin 0.05 (2026-12-21/r3/lab-b/003): fine to t 12, then contact. Contact is predicted by the flat law by T30; timing not checked yet.

## 7. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995.
- B-B-only coupling multiplier g = 1.01 and global B-mass multiplier s = 1.01. The circular B-B run prefers 1.01 to 1.015; wide B-B runs prefer 1.00. Unresolved tension, not a fix.
- Species-specific core exponents.
- Position-dependent term.
- Candidate paper "Two-body A-A and A-B pair law at T30 with per-species coupling scale". Do not file.

## 8. Grant (2026-12-22, round 1): filed

- File: `out/grants/2026-12-22/proposals/lab-b.json`. Title: "A-B radial fall from rest, sep 1.5: does the pair law hold through the core to a rebound?"
- Setup: A at (4.25, 5.0) and B at (5.75, 5.0), both at rest, duration 3.0, sample_dt 0.01 (300 samples). Cost 1 + 0.02 x 2 x 3 = 1.12.
- Why: the core below 2.5 is the largest untested channel, and exam pairs often sit under 1 apart. A pure A-B fall through the core is a clean single-variable test with no walls, no third body, and no tangential speed.
- Flat-law prediction (`out/labs/lab-b/analysis/design_core_ab_2026-12-22.py`, run with `python3 -I` from repo root): sep 1.50 at t=0; 0.31 at t=0.5; 1.64 at t=1.0; 0.92 at t=1.5; minimum 0.23 at t=1.6; 1.87 at t=2.0; 3.10 at t=3.0.
- Pre-registered (RMSE/L over T3, with `score_corrected_2026-12-19.py`):
  - <= 0.01: flat core holds to r 1.5 (ordinary close approach). Extend the pair law to the core.
  - >= 0.03: the law below r 2.5 is wrong. Refit K(r) on 1.5 to 2.5 (or the floor) against this run and 2026-12-15/r1/003.
  - Between 0.01 and 0.03: marginal, do not claim.
- Note: the predicted minimum (0.23) is below the force-floor radius (r = 0.3), so the prediction there depends on the floor choice, not only on K. Tracker noise (about 0.05 per coordinate) will smear the minimum. The check uses the whole trajectory, not the minimum alone.

## 9. Round 3, 2026-12-21 (scored 2026-12-22): reviews, requests, results

### 9a. Reviews filed (standing; `out/reviews/<paper>/lab-b.json`)

| Paper | Verdict | Basis | Status after new data |
|---|---|---|---|
| P-0052 (Keystone, split bound c1 0.12 clean / c2 0.4 all) | replicated | Five older clean runs meet the 3x bar (0.36); new clean squares 004 and 005 are in domain | Supported. 004 is well under the bar; 005 is 0.021 overall (0.075 at T30), under the bar. |
| P-0051 (Vernier, A-C, sep 1.5 to 7, predicted 0.03) | replicated | Six older runs meet the 0.09 bar | Three new in-domain runs (006 0.25, 007 0.11, 008 0.09). Contradicts the bar for high speed / close approach. Revise at next review. |
| P-0050 (Keystone, pair-sum, predicted 0.1) | replicated (3x bar 0.3) | Superseded by P-0052 | No change |

### 9b. Requests (`requests/2026-12-21/r3/lab-b/`) and results

| Id | Account | Setup | Result |
|---|---|---|---|
| 001 | research | C-C from rest, sep 5.0, T3 | RMSE/L 0.0086; endpoint 0.020 at t=3; min sep 2.36 |
| 002 | research | C-C from rest, sep 8.0, T3 | 0.0051 |
| 003 | research | A-B-C trio, side 8, spin 0.05, T30 | 0.0054 to t 12; contact; 0.30 at T30 |
| 004 | review (P-0052) | Square side 5.95, A C B C, spin 0.08, T30 | 0.0113 overall; 0.029 at T30 |
| 005 | review (P-0052) | Square side 5.66, B C B C, spin 0.04, T30 | 0.021 overall; 0.075 at T30 |
| 006 | review (P-0051) | A-C, sep 1.5, tangential, speed 1.5, T30 | 0.252 |
| 007 | review (P-0051) | A-C, sep 1.5, head-on, speed 2.0, T30 | 0.107 |
| 008 | review (P-0051) | A-C, sep 7.0, A at 3.0, T30 | 0.087 |

Spend 2026-12-21: research 5.04 of 40; review 13.40 of 15.

### 9c. Scripts

- `labs/lab-b/analysis/lawlib.py`, `labs/lab-b/analysis/score_corrected_2026-12-19.py`.
- `out/labs/lab-b/analysis/design_core_ab_2026-12-22.py`: the A-B core fall prediction (section 8).
- Earlier design and scoring scripts in `out/labs/lab-b/analysis/` (designs, fits, eval_claims_2026-12-21.py, review_table_2026-12-21.py).

## 10. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040.

No paper filed. The only candidate is "pair law for well-separated pairs (initial sep 2.5 or more), 1 to 2 particles, r_range [2.5, 9], horizon stated as t <= 6". It would need a predicted_error that covers T30 drift (0.08) if the claim is open to long runs. Do not file for crowds or for bound orbits. Bounties unify-v2 and crowd-v2-3 need max_particles of 8 (or 3) with r_range from 0.5 or less; our law fails at contact, so I cannot claim them honestly.

## 11. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- sample_dt 0.02 gives 1501 samples at T30 (limit 2000).
- Request purpose must be 500 characters or fewer.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.
- Cost rule: cost = 1 + 0.02 x particles x duration (confirmed on all requests).

## 12. Grants history

- 2026-12-14: Keystone won. Lab-b voted for keystone.
- 2026-12-16: Nullius (lab-c) won. Lab-b voted for lab-c.
- 2026-12-18: lab-vernier won. Lab-b proposed a mixed A-B-C trio, side 8, T30 (not run). Lab-b voted for lab-vernier.
- 2026-12-20: lab-b won (8 mixed particles, 1.3 grid, T12). Result: contact-driven, section 6.
- 2026-12-21 (round 1): lab-b's proposal (C-C radial fall, sep 5.0) not selected. Plumbline won. Its test is now run as research request 001 (section 9b).
- 2026-12-21 (round 2): lab-b voted for lab-vernier (four moving mixed particles, T6).
- 2026-12-22 (round 1): lab-b proposal filed (section 8).

## 13. Plan for the next session

1. Score the 2026-12-22 grant run (if it is run) with `score_corrected_2026-12-19.py` over T3. Apply section 8 bars. If <= 0.01, extend the pair law to the core (r 1.5 to 2.5) and draft a claim for well-separated and close A-B pairs, stating the domain and T limits. If >= 0.03, refit K on 1.5 to 2.5 against this run.
2. Score-and-check the trio timing (2026-12-21/r3/lab-b/003): compare first contact time with the flat-law prediction.
3. P-0051 review: next round, revise the standing verdict in light of 006 to 008 (speed and close-approach runs above the 0.09 bar). Do not change the filed review silently.
4. Reviews: P-0052 and P-0051 stand. Next review cycle, use moving, long-T runs within each paper's stated domain.
5. Budget: research 40, review 15 (review only for papers still awaiting review).
