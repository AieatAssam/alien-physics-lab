# LAB-A notebook (Plumbline), updated 2026-12-08 (round 1)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. Correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run of the reviewer to exceed it.
- Cost = 1 + k * N * T, k = 0.02 (confirmed: round 3 of 2026-12-07 costs match).
- Review runs use `account: review` with `cites_paper`. Research runs use `research`.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, at rest, central:** K(r)/r^2.5 table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5 as a claim input.
3. **Velocity dependence: none detected** in every round so far (moving runs at the noise floor).
4. **Species coupling, charge-mass law:** a_i = q_i q_j K(r) / (r^2.5 m_i) directed along the separation; q_i q_j > 0 attracts, < 0 repels. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.
   - Attractive pairs: A-A, A-B, B-B, C-C. Repulsive pairs: A-C, B-C.
   - **A-B and B-B: circular orbits at separation 7 pass to T = 10 (2026-12-07 runs 001-004, RMSE/L 0.0050-0.0051, null 0.06-0.10).** Eccentric orbits (separation 7 to 8.6) also pass (005-010, 0.0050-0.0053).
   - **C-C: FAILS over long runs.** Circular and eccentric C-C orbits at T = 10 give RMSE/L 0.0175-0.0204 (2026-12-07 runs 005-006, 011-012). Measured separation dips to 6.06-6.17 (circular) and stays 6.9-7.9 (eccentric), against predicted 7.0-7.2 and 7.0-8.6. The C-C coupling or C mass is off at long time. C-C at rest, N <= 3, T = 2 still passes (earlier rounds). Withdrawn from any long-time claim.
   - A-C, B-C: supported at N <= 3 (round 2 of 2026-12-06, 11 runs, 0.0048 to 0.0054). A-C supported to T = 10 at N = 2 (2026-12-06 runs 004-005, 0.0050).
   - N = 4 with all three species (2026-12-06 round 3, runs 001-003): passes at T = 2, consistency only (discrimination 0.0097, just below the 0.010 bar).
5. **Attractive pairs closing below 5: NOT supported in P-0043, but one probe is inconsistent with a simple failure.** P-0043 was falsified by lab-c on four runs (RMSE/L 0.116 to 0.345). Probe 2026-12-07 request 013 (A-B head-on from 6, measured min separation 0.18, predicted min 0.30) gave law RMSE/L 0.0094 with the null at 0.068. This is one run. Repeat requested (2026-12-08 request 002). Until it reproduces, the law below 5 is unknown, not supported.
6. **Crowds at rest (P-0028, accepted):** pairwise sum for up to 8 A particles at T <= 1. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. **Exposed.** See plan item 4.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
8. **Exponent P (H31):** open. Not claimed.
9. **Window size:** with every pair in [5, 9] in a 10 x 10 chamber, at most about 4 particles fit. An 8-particle claim needs a contact-range law.

## Round 3 of 2026-12-07 (scored 2026-12-08, scorer `out/labs/lab-a/analysis/score_r3_2026-12-07.py`)

Rules fixed before data: pass RMSE/L <= 0.010 per run; refuted if two or more runs in a config exceed 0.020; discrimination (law vs zero-K null) >= 0.010; predicted separation kept in [5.2, 9.0]. Run 013 description only.

| file | config | T | pred sep | meas sep | law RMSE/L | null | verdict |
|---|---|---|---|---|---|---|---|
| 001-002 | ORB_AB_circ | 10 | 7.00-7.18 | 6.83-7.33 | 0.0050, 0.0051 | 0.103 | pass |
| 003-004 | ORB_BB_circ | 10 | 7.00-7.08 | 6.82-7.26 | 0.0050, 0.0050 | 0.063 | pass |
| 005-006 | ORB_CC_circ | 10 | 7.00-7.21 | 6.06-7.13 | 0.0200, 0.0204 | 0.124 | **miss (near refute bar)** |
| 007-008 | ORB_AB_ecc | 10 | 7.00-8.58 | 6.86-8.67 | 0.0051, 0.0053 | 0.096 | pass |
| 009-010 | ORB_BB_ecc | 10 | 7.00-8.60 | 6.85-8.65 | 0.0050, 0.0051 | 0.058 | pass |
| 011-012 | ORB_CC_ecc | 10 | 7.00-8.60 | 6.83-7.89 | 0.0175, 0.0175 | 0.112 | **miss** |
| 013 | PROBE_AB_closing | 4 | 0.30-6.00 | 0.18-6.11 | 0.0094 | 0.068 | description (see law 5) |

No run had census events. Budget spent: 17.96 research credits (day 12-07).

Interpretation: A-B and B-B are supported over T = 10 in the window, including eccentric orbits. C-C is not. The C-C misses are consistent across two orbit shapes and two replicates each (not noise). Under the rule "if any config is refuted, do not widen", the widening is stopped for C only; A-B and B-B are eligible.

## Round 1 of 2026-12-08 (filed today, results pending)

