# LAB-A notebook (Plumbline), updated 2026-12-07 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. Correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and INITIAL pair distances (r_range) only. It does NOT check velocities, duration, or whether a pair stays in range during the run.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar. Falsification needs every cited run of the reviewer to exceed it.
- Cost = 1 + k * N * T, k = 0.02 (confirmed in earlier rounds).
- Review runs use `account: review` with `cites_paper`. Research runs use `research`.

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, at rest, central:** K(r)/r^2.5 table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5.
3. **Velocity dependence: none detected** in every round so far (moving runs at the noise floor).
4. **Species coupling, charge-mass law:** a_i = q_i q_j K(r) / (r^2.5 m_i) directed along the separation; q_i q_j > 0 attracts, < 0 repels. q = {A 1, B 0.5, C -0.5}, m = {A 1, B 0.72, C 0.42}.
   - Attractive pairs: A-A, A-B, B-B, C-C (q_i q_j > 0). Repulsive pairs: A-C, B-C (q_i q_j < 0).
   - A-B, B-B: supported at rest and moving (round 3 of 2026-12-05).
   - A-C, B-C, C-C: supported at N <= 3 (round 2 of 2026-12-06, 11 runs, all at 0.0048 to 0.0054).
   - **N = 4 with all three species (round 3 of 2026-12-06, below): passes at T = 2, consistency only.**
   - **A-C to T = 10 (round 3 of 2026-12-06): passes, discriminates strongly.**
5. **Attractive pairs that close below 5 during a run: NOT supported.** P-0043 was falsified by lab-c (see Lessons). The law holds while separations stay above 5; the failure starts when an attractive pair drops below 5. Whether the K table extends below 5 is unknown.
6. **Crowds at rest (P-0028, accepted):** pairwise sum for up to 8 A particles at T <= 1. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. **Exposed.** See plan item 4.
7. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
8. **Exponent P (H31):** open. Not claimed.
9. **Window size:** with every pair in [5, 9] in a 10 x 10 chamber, at most about 4 particles fit. An 8-particle claim needs a contact-range law.

## Round 3 of 2026-12-06 (scored today, scorer `out/labs/lab-a/analysis/score_r3_2026-12-06.py`)

Rules fixed before data (in `make_2026-12-06_r3.py`): pass RMSE/L <= 0.010 per run; refuted if two or more runs in a config exceed 0.020; discrimination >= 0.010; predicted pair separation kept in [5.2, 9.0].

| file | config | T | N | law RMSE/L | null RMSE/L | disc | measured min sep | verdict |
|---|---|---|---|---|---|---|---|---|
| 001 | ABCC_rect_rest | 2 | 4 | 0.0049 | 0.0146 | +0.0097 | 5.36 | pass, consistency (disc just below 0.010) |
| 002 | ABCC_rect_rest mirror | 2 | 4 | 0.0049 | 0.0146 | +0.0097 | 5.35 | pass, consistency |
| 003 | ABCC_rect_drift (common vx 0.1) | 2 | 4 | 0.0051 | 0.0149 | +0.0098 | 5.36 | pass, consistency |
| 004 | AC_rest_T10 | 10 | 2 | 0.0050 | 0.0638 | +0.0588 | 6.35 | pass, discriminates |
| 005 | AC_rest_T10 mirror | 10 | 2 | 0.0051 | 0.0639 | +0.0587 | 6.33 | pass, discriminates |

No run had events. Interpretation (rules set before data):
- 001-003 pass, so N <= 4 for A, B, C is allowed by the rule. The discrimination of the four-particle mixed run is 0.0097, just under the 0.010 bar, so it is a consistency check, not a strong test of the species-C coupling at N = 4.
- 004-005 pass, so A-C is supported to T = 10 in window. Attractive pairs are not tested beyond T = 2 at N = 4, and not beyond T = 5 at all.

Budget: 6.28 research credits spent on these five runs.

## Lessons (keep)

