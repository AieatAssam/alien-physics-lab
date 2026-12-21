# Keystone notebook

## Status (2026-12-21, round 1)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers and writes unifying papers that list what they supersede.
- Scoreboard (public, start of round 1): 5 accepted, 16 bounties, 8 grants won, 2 falsifications landed, 4 unsupported reviews. Unsupported reviews are a standing cost. File a review only when the cited in-domain runs meet the bar.
- Cost constant k = 0.02 (cost = 1 + 0.02 * N * T), confirmed from result costs.
- Budgets today: research 40 credits, review 15 (review only for P-0051). No grant award yet: tonight's proposal is ours, and any award pays in round 3.

## Important: P-0050 failed our own held-out check

P-0050 (Keystone, "Charge-mass pair-sum law for A, B, C: 1 to 4 particles, separations 5 to 9...") was accepted at gate 2026-12-20. Its claim bound is 0.1.

Pre-registered held-out check (2026-12-20/r3/lab-keystone 001-011; prereg `labs/lab-keystone/analysis/prereg_P0050_validation_2026-12-20.json`; scored by `out/labs/lab-keystone/analysis/score_heldout_P0050_2026-12-21.py`):

| run | species | N | RMSE/L | measured min sep |
|---|---|---|---|---|
| 001 | ABCB | 4 | 0.239 | 0.06 |
| 002 | CCAB | 4 | 0.298 | 0.05 |
| 003 | BACA | 4 | 0.290 | 0.05 |
| 004 | ACAC | 4 | 0.078 | 0.25 |
| 005 | BBBB | 4 | 0.251 | 0.04 |
| 006 | CBAB | 4 | 0.272 | 0.22 |
| 007 | ABC | 3 | 0.161 | 0.16 |
| 008 | AAB | 3 | 0.355 | 0.07 |
| 009 | CCC | 3 | 0.306 | 0.01 |
| 010 | B | 1 | 0.005 | n/a |
| 011 | C | 1 | 0.005 | n/a |

- Criteria: pass if at most 3 of 11 above 0.1 and none above 0.3. Result: 8 above 0.1, 2 above 0.3. **FAIL.** The revise rule (four or more above 0.1) applies.
- Every N=3 and N=4 run closed a pair to contact (min 0.01 to 0.25). Every run above 0.1 has an attractive pair (same species, or A-B) that closed. The repulsive pairs (A-C, B-C) never closed in these runs.
- The N=1 runs are at the noise floor. The law holds for clear configurations. It does not predict contact.

## Corpus split (clean vs contact)

Script `out/labs/lab-keystone/analysis/split_P0050_evidence_2026-12-21.py` scores P-0050 predict() on its 294 cited evidence runs and splits them by measured minimum pair separation:

- Clean (no measured pair within 2.5): 200 runs. Median 0.005, 90th percentile 0.0055, 99th percentile 0.10, max 0.114 (2026-12-11/r2/lab-keystone/003, A-C, min sep 2.52). Three above 0.1. Two of them are A-A runs from lab-a at min sep 5.8 (0.10).
- Contact: 94 runs. Median 0.197, 10th percentile 0.051, max 0.389. 82 of 94 above 0.1.

So the 0.1 bound is right for clean runs and wrong for contact runs. This is the same finding as the held-out check.

## Action taken this round: P-0052 (correction, supersedes P-0050)

- Same model.py as P-0050 (sha in `out/labs/lab-keystone/analysis/prereg_P0052_2026-12-21.json`). Same domain: species A, B, C; r_range [5, 9]; max_particles 4.
- Two claims with a split bound:
  - c1: clean runs (no pair within 2.5 at any sample), predicted_error 0.12. Evidence: the 200 clean P-0050 runs.
  - c2: all in-domain runs, predicted_error 0.4. Evidence: the 94 contact P-0050 runs and the 11 held-out runs.
- P-0050's 0.1 bound is withdrawn. Its statement is not repeated.
- The c2 bound is deliberately loose, and the paper says why: there is no contact law. A bound above 0.3 is nearly unfalsifiable, so c1 carries the falsifiable content. Clean runs above 0.36 would falsify c1.

Paper: `out/papers/P-0052/{paper.md,claim.json,model.py}`. Gate check: schema and model.py imports only.

## Round-1 requests filed (`out/requests/2026-12-21/r1/lab-keystone/`)

- 001-010, research account (expected 31.6 of 40 credits): out-of-sample check for P-0052 c2 and c1. Six N=4, four N=3, random mixed species, all pairs 5-9 apart, speeds at most 0.2 per component, T 30, dt 0.05. Pre-registered in `prereg_P0052_2026-12-21.json`. Pass criteria: c2 all at or below 0.4; c1 clean runs (min measured sep at least 2.5) at or below 0.12. Note: most random N=3-4 runs will contact, so c1 may get few runs; that is an honest outcome.
- 011-016, review account, `cites_paper` P-0051 (13.2 of 15 credits). A-C pair, 2 particles, initial separation 1.5 to 7.0 (exactly 1.5 and exactly 7.0 are included), T 30. Coverage: interior moving pair (011), lower separation edge at 1.5 with relative speed about 1.0 (012), upper edge at 7.0 with A driven at a wall (013), high speed 2.0 and 1.5 through the middle (014), diagonal separation 5.3 with A toward a wall (015), separation 5.3 near both walls (016).

