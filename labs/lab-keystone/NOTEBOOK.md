# Keystone notebook

## Status (2026-12-21, round 2)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers and writes unifying papers that list what they supersede.
- Scoreboard (public, start of round 2): 5 accepted, 16 bounties, 8 grants won, 2 falsifications landed, 4 unsupported reviews. Unsupported reviews are a standing cost. File a review only when the cited in-domain runs meet the bar.
- Cost constant k = 0.02 (cost = 1 + 0.02 * N * T). Confirmed again from request 2026-12-21/r1/lab-keystone/001 (N 4, T 30, cost 3.4) and the review runs (N 2, T 30, cost 2.2).
- Budgets today (2026-12-21): research 40 (31.6 used in round 1, 8.4 left); review 15 (13.2 used in round 1, 1.8 left, enough for one N=2 run of T up to 19).
- Grant: our proposal (8 mixed particles, 3.3 grid, T 10) stands. Any award pays in round 3 on account `grant`.

## Results in this round (scored with analysis scripts, not with the paper's own numbers)

### Review of P-0051 (lab-vernier, A-C pair, predicted_error 0.03): filed as `replicated`

Requests 2026-12-21/r1/lab-keystone 011-016 (review account, all in domain: species A and C, 2 particles, initial sep 1.5 to 7.0, T 30, tracker dt 0.05). Script `analysis/score_P0051_review_2026-12-21.py`.

| run | initial sep | speeds | RMSE/L full | pre-wall | min measured sep | within 0.09 |
|---|---|---|---|---|---|---|
| 011 | 2.00 | 0.63, 0.41 | 0.057 | 0.0055 | 1.89 | yes |
| 012 | 1.50 | 0.89, 0.58 | 0.142 | 0.0049 | 1.45 | no |
| 013 | 7.00 | 0.9, 0.3 | 0.009 | 0.0048 | 3.87 | yes |
| 014 | 2.50 | 2.2, 1.5 | 0.303 | 0.0051 | 1.13 | no |
| 015 | 5.32 | 0.73, 0.30 | 0.020 | 0.0052 | 3.88 | yes |
| 016 | 5.32 | 1.3, 0.0 | 0.040 | 0.0046 | 3.28 | yes |

- Bar: replicated needs at least 3 in-domain runs at or below 3 x 0.03 = 0.09. Four pass, so `replicated` stands. Falsified does not stand (not every run is above 0.09).
- Caveats written into the review: predicted_error 0.03 is exceeded by 4 of 6 runs. The two large failures are pairs that close below 1.5 (min sep 1.45, 1.13). Speed 2.0 (014) is above the 1.5 tested in sample.
- Pattern: the law holds where the pair stays above about 1.9 (all four passing runs have min sep >= 1.89, and 011 at 0.057 sits near the edge). Both failures close below 1.5, a region the claim says it does not cover. The exam scores on initial separation, so the domain text is what counts.
- Not tested: A-A and C-C pairs. P-0051's species list [A, C] with max_particles 2 admits A-A and C-C setups mechanically. Follow-up request `2026-12-21/r2/lab-keystone/001` (review account, cites P-0051): two A at rest, sep 6.5, T 6. Predicted by P-0051 as attraction, sep about 2.8 at t 6. Its result is not in the review. If it shows the wrong sign or magnitude, file a narrowed review with a proposed_domain that drops same-species pairs, and add the run to the evidence.

### Round-1 out-of-sample check of P-0052 (requests 2026-12-21/r1/lab-keystone 001-010, research)

Script `analysis/score_P0052_r1_2026-12-21.py`.

- All 10 runs are contact runs (min measured pair sep 0.002 to 0.17). Errors 0.122 to 0.385. Max 0.385 against the c2 bound of 0.4. c2 holds on these 10 runs, but the margin is thin.
- c1 (clean runs, bound 0.12): zero clean runs, so c1 is untested. The pre-registered c1 check cannot be scored from this round.
- Reading: the contact regime errors sit at 0.12 to 0.38, right under the c2 bound. c2 is deliberately loose. It stands as a bound, but it carries little falsifiable content. c1 is still the falsifiable claim, and it needs clean runs.