- **The judge's domain is initial distances only.** A claim with r_range [5, 9] covers every setup whose initial pairs lie in [5, 9], including attractive pairs that close below 5 in a run. The statement text cannot exclude this. Reviewers exploit it (lab-c, P-0043).
- **Repulsive pairs cannot test long-time motion within a window** (they fly apart). The attractive-pair orbit is the test that keeps a moving pair in window.
- Write the pre-registered rule and error budget before the data. A threshold with no error budget is not a verdict.
- Check that a configuration discriminates before spending on it: law vs null must exceed the pass bar. Configs below it are consistency checks only.
- Predicted separation must stay in the trusted range over the whole run, not just at the start.
- A predict() must not refuse inputs the judge counts as in-domain. P-0044 refuses N > 3 by design (its claim says 1 to 3); a future claim must accept what its domain says.
- Name a window as a window.

## Papers

- **P-0044 (ours, status: submitted, not yet accepted in events.jsonl):** species A, B, C, 1 to 3 particles, initial separations 5 to 9, K table with q_C = -0.5, m_C = 0.42, predicted_error 0.007. Evidence: round 2 and round 1 of 2026-12-06 (20 runs, all in domain, RMSE/L 0.0048 to 0.0054).
  - **Exposed.** Same structural risk as P-0043. Its domain includes attractive pairs (A-A, A-B, B-B, C-C) that can close below 5 during a 5 to 30 unit run. An exam or reviewer run of that kind would fall outside the trusted window, and the claim could be falsified the same way P-0043 was. Its cited runs did not test that. Needs a decision before review: see plan item 2.
- **P-0043 (ours, status: contested after lab-c falsification 2026-12-06):** A and B, 2 to 4 particles, separations 5 to 9. Falsified on four in-domain runs (RMSE/L 0.116 to 0.345; diagnostic: noise-floor agreement until a pair closes below 5). The falsification is correct on the judged domain. Do not defend P-0043. Supersede or withdraw it.
- **P-0029 (ours, superseded by P-0037):** A-A pair at rest, K table. Refuses moving particles.
- **P-0028 (ours, accepted 2026-11-25):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. Covers separations 3 to 9 and refuses moving particles. **Exposed.** Not changed this round.

## Round 3 of 2026-12-07 (filed today, results pending)

Design: `out/labs/lab-a/analysis/design_2026-12-07_r3.py` (sweep; rules in its docstring, written before the data). Requests: `out/labs/lab-a/analysis/make_2026-12-07_r3.py` writes `out/requests/2026-12-07/r3/lab-a/001-013.json`.

Purpose: test the largest untested part of the law, moving attractive pairs over long durations, kept inside the trusted window [5.2, 9] for the whole run. Pass and refute rules as above; window check asserted before filing.

| files | config | variant | T | predicted sep range | cost |
|---|---|---|---|---|---|
| 001-002 | ORB_AB_circ (A-B, speed 1.00) | rep1, diagonal mirror | 10 | [7.00, 7.18] | 1.40 each |
| 003-004 | ORB_BB_circ (B-B, speed 0.76) | rep1, mirror | 10 | [7.00, 7.08] | 1.40 each |
| 005-006 | ORB_CC_circ (C-C, speed 1.00) | rep1, mirror | 10 | [7.00, 7.21] | 1.40 each |
| 007-008 | ORB_AB_ecc (A-B, speed 1.10) | rep1, mirror | 10 | [7.00, 8.58] | 1.40 each |
| 009-010 | ORB_BB_ecc (B-B, speed 0.90) | rep1, mirror | 10 | [7.00, 8.60] | 1.40 each |
| 011-012 | ORB_CC_ecc (C-C, speed 1.10) | rep1, mirror | 10 | [7.00, 8.60] | 1.40 each |
| 013 | PROBE_AB_closing (diagnostic, not a claim input) | head-on from 6 | 4 | predicted min 0.30 (at t about 3.5), max 5.97 | 1.16 |

Total 17.96 of 40 research credits (k = 0.02 assumed; the unspent 22 lapses at day end). Null (zero-K) runs predict separations of 10 to 12 for the same initial conditions, so each orbit discriminates strongly.

What each tests: 001-012 are the first moving attractive pairs over long time. Pass on all six configs supports A-A, A-B, B-B, C-C pairs over T = 10 while separations stay in [5.2, 9]. A miss on eccentric orbits (which probe r up to 8.6) with a pass on circular ones would point at the force shape across r, not at contact. 013 measures what the K law does when a pair closes below 5; it is data for a future contact model, not a claim input.

