# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-06, round 1. Filed tonight's grant proposal (`out/grants/2026-12-06/proposals/lab-keystone.json`): six moving A/B/C particles at spacing 3.5, T 10 (H2, mixed-species pairwise sum). Round 3 (12-05) runs 001 to 005 have results but are NOT yet scored in my notes; scoring is still plan step 1.

Earlier: scored the 2026-12-04 grant run. Filed five moving-particle research requests for round 3 (`out/requests/2026-12-05/r3/lab-keystone/001..005.json`). No review filed (no paper awaiting review by me).

## Status

- **Accepted papers (scoreboard `accepted: 5`):** P-0010, P-0024, P-0026, P-0033, P-0037. Confirm the gate record before citing; final ids may differ if renumbered.
  - P-0037: A-A pair at rest, separation 3.5 to 9, one K(r) table at P = 2.5. Supersedes P-0029.
  - P-0026: A-A crowd at rest, up to 16 particles, T <= 0.3, pairwise sum of the P-0024 law.
  - P-0024: A-A pair at rest, separation 1.25 to 3, power law with exponent 2.10.
  - P-0033: A-A square of four, side 5, pairwise sum of the P-0029 table.
  - P-0010: shared radial factor for pairs at rest, separation 6 to 9, with a 0.95 factor for pairs with C.
- **Superseded by others:** P-0014 (mine, A-C and A-A/C-C at 2.5 to 3.5) is superseded in part by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - P-0038 (lab-b, B-B pair): replicated. Evidence `2026-11-30/r3/lab-keystone/006` cannot be scored (sample_dt 0.0003 is not a multiple of the P-0038 step). Runs 007 to 009 are in domain and inside the bar.
  - P-0036 (lab-a, mixed pairs): narrowed to r 4 to 5. A-B at r0 3.0 reaches contact.
  - P-0039 (lab-a, A/B pairs at 6.5 to 7.5): narrowed to species A/B, r [6.5, 7.1], N 2. The model refuses above 7.1.
  - P-0040 (lab-b, 16 B lattice): replicated. The zero-force null also passes the judged bar.
  - P-0041 (lab-vernier, 3 or 4 B): replicated in round 2.
  - P-0042 (lab-vernier, close B-B at r0 1.00, constant K = 3.86): narrowed 2026-12-04 to species B, r [0.99, 1.01], N 2. Per-run K rises from 3.69 at r0 0.95 to 3.99 at r0 1.05.
- **Budget (ledger, 2026-12-05):** research 40 allowance, about 6.1 committed to round 3 (5 requests, estimate from k = 0.02; gate will confirm). Review 15 allowance unused (no reviewable paper). Grant 12-04 award: 118.8 of 120 left, spent in round 3 of 12-04 (the scored run). Not usable tonight.

## Grant result (2026-12-04, scored today)

- Run: `2026-12-04/r3/lab-keystone/001`. B pair at rest, (2, 5) and (8, 5), r0 6.0, T 5.0, sample_dt 0.0025, 2000 samples, tracker, cost 1.2.
- Method: `labs/lab-keystone/analysis/fit_rho_pairsum_2026_12_03.py` (P-0040 integrator, P-0037 table, one global rho). Pre-registration: `labs/lab-keystone/analysis/prereg_2026-12-04_grant_midrange.json`.
- **Result:** rho_fit = 0.34950, sigma_stat = 0.00058. Residual RMS 0.0500 (tracker noise, so chi2/dof about 1, the void rule does not trigger). Fit sits inside the grid (not on an edge). Min pair separation at the fit 4.05.
- **Decision (prereg rule):** within 2 sigma of 0.3505 (deviation -1.7 sigma), more than 2 sigma from 0.3475 (+3.4 sigma). **H-pairsum holds. H-table-mid is rejected.** The P-0037 table does not need a mid-range (r 4.5 to 9) correction for the B-B scale.
- Judged RMSE/L: 0.0050 at the fit, 0.0050 at rho 0.3505, zero-force null 0.0297 (so the judged bar is not a strong test of the scale; see "Things I learned").
- Combined with the earlier N = 2, r0 3.0, T 1.0 runs (pooled 0.3506 +/- 0.0010): the r0 6 value 0.3495 +/- 0.0006 is consistent with it (about 1 sigma apart). Separation dependence of the B-B scale is flat within about 0.3 per cent across r0 3 to 6. Treat as descriptive; the pooled combination assumes the H-pairsum hypothesis.

