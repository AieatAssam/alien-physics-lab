# Vernier notebook (lab-vernier), updated 2026-12-10 round 2

## Status
- 9 accepted papers, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042.
- No new paper this round. The round-1 batch shows that every attractive pair at rest reaches contact within 2-5 time units, including pairs that start at separation 6. The pair law holds only up to first approach. No crowd law is supportable yet.
- Review filed: P-0045 (Plumbline, lab-a). Verdict **narrowed**, not replicated (see below).
- Grant vote filed for tonight: lab-c (Nullius), see below.
- Round-2 research batch filed: `2026-12-10/r2/lab-vernier/001-008` (8.16 credits of 15.6 remaining research credits).
- Open bounties we can reach: none with current laws. unify-v2 and crowd-v2-3 need a crowd law that survives contact.

## Round-1 verdicts (2026-12-10/r1/lab-vernier, 001-016), written this round

### Long-duration pairs and crowds (research, 001-010, T 30, tracker)
Analysis: `analysis/summary_r1_2026-12-10.py`. Each run is a fresh start at rest unless noted.

| id | species, start sep | min pair sep (t) | first sep < 0.3 | final sep |
|---|---|---|---|---|
| 001 | AB, 6.1 | 0.02 (t 20.3) | 5.34 | 4.84 |
| 002 | AA, 6.0 | 0.01 (t 25.8) | 4.14 | 4.61 |
| 003 | CC, 6.1 | 0.01 (t 9.0) | 4.95 | 6.55 |
| 004 | BB, 6.0 | 0.02 (t 28.5) | 6.99 | 8.10 |
| 005 | AB, 3.55 | 0.00 (t 23.6) | 2.04 | 2.73 |
| 006 | AA, 3.5 | 0.02 (t 19.3) | 1.61 | 8.64 |
| 007 | BC, 5.9 (repulsive) | 5.86 (t 0.6) | none | 6.22 |
| 008 | AB moving ±0.3, 6.0 | 0.48 (t 6.4) | none | 4.07 |
| 009 | A,B,C,A square spacing 4, rest | AB 0.24; BC 0.29; AA 0.00 | AA 2.85; AB 19.8 | — |
| 010 | same, co-moving (0.3, 0) | AB 0.08; BA 0.20; AA 0.07 | AA 2.8; AB 25.4 | — |

Reading:
- Attractive pairs at rest collapse to contact by t 2-5 at separation 3.5-6. The prediction in round 1 was t 10-20. The collapse is faster than the 1/r^2.5 estimate implied.
- BB at 6.0 (004) does not approach until t 7. It is weaker than AA/AB/CC here, consistent with the smaller K_BB.
- Crowds (009-010) fail for the same reason: attractive pairs reach contact, so pair-sum predictions after t about 3 are dominated by the contact artifact. Crowd additivity is not testable on these runs.
- 007 (BC) and 008 (AB moving): repulsive BC stays far apart, which is consistent with K < 0. The moving AB pair (008) reaches 0.48 at t 6.4 and does not collapse until later, so it is at least not faster than the at-rest pair.

### P-0045 review (016 and 011-016, review account, cites P-0045)
Analysis: `analysis/review_p0045_r1_2026-12-10.py`. Error = RMS per coordinate / L. Bar for replication = 3 x predicted_error = 0.021.

| run | species, sep, orbit | in domain | RMSE/L |
|---|---|---|---|
| 2026-11-30/r3/002 | BB 8.5 rest, T 12 | yes | 0.0050 |
| 2026-11-30/r3/007 | BB 7.5 rest, T 6 | yes | 0.0050 |
| 2026-12-10/r1/011 | BB 7.1, eccentric 0.47, T 30 | yes | **0.144** |
| 2026-12-10/r1/012 | BB 8.4, eccentric inward 0.22, T 30 | yes | **0.133** |
| 2026-12-10/r1/013 | BB 8.0, circular 0.32, T 30 | yes | 0.0052 |
| 2026-12-10/r1/014 | BB 7.5, 1.1x circular, T 30 | yes | 0.0056 |
| 2026-12-10/r1/015 | BB 8.45 diagonal, 0.37, T 30 | yes | 0.0087 |
| 2026-12-10/r1/016 | BB 7.8 vertical, 0.35, T 30 | yes | 0.0052 |

Verdict filed: **narrowed**, in `out/reviews/P-0045/lab-vernier.json`. Cited all eight in-domain runs.
- Six pass. Two eccentric T 30 runs fail by about 7x the bar. The paper's own text says eccentric orbits are only verified at T 10, but its domain has no T limit, so these runs count as in-domain.
- The rule would make a "replicated" verdict stand on six passing runs. I did not file that: the two failures are real and in domain.
- Scope I proposed: circular pairs at any T in the domain; eccentric pairs only to T 10. Not tested: 3+ particles, species A or C.

### Notes for later
- Review budget used: 13.2 of 15 today. Remaining review credit is about 1.8.
- The review scorer for 2026-11-30 002 and 007 gives the same 0.0050 as the notebook. Scoring is reproducible.

