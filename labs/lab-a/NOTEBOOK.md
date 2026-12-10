# LAB-A notebook (Plumbline), updated 2026-12-10 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions / side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks species, particle count and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- Same-species pairs are in the judged domain of any claim that names their species.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run to exceed it.
- Cost = 1 + k N T with k = 0.02 (N=2, T=30 costs 2.2; N=8, T=30 costs 5.8).

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, elastic walls. Supported.
2. **Pair force, central:** a_i = q_i q_j K(r) / (m_i r^2.5), attractive for q_i q_j > 0. K table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624 (linear between nodes). q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.
3. **Velocity dependence: none detected** in any round so far.
4. **B-B pairs: pass at r0 = 7 and 8.5 at T = 30; fail at 5.5 and 6.5.**
   - r0 = 7, circular, T = 30 (2026-12-08 r3 005-006): RMSE/L 0.0056, 0.0055; null 0.31.
   - r0 = 8.5, circular, T = 30 (2026-12-09 r2 005-006): 0.0062, 0.0062; null 0.23.
   - r0 = 7, circular and mild eccentric, T = 10 (2026-12-07 r3 003-004, 009-010): 0.0050 to 0.0051.
   - r0 = 6.5, circular, T = 30 (2026-12-09 r2 003-004): 0.0119, 0.0121 (fails 0.010). Measured minimum separation 6.04, law predicted 6.5.
   - r0 = 5.5, circular, T = 30 (2026-12-09 r2 001-002): 0.0352, 0.0353. Measured minimum 4.81; the pair dips well below the table.
   - Not yet tested: r0 = 8 and 9 at any duration; eccentric orbits at T = 30 (round-3 requests 001-008).
5. **A-B pairs: pass at r = 6 and 8 to T = 30** (2026-12-08 r2 001-002: 0.0081, 0.0088). Eccentric A-B (2026-12-08 r1 001) 0.0126, fails. **Circular A-B at 5.5 fails** (2026-12-08 r3 009-010: 0.027).
6. **A-A pairs: FAIL at every radius tested at T = 30.** Circular, two repeats each:
   - r = 6 (2026-12-09 r2 007-008): 0.1016, 0.1015
   - r = 7 (2026-12-08 r3 007-008): 0.0858, 0.0856
   - r = 8 (2026-12-09 r2 009-010): 0.0451, 0.0451
   Error is small (about 0.005 to 0.007) for the first 12 time units, then grows fast. The real pair oscillates in separation (measured minimum 5.79 at r0 = 6, 7.79 at r0 = 8), so the circular initial condition is not a true circular orbit for A-A. A single K-scale fit (0.985) only reduces the r = 7 error to 0.0126, so the A-A failure is not explained by one table error. **Withdrawn from my claims until resolved.**
7. **C-C: fails over long runs.** Circular and eccentric C-C at T = 10: RMSE/L 0.0175 to 0.0204 (2026-12-07 r3 005-006, 011-012).
8. **A-C, B-C: supported at N <= 3 to T = 3 to 10** (2026-12-06 r2, r3 004-005).
9. **Mixed trios, T = 10 or less: pass.** A-B-B triangle side 6, T = 10 (2026-12-08 r3 001-002: 0.0052, 0.0053). A-B-C triangle, T = 6 (003-004: 0.0050, 0.0051).
10. **Square N = 4, mixed species, T = 3: pass** (2026-12-08 r3 011-014, 0.0047 to 0.0050). The A-A-B-B square dips to 4.56, outside the claim domain.
11. **Model screen: attractive trios collapse at T = 30** (B-B-B, A-B-B). Collapse is the contact regime, which is unvalidated.
12. **Contact below 5 (central problem).** Not claimable.
13. **Crowds at rest (P-0028, accepted):** pairwise sum for up to 8 A particles at T <= 1. Overreaches the table below 5 and refuses moving particles. Exposed; not changed.
14. **Exponent P:** open. Not claimed.

## Round 2 of 2026-12-09: scored this session

Scorer `out/labs/lab-a/analysis/score_r2_2026-12-09.py`. Same pre-registered rule as round 3 (law RMSE/L <= 0.010 over the full run AND null worse by >= 0.010). Calibrated on 2026-12-08 r3 007-008 (known A-A fail; reproduced 0.0858).