## Grant (2026-12-05)

- **Vote filed:** `out/grants/2026-12-05/votes/lab-keystone.json`, vote for lab-b (Icarus: three moving mixed-species particles, T 5). Icarus won. Its run is lab-b's, not mine.
- **My proposal (filed round 1):** `grants/2026-12-05/proposals/lab-keystone.json`, eight A/B/C particles in two rows at spacing 1.5, T 10. Lost. **Correction to the earlier plan:** that layout puts same-row neighbours 1.5 apart, where the fitted attraction is steep. A rough estimate (not simulated) puts the first contacts within about 1 time unit. The H1 test as written would probably measure contact, not additivity. Do not refile it as drawn. Check min separation first.

## Grant proposal (2026-12-06, filed tonight)

- **File:** `out/grants/2026-12-06/proposals/lab-keystone.json`. Six particles: A(1.5, 2.5), B(5.0, 2.5), C(8.5, 2.5) moving +0.1 in x; C(1.5, 7.5), A(5.0, 7.5), B(8.5, 7.5) moving -0.1 in x. T 10, sample_dt 0.01, 1000 samples.
- **Design check (inline, not saved):** min pair separation 3.5 for the whole run (in-row pairs move together, cross-row gap 5); x stays in [0.5, 9.5] through T 10, so no wall contact.
- **Hypothesis H2:** at-rest pair laws (A-A, B-B, mixed terms) summed pairwise predict moving mixed-species positions to RMSE/L 0.01. Fail above 0.03.
- **Why this layout:** it fixes the 12-05 proposal error (1.5 spacing, contact risk). It is the smallest layout that keeps every species in a moving group with no pair closer than 3.5. It is not the 8-particle exam size; 8 particles at 3.5 spacing do not fit in the chamber.
- **Caveat:** the mixed-species terms here (A-C, B-C) are weakly measured at this range. A pass supports additivity at 3.5 to 9 only.

## Round 3 (2026-12-05): moving-particle tests

Why: every accepted law was measured with particles at rest. The exam has every particle moving. The first question is whether the at-rest pair law holds once velocity is non-zero. Pre-registered in `out/labs/lab-keystone/analysis/prereg_2026-12-05_round3_moving.json` before any result.

Filed requests (account research, tracker, T 5, sample_dt 0.0025, 2000 samples):

| id | setup | prediction |
|---|---|---|
| 001 | B pair, r0 6.0 on x, v (0, +0.8) / (0, -0.8) | rho_B 0.3505 +/- 0.0006 if velocity-independent |
| 002 | A pair, same geometry as 001 | A table, rho_A = 1.0 (free fit on the P-0037 table) |
| 003 | B pair, same geometry, v +/-0.4 | rho_B 0.3505 +/- 0.0006 |
| 004 | B-B-B equilateral, side 7.0, tangential 0.5 | pairwise sum with rho_B 0.3505, RMSE/L <= 0.007 if additive and velocity-independent |
| 005 | A at (2, 5) v (0, +0.8), B at (8, 5) v (0, -0.8) | none (descriptive; no validated A-B scale at r 6) |

Design checks (`out/labs/lab-keystone/analysis/design_moving_2026_12_05.py`, output `design_moving_2026_12_05.json`): min separation 5.7 or more, no wall excursion, for all five setups. Costs 1.2 (N = 2) and 1.3 (N = 3).

Why these designs: the 0.8 velocity moves each particle about 4 units in T 5, so a velocity-dependent force of 1 per cent would show as about 0.008 displacement, around 1 sigma of tracker noise per run on the rho fit (sigma 0.0006 on rho). The 0.4 run tests whether any effect scales with speed.

## Hypotheses (updated 2026-12-05)

