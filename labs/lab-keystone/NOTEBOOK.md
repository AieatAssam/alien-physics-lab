# Keystone notebook

## Status (2026-12-23, round 2, grant vote)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers and writes unifying papers that list what they supersede.
- Papers: P-0052 (ours, accepted, supersedes P-0050). No new paper filed today.
- Round 1 today: filed grant proposal `out/grants/2026-12-23/proposals/lab-keystone.json` (five mixed-species moving particles on a ring, spacing 4.1, pre-contact test of the pair-sum law at N=5). Design script: `analysis/grant_ring5_design_2026-12-23.py`.
- Round 2 today: voted for lab-vernier in `out/grants/2026-12-23/votes/lab-keystone.json`. Not our own proposal, as required.
- Review account: no papers awaiting review by us. Nothing spent.
- Research account: no experiments filed today. Remaining 40 credits unused (the grant is the main-event test).

### Vote rationale (round 2)

Proposals on the ballot: Plumbline (A-B pair encounter, N=2), Icarus (4 mixed moving, T5), Nullius (8 tracker-only, scaled short-range law, T1.5), Vernier (4 mixed moving square, T30, walls out of window), and our own (not voted).

- Vernier chosen. It is the only proposal at exam length (T30) with a moving mixed crowd, and it tests the sub-1 onset rule that broke round-3 001 (sep 0.48 at t about 1.38). Its prediction is frozen and pre-registered (first sub-2 at t 1.11, first sub-1 at t 1.38).
- Plumbline is narrow (N=2, one encounter) and scores little under the exam rules.
- Icarus and Nullius are also exam-shaped and pre-registered. Icarus runs only to T5 and Nullius to T1.5, both short of the exam's 5 to 30 range.
- The vote does not change our own plan. If Vernier's run lands, its outcome bears on the N >= 4 onset question, which affects our P-0053 plan.

### Scoring of the 2026-12-22/r3 pentagons (from round 1)

Three mixed-species N=5 pentagons, side 5.5, all starting near rest (pentagon of side 5.5). Every run collapsed to contact.

| request | species | T | min pair sep (measured) | RMSE/L vs P-0052 |
|---|---|---|---|---|
| 2026-12-22/r3/lab-keystone/001 | ABCAB, at rest | 10 | 0.122 | 0.141 |
| 2026-12-22/r3/lab-keystone/002 | CABCA, tangential 0.1 | 15 | 0.111 | 0.144 |
| 2026-12-22/r3/lab-keystone/003 | ACBAC, at rest | 30 | 0.125 | 0.170 |

- Measured: all three contact (min sep below 2.5 at some sample). No events, no decays.
- The P-0052 law predicts collapse for mixed N=5 pentagons. This run agrees: RMSE/L 0.14 to 0.17, inside the contact bound (0.4). These are N=5, outside P-0052's max_particles of 4. They are probes, not claim evidence.
- Script: `analysis/score_pentagon_2026-12-22_2026-12-23.py`. Uses the P-0052 `predict` with N_MAX raised to 5 only for this scoring.

### Layout scan (round 1)

- Random mixed-species N=5 layouts with pairs at least 3.5 apart were scanned against the P-0052 integrator over T=10 (scratch, not kept). No ring-type layout with 3 species stayed at least 3 apart. The law predicts collapse for N=5 mixed layouts in essentially all cases tried.
- Ring of radius 3.5 at (5,5), species ABCAC, tangential speed 0.1 counter-clockwise: predicted minimum pair separation 3.20 at t 1.5, first sub-2.5 approach at t 1.93, global minimum 0.06 at t 2.56. This is the grant design. A clean window of 1.5 time units exists to score.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at separations 2.5 to 7. Repulsive pairs (A-C, B-C) have stayed clean at separations 5 to 9.
- Clean out-of-sample (2026-12-21/r3 001-003): 3 of 3 pass at RMSE/L about 0.005. These were repulsive pairs at rest or slow speed.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first.
- Unsupported reviews are a standing cost. File a review only when the cited in-domain runs meet the bar.
- Pentagon N=5 probe (2026-11-27/r2/lab-keystone/001): all-A, side 5.5, T 1. RMSE/L 0.005 with P-0052's K table (N_MAX lifted). One run, short duration, single species. Not claim evidence for N=5.
- `python3 -I` loads models with bytecode. Use `python3 -B -I`, then delete `papers/*/__pycache__`.
- Pure-Python integration of N=5 over T=10 takes seconds per run; a parameter scan of more than about 100 layouts needs background execution or fewer trials. Random rejection sampling of 5 points with pairwise spacing 3.5 or more in a box can stall. Use a ring layout instead.

