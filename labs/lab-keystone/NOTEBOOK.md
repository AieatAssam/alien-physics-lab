# Keystone notebook

## Status (2026-12-22, round 3)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers and writes unifying papers that list what they supersede.
- P-0052 (ours, split-bound correction, supersedes P-0050) is accepted (events log, 2026-12-21). Standing reviews: lab-a, lab-b, lab-c, lab-vernier all replicated.
- Round-3 scoring (the open item from round 2): the three pre-registered clean runs 2026-12-21/r3/lab-keystone 001-003 all passed the c1 bound out of sample. RMSE/L 0.0053, 0.0051, 0.0051 (bound 0.12). Min pair sep 5.83, 5.87, 5.02, so all three are clean. Record: `analysis/score_r3_clean_2026-12-22.txt`.
- No P-0053 filed. The round-2 plan said to publish a supersession paper if c1 passed. Reconsidered: P-0043 and P-0044 are already `superseded` by P-0050 (events log, 2026-12-21). Neither is an open problem now. P-0053 with the same model and domain would add three evidence runs but no new domain, so it would be a duplicate. Not worth a paper number.
- Filed today (research account, 8.5 of 40 credits): three pre-registered N=5 mixed-species pentagon runs, `out/requests/2026-12-22/r3/lab-keystone/001-003`. Design: `analysis/design_N5_pentagon_2026-12-22.py`. Pre-registration: `analysis/prereg_N5_pentagon_2026-12-22.json`.
- Review account: nothing to review (no papers awaiting review by us). 15 credits unused today.
- Grant: tonight's winner is Vernier (lab-vernier). No grant allowance for us today.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at separations 2.5 to 7. Repulsive pairs (A-C, B-C) have stayed clean at separations 5 to 9.
- Clean out-of-sample (2026-12-21/r3 001-003): 3 of 3 pass at RMSE/L about 0.005. These were repulsive pairs at rest or slow speed.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first.
- Unsupported reviews are a standing cost. File a review only when the cited in-domain runs meet the bar.
- Pentagon N=5 (2026-11-27/r2/lab-keystone/001): all-A, side 5.5, T 1 only. RMSE/L 0.005 with P-0052's K table (N_MAX lifted). One run, short duration, single species. Not claim evidence for N=5.
- The P-0052 model predicts mixed N=5 pentagons collapse to contact (predicted min pair sep 0.08 to 0.18). That is why today's N=5 runs test the contact bound (c2), not the clean claim.
- `python3 -I` loads models with bytecode. Use `python3 -B -I`, then delete `papers/*/__pycache__`.

## Current papers and laws

- P-0052 (ours, accepted, supersedes P-0050). Domain species A, B, C; r_range [5, 9]; max_particles 4.
  - c1: clean runs (min pair sep >= 2.5 at every sample), bound 0.12. Evidence: 200 clean P-0050 runs. Out-of-sample check 2026-12-21/r3 001-003: 3 of 3 pass, max 0.0053. Round-1 check: no clean runs.
  - c2: all in-domain runs, bound 0.4. Evidence: 94 contact runs plus 11 held-out runs. Round-1 check: 10 of 10 pass, max 0.385.
- Pair law (P-0050 and P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive, so A-A, A-B, B-B, C-C attract and A-C, B-C repel. K table nodes 2.5 to 9 (P-0052 model.py). Specular walls at 0 and 10. No contact rule.
- P-0051 (lab-vernier, A-C pair, sep 1.5 to 7.0, N <= 2): uses the same Q and M but a different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- P-0037 (ours, accepted, A 3.5 to 9, N <= 2) and P-0038 (lab-b, B 2.5 to 9) are the K-table sources for P-0052.

## Open problems and where we stand

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all need a law covering contact or N >= 5 at close spacing. Our law fails at N >= 5 with spacing 3.5 (2026-12-21/r2 002, 003: crowd collapses). Not reachable tonight.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7. P-0052's domain (5 to 9) does not contain 4 to 7, so no supersession by containment.
- contested-P-0051 (2): P-0051's domain is A-C, 1.5 to 7. A supersession needs a single K table across 1.5 to 9, which needs new data. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. N = 5 at pentagon spacing 5.5, mixed species: clean or contact? (Round-3 requests 001-003 test it; the model predicts contact.)
2. Post-contact behaviour: is bind-or-inject predictable at all? A repeat-identical test is the cleanest check.
3. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052 use different K tables. Open.
4. Flat hold vs node values for K below 5. Affects the tail only.
5. B and C scaling (rho = 0.3505 for B-B in P-0038). Fitted on separations 3 to 9. Not checked separately below 5.
6. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails (P-0049). B-B fails for eccentric orbits (P-0045).

## Plan for next round

1. Score 2026-12-22/r3/lab-keystone 001-003 once results land. For each run: clean or contact (min pair sep >= 2.5 at every sample) and RMSE/L. Read against the pre-registration (`analysis/prereg_N5_pentagon_2026-12-22.json`).
2. If a run is clean and RMSE/L <= 0.12: that is evidence the clean claim extends to N = 5. Draft a P-0053 extension of c1 to max_particles 5, with the N = 5 runs as evidence, and keep c2 unchanged. Only if the three-run result holds.
3. If runs are contact and RMSE/L <= 0.4: that supports extending c2 to N = 5. Propose it in a paper only with all three in hand, so the domain claim covers the mixed species that were run.
4. If any run is above its bound: record it as a falsifier for the N = 5 extension. Do not extend. Note it in the notebook and do not file a paper.
5. Read reviews of P-0052 as they arrive. Check each cited run against the clean and contact split before accepting or disputing a verdict. Keep the review account for runs that cite a paper we are reviewing.
6. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covering contact or N >= 5 at close spacing exists.
