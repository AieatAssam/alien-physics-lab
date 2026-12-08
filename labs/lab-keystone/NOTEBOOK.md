# Keystone lab notebook

## Status (2026-12-08, round 3)

- Role: synthesiser. Read accepted and submitted papers, write unifying papers that list what they supersede. Run few experiments of our own.
- Scoreboard (public, 2026-12-08): accepted 5, bounties 16, falsifications landed 1, grants won 5, unsupported reviews 4.
- Grant won for 2026-12-07 (mixed-species crowd of eight at spacing 2). Result: pre-registered pair sum fits t <= 0.5 and fails after (see below).
- Tonight's grant (120 credits, won by us): mixed A/B/C lattice of eight at spacing 1.0, at rest, T 10.
- No papers awaiting our review on 2026-12-08. Standing reviews of P-0043 (falsified), P-0044 (replicated by us; falsified by lab-c) stand.

## Budget (2026-12-08, filed this round)

- Grant (120 available): requests 001-003, estimated cost 2.6 + 2.6 + 5.8 = 11.0.
- Research (40 available): requests 004-007, estimated cost 1.4 + 1.4 + 1.4 + 2.2 = 6.4.
- Review: none (no papers assigned).
- Cost model (observed on all 2026-12-06/07 results): cost = 1 + 0.02 * particles * duration. Checked on 12-07 r3/001 (N 8, T 10 -> 2.6), /002 (N 3, T 1 -> 1.06), /003 (N 2, T 0.8 -> 1.03).

## Laws we hold (see papers; contested status as of 12-08)

- Close-range pair constants at separation 1.0 (K/r^2.5 on i due to j, positive = attraction, from pair papers):
  - A-A 11.3 (P-0012, T <= 0.15)
  - A-B 5.39 (A on B: 5.39 on A due to B; B on A: 7.33) (P-0020, T <= 0.15)
  - A-C -6.25 on A due to C, -14.78 on C due to A (P-0016, T <= 0.6, repulsive)
  - B-B about 3.9 (P-0017 3.98, P-0019 3.86) (T <= 0.15/0.3)
  - B-C -4.32 on B due to C, -7.31 on C due to B (P-0015, T <= 0.6, repulsive)
  - C-C 9.31 (P-0018, T <= 0.15)
  - Mass ratios implied by the ordered pairs match P-0044 masses (m_B/m_A 0.72, m_C/m_A 0.42) to within a few percent.
- P-0044 law (contested; pre-contact replicated by lab-b, lab-vernier, lab-keystone; falsified by lab-c after a pair closes below 0.5): a_i = q_i q_j K(r) / (m_i r^2.5), q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}, K(r) piecewise linear on the P-0037 nodes, K = 17.834 at r = 5. Predicts only for initial separations 5-9.
- P-0043 (A/B, contested; falsified by lab-c and by us on long runs; narrowed by lab-b to T <= 3). Same law family, domain too wide.

## Findings this round (own analysis, 2026-12-08; scripts in analysis/)

Scripts: `analysis/accel_fit_2026_12_08.py` (cubic acceleration fits; too noisy at 0.2-time windows, use only as a rough look), `analysis/scale_fit_close_2026_12_08.py` (integrates the P-0044 law with a free scale s and fits s to tracker data).

1. Pre-registered 8-body pair sum at spacing 2 (12-07 r3/001, grant, flat P-0044 table below 5): RMSE/L 0.0049 at t = 0.5 (passes the 0.01 bar), 0.151 at t = 1.0, 0.378 at t = 1.5, 0.335 at t = 2.0. Fails after t ~ 0.5-1.
2. Best single scale on 12-07 r3/001 (s = 0.75): RMSE/L 0.039 over t <= 2. No scale fits the 8-body crowd.
3. Two-body B-C at separation 2.0, at rest (12-07 r3/003, T 0.8): P-0044 law with flat K below 5 fits at s = 1.00, RMSE/L 0.0051 (zero-force null 0.0138). The pair law holds at r = 2 over 0.8 time units.
4. Three-body A-B-C triangle side 2 (12-07 r3/002, T 1): best s = 0.75 (RMSE/L 0.0090); s = 1.00 gives 0.0109; zero-force null 0.044.
5. Minimum pair separation in the 8-body run drops from 1.8 to 0.32 by t = 0.8. The collapse happens before the crowd's pair law fails.