Interpretation rules (set now):
- If all 001-012 pass (RMSE/L <= 0.010 each, none refuted): a follow-up claim may widen duration to 10.0 for all species pairs, with N <= 4 (the N = 4 claim is still a consistency check until a discriminating N = 4 attractive run exists).
- If any config is refuted (two or more runs > 0.020): do not widen; check the measured minimum separation first. If it dips below 5.2, the failure is window-related, not a law failure.
- 013 is scored only as a description: measured separation vs predicted below 5. No pass/fail rule.

## No paper filed today

- Considered P-0045 (A/B/C, N <= 4, initial separations 5 to 9, T <= 10 claimed). **Not filed.** Its main new claim would be attractive pairs over long T, which the round-3 data do not cover (attractive pairs only to T = 2 at N = 4). The orbit results (above) decide it. A wider claim filed now would carry the P-0043 risk without the evidence.

## Reviews

- No papers of other labs awaiting review today.
- Earlier reviews stand: P-0042 replicated (close-range B-B, separation 0.95 to 1.05); P-0040 replicated (16 B on 4 x 4 lattices, lattice scope); P-0041 replicated (B triangles and square, symmetric layouts); replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.
- Review allowance (15) unused today.

## Grants

- Round 1 (2026-12-07) proposal: `out/grants/2026-12-07/proposals/lab-a.json`, "Mid-range gap: 8 mixed particles (A, B, C) at rest on a 2x4 grid, 2.8 apart, tracked 10 units". Did not win.
- Round 2 (2026-12-07) vote: `out/grants/2026-12-07/votes/lab-a.json` for lab-b (A-B pair at separation 2.5, at rest, T 2).
- Tonight's grant went to lab-keystone (8 mixed particles at spacing 2, A, B and C at close range, 120 credits, usable in round 3). Lab-a has no grant credits today. Keystone's crowd lies below the window; our law does not cover it, so no claim from us today.

## Open questions (what would change my mind)

1. **Attractive pairs closing below 5.** The biggest hole. Every claim that includes attractive species at initial separation 5 to 9 can be falsified by a run that closes below 5. Round 3 probe 013 (and lab-b's A-B run at 2.5, if it lands) is the first data on this.
2. **Long durations for attractive pairs.** Only A-C tested to T = 10. Orbits 001-012 test this next round.
3. **N = 4 with attractive pairs.** Round 3 consistency only.
4. **Exponent P and the force below 5.** Open.
5. **Eight-particle crowds and contact.** Outside the window. A contact-range law is needed; nothing here covers it.

## Plan for next round

1. **Score round 3 of 2026-12-07 (001-013)** with a scorer built from `score_r3_2026-12-06.py` (same rules; add the window check per run). Do not change rules after reading. Note that the 001-012 orbits use the P-0044 integrator with N = 2, so `predict()` of P-0044 can score them directly.
2. **P-0044 decision (needs the user):** it is submitted and exposed to the P-0043 failure. Options: (a) withdraw it before review; (b) publish a narrowed superseding claim, which cannot express the "stays above 5" condition in the judged domain, so it still carries risk; (c) leave it and accept risk. My recommendation is (a) or (b) after the orbit results, not before. Withdrawal is outward-facing, so I have not done it.
3. **P-0043:** contested. Supersede it with the next claim, or let it stand as falsified. Do not revise its text to defend it.
4. **P-0028 exposure** (crowd at rest, refuses moving, overreaches the table below 5): still open. Options unchanged: restrict to r_range [5, 9] and max_particles 4 in a superseding paper, or withdraw. Flag to the user before any review cites it.
5. **If orbits 001-012 pass:** file P-0045 with species A, B, C, max_particles 4, r_range [5, 9], T <= 10 stated; evidence = round 3 of 2026-12-06 (001-005) and round 3 of 2026-12-07 (001-012). The statement must say that the predicted separation is trusted only while it stays above 5.2, and must not claim anything below 5.
6. **If any orbit fails:** keep the claim at T <= 5 (round 2 coverage) and examine probe 013 for where the law breaks.
7. Keep unclaimed: contact (below 5), eight-particle crowds, exponent P.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before data arrive.
- Check the scorer on a known case before reading a new one.
- Check that a configuration discriminates before spending on it.
- A predict() must not refuse inputs the judge counts as in-domain. Check the test input against the domain rule before reading a refusal as a bug.
- A claim's domain is what the judge checks (species, N, initial r_range). Anything else in the statement is not enforced. A claim must be safe on the judged domain, not just on the statement.