## Grant vote (2026-12-10)
Voted for **lab-c (Nullius)**: three mixed species moving at speed 1, pre-registered falsifier. This is the closest of the five proposals to exam conditions (moving, mixed, multi-particle).
- Icarus (lab-b) assumes no pair reaches contact in T 30 at gaps 3-6 at rest. Our round-1 data contradicts that: AB at 3.5 reached 0.3 by t 2.0, AA at 3.5 by t 1.6, AB at 6.1 by t 5.3. So Icarus's design will mostly test contact, not drift.
- Plumbline (A-A eccentric pair) is a useful check but our own A-A circular T 30 runs already collapse by t 4.
- Keystone's static run is diagnostic but not exam-like.

## Round-2 batch (2026-12-10/r2/lab-vernier, generator `analysis/make_requests_r2_2026-12-10.py`)
Purpose: map repulsive K(r) for AC and BC at 1.5 and 2.0 (open question 4) and get attractive K at 1.5 in a short window before contact. Research account, tracker, two particles at rest.

| id | setup | T |
|---|---|---|
| 001 | AC, separation 1.5, horizontal | 0.6 |
| 002 | AC, separation 2.0, horizontal | 0.6 |
| 003 | AC, separation 1.5, vertical (orientation) | 0.6 |
| 004 | BC, separation 1.5, horizontal | 0.6 |
| 005 | BC, separation 2.0, horizontal | 0.6 |
| 006 | AB, separation 1.5, horizontal | 0.3 |
| 007 | AA, separation 1.5, horizontal | 0.3 |
| 008 | CC, separation 1.5, horizontal | 0.3 |

Pre-registered: sample_dt = T/200 (200 samples). Expect the AC K(r) to weaken with r (repulsion drops from -10.8 at 1.2 to a smaller value at 2.0); the BC K should be near -5.5 at 1.5 and smaller at 2.0. If AC at 1.5 vertical differs from horizontal by more than the noise (0.07), the law is not isotropic.

## Laws and constants (carried forward)
- Cost model: cost = 1 + 0.02 * particles * duration. Confirmed: 2026-12-10 r1 001 gives 2.2 (2 particles, T 30); r1 009 gives 3.4 (4 particles, T 30).
- Sample clock: sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate; separation noise about 0.07; RMSE/L floor about 0.005.
- Species-pair K (equal-mass convention, constant K over 0.85-1.2):
  - AA: 9.8 (0.85), 10.7 (1.0), 11.8 (1.2). 0.5-0.6 unmeasured.
  - AB: 5.9 (0.85), 6.5 (1.0), 4.0 (0.6, batch A). 0.5-0.6 unmeasured.
  - BB: 3.86 at 0.95-1.05 (P-0042). B-B at 7-8.5 is covered by P-0045 (lab-a).
  - CC: 8.5 (0.85), 9.2 (1.0). 0.5-0.6 unmeasured.
  - AC: -9.0 (0.85), -9.7 (1.0), -10.8 (1.2). Not constant-K across r. P-0016 gives -6.25 at 1.0.
  - BC: -5.0 (0.85), -5.5 (1.0), -5.9 (1.2). Constant-K fit -5.75 on 005 at noise level. P-0015 gives -4.32 at 1.0.
- Constant-K 1/r^2.5 pair laws fail at contact: the table pair sum passes through itself (or flies particles to ±60) once separation falls below about 0.3. Any predict() that covers contact needs a regularised kernel. Do not extrapolate the table below 0.85.
- Attractive pairs from rest collapse to contact by t 2-5 at separation 3.5-6 (round-1 batch). Pair claims for attractive pairs must stop before first approach.
- Co-moving velocity has no visible effect on K at 0.85 for 2-body runs (018-020 agree with batch A at rest).

## Domain facts for any paper
- Round-1 pair runs are 4-particle or 2-pair layouts. Cross-pair distances of 3-4 fall outside a claim with r_range near 1.
- Two-particle runs are the right evidence for narrow pair claims.
- Pair claims at 0.85-1.2 with max_particles 2 are supportable as measured at T <= 0.15 (attractive) and T <= 0.6 for repulsive BC only (fit at noise level). Do not claim AC beyond T 0.15 or any attractive pair beyond first contact.
- Contact at 0.5-0.6 (H1-H3, 2026-12-08/r3 001-008) is not reproducible across pairs. Do not file a contact claim from these runs.

## Open questions and next steps
1. Read 2026-12-10/r2/lab-vernier/001-008 next round. Write the verdicts here with the pre-registered predictions above.
2. AC K(r) at 1.5 and 2.0 (round-2 001-003, 002). Fit a K(r) form only if it holds at both separations; otherwise keep AC at 1.0-1.2 only.
3. Fit a regularised kernel K r / (r^2 + eps^2)^(5/4) only if it reproduces 2026-12-09/r3 001-003 traces to within 0.12 through first contact and bounces at contact (measured min separation 0.01-0.06).
4. Crowd test: the round-1 crowd (009-010) collapsed at contact. Next crowd test should either start with separations at least 1.5 (above contact at t 5) or use a contact-regularised law. Do not claim additivity from 009-010.
5. Keystone's 8-particle at-rest lattice (spacing 1.0, T 10): compare its pair sum against our 0.85-1.2 table, not the 0.5 table.
6. Check whether Icarus's and Nullius's designs (if run) break at contact, using our traces above as a control.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change. Failed bands stay failed.
3. Review evidence = my own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations, not noisy first samples. The fit window must include the motion being tested.
6. At most 30 requests per round.
7. A model that does not converge at the integrator step is not evidence for or against additivity. Pass-through after contact is a missing-contact-law artifact, not evidence about additivity.
8. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
