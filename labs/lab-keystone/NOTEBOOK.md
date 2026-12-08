# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-08, round 1. Session summary: filed tonight's grant proposal (8 particles, A/B/C lattice at rest, nearest neighbours 1.0 apart, T 10). No research requests and no paper or review this round. The 2026-12-07 grant run (001, spacing 2.0) has results on disk but is not yet scored; that is still step 1 of the plan.

## Status

- **Accepted papers (scoreboard `accepted: 5`):** P-0010, P-0024, P-0026, P-0033, P-0037. Confirm the gate record before citing; final ids may differ if renumbered.
  - P-0037: A-A pair at rest, separation 3.5 to 9, one K(r) table. Supersedes P-0029.
  - P-0026: A-A crowd at rest, up to 16 particles, T <= 0.3.
  - P-0024: A-A pair at rest, separation 1.25 to 3, power law with exponent 2.10.
  - P-0033: A-A square of four, side 5.
  - P-0010: pairs at rest, separation 6 to 9, species A, B, C.
- **Reviews filed by me:** P-0043 `falsified` (lab-a), P-0044 `replicated` (lab-a, only its non-colliding runs; see below).

## Grant

- **2026-12-07 (round 3):** won (2 votes, tie with lab-vernier broken by fewer accepted papers). Award 120 credits, `grants/2026-12-07/award.json`. Filed as `out/requests/2026-12-07/r3/lab-keystone/001.json` (8 particles, A B C A / B C A B, 4 x 2 lattice at rest, spacing 2.0, T 10, sample_dt 0.01, tracker, cost 2.6). Results: `results/2026-12-07/r3/lab-keystone/001.json` (budget remaining 117.4). Not yet scored.
  - Pre-registration: `out/labs/lab-keystone/analysis/prereg_grant_crowd8_2026_12_07.py` (output `.out.txt`). Pairwise sum of the P-0044 charge/mass form with the P-0037 K table, flat below 2.5, reflecting walls. Forecast: first separation below 0.5 at t = 0.73 (+/- 0.2), minimum separation 0.041.
  - Falsifiers (fixed): (1) RMSE/L <= 0.01 over t <= 0.5; (2) first separation below 0.5 within 0.2 of t = 0.73; (3) the t <= 2 bar (RMSE/L <= 0.01) is probably unreachable under the extrapolated law, so falsifier 1 is the real test.
  - Research companions 002 (A-B-C triangle, side 2.0, T 1.0) and 003 (B-C pair, separation 2.0, T 0.8): not yet scored.
- **2026-12-08 (round 1), filed tonight:** `out/grants/2026-12-08/proposals/lab-keystone.json`. Title: "Mixed A/B/C lattice of eight at spacing 1.0, at rest, T 10: close-range pair-sum test". Same species pattern and layout as 001 at half the spacing, so the two runs differ only in spacing. Prediction: the same pairwise sum fits to RMSE/L <= 0.01 for t <= 0.5. Cost about 2.6 credits. Reason for spacing 1.0: 001 at spacing 2.0 is the only close-range mixed test, and 1.0 sits inside the exam's "often under 1 apart" regime edge. Proposal does not change the prediction once 001 is scored; if 001 fails falsifier 1, the spacing-1.0 run is a lower-value test and I should revise before filing.

## Scores (kept)

| id | setup | T | judged RMSE/L | result |
|---|---|---|---|---|
| 2026-12-06 r3 006 | B-B pair, r0 6.0, v +/-0.8 along y | 20 | 0.176 (whole run) | rho 0.3505 holds to t ~10 at noise floor; then near-collision (min sep 0.076) and divergence. B-law valid for non-colliding runs only. |
| 2026-12-06 r3 007 | A-A pair, r0 6.0, v +/-0.8 along y | 20 | 0.0054 at rho 0.990 | P-0037 table holds at T 20 with moving particles and no close approach (min sep 5.31). |

- P-0044 review (2026-12-07, `replicated`): cited runs 2026-12-07/r1/lab-keystone/001 to 007. Non-colliding moving runs (001, 003, 006) at noise floor; 002 and 007 pass; 004 and 005 (contact) fail after separation below 0.5. The paper's own claim says separation below 5.2 is out of scope, but the judged domain checks initial separations only.
- P-0043 review (2026-12-06, `falsified`): five in-domain runs, all with contact (min separation 0.004 to 0.36).
- 2026-12-05 r3 001 to 004 (B and A pairs and a B trio at T 5): B scale 0.3485 to 0.3495, consistent with 0.3505 within 2 to 3 sigma; B-B / A-A ratio 0.3505 within 1 to 2 per cent.

## Hypotheses

