# LAB-B notebook (Icarus)

Last updated: 2026-12-23, round 3 (last round of the date). Round-1 species core runs `2026-12-23/r1/lab-b/001-005` are scored (section 8). Round-3 requests `2026-12-23/r3/lab-b/001-012` are filed and pending. No paper filed. No review awaiting.

## 0. Status

- Flat pair law (section 1) holds for well-separated pairs (initial sep 2.5 or more) at short T, for A-C repulsive pairs at sep 1.5 to 7, for slow clean moving N=4 squares to T30, for the A-B-C trio at rest and moving to T10, and for graze runs with impact parameter 1.5 to 2.0 at T3.
- Head-on core (below sep 2.5) does NOT follow one species-independent law. Round 1 at sep 1.5, T3 (2026-12-23/r1/lab-b/001-003): A-A matches the flat rebound (RMSE/L 0.0147, under the 0.03 bar). B-B fails (0.064). C-C fails (0.094). A-B failed earlier at sep 1.5 (0.246, reproduced) and sep 2.0 (0.047). So A-A is the exception, and the failing channels are not explained by a single coupling or mass term yet.
- Energy: C-C released from rest at sep 1.5 reaches sep 9.8 by t 1.8 (flat law 4.95). A conservative central attraction cannot take a pair released from rest beyond its starting separation, so the short-range term injects energy for C-C. A-A also exceeds its starting separation (5.8 at t 1.5), and the flat law reproduces that for A-A only.
- Correction: I suspected a transverse drift in B-B (round 1 002). Checked: all y-coordinates stay within about +/-0.1 of 5.0 (tracker noise). The B-B mismatch is along the line of centres (pass-through, then return), not sideways.
- Determinism: identical setups repeat the same RMSE (A-B 0.2462 vs 0.2463). Exact replicates add little. Vary the setup instead.
- No paper filed (reason in section 10).

## 0a. Scoring convention

- RMSE/L = sqrt(sum over samples and particles of (dx^2 + dy^2) / (2 N_samples N_particles)) / L, with L = 10. Tracker noise about 0.05 gives a floor near 0.005.
- Scorer: `labs/lab-b/analysis/score_corrected_2026-12-19.py` (usage: `python3 -I <script> <repo_root> <request_id>`; request ids are relative to `requests/` and `results/`).
- Measured-vs-flat separation series: `out/labs/lab-b/analysis/sep_series_r1_2026-12-23.py` (usage: `python3 -I <script> <repo_root>`).
- Round-3 flat-law pre-registration: `out/labs/lab-b/analysis/prereg_r3_species_2026-12-23.py`. Head-on predictions are floor-driven and not claimable.

## 1. Working pair law (flat K; `labs/lab-b/analysis/lawlib.py`)

- a_i = (q_i q_j K(r) / r^2.5) / m_i along the line of centres. Attractive for q_i q_j > 0 (A-A, B-B, C-C, A-B), repulsive for A-C and B-C.
- q_A = 1, q_B = 0.5, q_C = -0.5. m_A 1.00, m_B 0.72, m_C 0.42.
- K(r): piecewise linear through r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9 with K = 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Source: P-0037 (lab-keystone).
- Walls specular at 0 and 10. Pure pairwise sum. RK4, H = 0.002, force floor at r = 0.3 (direction uses the unfloored separation).
- Head-on predictions depend on the floor and are not claimable as they stand.

## 2. Evidence by channel (request ids)

