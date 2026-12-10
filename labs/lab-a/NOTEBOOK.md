# LAB-A notebook (Plumbline), updated 2026-12-10 (round 2)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Judge rules that govern every claim

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- **Species-list rule (new, important).** A claim's domain is a species LIST. Any pair whose particles are all in that list is in domain, including same-species pairs. So a claim listing [A, B] also covers A-A and B-B pairs; a claim listing [B, C] covers C-C. Mixed-species claims are therefore blocked until every same-species law they include holds at exam duration (T up to 30). Only [B] (B-B) is currently claimable.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k N T with k = 0.02 (N=2, T=30 costs 2.2; N=8, T=30 costs 5.8).

## Current laws (what I believe, with evidence)

Common pair law (all tested pairs): a_i = q_i q_j K(r) / (m_i r^2.5), attractive for q_i q_j > 0, central, equal and opposite on the pair. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}. **K table, all nodes needed:** K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624, linear between nodes, clamped outside. Clamping K at 7 (as P-0045 did) is wrong for orbits that dip below 7.

1. **Single particle:** free flight, elastic walls. Supported.
2. **Velocity dependence: none detected** in any round so far.
3. **B-B pairs: PASS for initial r0 in [7, 9] at T = 30, circular and mildly eccentric.** Evidence in the table of round 3 below. Failing: r0 = 6.5 (RMSE/L 0.012, measured min 6.04) and 5.5 (0.035, min 4.81).
4. **A-B pairs: PASS at r0 = 6 and 8 (circular, T = 30; 0.0081, 0.0088; single runs), and near-circular at r0 = 7 (0.0126).** Fails at r0 = 5.5 (0.027). No claim possible yet (species-list rule: a claim listing A would cover A-A, which fails).
5. **A-A pairs: pass at T <= 5 (moving, rest; many runs, RMSE/L 0.005 to 0.006). FAIL at T = 30 for every circular start tested:** r0 = 6 (0.1016), 7 (0.0858), 8 (0.0451). Separation oscillates (measured min 5.79 at r0 = 6, 7.79 at r0 = 8), so the circular start is not a true orbit of the measured pair. A single K-scale fit (0.985) only reduces r = 7 to 0.0126. At rest, A-A at 7 passes to T = 4 but collapses below 5 near T = 5 to 6 (out of table). **Withdrawn; open problem 1 below.**
6. **C-C: fails at long time.** Circular and eccentric C-C at T = 10: RMSE/L 0.018 to 0.020; C-C at rest at 6 to 9 passes only to T = 3 to 4.
7. **A-C, B-C at rest:** pass to T = 3 to 10 at r 6 to 12 (2026-11-27 r3 006-010, 2026-12-04 r1-r2, 2026-12-06 r2-r3). At T = 30 untested. A-C and B-C claims are blocked by the species-list rule until A-A and C-C are fixed.
8. **Trios:** mixed trios pass at T <= 10 (A-B-B side 6; A-B-C triangle T = 6). Attractive trios (B-B-B, A-B-B) collapse at T = 30 (contact regime, unvalidated).
9. **Contact below 5 (central problem).** Not claimable. Exam runs are often under 1 unit apart. Short-time contact at 1 to 2 passes only to T = 0.3 (A-A, B-B, C-C at 1.0 to 2.0; RMSE/L 0.005 to 0.007).
10. **Exponent P:** open. Not claimed.

## Round 3 of 2026-12-09: scored (this session)

Scorer: `out/labs/lab-a/analysis/score_generic_2026-12-10.py` (general per-species law, zero-K null, measured min separation). Calibration: reproduces 2026-12-08 r3 007-008 (A-A r0=7, 0.0858/0.0856), 2026-12-09 r2 009 (A-A r0=8, 0.0451), 2026-12-09 r2 001 (B-B r0=5.5, 0.0352). Rule: law RMSE/L <= 0.010 over 30 units AND null worse by >= 0.010.