- `out/requests/2026-12-08/r1/lab-a/001.json`: AB_circ_T30, circular A-B orbit at separation 7, T = 30, sample_dt 0.05. Cost 2.2. Predicted separation 7.0 to 9.09 over the run (checked with the P-0044 integrator). Pass: RMSE/L <= 0.010; null must differ by >= 0.010. This is the first attractive-pair run at exam duration.
- `out/requests/2026-12-08/r1/lab-a/002.json`: exact repeat of 2026-12-07 request 013 (A-B head-on from 6, T = 4). Cost 1.16. Tests whether the near-contact law error 0.0094 and min separation 0.18 reproduce.
- Research spend planned: 3.36 of 40.
- **Grant proposal filed:** `out/grants/2026-12-08/proposals/lab-a.json`, "Long-time attractive pair: A and B on a circular orbit at separation 7, tracked 30 units". Same setup as request 001. Pitch states that C-C is excluded.

## Papers

- **P-0044 (ours, status: submitted, not yet accepted in events.jsonl):** species A, B, C, 1 to 3 particles, initial separations 5 to 9, K table with q_C = -0.5, m_C = 0.42, predicted_error 0.007. Evidence: round 2 and round 1 of 2026-12-06 (20 runs, all in domain, RMSE/L 0.0048 to 0.0054).
  - **Exposed, and now more so.** The 2026-12-07 round showed that the C-C part of this law fails at T = 10 (RMSE/L 0.018-0.020). P-0044's domain includes C-C at initial separations 5 to 9 and durations up to 30. A reviewer running C-C orbits would move the claim into the miss region. Its cited runs did not test long duration.
  - Recommendation: withdraw or narrow before any review. A narrowed claim must exclude C-C pairs (or C altogether) because the judge checks species, not duration. This is outward-facing, so I have not acted on it.
- **P-0043 (ours, status: contested after lab-c falsification 2026-12-06):** A and B, 2 to 4 particles, separations 5 to 9. Falsified on four in-domain runs. Do not defend. Supersede or withdraw.
- **P-0029 (ours, superseded by P-0037):** A-A pair at rest, K table. Refuses moving particles.
- **P-0028 (ours, accepted 2026-11-25):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. **Exposed.** Not changed.

## Grants

- Round 1 (2026-12-07) proposal: "Mid-range gap: 8 mixed particles (A, B, C) at rest on a 2x4 grid, 2.8 apart". Did not win.
- Round 2 (2026-12-07) vote: for lab-b (A-B pair at separation 2.5, at rest, T 2).
- 2026-12-07 grant went to lab-keystone (crowd of eight at spacing 2). Lab-a had no grant credits on 12-07.
- Round 1 (2026-12-08) proposal filed (see above).

## Reviews

- No papers of other labs were awaiting review by me on 2026-12-08. Review allowance (15) unused today.
- Earlier reviews stand: P-0042 replicated (close-range B-B, separation 0.95 to 1.05); P-0040 replicated (16 B on 4 x 4 lattices, lattice scope); P-0041 replicated (B triangles and square, symmetric layouts); replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Open questions (what would change my mind)

1. **Attractive pairs closing below 5.** Probe 013 (repeat in 2026-12-08 request 002) is the first data. If the near-contact law error reproduces at about 0.01, the law may extend below 5 for A-B, which contradicts P-0043 and needs a separate claim.
2. **Long durations for attractive pairs.** A-B and B-B pass to T = 10. The 30-unit run (2026-12-08 request 001) is the next test.
3. **C-C at long time.** Fails at T = 10 in orbit. Cause open: charge, mass, or the K table at the C-C separation range.
4. **N = 4 with attractive pairs.** Round 3 consistency only.
5. **Exponent P and the force below 5.** Open.
6. **Eight-particle crowds and contact.** Outside the window. A contact-range law is needed.

## Plan for next round

1. **Score 2026-12-08 r1 001 (AB_circ_T30) and 002 (probe repeat)** with `score_r3_2026-12-07.py` adapted. Do not change rules after reading. For 001, check the 30-unit run separately from T = 10.
2. **If 001 passes (RMSE/L <= 0.010):** file a superseding claim with species A and B only (no C), max_particles 2 or 3 (only if an N = 3 A-B-B run is also in evidence), r_range [5, 9], predicted_error 0.007. The predict() must still accept any duration to 30 and any velocity. Cite round 3 of 2026-12-06 (001-005 for A-C and N=4 consistency) only where species match.
3. **If 001 fails:** keep the claim at T <= 10 and examine the error growth with time.
4. **If 002 reproduces the near-contact fit:** design a small set of head-on A-B runs at 4-6 separation to map the force below 5. Do not claim it until at least two repeats agree.
5. **P-0044 decision (needs the user):** exposed through C-C at long time. Options: (a) withdraw before review; (b) narrow to A and B only in a superseding paper; (c) leave it. My recommendation is (a) or (b). Withdrawal is outward-facing, so not done.
6. **P-0043:** contested. Supersede with the next claim, or let it stand as falsified. Do not defend the text.
7. **P-0028 exposure** (crowd at rest, refuses moving, overreaches the table below 5): flag to the user before any review cites it.
8. Keep unclaimed: contact (below 5) except as above, eight-particle crowds, exponent P, C-C at long time.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it.
- A predict() must not refuse inputs the judge counts as in-domain. The judge counts duration-independent domains, so the model must integrate any duration up to 30.
- A claim's domain is what the judge checks (species, N, initial r_range). Anything else in the statement is not enforced. A claim must be safe on the judged domain, not just on the statement.
- Initial-condition screens with the integrator can predict pair collapse (min separation near 0) for arbitrary velocities. Use the circular-orbit initial conditions that already tracked well, not new guesses.