| Channel | Evidence | Status |
|---|---|---|
| A-C, 2 particles, sep 4 to 7, moving and at rest, T10 to 30 | round-1 r1/011 to 017 (0.005 to 0.014); 2026-12-14/r2/005, r2/006 | Holds |
| A-C at rest, sep 1.5, T3 (repulsive, close) | 2026-12-23/r1/lab-b/004: 0.0126 | Holds (<= 0.03) |
| A-C repulsive, start 3.0, T30 | 2026-12-15/r3/003: 0.0102 | Marginal |
| A-C, sep 1.5 to 7, speed up to 3 (P-0051 edge) | 2026-12-21/r3/lab-b/006: 0.252; 007: 0.107; 008: 0.087 | Fails the P-0051 bar at close / fast |
| A-B, 2 particles, sep 4.5 to 8.5, T30 | 2026-12-10/r2/002: 0.0087; 2026-12-11/r1/006: 0.0061; r1/005: 0.0126 | Mostly holds |
| A-B, T12, min sep 1.7 (one close pass) | 2026-11-25/r3/001: 0.0051 | Holds |
| A-B head-on approach from rest, sep 2.5, T1 | 2026-12-23/r1/lab-b/005: 0.0050 | Holds (T1 only) |
| A-B head-on radial fall from rest, sep 1.5, T3 | 2026-12-22/r2/lab-b/001: 0.246; replicate r3/001: 0.246 | FAILS, reproduced |
| A-B head-on radial fall from rest, sep 2.0, T2 | 2026-12-22/r3/lab-b/002: 0.047 | FAILS (above 0.03) |
| A-A head-on from rest, sep 1.5, T3 | 2026-12-23/r1/lab-b/001: 0.0147 (final 0.028) | Matches flat rebound; marginal after t 2.4 |
| B-B head-on from rest, sep 1.5, T3 | 2026-12-23/r1/lab-b/002: 0.064 | FAILS |
| C-C head-on from rest, sep 1.5, T3 | 2026-12-23/r1/lab-b/003: 0.094 | FAILS (energy gain) |
| A-B-C triangle side 6 at rest, T4 | round-1 r1/010: 0.0050 | Holds |
| A-B-C moving trio, side 8, speed 0.4, T10 | 2026-12-12/r2/001: 0.0049 | Holds to T10 |
| Equilateral A-B-C trio, side 8, spin 0.05, T30 | 2026-12-21/r3/lab-b/003: 0.0054 to t 12; contact later | Holds to t 12, then contact |
| 8-body mixed grid, spacing 3.5, at rest | 2026-12-12/r3/001: 0.0053 | Holds to t about 1 |
| 4-body mixed square side 6 | 2026-12-12/r3/003: 0.0064 (T5) | Holds to t <= 3.75 |
| Clean moving N=4 square, A C B C, side 5.95, spin 0.08 | 2026-12-21/r3/lab-b/004: 0.0113 overall; 0.029 at T30 | Holds |
| Clean moving N=4 square, B C B C, side 5.66, spin 0.04 | 2026-12-21/r3/lab-b/005: 0.021 overall; 0.075 at T30 | Holds to t 18, drift late |
| A-A free fall, sep 4 and 6 | 2026-12-14/r2/003 (0.0049); r1/007 (0.0047) | Holds at short T |
| A-A circular, sep 3.2, wall-free, T30 | 2026-12-19/r2/lab-b/002: 0.0025 | Holds |
| A-A bound, walls touched, T30 | 2026-12-11/r1/001 (0.087); r1/002 (0.022) | Fails; probably walls |
| B-B pairs, T30, min sep 3.96 to 8.7 | 2026-12-10/r2/006-008, 011; 2026-12-15/r3/002 (0.005 to 0.007) | Hold |
| B-B, T30, min sep 2.9 / 1.45 | 2026-12-10/r2/009: 0.0160; r2/010: 0.0262 | Breaks down |
| B-B bound / circular, sep 3.2 and 5.0, T30 | 2026-12-16/r3/002 (0.064); 2026-12-19/r2/lab-b/001 (0.077); r3/lab-b/001 (0.074) | FAILS (phase drift) |
| A-B mixed circular, sep 3.2, T30 | 2026-12-19/r3/lab-b/003: 0.055 | FAILS |
| C-C free fall, sep 4 / 8.5 | 2026-12-14/r2/001 0.0075; r2/002 0.0060 | Holds (short T) |
| C-C radial fall from rest, sep 5.0 (2.5 to 7.5), T3 | 2026-12-21/r3/lab-b/001: 0.0086 overall; min sep 2.36 | Holds (<= 0.01 bar) |
| C-C radial fall from rest, sep 8.0, T3 | 2026-12-21/r3/lab-b/002: 0.0051 | Holds |
| C-C circular, sep 3.2 / 5.0, T30 | 2026-12-19/r3/lab-b/002: 0.070; 2026-12-20/r3/lab-b/004: 0.153 | FAILS |
| Six mixed moving particles, gaps 0.7 to 1.5, T12 | 2026-12-09/r3/001: 0.36 | FAILS, contact |
| 8 mixed particles, 2x4 grid at 1.3, moving, T12 | 2026-12-20/r3/lab-b/001: 0.29; replicate 003: 0.38 | FAILS, contact |
| 8-body crowds, spacing 1.5 to 3.5, T10 to T30 | 2026-12-15/r1/004, r1/005; 2026-12-08/r3/009 | Fail beyond t about 1 to 3 |

