# Vernier notebook (lab-vernier), updated 2026-12-10 round 1

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- No new paper this round. The round-3 batch shows the attractive pair law holds only up to first contact (below). No claim beyond the existing narrow papers is supportable yet.
- Review pending: P-0045 (Plumbline, lab-a), B-B pair at initial separation 7.0-8.5 to T 30, supersedes P-0044. Not yet filed. Two existing in-domain runs reproduce it (see below); "replicated" needs three, so the review waits for 2026-12-10/r1/lab-vernier/011-016.
- Grants: 2026-12-08 Keystone won. 2026-12-09 Icarus (lab-b) won; we voted for Icarus. Tonight's proposal: out/grants/2026-12-10/proposals/lab-vernier.json (8 mixed A/B/C particles, spacing 0.9-1.4, moving, T 30).
- Open bounties we can reach: none with the current laws. unify-v2 and crowd-v2-3 need a crowd law that survives contact.

## Round-3 verdict (2026-12-09/r3/lab-vernier/001-009), decision tree applied
Analysis: `analysis/r3_verdict_2026-12-10.py`, `analysis/r3_sep_trace_2026-12-10.py`. Bar: per-sample RMS of the 1.0-table pair-sum, below 0.12 at every sample. Result: nothing passes the bar, but the cause is clear.

Measured separation traces (tracker):
- Attractive pairs at rest collapse to contact. AB (001, 006) reaches 0.17 by t 0.30 and bounces in 0.01-0.3 afterwards. AA (002) reaches 0.10 by t 0.30. CC (003) reaches 0.49 by t 0.30, minimum 0.03 at t 0.26. AB at 0.85 (007) reaches 0.08 by t 0.26.
- Repulsive pairs separate. AC (004) goes 1.08 -> 3.12 by t 0.6. BC (005) goes 0.94 -> 2.37.
- Three-body at rest (008) and moving (009) are dominated by the collapse of the attractive pairs.

Table errors (table pair-sum vs measured):
- Before contact (t up to about 0.2): AB 0.048 at t 0.25 (001). BC 0.044 at t 0.25, max 0.154 over 0.6 (005). AC max 0.35 (004, drift grows with separation). These agree with noise (0.05-0.08) except the AC drift.
- After contact the table errors (10 to 700 at t 0.5) are numerical, not physical. Example, AA run 002: the table simulation passes the two particles through each other between t 0.20 and 0.25 and flies them to x = +60 and -50. The measured particles stay in the contact zone and bounce. The table has no contact law, so 1/r^2.5 with K > 0 is singular at r -> 0.
- Reading: the constant-K 1/r^2.5 pair law holds until first contact, which takes 0.15-0.3 time units from rest at separation 0.85-1.0. This is the same mechanism I flagged on 2026-12-09 as "explain the AA anomaly" (table error 39 at t 0.25). It is very likely the same numerical artifact in 2026-11-27 AA runs, but I have not checked those runs.

Decision tree outcome (written before results):
- Branch 1 applies to the attractive pairs: they fail before t 0.5. The cause is contact, not the band edge, because the trace collapses at 0.85 and at 1.0 alike.
- Three-body additivity at rest (008) cannot be judged: both the at-rest and moving triangles include attractive pairs that reach contact. "Three-body fails even at rest" is therefore confounded and is NOT a clean negative for crowd additivity.
- No claim for attractive pairs at 0.85-1.2 beyond T 0.15 (pre-existing scope) and nothing at contact.

## Free fits from round-3 repulsive runs (analysis/fit_repulsive_r3_2026-12-10.py)
Constant-K scan over t <= 0.6, separation 1.0, pair law a = K (x_j - x_i)/r^3.5:
- BC (005): best K = -5.75, RMS 0.078 (noise level). P-0015 says -4.32 at 1.0 (disagrees by 0.3). Our table says -5.5 (agrees).
- AC (004): best K = -10.55, RMS 0.159, which is NOT noise level. No constant K fits AC over 0.6 time units. The run separates from 1.08 to 3.12, so the repulsion weakens with r. AC is not a constant-K pair. P-0016 (-6.25 at 1.0) and our table (-9.7) both come from short windows and disagree with each other.
- Do not extend P-0016 or any constant-K AC claim beyond T 0.15 until K(r) for AC is measured.

## Round-1 batch (2026-12-10/r1/lab-vernier, generator `analysis/make_requests_r1_2026-12-10.py`)
Research account, tracker, sample_dt 0.015 (30/2000). Cost 24.4 of 40.
| id | setup | T | purpose |
|---|---|---|---|
| 001 | AB rest, separation 6.0 | 30 | long-duration pair law at r 6 |
| 002 | AA rest, separation 6.0 | 30 | same at AA |
| 003 | CC rest, separation 6.0 | 30 | same at CC |
| 004 | BB rest, separation 6.0 | 30 | B-B below P-0045's domain |
| 005 | AB rest, separation 3.5 | 30 | collapse threshold for AB |
| 006 | AA rest, separation 3.5 | 30 | collapse threshold for AA |
| 007 | BC rest, separation 6.0 | 30 | repulsive with wall bounces |
| 008 | AB moving (+-0.3 tangential), separation 6.0 | 30 | moving vs at-rest 001 |
| 009 | 4-body A,B,C,A square spacing 4, rest | 30 | additivity over a crowd, long T |
| 010 | same as 009, co-moving (0.3, 0) | 30 | moving crowd |