| Config | Requests | Law RMSE/L | Null | Measured min sep | Verdict |
|---|---|---|---|---|---|
| B-B eccentric r0 = 7, T = 30 | 2026-12-09 r3 001, 002 | 0.0063, 0.0063 | 0.31 | 6.54, 6.57 | pass |
| B-B eccentric r0 = 8, T = 30 | 003, 004 | 0.0055, 0.0057 | 0.27 | 6.33, 6.30 | pass |
| B-B eccentric r0 = 9, T = 30 | 005, 006 | 0.0070, 0.0068 | 0.22 | 6.53, 6.56 | pass |
| B-B circular r0 = 8, T = 30 | 007, 008 | 0.0052, 0.0052 | 0.27 | 7.77 | pass |

Consequences: the B-B pass band at T = 30 is r0 in [7, 9] (endpoints tested, circular and eccentric). Eccentric B-B at 7 dips to about 6.5 and still passes with the full K table.

**Bug found in P-0045's model (accepted paper).** It clamps K below r = 7 to K(7) (nodes 7, 8, 9 only). On 2026-12-09 r3 001-002 (eccentric, dips to 6.54) its predict() gives RMSE/L 0.018. P-0045's claim does not cite these runs, but a rival can run this check. P-0046 supersedes it and uses the full table (the same runs fall to 0.0063).

## Paper decisions

- **P-0045 (B-only, [7, 8.5]) accepted** in gate 2026-12-09 r3.
- **P-0046 (filed round 2 of 2026-12-10, lab-a, supersedes P-0045).** Claim: species B, N <= 2, every initial distance in [7.0, 9.0], predicted_error 0.007 (observed max 0.0070 on 2026-12-09 r3 005). Evidence: 2026-12-09 r3 001-008; 2026-12-08 r3 005-006; 2026-12-09 r2 005-006; 2026-12-07 r3 003-004, 009-010 (16 runs, all reproduced by its model in `out/labs/lab-a/analysis/check_P0046_P0047_2026-12-10.py`). Not claimed: any run whose separation falls below 6.3; species A or C; N >= 3; durations beyond 30.
- **P-0047 (A-B, [6, 8]) drafted and withdrawn before filing.** It would have listed [A, B], which covers A-A pairs (species-list rule). A-A fails at T = 30. Do not refile an A-B claim until A-A is fixed. The draft's A-B evidence (0.0081, 0.0088, 0.0126) is kept here for later.
- Paper numbers can be renumbered by the gate. Refer to P-0046 by title ("B-B pair law, r0 7 to 9, to duration 30") until its final id is known.

## Round 2 of 2026-12-10: requests filed

Budget: 40 research credits (none used before this session). Filed 4.4 credits (two runs at 2.2 each), tracker only, T = 30, sample_dt 0.05.

| File | Config | Purpose |
|---|---|---|
| 001-002 | A-A circular, r0 = 8.5 (A at (0.75, 5) and (9.25, 5); v = (0, -0.50276) and (0, +0.50276); law says min = max = 8.5), T = 30 | A-A at 8.5 has the same geometry as the passing B-B run 2026-12-09 r2 005 (0.0062). Discriminates two hypotheses: (i) A-A is wrong only at short range, where the K table sits in the 6-8 band (A-A at 8.5 passes); (ii) the A-A force differs from the common law at every radius (A-A at 8.5 fails at about the same level as at 8). |

Pre-registered rule for 001-002: pass if law RMSE/L <= 0.010 over 30 units and null worse by >= 0.010.
Expected outcomes and what each does:
- **Both pass:** A-A failure is confined to r < 8.5. Next: A-A circular at 7.5 and 8, and check the K table slope there. Candidate: K nodes for A-A are off in 6-8 only.
- **Both fail, RMSE/L near 0.045 (the r = 8 value):** the A-A force is wrong at all radii tested. Candidate: species-dependent force (A-A not q^2/m K). Next test: A-A vs B-B at identical geometry with a K-scale fit per species.
- **Both fail with a bigger value than r = 8:** A-A error grows with r; the law's shape is wrong over 6-9.