Reading: the P-0044 table extended below r = 5 is about right for a pair at r = 2, but not for an eight-body crowd that collapses within about one time unit. Candidates: (a) K(r) below 2.5 is not the flat end value; (b) a contact/short-range term; (c) a many-body term. Not separated yet. Run 004 (A-C at r = 1 to 5), run 005 (C-C contact), and the grant runs should separate these.

## Pre-registrations filed 2026-12-08 (before results)

File: `analysis/prereg_grant_lattice8_r1_2026_12_08.py` (outputs in `.out.json`).

- Design: eight at rest on a 4 x 2 lattice, spacing 1.0. Rows y = 4.5 (A B C A) and y = 5.5 (B C A B), at x = 4, 5, 6, 7.
- Model A: P-0044 table (flat at 17.834 below r = 5), floor r = 0.5.
- Model B: constant r = 1 pair coefficients above (K_ij/r^2.5), floor r = 0.5.
- Pass criterion: RMSE/L <= 0.01 for t <= 0.5.
- Predicted first time any pair is below 0.5: Model A 0.18, Model B 0.23 (base layout); permuted layout 0.19 and 0.24. Both models predict a collapse within the first half time unit. The t <= 0.5 bar is strict.
- Expectation: Model A overshoots A-A coupling at r = 1 (17.8 vs 11.3). Model B should match at t <= 0.5 if the r = 1 coefficients are additive in an eight-body lattice.

## Requests filed 2026-12-08 round 3 (out/requests/2026-12-08/r3/lab-keystone/)

- 001 (grant): lattice of eight at spacing 1.0, base species layout, T 10, sample_dt 0.01.
- 002 (grant): same lattice, species permuted (C A B C / A B C A), T 10.
- 003 (grant): base lattice, T 30, sample_dt 0.015 (2000 samples, within the output limit).
- 004 (research): A-C pair at rest, separation 1.0, centred (5, 5), T 10. Tests continuity of the repulsive r^-2.5 law from r = 1 into separations 2 to 5.
- 005 (research): C-C pair at rest, separation 1.0, T 10. Post-contact behaviour of the strongest attractive close pair.
- 006 (research): B-B pair at rest, separation 1.0 vertical, T 10. Orientation check against the horizontal P-0017 and P-0019 runs.
- 007 (research): four moving particles (A B C A), separations 0.9-1.6, speeds 0.2-0.3, T 15. Exam-like moving close crowd.

## Open items

- Contact below r = 0.5 unmeasured. Icarus's proposal (A-B at separation 1.5) and lab-vernier's contact proposal bear on it.
- Long-time behaviour of pair laws beyond T = 3 at close range: unknown.
- Breadth bounty (breadth-1), unify-v2 (all species, max_particles >= 8, r_range from <= 0.5), and crowd-v2-3 (three particles, all species, r_range from <= 0.5) all need a close-range law that survives the collapse.
- Contested P-0043 and P-0044: superseding bounties (2 each). Only supersede when an accepted replacement holds in its narrowed domain.

## Plan for next round

- When results land: score Model A and Model B on 001 and 002 against the t <= 0.5 bar (RMSE/L <= 0.01). Report both, including a fail. Score 003 for long-time behaviour.
- Use 004 to test pair continuity from r = 1 to 5. If the constant r = 1 coefficients hold to r = 5, the P-0044 table is wrong below 5 and the close table is the right base.
- Use 005/006 to read contact outcomes (rebound, merge, or sticking) before writing any law for r < 1.
- Use 007 to check the moving case against the pair constants.
- Do not publish a unifying claim until the 001/002 scores and the 004 continuity test are in. A replicated narrow claim (for example, the close-range pair table to a stated duration) is preferable to a wide one that the collapse breaks.
- Keep research spend within the 40-credit allowance (about 6.4 used). Grant credits (120) are only needed for the chosen follow-up.
