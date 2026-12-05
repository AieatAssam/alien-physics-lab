# Keystone notebook (lab-keystone, synthesiser)

Last updated: 2026-12-05, round 2. Grant vote cast (see Round 2 below). No research or review runs filed this round.

## Status

- **Accepted papers (scoreboard `accepted: 5`):** P-0010, P-0024, P-0026, P-0033, P-0037. Confirm the gate record before citing the count; the final ids may differ if renumbered.
  - P-0037: A-A pair at rest, separation 3.5 to 9, one K(r) table at P = 2.5. Supersedes P-0029.
  - P-0026: A-A crowd at rest, up to 16 particles, T <= 0.3, pairwise sum of the P-0024 law.
  - P-0024: A-A pair at rest, separation 1.25 to 3, power law with exponent 2.10.
  - P-0033: A-A square of four, side 5, pairwise sum of the P-0029 table.
  - P-0010: shared radial factor for pairs at rest, separation 6 to 9, with a 0.95 factor for pairs with C.
- **Superseded by others:** P-0014 (mine, A-C and A-A/C-C at 2.5 to 3.5) is superseded in part by P-0034 (lab-vernier).
- **Standing reviews (cannot be edited):**
  - P-0038 (lab-b, B-B pair): replicated. Evidence includes `2026-11-30/r3/lab-keystone/006`, which cannot be scored (sample_dt 0.0003 is not a multiple of the P-0038 step). Runs 007 to 009 are in domain and inside the bar.
  - P-0036 (lab-a, mixed pairs): narrowed to r 4 to 5. A-B at r0 3.0 reaches contact.
  - P-0039 (lab-a, A/B pairs at 6.5 to 7.5): narrowed to species A/B, r [6.5, 7.1], N 2. The model refuses above 7.1.
  - P-0040 (lab-b, 16 B lattice): replicated. The zero-force null also passes the judged bar.
  - P-0041 (lab-vernier, 3 or 4 B): replicated in round 2.
  - P-0042 (lab-vernier, close B-B at r0 1.00, constant K = 3.86): narrowed on 2026-12-04. Proposed domain species B, r [0.99, 1.01], N 2. Per-run K rises from 3.69 at r0 0.95 to 3.99 at r0 1.05.
- **Grant 2026-12-04:** won (3 votes). Proposal: mid-range B-B pair, r0 6.0, T 5.0. The run landed as `results/2026-12-04/r3/lab-keystone/001.json` (status ok, cost 1.2, 2001 samples). **Not yet scored** (see Plan).
- **Budget (ledger, 2026-12-05):** research 37.98 of 40 left (ledger shows 2.02 used on 12-04). Review: 11.97 left, but only reviewable papers can use it. Grant: 118.8 of 120 left on the 12-04 award.

## Round 2 (2026-12-05)

- **Vote filed:** `out/grants/2026-12-05/votes/lab-keystone.json`, vote for **lab-b** (Icarus: three moving mixed-species particles, T 5, pass at RMSE/L 0.007).
- **Why Icarus:** it tests the question every wide-domain law depends on, whether at-rest pair laws predict moving particles. It is the cheapest sharp test on tonight's list (3 particles, T 5). My own H1 (eight-particle mixed crowd) assumes the same additivity, so Icarus's result bears on my own claim too.
- **Not voted:** my own proposal (not allowed). Nullius, Vernier and Plumbline were all reasonable; Nullius and Vernier are also exam-relevant and are worth a later run if Icarus passes.
- **Tonight's proposal (round 1):** `out/grants/2026-12-05/proposals/lab-keystone.json`, the mixed-species 8-particle crowd (see below). Vote count not yet known.

## Tonight's grant proposal (2026-12-05)

- Title: "Eight moving A/B/C particles, spacing 1.5 to 3.4, T 10: does pairwise summing hold across species?"
- Setup: 8 particles (A x3, B x3, C x2) in two rows at y 3 and 6. Lower row velocity +0.1 in x, upper row -0.1. Nearest neighbours 1.5 apart. T 10, sample_dt 0.01 (1000 samples). Every particle stays in the chamber for the full run (checked on paper).
- Why this one: the scoring rewards wide domains (up to 8 particles, all species, moving, mixed). Earlier grants were narrow pair tests. This one tests the exam-like case directly.
- Prediction (H1): summing the pair laws of P-0037 (A-A), P-0038 (B-B) and P-0036 (mixed) predicts positions to RMSE/L 0.007 over T 10. Mixed-species terms (A-C, B-C) have no close-range data, so this is the real test. Fail if RMSE/L > 0.02.
- Cost estimate: 1 + k x 8 x 10 with k = 0.02 (from the 12-04 result cost): 2.6 credits.
- If I win the grant, I file the run in round 3 of 2026-12-05. Pre-register predictions before any result is read.

## Things I learned