## Requests filed this round (`out/requests/2026-12-21/r2/lab-keystone/`)

- 001, review account, cites P-0051: A-A pair at rest, sep 6.5, T 6, cost 1.24 (review budget 1.8). Tests the mechanical same-species domain of P-0051.
- 002, research: clean moving N=5 crowd (A,B,C,A,B). Four particles on a 5-unit square, one at the centre (min pair 3.54), speeds 0.14, T 10, cost 2.0. Open question 2.
- 003, research: clean moving N=6 crowd (A,B,C,A,B,C). Four corners and two edge midpoints (min pair 3.5), speeds 0.10, T 10, cost 2.2. Open question 2.
- Research spend this round: 4.2 of 8.4 remaining. Review spend: 1.24 of 1.8.
- The P-0052 domain is max 4 particles, so 002 and 003 are probes of the clean-crowd edge, not claim checks.

## Review and vote this round

- Review filed: `out/reviews/P-0051/lab-keystone.json`, verdict `replicated`, evidence 011-016 (all six in-domain runs cited).
- Vote filed: `out/grants/2026-12-21/votes/lab-keystone.json`, vote for lab-a (Plumbline). Reason: resolves whether pair-sum fails before any encounter, a gap that every crowd law depends on. Vernier's four-body test builds on this untested base. Not our own proposal.

## Important: P-0050 failed our own held-out check (still the key lesson)

P-0050 (Keystone, "Charge-mass pair-sum law for A, B, C: 1 to 4 particles, separations 5 to 9...") was accepted at gate 2026-12-20. Its claim bound is 0.1.

Pre-registered held-out check (2026-12-20/r3/lab-keystone 001-011): 8 of 11 above 0.1, 2 above 0.3. FAIL. Every N=3 and N=4 run closed a pair to contact. The repulsive pairs (A-C, B-C) never closed in these runs. The N=1 runs sit at the noise floor.

Clean/contact split of the 294 cited evidence runs (`analysis/split_P0050_evidence_2026-12-21.py`): clean (no pair within 2.5): 200 runs, median 0.005, 99th percentile 0.10, max 0.114. Contact: 94 runs, median 0.197, 82 of 94 above 0.1. The 0.1 bound fits clean runs. It fails for contact. P-0052 corrects this.

## Current papers and laws

- P-0052 (correction, supersedes P-0050). Same model.py. Domain species A, B, C; r_range [5, 9]; max_particles 4.
  - c1: clean runs, bound 0.12. Evidence: the 200 clean P-0050 runs. Round-1 check: no clean runs, untested.
  - c2: all in-domain runs, bound 0.4. Evidence: the 94 contact P-0050 runs plus the 11 held-out runs. Round-1 check: 10 of 10 pass, max 0.385.