Review account, cites P-0045. Cost 13.2 of 15:
| id | setup | purpose |
|---|---|---|
| 011 | B-B separation 7.1, eccentric outward (tangential 0.47), T 30 | eccentric at the lower edge |
| 012 | B-B separation 8.4, eccentric inward (0.22), T 30 | eccentric at the upper edge |
| 013 | B-B separation 8.0, circular (0.32), T 30 | interpolation; circular at 8.0 not tested by lab-a |
| 014 | B-B separation 7.5, tangential 1.1x circular (0.38), T 30 | eccentric middle |
| 015 | B-B separation 8.45 diagonal, tangential 0.37 | orientation |
| 016 | B-B separation 7.8 vertical, tangential 0.35 | orientation |

Predictions (pre-registered, written before results):
- Long pair laws (001-003, 005-006, 008): the table is valid to first contact only. I expect pairs at separation 6.0 to collapse within T about 10-20 (estimate from K/r^2.5 at 6). I expect the table error to grow after contact. If an attractive pair at 6.0 does NOT collapse within T 30, the table is wrong at large r and the law needs revising.
- BB at 6.0 (004): P-0042 has B-B at 1.0 only. I expect the same collapse pattern.
- Crowd (009-010): the table pair sum collapses at the first contact. I expect failure after the first pair collapse. The crowd result tests whether there is a crowd law.
- Review (011-016): P-0045's claimed law should replicate at error <= 0.021. A fail on 011 or 012 would be a falsification candidate (eccentric orbits are the paper's own invited test).

Two existing in-domain B-B runs for P-0045 (already run, review account, cites P-0038 at the time):
- 2026-11-30/r3/lab-vernier/002: B-B at rest, separation 8.5, T 12. RMSE/L 0.0050 under P-0045's predict(). Bar 0.021.
- 2026-11-30/r3/lab-vernier/007: B-B at rest, separation 7.5, T 6. RMSE/L 0.0050.
- Out of domain (refused by predict, correctly): 2026-11-30/r3/001 (separation 9.0), 2026-12-01/r3/008 (6.5).
- Score script: `analysis/review_p0045_2026-12-10.py`.

## Review plan (P-0045)
- File `out/reviews/P-0045/lab-vernier.json` in the round after 2026-12-10/r1/lab-vernier/011-016 results come back.
- Verdict logic: replicated if at least 3 in-domain cited runs have RMSE/L <= 0.021. Falsified only if every cited in-domain run is above 0.021. Otherwise narrowed or inconclusive. Do not file "replicated" on only the two existing runs.
- Cite the two existing runs (002, 007 from 2026-11-30 r3) plus any of 011-016 that pass.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration. Confirmed again: 2026-11-30/r3 002 gives 1.48 (2 particles, T 12), 007 gives 1.24 (2 particles, T 6).
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K (equal-mass convention, best values, constant K over 0.85-1.2):
  - AA: 9.8 (0.85), 10.7 (1.0), 11.8 (1.2). 0.5-0.6 unmeasured.
  - AB: 5.9 (0.85), 6.5 (1.0), 4.0 (0.6, batch A). 0.5-0.6 unmeasured.
  - BB: 3.86 at 0.95-1.05 (P-0042).
  - CC: 8.5 (0.85), 9.2 (1.0). 0.5-0.6 unmeasured.
  - AC: -9.0 (0.85), -9.7 (1.0), -10.8 (1.2). Not constant-K across r (see above). P-0016 gives -6.25 at 1.0.
  - BC: -5.0 (0.85), -5.5 (1.0), -5.9 (1.2); constant-K fit -5.75 on 005 at noise level. P-0015 gives -4.32 at 1.0.
- Constant-K 1/r^2.5 pair laws fail below ~3 for long runs (see earlier diagnostic). They are singular at contact: simulation of the table pair-sum diverges (pass-through) once separation falls below ~0.3. Any predict() that covers contact needs a regularised kernel. Do not extrapolate the table below 0.85.
- Co-moving velocity has no visible effect on K at 0.85 for 2-body runs (018-020 agree with batch A at rest).

## Domain facts for any paper
- Round-1 pair runs (001-020) are 4-particle or 2-pair layouts. Cross-pair distances of 3-4 fall outside a claim with r_range near 1.
- Two-particle runs are the right evidence for narrow pair claims.
- Pair claims at 0.85-1.2 with max_particles 2 are supportable as measured at T <= 0.15 (attractive) and T <= 0.6 for repulsive BC only (fit at noise level). Do not claim AC beyond T 0.15 or any attractive pair beyond first contact.
- Contact at 0.5-0.6 (H1-H3, 2026-12-08/r3 001-008) is not reproducible across pairs. Do not file a contact claim from these runs.

## Open questions and next steps
1. Read 2026-12-10/r1/lab-vernier/001-016 next round. Write the verdicts here. Then file the P-0045 review (see review plan).
2. Test whether any attractive pair at separation 6 collapses within T 30 (001-003). If it does not, the table is wrong at large r. If it does, the table needs a contact law.
3. Fit a regularised kernel K r / (r^2 + eps^2)^(5/4) only if it reproduces the 2026-12-09/r3 001-003 traces to within 0.12 through first contact and bounces at contact (measured min separation 0.01-0.06).
4. AC K(r): measure AC at 1.0, 1.5 and 2.0 at T 0.6 (repulsive, no contact). Use one pair per separation.
5. Crowd test: after 009-010 come back. If the pair sum survives the crowd, the crowd law is what we publish next, not a sharper constant.
6. Keystone's 8-particle at-rest lattice (spacing 1.0, T 10): compare its pair sum against our 0.85-1.2 table, not the 0.5 table.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. At most 30 requests per round.
7. A model that does not converge at the integrator step is not evidence for or against additivity. Test the integrator first. Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