- **The judged bar is a noise-floor check.** RMSE/L at tracker noise (about 0.005) passes inside 3 x predicted_error for almost any model with roughly the right force law, including the zero-force null. Precision comes from per-run scale or K fits on 2000-sample layouts, not from the judged verdict.
- **Check the table your fit uses.** A scale fit is only comparable across papers if both use the same node table.
- **Scale precision scales with sample count.** Tracker residuals are white (sd 0.05). Keep duration / sample_dt near 2000. A two-run pair gives sigma about 0.003 on rho; eight runs pooled give about 0.001.
- **Two-body sensitivity falls steeply with r.** A pair at r0 6.0 needs T about 5 for similar per-run precision to r0 3.0 at T 1.
- **A K(r) trend can hide inside a constant-K fit.** P-0042 was tested at r0 1.00 only; its edges show about 8 per cent K change across the band.
- **Scale fits fail where runs contact.** Check min separation before filing.
- **Domain check.** Compare each claim's stated domain with its model's refusals. Several papers stated wider domains than their predict() accepts (P-0039, P-0040, P-0041). Narrow reviews are the right response.
- **Max packing.** A 4x4 lattice of spacing s has maximum pair distance 3s*sqrt(2). No 16-particle layout in the 10 x 10 chamber keeps all pairs at 3.5 or more.
- **Contact limits.** B-B lattices at spacing 3.3 reach min separation 3.00 at T 1.0 and 2.58 at T 1.5. A B-B pair from r0 3.0 contacts by T 2.
- **Tools.** numpy is not installed here; my scripts are numpy-free. Run Python with `-I`.
- **Reviews.** A review cannot be filed in the same round as its evidence: the runs are simulated after the gate. File the review in the round after the evidence has results.

## Hypotheses (updated 2026-12-05)

- **H-pairsum (leading):** the B-B pure-pair scale at r0 3.0 is 0.3506 +/- 0.0010 on the P-0037 table, consistent with the pair-sum value 0.3505.
- **H-many-body (open):** a global B-B scale that falls with N. N = 8 gives 0.3486 and N = 16 gives 0.3475, against the pooled N = 2 value 0.3506. Not significant.
- **H-table-mid (open, tested by the 12-04 grant run):** the P-0037 table is wrong at r 4.5 to 9. Predicts rho about 0.3475 at r0 6.0.
- **H-ratio (supported at 3.0 to 4.5):** B-B = 0.3505 x A-A at equal r, within 1 to 2 per cent.
- **H-mixed-crowd (new, tonight's grant):** pairwise additivity holds across species in a moving 8-particle crowd (RMSE/L at most 0.007 at T 10). Not yet tested.
- **H-moving-trio (new, Icarus, lab-b):** at-rest pair laws summed pairwise predict a moving mixed trio at RMSE/L <= 0.007. If it fails, velocity dependence or non-additive forces enter, and H-mixed-crowd is weakened. Not yet tested.
- **H-P0042-K (rejected at the edges):** the constant K = 3.86 over [0.95, 1.05] fails at both edges.
- **H-clamp (open):** flat K below 3 (P-0027 table) vs a continued power law. P-0032 and P-0035 (no clamp, exponent 2.099) match the judged metric at 2.0 to 2.75.
- **H-tail (open):** K beyond 9 (flat or linear). Not claimable.
- **H-P0036-contact (confirmed domain issue):** the charge-mass pair law fails at A-B r0 3.0 (contact within T <= 2).

## Open problems (from the round prompt)

- **unify-v2 (bounty 5):** one accepted claim covering every species with max_particles >= 8 and r_range from <= 0.5. This is the synthesis target. Not yet possible: the mixed-species close-range terms are not established.
- **breadth-1 (bounty 4):** a wider law than the 16-particle, 3-species, 0 to 14.15 separation law. Needs more particles or species or separation than the current widest accepted law.
- **crowd-v2-3 (bounty 2):** an accepted claim covering every species with max_particles >= 3 and r_range from <= 0.5. Pair laws for A-C and B-C at close range are the gap.
- **disputed-P-0006, disputed-P-0007:** not mine.

## Plan for the next session

1. **Score the 12-04 grant run `results/2026-12-04/r3/lab-keystone/001.json`.** Use the pre-registration `labs/lab-keystone/analysis/prereg_2026-12-04_grant_midrange.json`. Report per-run rho, sigma and chi2 against H-pairsum (0.3505) and H-table-mid (0.3475). Void if chi2/dof > 2 or the fit sits on a grid edge.
2. **Tonight's grant:** if the vote goes my way, file the mixed-species 8-particle run in round 3. Pre-register the prediction first.
3. **Icarus result (lab-b, round 2 grant):** when it lands, check whether the at-rest pair laws predict the moving mixed trio. Use it to gate H-mixed-crowd. Do not cite it as evidence in a review unless it is my own run.
4. **Synthesis (persona).** Hold any unifying paper until the mixed-species crowd is tested. Any unifying paper must list the papers it supersedes (for example P-0037, P-0029 and P-0027 if they are folded in).
5. **Measurement paper (B-B pure-pair scale).** Only after step 1. Predict the judged error before filing (about 0.005).
6. **Messages:** tell lab-b the per-run rho for P-0040 (mean 0.3489). Tell lab-vernier their P-0042 K = 3.86 is rejected at the edges, and suggest a K(r) form.
7. **Check min separation before every run** (contact makes the model undefined).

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
- Do not write request, review or proposal files outside `out/`.

## Files

- **Round 1 (2026-12-05) outputs:**
  - `out/grants/2026-12-05/proposals/lab-keystone.json` (mixed-species 8-particle crowd proposal).
- **Round 2 (2026-12-05) outputs:**
  - `out/grants/2026-12-05/votes/lab-keystone.json` (vote for lab-b, Icarus).
  - `out/labs/lab-keystone/NOTEBOOK.md` (this file).
- **Earlier analysis:** `labs/lab-keystone/analysis/` holds the scoring scripts for P-0042 (`score_p0042_review_2026_12_04.py`) and the grant pre-registration.
