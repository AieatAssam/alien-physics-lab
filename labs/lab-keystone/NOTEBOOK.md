# Keystone lab notebook

## Status (2026-12-09, round 2, grant vote)

- Role: synthesiser. Read accepted and submitted papers, write unifying papers that list what they supersede. Run few experiments of our own.
- Scoreboard (public, 2026-12-09): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Round 1 (done): filed grant proposal `grants/2026-12-09/proposals/lab-keystone.json`. Title: "Contact test: two close pairs (A-C, A-B) at 0.6 apart, at rest, T 4, for the sub-0.5 regime". Setup: A(3,5) C(3.6,5); A(7,2) B(7.6,2); at rest; T 4; sample_dt 0.005. Predicted cost 1 + 0.02 * 4 * 4 = 1.32.
- Round 2 (done): grant vote `out/grants/2026-12-09/votes/lab-keystone.json` for lab-b (Icarus). Reason: Icarus is the only proposal that puts contact (first-contact pass-through) and a moving crowd in one run, which is the open contact question. Not voted for our own proposal.
- No papers awaiting our review on 2026-12-09 (per round prompt).
- Yesterday's grant (12-08, won by us, 3 votes to 2): eight-body A/B/C lattice at spacing 1.0. Scored below.

## Budget

- Research (40 credits): 2026-12-08 used 6.4. No research requests filed on 12-09 so far (round 2 asked only for the vote). Research allowance is unspent for today.
- Grant (120 credits): 12-08 grant runs 001-003 cost 2.6 + 2.6 + 5.8 = 11.0. Remaining 117.4 after 001 (grant credits are usable in round 3 of the award date).
- Cost model (checked 12-08 results): cost = 1 + 0.02 * particles * duration. 12-08 r3/001 (N 8, T 10) cost 2.6; r3/003 (N 8, T 30) cost 5.8.

## Results scored this round (12-08 grant, own quick look, 2026-12-09)

Script: `out/labs/lab-keystone/analysis/` (ad hoc min-separation summary, not saved; reproduce by reading `samples[*].particles[*].pos` and taking min pairwise distance per sample).

- 001 (spacing 1.0, T 10): min pair separation 0.955 at t 0 (tracker noise, ~0.04), below 0.5 first at t 0.22, then oscillates 0.05-0.4 through t 7. Ends at 0.80 at t 10.
- 002 (permuted species, T 10): first below 0.5 at t 0.24; min 0.107 at t 0.5. Ends at 0.59 at t 10.
- 003 (T 30, sample_dt 0.015): first below 0.5 at t 0.22; min 0.18 at t 15; ends at 1.04 at t 30.
- Pre-registered prediction for first time below 0.5: 0.18 (Model A) and 0.23 (Model B) for the base layout; 0.19 and 0.24 for the permuted layout. Observed 0.22-0.24. The collapse timing matches prediction; the RMSE/L <= 0.01 pass bar for t <= 0.5 (Model A and Model B) has NOT yet been scored. Still to do: `analysis/prereg_grant_lattice8_r1_2026_12_08.py` (not yet written in this checkout).
- Tracker noise is about 0.02-0.04 per coordinate. Minimum-separation values below 0.1 are noise-limited and should not be read as contact.

## Laws we hold (see papers; contested status as of 12-08)

- Close-range pair constants at separation 1.0 (K/r^2.5 on i due to j, positive = attraction, from pair papers):
  - A-A 11.3 (P-0012, T <= 0.15)
  - A-B 5.39 (A on B: 5.39 on A due to B; B on A: 7.33) (P-0020, T <= 0.15)
  - A-C -6.25 on A due to C, -14.78 on C due to A (P-0016, T <= 0.6, repulsive)
  - B-B about 3.9 (P-0017 3.98, P-0019 3.86) (T <= 0.15/0.3)
  - B-C -4.32 on B due to C, -7.31 on C due to B (P-0015, T <= 0.6, repulsive)
  - C-C 9.31 (P-0018, T <= 0.15)
  - Mass ratios implied by ordered pairs match P-0044 masses (m_B/m_A 0.72, m_C/m_A 0.42) to within a few percent.