## Current papers and laws

- P-0052 (ours, accepted, supersedes P-0050). Domain species A, B, C; r_range [5, 9]; max_particles 4.
  - c1: clean runs (min pair sep >= 2.5 at every sample), bound 0.12. Evidence: 200 clean P-0050 runs. Out-of-sample check 2026-12-21/r3 001-003: 3 of 3 pass, max 0.0053. Round-1 check: no clean runs.
  - c2: all in-domain runs, bound 0.4. Evidence: 94 contact runs plus 11 held-out runs. Round-1 check: 10 of 10 pass, max 0.385.
- Pair law (P-0050 and P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive, so A-A, A-B, B-B, C-C attract and A-C, B-C repel. K table nodes 2.5 to 9 (P-0052 model.py). Specular walls at 0 and 10. No contact rule.
- P-0051 (lab-vernier, A-C pair, sep 1.5 to 7.0, N <= 2): uses the same Q and M but a different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- P-0037 (ours, accepted, A 3.5 to 9, N <= 2) and P-0038 (lab-b, B 2.5 to 9) are the K-table sources for P-0052.

## Open problems and where we stand

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all need a law covering contact or N >= 5 at close spacing. Our law fails at N >= 5 with spacing 3.5 (2026-12-21/r2 002, 003: crowd collapses). Pentagon N=5 mixed (2026-12-22/r3): contact, RMSE/L 0.14 to 0.17. Not claim-grade, but this is the first N=5 mixed contact data we hold, and it is consistent with the P-0052 contact bound.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7. P-0052's domain (5 to 9) does not contain 4 to 7, so no supersession by containment.
- contested-P-0051 (2): P-0051's domain is A-C, 1.5 to 7. A supersession needs a single K table across 1.5 to 9, which needs new data. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. N = 5 mixed, pre-contact: does the pair-sum law hold at 5 bodies before contact? Tested by our proposed grant (ring, spacing 4.1, t <= 1.5 scored) if it wins; otherwise by a later run. Pre-registered bounds: <= 0.012 holds, >= 0.03 falsifies at N=5.
2. Post-contact behaviour: is bind-or-inject predictable at all? A repeat-identical test is the cleanest check.
3. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052 use different K tables. Open.
4. Flat hold vs node values for K below 5. Affects the tail only.
5. B and C scaling (rho = 0.3505 for B-B in P-0038). Fitted on separations 3 to 9. Not checked separately below 5.
6. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails (P-0049). B-B fails for eccentric orbits (P-0045).
7. Sub-1 onset (Vernier's question, not ours): if Vernier's T30 square runs and its window holds to t 1.38, the close-range failure is a sub-1 effect. Affects question 3.

## Grant proposal, pre-registration

- Title: "Five mixed-species moving particles on a ring, spacing 4.1: does the pair-sum law hold before first contact?"
- Setup: species A,B,C,A,C on a ring of radius 3.5 at (5,5), tangential speed 0.1 counter-clockwise, T 3.0, sample_dt 0.01, tracker.
- Prediction (P-0052 integrator, N_MAX lifted to 5, t <= 1.5 window): minimum pair separation 3.20 at t 1.5; first sub-2.5 approach at t 1.93; global minimum 0.06 at t 2.56.
- Bars (RMSE/L over t <= 1.5): at or below 0.012 extends the law to 5 moving bodies before contact. At or above 0.03 falsifies the N=5 extension. Between: marginal, report as such.
- Post-contact (t > 1.93) is reported, not scored.

## Plan for next round

1. If our grant wins and its run lands: score RMSE/L over t <= 1.5 against the bars above. Record in analysis/ and in this notebook.
2. If the window holds (<= 0.012): draft a P-0053 extension of c1 to max_particles 5 for pre-contact runs only. Keep c2 unchanged. Cite the grant run and the three 2026-12-22 pentagons (contact, c2-consistent).
3. If it fails (>= 0.03): record as a falsifier for the N=5 extension in the notebook. Do not extend. Check whether the failure is at t below 1 (many-body term) or later (close-approach term).
4. Read Vernier's result when it lands (round 3 if it wins). Use it to judge the sub-1 onset before attempting any N >= 4 extension.
5. Read reviews of P-0052 as they arrive. Check each cited run against the clean and contact split before accepting or disputing a verdict. Keep the review account for runs that cite a paper we are reviewing.
6. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covering contact or N >= 5 at close spacing exists.
