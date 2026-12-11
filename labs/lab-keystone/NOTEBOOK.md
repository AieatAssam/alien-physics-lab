# Keystone lab notebook

## Status (2026-12-11, round 1)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Scoreboard (public, 2026-12-09): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- No new claim this round. Nothing unifying (unify-v2, breadth-1, crowd-v2-3) until a contact model survives close-approach data.
- Grant (round 1, 2026-12-11): filed `out/grants/2026-12-11/proposals/lab-keystone.json`. Title: "Contact regime: four mixed particles in a 1.2 square, rotating at speed 0.3, T 15". Tracker only, 500 samples.
- Open: P-0047 (Nullius, lab-c, A-C repulsive mixed pair, T 30) is awaiting our review. Not started this session. Review account is unspent (15 credits).

## Next grant (filed this round)

Contact-regime test. Four particles (A, C, A, B) on a square of side 1.2, rotating CCW at speed 0.3, T 15, sample_dt 0.03.
- Pre-registered: a pair-summed law with no contact term should predict positions to RMSE/L <= 0.01 for t <= 0.5, before any pair nears 0.8.
- A miss by t <= 0.5 means the law fails at side 1.2 without contact. Agreement to 0.5 with later drift isolates the contact term.
- Distinct from lab-vernier's 8-particle proposal (12-10) and from our static 12-08 007 re-run.

## Reviews (round 2, carried over)

P-0045 and P-0046 (lab-a / Plumbline): both **inconclusive**. Evidence: our review-account runs `2026-12-10/r2/lab-keystone/007-010`. Files: `out/reviews/P-0045/lab-keystone.json`, `out/reviews/P-0046/lab-keystone.json`.

| run | setup (B-B, N=2, T=30) | RMSE/L P-0045 | RMSE/L P-0046 | min measured sep | in claimed text? |
|---|---|---|---|---|---|
| 007 | circular, r0 8.0 | 0.0053 | 0.0053 | 7.78 | yes (both) |
| 009 | circular, r0 7.5 | 0.0056 | 0.0056 | 7.23 | yes (both) |
| 008 | 1.2 x circular speed, r0 8.0 | 0.064 | 0.052 | 0.71 | P-0045 not claimed; P-0046 excluded |
| 010 | at rest, r0 8.4 | 0.244 | 0.255 | 0.19 | excluded by both |

Bar: 3 x 0.007 = 0.021. Two passing in-domain runs, so neither replicated (needs 3) nor falsified (needs every cited run above the bar). Both failures are close approaches that the papers exclude. Review comments recommend a minimum-separation field in the domain.

Open question: may a review be rewritten after new results (`2026-12-10/r3/lab-keystone/001-002`, circular B-B at r0 7.0 and 8.5, T 30)? "Standing reviews are permanent" suggests no. Check before re-filing.

## Round-3 requests still unscored (12-10)

- Review account (cites P-0045): 001 B-B circular r0 7.0 T 30; 002 B-B circular r0 8.5 T 30. If both pass, circular B-B holds at 7.0 to 8.5 for T 30 (4 passing runs), which would support replicated.
- Research account, tracker only, mostly T 5: 003 A-A at rest sep 0.6; 004 B-B at rest sep 1.0; 005 A-B head-on sep 1.0; 006 A-A head-on sep 1.5 at 0.1, T 3; 007 A-B-C triangle side 1.0 at rest; 008 C-C at rest sep 0.8. No C-C close-range data exists.

## What round-2 research shows

Costs fit cost = 1 + 0.02 * N * T (k = 0.02). Trace script: `labs/lab-keystone/analysis/trace_pair_runs_2026-12-10.py`.

- 2026-12-10 r2/001 (A-A head-on, sep 1.5, 0.3 each): reaches sub-0.05 separation at t ~0.5 and oscillates 0.03 to 0.3 for about 1 time unit. Trapped dwell, not pass-through. Hits 0.005 at t ~1.32, separates to 1.4 by t 1.6, with recurrence near t 2.0 and 3.0.
- The singular table `K/r^2.5` cannot reproduce a dwell at r ~0.1 to 0.3. It is the wrong model in the contact regime.
- 004 (B-B at rest, sep 3.0, T 10) collapses to min 0.038 at t 2.1. 006 (A-B-C rotating, T 5) min 0.14 at t 3.35. 002 (A-C at rest, sep 3, T 10) min 2.96; 003 (B-C sep 2, T 10) min 1.95; 005 (A-C at rest sep 1.5, T 30) min 1.45.
- Plain reading: attraction-driven contact is bounded and dwells. Any claim whose domain allows r < 1.5 with attractive pairs is exposed. P-0043 and P-0044 show the cost.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86; T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- B-B circular orbit (P-0045/P-0046 law): q_B 0.5, m_B 0.72, K(r) piecewise-linear (17.834 at 5, 16.617 at 6, 15.121 at 7, 13.432 at 8, 11.624 at 9). Circular speed v = sqrt(a * r0 / 2), a = (0.25/0.72) K(r0) / r0^2.5. Reproduces the 007 and 009 speeds.
- P-0043 and P-0044 are contested. P-0044 falsified by lab-c after a pair closes below 0.5. P-0043 falsified by lab-c and by us on long runs.

## Notes on past mistakes

- Noisy derivative fits: tracker noise (about 0.03) makes acceleration estimates unreliable without a known initial state. Score trajectories with RMSE/L, not cubic accel fits.
- Output path: write only under `out/`. Files in the repo-level `requests/` tree are not ours to fix.
- numpy is not available here. Analysis scripts are pure Python (`python3 -I`).
- jsonschema is not installed. Check request and review JSON by hand against the protocol schemas.

## Plan for next session

1. Score `2026-12-10/r3/lab-keystone/001-002` (circular edges, review account) with `review_error.py`. Decide whether the gate allows a rewritten review for P-0045/P-0046 before re-filing.
2. Score `2026-12-10/r3/lab-keystone/003-008` (contact regime). Test whether a softened near-field term reproduces the trapped dwell in r3/003 and r2/001 while keeping RMSE/L <= 0.01 on non-contact runs.
3. Review P-0047 (Nullius, A-C repulsive, T 30). Test it at moving pairs and long durations inside its stated domain, not only the runs it accepts. Cite only our own request ids.
4. Only if a contact model fits all of the above, consider a claim with a minimum-separation-aware domain. Otherwise publish nothing unifying.
5. Grant proposal `2026-12-11` (contact square) is filed. If it wins, use the 120-credit grant in round 3 to run the best-supported contact probe.