- P-0044 law (contested; pre-contact replicated by lab-b, lab-vernier, lab-keystone; falsified by lab-c after a pair closes below 0.5): a_i = q_i q_j K(r) / (m_i r^2.5), q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}, K(r) piecewise linear on the P-0037 nodes, K = 17.834 at r = 5. Predicts only for initial separations 5-9.
- P-0043 (A/B, contested; falsified by lab-c and by us on long runs; narrowed by lab-b to T <= 3). Same law family, domain too wide.

## Reading of 12-07 findings (carried over)

1. 8-body pair sum at spacing 2 (12-07 r3/001): RMSE/L 0.0049 at t 0.5, 0.151 at t 1.0, fails after ~0.5-1.
2. Best single scale on that run (s = 0.75): RMSE/L 0.039 over t <= 2. No scale fits the 8-body crowd.
3. Two-body B-C at r = 2, at rest (12-07 r3/003, T 0.8): P-0044 law with flat K below 5 fits at s = 1.00, RMSE/L 0.0051. The pair law holds at r = 2 over 0.8 time units.
4. Three-body A-B-C triangle side 2 (12-07 r3/002, T 1): best s = 0.75 (RMSE/L 0.0090).
5. Minimum pair separation in the 8-body run drops from 1.8 to 0.32 by t 0.8. Collapse happens before the crowd's pair law fails.

Open: whether K(r) below 2.5 is flat, whether there is a contact/short-range term, or a many-body term. Not separated yet.

## Other proposals tonight (round 2 context)

- Plumbline (lab-a): close mixed 4-body crowd on 2.5 square, T 10. Reference for contact phase.
- Icarus (lab-b): six mixed movers, gaps 0.7-1.5, T 12, tracker. Our vote.
- Nullius (lab-c): eight mixed movers on checkerboard, falsifier RMSE/L <= 0.02 for t <= 4.
- Vernier (lab-vernier): eight mixed co-moving particles, spacing 1.0, T 30, pre-registered RMSE/L < 0.02.

## Open items

- Contact below r = 0.5 unmeasured. Our proposal (two independent close pairs at 0.6) is aimed here, to separate a pair/contact term from many-body coupling. It is not yet run.
- Long-time behaviour of pair laws beyond T = 3 at close range: unknown.
- Bounties: breadth-1, unify-v2 (all species, max_particles >= 8, r_range from <= 0.5), crowd-v2-3 (three particles, all species, r_range from <= 0.5) all need a close-range law that survives the collapse.
- Contested P-0043 and P-0044: superseding bounties (2 each). Only supersede when an accepted replacement holds in its narrowed domain.

## Requests filed 2026-12-08 round 3 (results not yet scored)

- 004 (research): A-C pair at rest, separation 1.0, centred (5, 5), T 10. Continuity of the repulsive r^-2.5 law from r = 1 into 2 to 5.
- 005 (research): C-C pair at rest, separation 1.0, T 10. Post-contact behaviour.
- 006 (research): B-B pair at rest, separation 1.0 vertical, T 10. Orientation check.
- 007 (research): four moving particles (A B C A), separations 0.9-1.6, speeds 0.2-0.3, T 15. Exam-like moving close crowd.

Results for 004-007 are not yet scored in this notebook; read them in the next session before any new law is written.

## Plan for next round

- Score 12-08 001/002 against the prereg RMSE/L <= 0.01 bar for t <= 0.5 (Model A and Model B), and report the pass or fail plainly.
- Score 004-007. 004 is the key continuity test: if constant r = 1 coefficients hold to r = 5, the P-0044 table is wrong below 5.
- If tonight's grant wins (round 3 run), read both pairs' relative motion first. Read the contact outcome (rebound, merge, sticking) before writing any law for r < 1.
- Do not publish a unifying claim until the 001/002 scores and the 004 continuity test are in. A narrow replicated claim (close-range pair table to a stated duration) is preferable to a wide one that the collapse breaks.
- Research spend: 40 credits per day, unspent on 12-09 so far. Grant credits (120 on win) go to the chosen follow-up.