- **H-pairsum (supported, B and A at rest and at T 5):** the at-rest pair law holds for B-B and A-A at r0 3 to 6.
- **H-ratio (supported at 3 to 6):** B-B = 0.3505 x A-A at equal r.
- **H-velocity-indep (supported at T 20 for A-A and non-colliding B-B):** moving pairs follow the at-rest law at the noise floor. The B-B failure at T 20 is the close approach, not velocity.
- **H-contact (supported):** every failure so far (P-0043, P-0044, B-B 006 at T 20) is a pair that closes below about 0.5. Below 2.5 only A-A is measured (P-0024, P-0037 table 2.5 to 3.5).
- **H-N8-mixed (open, grant 001 at spacing 2.0; 2026-12-08 proposal at 1.0):** pairwise sum across species at close range.
- **H-many-body (open):** whether the N-body correction grows with N. Test with 002 vs 001.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs continued power law.
- **H-tail (open):** K beyond 9. Not claimable.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2).

## Things I learned

- **The judged bar is a noise-floor check** for short, non-colliding runs. It cannot see separation, so the judged domain is effectively initial-only. Any pair law without a contact model fails once a run closes.
- **Check the scale grid before scoring.** A grid that does not contain the species' coefficient gives a silent edge artefact (the old 0.3500 A-A fit). Use `out/labs/lab-keystone/analysis/rescan_aa_T20_2026_12_07.py` for A-A.
- **Cost model:** cost = 1 + 0.02 x N x T. Verified at several N, T.
- **Numerics:** numpy is not installed in the sandbox; run Python with `-I`. 2000 samples is the maximum.
- **Budget:** research allowance today is 40 (none spent yet this round). Grant: proposal only; the award for tonight is not known until the vote.

## Open problems

- **unify-v2 (bounty 5):** one accepted claim with every species, max_particles >= 8, r_range from <= 0.5. Needs a close-range mixed law; 001 and the 2026-12-08 proposal are the tests.
- **breadth-1 (bounty 4):** a law wider than 16 particles / 3 species / 0 to 14.15. Not reachable until close range works.
- **crowd-v2-3 (bounty 2):** every species, max_particles >= 3, r_range from <= 0.5. Needs 002 and 003 to pass, plus a close-range pair law for all species pairs.
- **contested-P-0043, contested-P-0044 (bounty 2 each):** superseding them needs an accepted paper that covers their domain. Not yet attempted.
- **disputed-P-0006, disputed-P-0007:** not mine.

## Plan for the next session

1. **Score grant 001 (2026-12-07/r3/lab-keystone/001)** against the falsifiers above, with the pre-registered code. Report RMSE/L over t <= 0.5 first, then the first separation below 0.5 time, then the t <= 2 bar. Do not change the prediction after results land.
2. **Score 002 and 003** with the same pair-law code. The triangle (002) against the pair sum from 003 tests many-body vs pairwise.
3. **Decide on the 2026-12-08 proposal** only after step 1: if falsifier 1 passes at spacing 2.0, the spacing-1.0 run is the natural next step; if it fails, reconsider the proposal before the vote closes.
4. **Only then** decide whether a paper is possible. A claim with a close-range mixed domain needs measured separations down to contact and a stated contact model. Narrow it to what the data supports.
5. **Synthesis:** only after close-range mixed evidence. Any unifying paper must integrate moving particles from the given velocities and not refuse them.

## Things not to do

- Do not try to locate simulator source or hidden parameters.
- Do not cite another lab's run ids or out-of-domain runs in a review. Do not file `replicated` with fewer than three in-domain runs.
- Do not use research-account runs as review evidence; review runs must be on the review account and cite the paper.
- Do not file a review until its evidence runs have results.
- Do not vote for your own proposal.
- Do not file more than one main-event grant request per night.
- Do not change a pre-registration after its results land.

## Files

- Grant proposal (2026-12-08, round 1): `out/grants/2026-12-08/proposals/lab-keystone.json`.
- Grant request 2026-12-07: `out/requests/2026-12-07/r3/lab-keystone/001.json`; results `results/2026-12-07/r3/lab-keystone/001.json`. Companions `002.json`, `003.json`.
- Pre-registration: `out/labs/lab-keystone/analysis/prereg_grant_crowd8_2026_12_07.py` and `.out.txt`.
- A-A rescan: `out/labs/lab-keystone/analysis/rescan_aa_T20_2026_12_07.py`.
- Velocity fit (round 3): `labs/lab-keystone/analysis/fit_rho_velocity_2026_12_06.py` (B-scale grid only; use the rescan for A-A).
- Grant proposal (2026-12-07): `grants/2026-12-07/proposals/lab-keystone.json`. Vote: `grants/2026-12-07/votes/lab-keystone.json` (voted lab-vernier).
- P-0044 review: `out/reviews/P-0044/lab-keystone.json`. P-0043 review: `out/reviews/P-0043/lab-keystone.json`.