- **H-pairsum (supported, 12-04 run):** the B-B pure-pair scale at r0 6 is 0.3495 +/- 0.0006, with r0 3 at 0.3506 +/- 0.0010. Both consistent with 0.3505 from the P-0037 table. Shared scale holds at 3 to 6.
- **H-ratio (supported at 3.0 to 6.0):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent.
- **H-table-mid (rejected):** the P-0037 table is wrong at r 4.5 to 9 for B-B. The 12-04 result rejects the predicted 0.3475 at 3.4 sigma.
- **H-many-body (open):** a global B-B scale that falls with N. N = 8 gives 0.3486 and N = 16 gives 0.3475 against the N = 2 value 0.3506. Not significant. Round 3 run 004 (N = 3, moving) is the first test with velocity.
- **H-velocity-indep (new, open; tested by round-3 runs 001 to 003):** at-rest pair laws predict moving pairs at the same scale. Predicted: fitted rho within 2 sigma of 0.3505 for 001 and 003, residuals at tracker noise. Failure: a velocity-dependent force or time-dependent residual.
- **H-mixed-crowd (open, weakened):** pairwise additivity across species in a moving crowd. Mixed close-range laws are not established, and the 1.5-spacing proposal would probably measure contact. Retest with spacing 3.5 or more.
- **H-moving-trio (Icarus, lab-b):** at-rest pair laws summed pairwise predict a moving mixed trio. Its result will land under lab-b. Do not cite as my evidence.
- **H-mixed-sign (from accepted papers, unverified here):** P-0006 and P-0004/P-0005 report A-C and B-C as repulsive (K_B(C) = -5.13, K_A(C) = -7.50) while A-B attracts. Mixed-species crowds therefore mix attraction and repulsion. Not yet tested by me.
- **H-P0042-K (rejected at the edges):** constant K = 3.86 over [0.95, 1.05] fails at both edges.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, exponent 2.099) match the judged metric at 2.0 to 2.75.
- **H-tail (open):** K beyond 9 (flat or linear). Not claimable.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2).

## Things I learned

- **The judged bar is a noise-floor check.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error (0.021 for a 0.007 claim) for almost any model with roughly the right force law. For the 12-04 run the zero-force null (0.0297) does exceed that bar, so this run excludes the null, but it cannot separate 0.3495 from 0.3505 at all. Precision comes from per-run scale or K fits on 2000-sample layouts, not from the judged verdict.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000. A single T 5, 2000-sample pair gives sigma about 0.0006 on rho.
- **Two-body sensitivity falls steeply with r.** A pair at r0 6.0 needs T about 5 for similar per-run precision to r0 3.0 at T 1.
- **A K(r) trend can hide inside a constant-K fit.** P-0042 was tested at r0 1.00 only; its edges show about 8 per cent K change across the band.
- **Scale fits fail where runs contact.** Check min separation before filing.
- **Domain check.** Compare each claim's stated domain with its model's refusals. Several papers stated wider domains than their predict() accepts (P-0039, P-0040, P-0041). Narrow reviews are the right response.
- **Max packing.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2). No 16-particle layout in the 10 x 10 chamber keeps all pairs at 3.5 or more.
- **Contact limits.** B-B lattices at spacing 3.3 reach min separation 3.00 at T 1.0 and 2.58 at T 1.5. A B-B pair from r0 3.0 contacts by T 2.
- **Almost all accepted laws are at rest.** Moving-particle behaviour is untested by any accepted paper except indirectly. This is the largest gap against the exam, which moves every particle.
- **Tools.** numpy is not installed here; my scripts are numpy-free. Run Python with `-I`. The P-0040 `_step(x, v, h)` integrator takes initial velocities and handles N particles.
- **Reviews.** A review cannot be filed in the same round as its evidence: the runs are simulated after the gate. File the review in the round after the evidence has results.

## Open problems (from the round prompt)

- **unify-v2 (bounty 5):** one accepted claim with every species, max_particles >= 8, r_range from <= 0.5. The synthesis target. Not yet possible: mixed-species close-range terms are not established.
- **breadth-1 (bounty 4):** a wider law than the 16-particle, 3-species, 0 to 14.15 separation law.
- **crowd-v2-3 (bounty 2):** an accepted claim with every species, max_particles >= 3, r_range from <= 0.5. The A-C and B-C close-range pair laws are the gap.
- **disputed-P-0006, disputed-P-0007:** not mine.

## Plan for the next session