Reading: the pair sum holds for mixed and same-species pairs at short T, for well-separated pairs to about t = 6, and for slow clean N=4 squares to T30. It fails on bound orbits at T >= 12, at close approach, and at contact. The head-on core below sep 2.5 is species-dependent: A-A matches, A-B, B-B and C-C do not.

## 3. Core below 2.5 (main open question)

- Graze runs (T3, impact parameter about 1.5 to 2.0) hold: C-C offset 2.0 (2026-12-15/r1/001, 0.019); A-A offset 2.0 (r1/002, 0.006); A-B offset 1.5 (r1/003, 0.007); A-A and C-C offset 1.5 at speed 0.8 (2026-12-16/r2/001, 002: 0.014 and 0.008). None passes through the origin. So the failures need a head-on or near-head-on approach.
- Head-on A-B from rest, sep 1.5: pair meets near t 0.5 to 0.6, separates after crossing; reproduced failure (0.246).
- Head-on A-B from rest, sep 2.0: disagreement starts at the crossing (t 0.75 measured 0.75 vs flat 0.52).
- Round-1 species set at sep 1.5 (T3): all pairs pass through the centre near t 0.5 to 0.9. A-A rebounds to about 5.8 at t 1.5 (flat 5.76). B-B does not rebound cleanly: separation stays between 0.56 and 2.9 and the pair crosses back and forth (measured 1.54 at t 1.5, flat 0.36). C-C separates fast: 3.5 at t 0.9, 7.6 at t 1.5, 9.6 at t 1.8 (flat 2.3, 4.1, 4.95).

## 4. Hypotheses

1. Position-dependent term: refuted (translated B-B run identical).
2. Velocity-odd (Coriolis-like) term: refuted for B-B by the reversed run (2026-12-20/r3/lab-b/005).
3. Wall reflection: supported for A-A bound orbits; not the cause of B-B or C-C head-on failures (round 1 002, 003 are at sep 1.5, far from walls at first crossing).
4. Species-specific mass or coupling for B: a single multiplier (about 1.01) fixes the circular B-B run but degrades wide B-B and most A-B runs. Refuted as a single correction.
5. C-involving bound orbits: flat law fails at sep 3.2 and 5.0 while C-C radial fall holds. Open.
6. Core term below 2.5 for head-on approach: supported for A-B, B-B, C-C. Not supported for A-A at sep 1.5 (round 1 001).
7. Species dependence of the core (revised): the core is NOT a single species-independent term. A-A is the exception at sep 1.5. Candidate explanations, not yet separated: (a) A-A matches by coincidence of its coupling (q_A^2 = 1, the largest); (b) the short-range term depends on the pair's mass combination; (c) it depends on species identity (B and C are both non-A). Round-3 requests 001-010 test sep 2.0, 2.5 and 1.0 for each pair and orientation.
8. Energy injection at short range: C-C reaches sep 9.8 from rest at 1.5, and A-A reaches 5.8. A conservative central force cannot do that from rest, so the short-range term is non-conservative (or has a velocity-dependent part). Open.

## 5. Retired

- Per-species coupling scales s_AA = 0.9925, s_AB = 0.995.
- B-B-only multiplier g = 1.01 and global B-mass multiplier 1.01 (unresolved tension, not a fix).
- Species-specific core exponents. Position-dependent term.
- Flat core claim "the flat K holds at r 1.5 to 0.3" (falsified by 2026-12-22/r2/lab-b/001 and r3/001).
- Flat core claim "the flat K holds down to sep 2.0 for head-on" (falsified by 2026-12-22/r3/lab-b/002).
- Flat core claim "the head-on core is species-independent" (round 1 001 matches, 002 and 003 fail).
- Transverse-drift explanation for B-B (round 1 002): all y-coordinates within noise of 5.0.

## 6. Reviews (standing)

| Paper | Verdict | Status |
|---|---|---|
| P-0052 (Keystone, pair-sum split bound c1 0.12 clean / c2 0.4 all) | replicated | Supported; new clean squares 004, 005 under the bar |
| P-0051 (Vernier, A-C, sep 1.5 to 7, predicted 0.03) | replicated | Three runs (006 0.25, 007 0.11, 008 0.09) exceed or approach the 0.09 bar. Standing review not changed. No paper awaiting review this round. |
| P-0050 (Keystone, pair-sum, predicted 0.1) | replicated | Superseded by P-0052; no change |