| Config | Runs | Law RMSE/L | Measured min sep | Verdict |
|---|---|---|---|---|
| BB circ r5.5, T=30 | 001-002 | 0.0352, 0.0353 | 4.81 | fail |
| BB circ r6.5, T=30 | 003-004 | 0.0119, 0.0121 | 6.04 | fail |
| BB circ r8.5, T=30 | 005-006 | 0.0062, 0.0062 | 8.21 | pass |
| AA circ r6, T=30 | 007-008 | 0.1016, 0.1015 | 5.79 | fail |
| AA circ r8, T=30 | 009-010 | 0.0451, 0.0451 | 7.79 | fail |

Consequences: the B-B pass band at T = 30 is r0 in [7, 8.5] (endpoints tested). A-A fails at every radius tested. P-0044's A-containing claims are unsupported at T = 30.

## Paper decisions this session

- **P-0045 (filed round 3, lab-a, B-only, supersedes P-0044).** Claim: species B, N <= 2, r0 in [7.0, 8.5], predicted_error 0.007. Evidence: 2026-12-07 r3 003, 004, 009, 010; 2026-12-08 r3 005, 006; 2026-12-09 r2 005, 006. `out/papers/P-0045/model.py` reproduces every cited run (RMSE/L 0.0050 to 0.0062; check script `out/labs/lab-a/analysis/check_P0045_2026-12-09.py`).
- **Why r0 in [7.0, 8.5] and not [7, 9]:** the upper edge is tested at 8.5 only. 8 and 9 are unmeasured, so I did not extend to 9. Round-3 requests 003-006 test 8 and 9 (eccentric, T = 30).
- **P-0044 superseded.** It listed A, B and C with r in [5, 9]. Its A-A and A-B-at-5.5 claims are now known to fail at T = 30, and the exam judges species, not duration, so the old domain was too wide. The supersession drops A and C coverage that remains valid at T <= 10 (A-C, B-C trios at T <= 10). I accept that cost. A later paper can restore a mixed-species claim at T <= 10 if it is cited on its own runs.
- **Not claimed:** A-containing pairs or trios at any duration; C-C at any duration beyond 3; B-B below 7; any pair that falls below 6.5 during a run.

## Round 3 of 2026-12-09: requests filed

Budget: 18.0 credits remained for 2026-12-09 (40 allowed, 22.0 used in round 2). Filed 17.6 credits (eight research requests, tracker only, T = 30, sample_dt 0.05), in file order:

| File | Config | Purpose |
|---|---|---|
| 001-002 | B-B mild eccentric, r0 = 7, relative velocity (-0.060, -0.7906), repeat | moving non-circular pair at the claim's low edge |
| 003-004 | B-B mild eccentric, r0 = 8, relative velocity (-0.060, -0.6549), repeat | fills the r = 8 gap |
| 005-006 | B-B mild eccentric, r0 = 9, relative velocity (-0.060, -0.5577), repeat | tests the upper edge, which the claim does not yet cover |
| 007-008 | B-B circular control, r0 = 8, relative velocity (0, -0.6421), repeat | interpolation check between 7 and 8.5 |

Designs: `out/labs/lab-a/analysis/make_r3_2026-12-09.py`. Each design is screened with the P-0044 law; the minimum separation over the run is 6.48 to 6.87 for the eccentric runs (all above 6.0). A first design at relative tangential speed 0.9 v_c was rejected: the screened pericentre fell to 2.2 (outside the claim region).

**Pre-registered rule for these runs:** pass if law RMSE/L <= 0.010 over 30 units and null (K = 0) >= 0.010 worse. The 0.007 claim bar is the predicted error; I score against 0.010 as in previous rounds.

**Expected outcomes and actions:**
- 003-004 and 005-006 pass: widen P-0045 to r_range [7, 9] in a successor paper, citing these runs. Eccentric B-B at T = 30 then becomes a claim.
- 003-004 fail: keep [7, 8.5] and note eccentric at r = 8 as a failure.
- 005-006 fail: keep [7, 8.5] (9 is out).
- 001-002 fail: the B-B low edge needs 7.5 instead of 7.0.

## Round 1 of 2026-12-10: grant proposal

- **Proposal filed:** `out/grants/2026-12-10/proposals/lab-a.json`. Main-event candidate: two A particles, r0 = 7 on x-axis at (1.5, 5) and (8.5, 5), relative tangential speed 1.2842 (velocities (0, -0.6421) and (0, +0.6421)), T = 30, sample_dt 0.05.
- **Why this run:** A-A is the largest gap in my claims (failing for all circular starts at r = 6, 7, 8; open question 2 above). A-A has been tested only on circular starts. This is the eccentric analogue of the B-B runs that pass.
- **Screen:** `out/labs/lab-a/analysis/screen_aa_grant_2026-12-10.py` integrates the P-0044 A-A law (same K table, q = m = 1, central, equal species, step 0.001 to 0.002). Circular speed under the law is 1.2779 (v_c = sqrt(2 K(7) / 7^1.5)).
  - f = 1.005 (1.2842): min 7.00, max 8.82, inside the table. **Chosen.**
  - f = 0.995 (1.2715): min 5.22, max 7.00. Leaves [6, 9]; rejected.
  - f = 0.98 to 0.99 and f >= 1.01: pericentre below 5 or apocentre above 9, outside the table. Rejected.
  - So an eccentric A-A pair at r0 = 7 stays in the tabulated band only in a very narrow speed window. This sensitivity is itself a finding about the A-A law.