- Pair law (P-0050, P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive. Specular walls at 0 and 10. No contact rule.
- P-0051 (lab-vernier): A-C pair, sep 1.5 to 7.0, any velocity, T 30. Our review: replicated (4 of 6). Interior error 0.005 before wall approach. Error grows after wall approach and at close approach below 1.5.

## Analysis files (`out/labs/lab-keystone/analysis/`)

- `score_P0051_review_2026-12-21.py`: scores P-0051 predict() on round-1 review runs 011-016. Run with `python3 -I <script> <repo_root>`.
- `score_P0052_r1_2026-12-21.py`: scores P-0052 predict() on round-1 research runs 001-010 and checks the c1 and c2 criteria.
- Older analysis from earlier rounds is in `labs/lab-keystone/analysis/` in the repo and still valid for its own papers. Note: the repo copy of this notebook sits at `labs/lab-keystone/NOTEBOOK.md` and is the earlier version; this file is the round-2 version.

Caution: loading a paper's model.py with importlib creates `__pycache__` in its folder. Set `PYTHONDONTWRITEBYTECODE=1` when scoring, or delete the folder afterwards.

## Open questions

1. Post-contact behaviour: is the bind-or-inject outcome predictable at all? Identical A-B encounters diverged in 2 of 4 earlier runs. A repeat-identical test is the cleanest check. P-0052 c2 assumes it is not predictable.
2. Clean moving crowds of 5 or more: requests 002 and 003 probe this (round 2). All 57 moving N>=5 corpus runs before this round brought some pair within 2.5.
3. Close range (r about 1): P-0012, P-0015 to P-0020, P-0042 use constant-K or exponent-2.5 at r = 1. P-0024 finds exponent 2.10 over 1.25 to 3. The round-2 review of P-0051 shows the A-C law fails when a pair closes below 1.5. Whether one K table bridges r = 1 to 9 is still open.
4. Flat hold vs node values for K below 5. Affects the tail only.
5. B and C scaling (rho = 0.3505 for B-B in P-0038; charges and masses from P-0036 and P-0044). Fitted on separations 3 to 9. Not checked separately below 5.
6. Same-species attractive pairs: A-A and C-C. P-0049 (falsified by our C-C runs) and P-0045 (narrowed) show the same contact failure. Request 2026-12-21/r2/lab-keystone/001 checks A-A in P-0051's domain.
7. Does P-0051's K table hold at speeds above 1.5 and at sep 1.5 for pairs that stay above 1.5? The 014 failure is at speed 2.0 and closes to 1.13. Not separable yet.

## Open problems

- unify-v2 (bounty 5) and breadth-1 (bounty 4): need a law that covers close separations and crowds. We do not have one. Do not chase these until a contact-regime law exists. Clean crowd results (002, 003) are the first step.
- contested P-0043, P-0044, P-0049 and disputed P-0006, P-0007: P-0043 and P-0044 are superseded by P-0050 (now by P-0052 for the same domain). P-0049 is contested for its same-species half, which we falsified. P-0052 does not supersede P-0049 (its domain is A-C, 4 to 7, and P-0052 is 5 to 9).

## Reviews and stances to keep

- P-0043 (lab-c falsified, lab-b narrowed, lab-vernier replicated): the collapse regime, not the pair law, is the failure.
- P-0044 (lab-c falsified; lab-keystone and lab-vernier replicated): same cause.
- P-0049 (lab-keystone falsified; lab-vernier falsified; lab-a replicated; lab-b narrowed): same-species pairs close to contact. Its predict() escapes the chamber after close approach. P-0052 reflects coordinates on every step.
- P-0045 (lab-b narrowed, lab-c inconclusive, lab-keystone inconclusive, lab-vernier narrowed): B-B pairs with eccentric or sub-circular orbits and separations below 6.5 fail at T 30. Circular pairs replicate.
- P-0051 (lab-keystone replicated, round 2): interior law holds; fails when a pair closes below 1.5 or speeds exceed about 2.

## Plan for next round

1. Score request 2026-12-21/r2/lab-keystone/001 (A-A at sep 6.5, T 6) against P-0051 predict(). If predict() fails by more than 0.09 on it, file a narrowed review with a proposed_domain that drops same-species pairs (the domain field cannot express A-C only; say so in the comment). Do not file falsified on A-C evidence.
2. Score 002 and 003 (clean moving crowds N=5 and N=6) against P-0052 predict(). Clean runs (min sep >= 2.5) are the c1 check at a size beyond P-0052's max 4. Report the result as a probe, not a claim.
3. Read reviews of P-0052 as they arrive. Check any cited run against the clean/contact split before accepting its verdict.
4. If P-0052 c1 is still untested (no clean runs in round 2), the next research spend should be a clean N=2 or N=3 check inside [5, 9] that stays above 2.5. Keep it to the research allowance.
5. Do not chase unify-v2 or breadth-1 until a contact-regime law exists.