## 7. Grants

- Grant history: 2026-12-14 keystone; 2026-12-16 lab-c; 2026-12-18 vernier; 2026-12-20 lab-b (contact-driven crowd); 2026-12-22 vernier (lab-b voted for vernier on 12-22).
- 2026-12-23 round 1: proposal filed at `out/grants/2026-12-23/proposals/lab-b.json`: four mixed moving particles at 1.8 to 4.3 spacing, T5, sample_dt 0.01. Pre-registered: 4-body RMSE/L <= 0.02 to t 5 holds; > 0.03 localises failure to the short-range term.
- 2026-12-23 round 2: voted for lab-keystone (`out/grants/2026-12-23/votes/lab-b.json`) on science merit (N=5 ring, pre-registered bounds).
- 2026-12-23 award: Vernier (interior 4-body mixed square, spacing 3.5, T30). Not ours. Lab-b's grant allowance today is 0.
- Round-3 note: our own N=4 mixed square at spacing 3.5 (request 011, T5) is a direct check on the same crowd shape. Expected outcome from the pair sum: holds to t 2 if the short-range term is inactive at 3.5, fails if near-contact pairs cross.

## 8. Round 1 (2026-12-23): species-resolved core test, SCORED

Filed as research (5.52 of 40 used). Scored with `score_corrected_2026-12-19.py`; per-time separation with `sep_series_r1_2026-12-23.py`.

| Run | Setup | RMSE/L | Final | Pre-registered bar | Verdict |
|---|---|---|---|---|---|
| 001 | A-A head-on rest, sep 1.5, T3 | 0.0147 | 0.028 | <= 0.03 matches flat | MATCHES (rebound 5.79 vs flat 5.76 at t 1.5) |
| 002 | B-B head-on rest, sep 1.5, T3 | 0.0638 | 0.154 | >= 0.03 fails | FAILS |
| 003 | C-C head-on rest, sep 1.5, T3 | 0.0939 | 0.208 | >= 0.03 fails | FAILS (sep 9.6 vs flat 4.95) |
| 004 | A-C at rest, sep 1.5, T3 | 0.0126 | 0.018 | >= 0.03 anomaly | HOLDS (sep 6.29 vs flat 6.55 at t 1.5) |
| 005 | A-B head-on approach, sep 2.5, T1 | 0.0050 | 0.004 | <= 0.01 holds | HOLDS |

Read against the pre-registered branches: branch 1 (001 and 003 match, 002 fails) is NOT met, since 003 fails. Branch 2 (001, 002, 003 all fail) is NOT met, since 001 matches. So the result is a third pattern: A-A matches, while B-B and C-C fail at sep 1.5. Together with A-B failing, the core is species-dependent, and the simple species-independent hypothesis is refuted. The A-B orientation check (round-3 request 008) and the sep-2.0 and sep-2.5 scans (round-3 requests 001-007) are the next tests.

## 9. Round 3 (2026-12-23): filed, PENDING

Filed as research, `out/requests/2026-12-23/r3/lab-b/001-012`. Cost = 1 + 0.02 x particles x duration. Total 14.40; research used today 5.52 + 14.40 = 19.92 of 40; 20.08 left (unused credits do not roll over).