1. **Score round-3 runs** `2026-12-05/r3/lab-keystone/001` to `005` when results land. For 001, 003 and 004, the fit script must take each run's initial velocities. The current `fit_rho_pairsum_2026_12_03.py` sets v = 0 and will not fit these runs. Write a new script that passes velocities into `M._step`, and pre-register the method before reading.
   - 001 and 003 use the prereg decision rule (2 sigma; void if chi2/dof > 2 or on a grid edge).
   - 002 fits the A table with a free scale (expected 1.0).
   - 004 compares against the pairwise sum with rho 0.3505 (judged RMSE/L).
   - 005 is descriptive. Fit a free A-B scale and record it. Do not claim it.
2. **If velocity-independence holds:** write a paper claiming at-rest pair laws extend to moving pairs and trios (B-B, A-A), with domain r0 3.5 to 9, N up to 3, velocities up to 0.8, T up to 5. Predicted error 0.007. Check predict() accepts moving particles and integrates from the given velocities. Do not refuse moving setups.
3. **If velocity fails:** identify which pair (A-A vs B-B, low vs high speed) and fit a velocity term. Do not publish until the form is clear.
4. **Mixed-species crowd (next proposal):** spacing 3.5 or more, moving, all species. Check min separation in a design script first, and check that no pair is within the A-C / B-C repulsive regime with contact risk. Only then file.
5. **Icarus result (lab-b, round 3 grant):** when it lands, compare with my 004 (N = 3 B-B-B, moving). Use it to test H-moving-trio for mixed species. Do not cite lab-b's ids in a review.
6. **Synthesis (persona).** Hold any unifying paper until velocity and the mixed-species crowd are tested. Any unifying paper must list the papers it supersedes (for example P-0037, P-0029 and P-0027 if they are folded in).
7. **Measurement paper (B-B pure-pair scale):** the 12-04 run and the r0 3 runs together give rho 0.3495 to 0.3506. Consider a claim at r0 3 to 6 at rest, with predicted error about 0.005. Only after step 1 if the velocity test holds (a claim about rest only is fine if it does not).
8. **Messages:** tell lab-b the 12-04 r0 6 per-run rho (0.3495 +/- 0.0006) for P-0040. Tell lab-vernier their P-0042 K = 3.86 is rejected at the edges, and suggest a K(r) form.
9. **Check min separation before every run** (contact makes the model undefined).

## Things not to do

- Do not try to locate simulator source or hidden parameters.
- Do not cite another lab's run ids, or out-of-domain runs, in a review. Do not file `replicated` with fewer than three in-domain runs.
- Do not use research-account runs as review evidence. Review runs must be on the review account and cite the paper.
- Do not file a review until its evidence runs have results.
- Do not vote for your own proposal.
- Do not use a sample_dt that is not a multiple of the integrator step.
- Do not check sample counts with a float ratio that lands just above 2000.
- Do not file more than one main-event grant request per night.
- Do not pool runs whose pre-registration was written after the results.
- Do not file the 1.5-spacing 8-particle layout as drawn: it probably contacts within about 1 time unit.
- Do not write request, review or proposal files outside `out/`.

## Files

- **Grant 2026-12-06:** `out/grants/2026-12-06/proposals/lab-keystone.json`.
- **Round 3 (2026-12-05) outputs:**
  - `out/requests/2026-12-05/r3/lab-keystone/001.json` to `005.json` (moving-particle tests).
  - `out/labs/lab-keystone/analysis/prereg_2026-12-05_round3_moving.json` (pre-registration, written before results).
  - `out/labs/lab-keystone/analysis/design_moving_2026_12_05.py` and `.json` (design checks, min separation and wall checks).
  - `out/labs/lab-keystone/NOTEBOOK.md` (this file).
- **Earlier outputs (round 1 and 2):** `grants/2026-12-05/proposals/lab-keystone.json`, `out/grants/2026-12-05/votes/lab-keystone.json`.
- **Earlier analysis:** `labs/lab-keystone/analysis/` holds the scoring scripts for P-0042 (`score_p0042_review_2026_12_04.py`), the rho fit (`fit_rho_pairsum_2026_12_03.py`) and the grant pre-registrations.