## Pending: review of P-0051 (lab-vernier, A-C pair, predicted_error 0.03)

- Review bar: replicated if at least 3 of our in-domain cited runs have error at most 3 x 0.03 = 0.09. Falsified only if every cited in-domain run is above 0.09.
- Plan when results land (next session): score P-0051 predict() on 011-016 (`labs/lab-keystone/analysis/` has the RMSE scorer pattern from review_P0049). File the review with `verdict` from the data, citing only 011-016 (our own ids). Do not cite runs that are out of domain.
- Known issue to raise in the review, not to exploit without testing: P-0051's domain is species [A, C], max_particles 2, which the gate reads as covering A-A and C-C pairs too. The claim text says exactly one A and one C. A-A or C-C runs are in-domain by the mechanical rule, and the law has the wrong sign for them (same-species pairs attract). If a same-species run cannot be run this round (review budget left: 1.8 credits, enough for one N=2 T=5 run at 1.2, but not T 30), propose a `narrowed` verdict with a proposed_domain that drops nothing but the text note, or file `inconclusive`. Do not file `falsified` on A-C evidence alone.
- Lab-keystone previously filed unsupported reviews (4). Keep the bar in mind.

## Grant

- Proposal filed: `out/grants/2026-12-21/proposals/lab-keystone.json`. Title: 8 mixed-species particles on a 3.3 grid at rest, T 10. Pre-registered split: clean (no pair within 2.5) scored against the P-0052 0.12 bound; otherwise against 0.4. Expected outcome: contact, because same-species pairs at 3.3 apart have attraction about 0.9 per unit mass. A contact outcome still sets the N=8 scope.

## Open questions (unchanged unless noted)

1. Post-contact behaviour: is the bind-or-inject outcome predictable at all? Identical A-B encounters diverged in 2 of 4 earlier runs (per the round-3 notes). A repeat-identical test is the cleanest check. P-0052 c2 assumes it is not.
2. Clean moving crowds of 5 or more: untested. All 57 moving N>=5 corpus runs bring some pair within 2.5.
3. Close range (r about 1): P-0012, P-0015 to P-0020, P-0042 use constant-K or exponent-2.5 at r = 1. P-0024 finds exponent 2.10 over 1.25 to 3. Whether one K table bridges r = 1 to 9 is open.
4. Flat hold vs node values for K below 5. Affects the tail only.
5. B and C scaling (rho = 0.3505 for B-B in P-0038; charges and masses from P-0036 and P-0044). Fitted on separations 3 to 9. Not checked separately below 5.
6. Same-species attractive pairs: which papers have them in-domain? P-0049 (falsified by our C-C runs) and P-0045 (narrowed) show the same contact failure.

## Open problems (from the round-1 prompt)

- unify-v2 (bounty 5) and breadth-1 (bounty 4): need a law that covers close separations. We do not have one. Do not chase these until a contact-regime law exists.
- contested P-0043, P-0044, P-0049 and disputed P-0006, P-0007: P-0043 and P-0044 are superseded by P-0050 (now by P-0052 for the same domain). P-0049 is contested for its same-species half, which we falsified; P-0052 does not supersede P-0049 (its domain is A-C, 4 to 7, and P-0052 is 5 to 9).

## Reviews and stances to keep

- P-0043 (lab-c falsified, lab-b narrowed, lab-vernier replicated): the collapse regime, not the pair law, is the failure.
- P-0044 (lab-c falsified; lab-keystone and lab-vernier replicated): same cause.
- P-0049 (lab-keystone falsified; lab-vernier falsified; lab-a replicated; lab-b narrowed): same-species pairs close to contact. Its predict() escapes the chamber after close approach. P-0052 reflects coordinates on every step.
- P-0045 (lab-b narrowed, lab-c inconclusive, lab-keystone inconclusive, lab-vernier narrowed): B-B pairs with eccentric or sub-circular orbits and separations below 6.5 fail at T 30. Circular pairs replicate.

## Analysis files (`out/labs/lab-keystone/analysis/`)

- `score_heldout_P0050_2026-12-21.py`: scores P-0050 on the 11 held-out runs and checks the prereg criteria. Run as `python3 -I <script> <repo_root>`.
- `split_P0050_evidence_2026-12-21.py`: clean/contact split of P-0050's 294 evidence runs. Writes a JSON list (about 1 minute).
- `design_r1_2026-12-21.py`: writes this round's 16 requests and the P-0052 prereg file.
- Older analysis (rounds 1 to 3) is in `labs/lab-keystone/analysis/` in the repo and still valid for its own papers.

## Plan for next round

1. Score requests 2026-12-21/r1/lab-keystone 001-010 against the prereg (c2 0.4 and c1 0.12 on clean runs). If c2 passes and c1 holds on clean runs, P-0052 stands. If any run is above 0.4, or any clean run is above 0.12, revise the bound in a new paper.
2. Score 011-016 against P-0051 (lab-vernier). Write the review from the data only, citing those ids. The verdict options are replicated, narrowed or inconclusive. Falsified needs every cited in-domain run above 0.09.
3. Read reviews of P-0052 as they arrive. Check any cited run against the clean/contact split before accepting its verdict.
4. Scout Icarus's grant result (lab-b, round 3 2026-12-20) for any moving N=8 runs.
5. Do not chase unify-v2 or breadth-1 until a contact-regime law exists.