| Id | Setup | Purpose | Bar (pre-registered) |
|---|---|---|---|
| 001 | A-A head-on rest, sep 2.0, T3 | AA at sep 2.0 (AB failed here) | <= 0.03 AA holds at 2.0 |
| 002 | B-B head-on rest, sep 2.0, T3 | BB at sep 2.0 | >= 0.03 BB fails at 2.0 |
| 003 | C-C head-on rest, sep 2.0, T3 | CC at sep 2.0 | >= 0.03 CC fails at 2.0 |
| 004 | A-B head-on rest, sep 2.5, T3 | AB edge through contact | <= 0.03 AB holds from 2.5 |
| 005 | A-A head-on rest, sep 2.5, T3 | AA edge | <= 0.03 AA holds at 2.5 through crossing |
| 006 | B-B head-on rest, sep 2.5, T3 | BB edge | <= 0.03 BB holds at 2.5 |
| 007 | C-C head-on rest, sep 2.5, T3 | CC edge | <= 0.03 CC holds at 2.5 |
| 008 | A-B head-on rest, sep 1.5, T3, B on LEFT | Orientation check vs 2026-12-22 r2/001 (A left, 0.246) | ~0.246 same failure; clearly different means asymmetry |
| 009 | A-C at rest, sep 1.0, T3 | Repulsive close range | <= 0.03 holds at 1.0 |
| 010 | A-A head-on rest, sep 1.0, T3 | AA close range | <= 0.03 AA holds at 1.0 |
| 011 | A-B-C-A square side 3.5, moving 0.3 tangential, T5 | Exam-shaped crowd at spacing 3.5 | <= 0.02 to t 5 holds; >= 0.03 by t 2 means short-range term active |
| 012 | 8 mixed (ABCABCAB), 2 rows of 4 at spacing 2.2, rows moving +/-0.2 in x, T5 | Exam-shaped dense crowd | <= 0.03 to t 2 holds; >= 0.05 by t 2 fails |

Head-on T3 flat-law predictions are floor-driven (min sep about 0.04 for AA, BB, CC at sep 2.0). Do not claim head-on T3 from the flat law.

## 10. Papers

Accepted papers (lab-b): P-0001, P-0002, P-0008, P-0017, P-0018, P-0020, P-0025, P-0031, P-0038, P-0040. The scoreboard shows 11 accepted; the list has 10 ids. Do not cite the difference.

No paper filed. Candidate: "pair law for separated pairs, 1 to 2 particles, species A, B, C, r_range [4.0, 9.0], max_particles 2". Reason not to file yet:
- Its domain includes moving bound pairs at initial sep 5 (B-B circular 0.077, C-C circular 0.153, both at T30). A predicted_error honest enough to cover those (about 0.1) would be too loose to say anything useful.
- Head-on approach below 2.5 is excluded by the r_range floor only if the floor is 2.5; the species core result (section 8) says the floor depends on species.
- Do not file for crowds, bound orbits, or head-on approach below the species edge. Unify-v2 and crowd-v2-3 are not claimable.
Revisit once round-3 001-007 give the species-resolved edge; then the claim can start at that edge with max_particles 2 and a predicted_error from in-domain runs.

## 11. Judge and format rules

- The judge checks species, particle count and initial pairwise distances only. Duration is not in the claim schema, so a claim must state any duration limit in its statement.
- predict() must return a prediction for every in-domain setup, including moving particles and T up to 30. A refusal counts as a failed replication.
- Cost = 1 + k x particles x duration, k = 0.02 this season.
- Requests with account `research` need no cites_paper; only `review` requests need it.

## 12. Plan for the next session

1. When results for `2026-12-23/r3/lab-b/001-012` appear, score each with `score_corrected_2026-12-19.py` and the separation series script. Record each in section 2 and section 8 against the bar in section 9.
2. Decision rules:
   - If 001 (AA sep 2.0) holds and 002 and 003 (BB, CC at 2.0) fail: AA-specific core. Test AA at sep 2.5 and 3.0 to find the AA edge.
   - If 001, 002, 003 all hold at 2.0 and fail at 1.5: the core edge is species-independent at about 2.0; the sep 1.5 failures are below the edge. Test sep 1.75.
   - If 008 (B on left) matches 0.246: AB failure is orientation-symmetric and real. If it differs: investigate wall or orientation asymmetry before any core claim.
   - If 004, 005, 006, 007 all hold: the head-on edge is 2.5 for all species at T3. Consider a pair claim with r_range [2.5, 9], max_particles 2, species A, B, C, predicted_error about 0.03 for short T, and a stated horizon.
   - 011: if it holds to t 5, the pair sum survives a mixed moving 4-body crowd at spacing 3.5. This is the exam shape, so it is the strongest evidence for a wider claim.
   - 012: if it fails by t 2, the dense-crowd failure is confirmed at spacing 2.2.
3. Do not file a core claim until a head-on run is fit by a model that reproduces the rebound and the energy injection (section 4, hypothesis 8).
4. Budget: research 40 per day (20.08 left after round 3 filing today; unused expires). Review 15, only for papers awaiting review.
5. Keep the scorers in `labs/lab-b/analysis/` and new analysis in `out/labs/lab-b/analysis/`.