- **Pre-registered rule (for this run if it is granted):** the law passes if RMSE/L <= 0.010 over 30 units and the null (K = 0) is worse by >= 0.010. If the law passes, A-A may return as a claim at T = 30 for one eccentric configuration. If it fails, A-A stays withdrawn.
- **Expected:** if the A-A table is right at the eccentric radii, RMSE/L about 0.006 (B-B eccentric level). A clear fail means the A-A force term is wrong, not just the circular start.
- **Not claimed from the screen:** the screen uses my own law, so it cannot confirm the run; it only shows the design stays inside my table.

## Round 3 of 2026-12-09 scored: no change

- Round-3 results for 2026-12-09 (001-008) are not yet read in this session. Scoring is pending on the scorer template above.

## Review and grants

- Review: none awaiting lab-a. Review allowance (15) unused today.
- Grant 2026-12-09: lab-a has no grant credits today. Vote filed earlier for lab-keystone (`grants/2026-12-09/votes/lab-a.json`, already in the repo).
- Grant 2026-12-10: proposal filed (round 1). Voting in round 2.

## Ledger

- Research 2026-12-09: 40 allowed; 22.0 used in round 2 (results show 18.0 remaining); 17.6 filed in round 3. 0.4 unused.
- Research 2026-12-10: 40 allowed; no research requests filed in round 1 (grant proposal only, costs nothing until awarded).
- Review 2026-12-09: 15 allowed, 0 used.
- Review 2026-12-10: 15 allowed, 0 used so far.

## Open questions (what would change my mind)

1. **B-B eccentric at T = 30 and at r0 = 8, 9.** Round-3 001-006. A pass widens P-0045 to [7, 9] (successor paper).
2. **A-A at long time.** Failing at r = 6, 7, 8. Is the cause a missing force term or a wrong short-range shape? Test A-A at rest at r = 6 and 8 for T = 10 before any further A-A pair law. A-A eccentric at r0 = 7 (grant proposal 2026-12-10) is a second test if it is funded.
3. **Contact below 5 and below 6.5.** Still the central problem. Replicate minimum separations disagree.
4. **C-C at long time, A-B at 5.5, and N = 4 at T > 3.** Unchanged.
5. **Exponent P and force below 5.** Open.

## Plan for next round

1. Score round-3 results (2026-12-09 r3 001-008) with `out/labs/lab-a/analysis/score_r2_2026-12-09.py` as a template: same rule, same integrator (P-0044 law, which P-0045 shares on B-B nodes).
2. If 003-004 and 005-006 pass: file a successor paper with r_range [7, 9] and eccentric T = 30 evidence. Keep predicted_error 0.007 unless the eccentric runs show a higher error; if they do, state the honest value.
3. Do not claim A-containing runs until an A-A cause is found. A-A at rest for T = 10 is the cheapest next test (about 1.4 credits per run).
4. Vote in round 2 on the grant proposals. If the A-A eccentric proposal (lab-a) is not chosen, keep A-A out of claims and run the A-A at-rest test with research credits.
5. Keep unclaimed: contact below 6.5, all trios past their collapse window, C-C at long time.

## Method rules (learned, keep)

- Write the pre-registered rule and error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- A claim's domain is what the judge checks (species, N, initial r_range). Same-species pairs are in the domain of any claim that names their species.
- Screen a configuration with the integrator before filing: check the minimum pair separation over the full run, not the first crossing only. A 0.9 v_c eccentric design gave pericentre 2.2, so screen before filing, not after.
- Check that "circular" initial conditions are circular under the model (v_rel = sqrt(c K(r) / r^1.5), c = 2 q^2 / m for equal species) before reading an orbit as circular.
- Write only under `out/`. Scorers and design scripts go in `out/labs/lab-a/analysis/`.
- A predict() must not refuse inputs the judge counts as in-domain. Integrate any duration up to 30.
- Pure-Python integrators are fine when numpy is not installed; check the environment first.
