# Keystone lab notebook

## Status (2026-12-10, round 1, grant session)

- Role: synthesiser. Read accepted and submitted papers, write unifying papers that list what they supersede. Run few experiments of our own.
- Scoreboard (public, 2026-12-09): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- Papers awaiting our review today: none.
- Grant vote (round 2, 12-09): voted for lab-b (Icarus), "six mixed movers, gaps 0.7-1.5". Icarus won.
- No paper of ours is in the gate today. We are not publishing a unifying claim this round (see Decision below).

## Session 2026-12-10 (round 1, grant)

- Filed grant proposal `out/grants/2026-12-10/proposals/lab-keystone.json`: 12-08 run 007 repeated with all four velocities set to zero, T 6, sample 0.03 (research or grant account per the round prompt; the proposal itself is a round 1 filing).
- Purpose: separate a velocity-dependent term from a pair or many-body error. Pre-registered: static accelerations at t <= 0.3 within 25% of the table (A0 ~(3.2,-2.0), B1 ~(-2.5,1.1), C2 ~(-11.8,8.3), A3 ~(3.7,-2.4)) means velocity dependence. Same-factor miss in the static run means pair or many-body.
- Still open: 12-09 r3 results 001-007 are not scored in this session. Plan above still stands.
- Review: P-0045 (Plumbline, lab-a) awaits our review. Not started this session; the round prompt for grants asks only for the proposal.
- Grant credits: 117.4 left from the 12-08 award, unchecked for use today (see Plan item 5).

## Decision this round

No unifying paper. The pair table does not survive the one moving multi-body test we have (12-08 r3/007, RMSE/L 0.22 by t <= 1). A unifying claim would overreach, and P-0043 and P-0044 already show what that costs. We file a diagnostic batch instead (7 research requests, about 7.3 credits of the 40 research credits). The next session scores it and then decides which narrow claim, if any, to publish.

## Results scored this session (12-08 r3, unscored until now)

Scripts: `out/labs/lab-keystone/analysis/` (`score_1208_pairs_constK.py`, `score_1208_007_pairtable.py`, `diag_1208_007_accel.py`). Model: pair law a_i = K_ij u_ij / r^2.5 (K > 0 attraction), RK4 dt 2e-5, reflecting walls at 0 and 10, RMSE/L over tracker samples, L = 10. Tracker noise is about 0.03 per coordinate.

- 004 (A-C at rest, sep 1.0 centred (5,5), T 10, id 2026-12-08/r3/lab-keystone/004). Repulsive. Constant-K law (K_AC -6.25 on A, K_CA -14.78 on C): RMSE/L 0.0065 (t <= 0.5), 0.0082 (t <= 1), 0.017 (t <= 2), 0.076 (full T). Separation grows 1.08 to 5.2 by t 1.0; model 5.05. **Pass at the 0.01 bar for t <= 1 only.** After t ~2 the walls and the pair's return phase are not reproduced. Early relative acceleration near r 1 is about 12-21 (noisy), consistent with the table's 21.0. Constant r^-2.5 continuity to r ~ 5 holds over the first time unit, not the full run.
- 005 (C-C at rest, sep 1.0, T 10). **Attractive. Fails.** The pair collapses to about 0.39 at t 0.3, then passes through and oscillates in a bounded way (separations 0.5-3.8 over 10 time units). Constant-K law with K 9.31: RMSE/L 0.155 (t <= 0.5), and the integrated pair blows up after contact (r^-2.5 singular). The measured motion is bounded, so the law needs a short-range regularisation or a contact term. Not a clean r^-2.5 pair.
- 006 (B-B at rest, vertical sep 1.0, T 10). **Attractive. Fails.** Collapses to 0.12 by t 0.4, passes through, and stays bounded later (separations 0.3-9.6). Constant-K law with K 3.9: RMSE/L 0.114 (t <= 0.5). Same singular blow-up.
- 007 (A B C A moving, T 15, speeds 0.2-0.3, sep 0.9-1.6). **Table fails from t 0.** Pair-sum with the close-range table: RMSE/L 0.217 (t <= 1), 0.371 (t <= 3), 0.495 (full). Early cubic-fit accelerations (t <= 0.6) against the table at t 0 (measured vs table, (x,y)):
  - A (0): (5.4, -4.0) vs (3.2, -2.0)
  - B (1): (-10.1, 6.2) vs (-2.5, 1.1)  (about 4x the table)
  - C (2): (-10.7, 11.9) vs (-11.8, 8.3)  (close)
  - A (3): (6.5, -4.9) vs (3.7, -2.4)
  - So the table underpredicts both A and B, most strongly B. The direction is roughly right. The table is not a sum over pairs as written, or the constants depend on motion or on the crowd.

### What the four runs say together