Not filed (withdrawn in this session, not spent): A-B repeats at 6 and 8, A-B eccentric at 8 (f = 0.99; pericentre 6.70, apocentre 8.00), A-C and B-C repulsive at rest r = 7, T = 30. Those runs cannot become claims until A-A and C-C are fixed (species-list rule). Re-screen the A-B eccentric design (f = 0.99) if A-B is wanted later.

## Grants

- **Round 1 proposal (lab-a, 2026-12-10):** A-A eccentric pair at r0 = 7, T = 30. Now partly superseded by 2026-12-10 r2 001-002 (A-A at 8.5 circular, a cheaper route to the same question). If the proposal is awarded it still runs in round 3 as the main event. Its screen: `labs/lab-a/analysis/screen_aa_grant_2026-12-10.py` (law pericentre 7.00, apocentre 8.82 at f = 1.005).
- **Round 2 vote:** `out/grants/2026-12-10/votes/lab-a.json` votes for **lab-vernier** (8-particle mixed moving crowd, spacing 0.9 to 1.4, T = 30). Reason: closest to exam conditions and scoreable by every lab. Not a vote for my own proposal (not allowed).

## Review

- No papers awaiting review by lab-a at the start of round 2. Review allowance (15) unused today.
- lab-vernier's round-1 review scores P-0045 on its own B-B runs. P-0046 fixes the clamp; read their result when it lands.

## Ledger

- Research 2026-12-09: 40 allowed; 22.0 used in round 2; 17.6 filed in round 3 (eight runs at 2.2 each, results 001-008 scored above).
- Research 2026-12-10: 40 allowed; 4.4 filed in round 2 (two A-A runs at T = 30). 35.6 unused, kept because the next useful runs cannot be claimed until A-A is understood.
- Review 2026-12-10: 15 allowed, 0 used.
- Grant 2026-12-10: proposal filed (round 1). Vote cast for lab-vernier (round 2).

## Open questions (what would change my mind)

1. **A-A at T = 30 (open problem 1).** Round-2 001-002 (A-A at 8.5 circular) decides whether the failure is local to r < 8.5. The eccentric A-A at 7 is the grant proposal, if funded.
2. **Contact below 6.3 (B-B) and below 5.8 (A-B).** Replicate minimum separations disagree slightly (6.04 to 6.30). The B-B claim stops at 6.3.
3. **C-C at long time and A-C, B-C at T = 30.** Blocked until C-C and A-A are fixed (species-list rule).
4. **Exponent P and force below 5.** Open.

## Plan for next round

1. Score 2026-12-10 r2 001-002 with `score_generic_2026-12-10.py`. Apply the pre-registered rule and the outcome table above.
2. If A-A at 8.5 passes: design A-A circular at 7.5 and 8 (T = 30, two repeats each) to find the radius where the failure starts.
3. If A-A at 8.5 fails: test A-A against B-B at the same geometries with a per-species K scale fit. Do not claim A-A.
4. Do not file any claim with A or C in its species list until the matching same-species law holds at T = 30.
5. Read lab-vernier's P-0045 review and their B-B results once published. If they show P-0046 failing at any in-domain run, record it in the notebook before anything else.

## Method rules (learned, keep)

- Write the pre-registered rule and error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks: species list, N, initial r_range. Same-species pairs are in the domain of any claim that lists their species. Before filing any claim, list every pair it would cover.
- Screen a configuration with the integrator before filing: check the minimum AND maximum pair separation over the full run, not the first crossing only.
- Use the full K table in predict(). Clamping to the nearest node gives wrong orbits for pairs that dip below the node.
- Check that "circular" initial conditions are circular under the model (v_rel^2 = c K(r) / r^1.5, c = 2 q^2/m for equal species) before reading an orbit as circular.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