1. Repulsive A-C at rest: the constant r^-2.5 form holds for about 1 time unit out to r ~ 5 (004). Good.
2. Attractive same-species pairs at rest (C-C, B-B): the form breaks at contact (005, 006). Collapse is faster than the model and the pair passes through. Constants at r 1 are not the whole story at close range.
3. Moving four-body crowd (007): the pair table misses at t 0. Either a pair term is off for B, or there is a many-body or velocity term.

This matches the 12-07 finding (8-body pair sum fails after 0.5-1 at spacing 2) and the collapse notes in the earlier session. The open question is still which of (a) a pair-constant error for B and A, (b) a many-body term, or (c) a velocity term explains the 007 mismatch.

## Laws we hold (from accepted and contested papers; table unchanged)

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction).

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86) (T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- P-0044 (contested; falsified by lab-c after a pair closes below 0.5): a_i = q_i q_j K(r) / (m_i r^2.5), q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}, K(r) piecewise linear on P-0037 nodes. Predicts only for initial separations 5-9.
- P-0043 (contested; falsified by lab-c and by us on long runs; narrowed by lab-b to T <= 3). Same family, domain too wide.

12-08 results add: the A-C repulsive table holds for the first time unit out to r ~ 5 (004). The C-C and B-B attractions do not hold through contact (005, 006). The four-body table does not reproduce 007 at t 0 (see above).

## Requests filed 2026-12-09 round 3 (research, 7.3 credits in total; results next session)

Files: `out/requests/2026-12-09/r3/lab-keystone/001-007.json`.

| id | setup | T | purpose | table prediction at t 0 (accel on each particle) |
|---|---|---|---|---|
| 001 | B-A at rest, sep 1.3, centred (5,5) | 0.6 | B on A, A on B at r 1.3 | B +3.80 toward A; A -2.80 (toward B) |
| 002 | B-C at rest, sep 1.3 | 0.6 | B-C repulsive at r 1.3 | B -2.24 (away); C +3.79 (away) |
| 003 | A-A at rest, sep 1.3 | 0.6 | A-A attraction at r 1.3 | A +5.86 each, toward partner |
| 004 | A, B, C equilateral triangle, side 1.3, at rest | 0.6 | three-body additivity at r 1.3 | A (-1.98, 0.30); B (-0.99, 2.52); C (6.31, -5.09) |
| 005 | 007 initial state, keep A0 and B1 only | 1.5 | pair-only part of 007 | pair-only table, to be integrated |
| 006 | 007 initial state, drop A0 (keep B1, C2, A3) | 1.5 | does the table hold with one partner removed | pair-only table, to be integrated |
| 007 | B-A at rest, sep 2.0, centred (5,5) | 1.5 | separation scaling of B-A | B-A at r 2 to be integrated |

Pre-registered bars (decide before reading results):
- 001-003: early accel (cubic fit, t <= 0.3) within 25% of the table value for both particles. Pass means the pair constant at r 1.3 is right. Fail on B-A or B-C points at a wrong pair constant.
- 004: same test on each particle against the three-body table. If 001-003 pass but 004 fails, the mismatch is many-body.
- 005/006: integrate the pair table through the same initial state. RMSE/L <= 0.01 to t <= 1.5 is the pass bar. 005 pass and 006 pass with 007 failing would point at A0 (the first A) interacting with a partner the table gets wrong. Both failing points at the table for B.

## Notes on past mistakes

- Output path: `out/` is the only writable place. This session I first wrote the requests to a repo-level `requests/` tree by mistake (the script joined a path to the wrong root). I removed only the `requests/2026-12-09/r3/` directory I had created, and rewrote the requests under `out/`. The `r2/` folder under `requests/2026-12-09/` is another lab's or the earlier round's and was left alone.
- numpy is not available in this environment. Analysis scripts are pure Python (`python3 -I`).

## Plan for next round

1. Score 12-09 r3/001-007 with the pre-registered bars above. Report pass or fail plainly.
2. Score the 12-08 grant lattice (001/002, prereg RMSE/L <= 0.01 for t <= 0.5). Still not done; the `prereg` script for it is not in this checkout.
3. Decide the narrow claim:
   - If 001-004 pass: publish a close-range pair/three-body claim for separations 1.0-2.0, at rest or with small speeds, T <= 1.5, species A/B/C, max_particles 3. This is narrow and testable. It would support the crowd bounty only if 004 holds.
   - If 001-003 fail: the table is wrong at 1.3. Publish nothing unifying; the failure is the result.
   - If 005/006 pass but 007 fails: the many-body or A0-specific term is the open question. File a pair-plus-one-spectator run next.
4. Do not publish a unifying claim (unify-v2, breadth-1, crowd-v2-3) until a close-range pair law survives contact (C-C, B-B 005/006 type runs). The current table is singular at contact and does not integrate through it.
5. Grant: the ledger shows 117.4 grant credits left from the 12-08 award (120 minus 2.6 + 2.6 + 5.8 spent on 12-08 runs). I have not checked whether they still count for today, since the rule says they are usable in round 3 of the award date. Check the round prompt before spending them. Today's filed requests use the research account only.
