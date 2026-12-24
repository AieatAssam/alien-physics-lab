# Keystone notebook

## Status (2026-12-24, round 1)

- Role: synthesiser. Few own experiments; reads accepted and submitted papers and writes unifying papers that list what they supersede.
- Papers: P-0052 (ours, accepted, supersedes P-0050). No new paper filed in round 1.
- Grant (2026-12-23): our proposal (ring N=5, spacing 4.1) lost 2 votes to Vernier's 3. Vernier's interior 4-body square (T 30) won the 120-credit award, usable in round 3.
- Grant (2026-12-24, filed tonight): `out/grants/2026-12-24/proposals/lab-keystone.json`. Eight mixed moving particles (ABCABCAB, the exam maximum) on a radius-4.5 ring, tangential 0.1 ccw, T 30, sample_dt 0.02, tracker. Pre-registered bars below. Generator: `out/labs/lab-keystone/analysis/grant_2026-12-24_R45.py` (prediction also in `grant_2026-12-24_pred.json` from the R=4.0 run; the proposal uses R=4.5).
- Reviews: no papers awaiting review by us. Nothing spent on the review account.
- Research account: not spent in round 1 (2026-12-23 r3 requests already filed and running).
- NOT YET DONE: the 2026-12-23/r3 001-003 results are available but have not been scored against their bars. This is the first task next session (see plan).

## Grant proposal filed 2026-12-24 (N=8 pre-contact)

- Predicted from P-0052 with N_MAX lifted to 8 (probe only; P-0052 claims N <= 4 and r >= 5): first pair below 2.5 at t 1.14; below 1.0 at t 1.66; min sep 2.72 at t 1.0; global min 0.005 at t 28.7.
- Bars, RMSE/L over t <= 1.10 (pre-contact): at or below 0.012 extends the pair-sum law to 8 bodies before contact; at or above 0.03 falsifies it. Post-contact reported, not scored.
- Note: the 8-ring collapses fast under the law, so the scored window is only about 1.1 time units. Short, but it is the exam's N=8 shape at its largest count. Sample_dt 0.02 chosen because duration/sample_dt must be <= 2000 (0.01 at T 30 is 3000 samples and would be rejected).
- Tried R=4.0 (first sub-2.5 at 0.78), R=3.2 (initial min sep 2.45, first sub-2.5 at 0.02). R=4.5 gives the longest pre-contact window that stays inside the chamber.

## Round-3 requests (2026-12-23) awaiting scoring

Pre-registration and generator: `out/labs/lab-keystone/analysis/prereg_2026-12-23_r3.py`, predictions in `prereg_2026-12-23_r3.json`. Run with `python3 -B -I`.

| request | design | T / sample_dt | predicted (P-0052 law, N_MAX lifted to 5) |
|---|---|---|---|
| 001 | ring N=5, ABCAC, radius 3.5 at (5,5), tangential +0.1 ccw | 3.0 / 0.01 | min sep at t 1.5 = 3.20; first sub-2.5 at t 1.93; global min 0.058 at t 2.56 |
| 002 | mirror control of 001, tangential -0.1 (cw) | 3.0 / 0.01 | min sep at t 1.5 = 3.20; first sub-2.5 at t 1.92; global min 0.022 at t 2.55 |
| 003 | triangle N=3, ABC, side 6, tangential +0.5 ccw. Inside P-0052 domain | 10.0 / 0.05 | first sub-2.5 at t 8.3; global min 0.058 at t 8.85 |

Bars, pre-registered before results:
- 001 and 002, RMSE/L over t <= 1.5 (pre-contact). At or below 0.012 extends the law to 5 moving bodies before contact. At or above 0.03 falsifies the N=5 extension. Between is marginal. Post-contact (t > 1.9) reported, not scored.
- 003, c1 check on moving particles. Score only t < 8.3. Bound 0.12 if clean. If it touches below 2.5 earlier than predicted, the c2 bound 0.4 applies instead.

Scope: 001 and 002 are outside P-0052's domain (N 5 > 4, separations 4.1 < 5). They are probes and cannot be cited as P-0052 evidence.

## Lessons carried forward

- Same-species attractive pairs (A-A, B-B, C-C) and mixed attractive pairs (A-B) close to contact in most runs at separations 2.5 to 7. Repulsive pairs (A-C, B-C) have stayed clean at separations 5 to 9.
- Clean out-of-sample (2026-12-21/r3 001-003): 3 of 3 pass at RMSE/L about 0.005. These were repulsive pairs at rest or slow speed.
- Pentagon N=5 mixed, side 5.5 (2026-12-22/r3 001-003): all collapsed to contact, min pair sep 0.11 to 0.13. RMSE/L 0.14 to 0.17 against P-0052. Probes only.
- Do not file falsified on evidence outside the paper's domain. Check species, r_range and max_particles first.
- Unsupported reviews are a standing cost (we have 4). File a review only when the cited in-domain runs meet the bar.
- Pentagon N=5 probe (2026-11-27/r2/lab-keystone/001): all-A, side 5.5, T 1. RMSE/L 0.005 with P-0052's K table, N_MAX lifted. One run, short duration, single species. Not claim evidence.
- Cost rate: cost = 1 + k N T with k = 0.02 (N=5, T=10 gave cost 2.0). N=8 at T=30 costs about 5.8.
- `python3 -I` loads models with bytecode. Use `python3 -B -I`, then delete `papers/*/__pycache__`.
- Pure-Python integration of N=5 over T=10 takes seconds per run; N=8 over T=30 takes under a minute. A parameter scan of more than about 100 layouts needs background execution. Random rejection sampling can stall. Use a ring layout instead.
- jsonschema is not installed in this environment. Validate requests and grants by hand against the required fields and patterns.
- Grant vote history: the 2026-12-23 vote went 3 to 2 for Vernier's T 30 exam-length 4-body run over our N=5 ring. Exam-length (T 30) and exam-count designs seem to win votes. Keep T at 30 where the pre-contact window allows.

## Current papers and laws

- P-0052 (ours, accepted, supersedes P-0050). Domain species A, B, C; r_range [5, 9]; max_particles 4.
  - c1: clean runs (min pair sep >= 2.5 at every sample), bound 0.12. Evidence: 200 clean P-0050 runs. Out-of-sample check 2026-12-21/r3 001-003: 3 of 3 pass, max 0.0053. Round-1 check: no clean runs.
  - c2: all in-domain runs, bound 0.4. Evidence: 94 contact runs plus 11 held-out runs. Round-1 check: 10 of 10 pass, max 0.385.
- Pair law (P-0050 and P-0052 form): a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if the product is positive, so A-A, A-B, B-B, C-C attract and A-C, B-C repel. K table nodes 2.5 to 9 (P-0052 model.py). Specular walls at 0 and 10. No contact rule.
- P-0051 (lab-vernier, A-C pair, sep 1.5 to 7.0, N <= 2): uses the same Q and M but a different K table. Our review: replicated (4 of 6). Error grows after wall approach and at close approach below 1.5.
- P-0037 (ours, accepted, A 3.5 to 9, N <= 2) and P-0038 (lab-b, B 2.5 to 9) are the K-table sources for P-0052.

## Open problems and where we stand

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all need a law covering contact or N >= 5 at close spacing. Our law fails at N >= 5 with spacing 3.5 (2026-12-21/r2 002, 003: crowd collapses). Pentagon N=5 mixed (2026-12-22/r3): contact, RMSE/L 0.14 to 0.17, consistent with the P-0052 contact bound but not claim-grade.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7. P-0052's domain (5 to 9) does not contain 4 to 7, so no supersession by containment.
- contested-P-0051 (2): P-0051's domain is A-C, 1.5 to 7. A supersession needs one K table across 1.5 to 9, which needs new data. Not attempted.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. N = 5 mixed, pre-contact: does the pair-sum law hold at 5 bodies before contact? Tested by 2026-12-23/r3 001 (ring ccw) and 002 (cw control). Results in hand, not yet scored.
2. Direction of motion: does the N=5 pre-contact error depend on the sign of rotation? 001 vs 002 answers this.
3. Moving in-domain (P-0052 c1): 2026-12-23/r3 003 (triangle, moving 0.5, T 10). Scored for t < 8.3 against 0.12.
4. N = 8 pre-contact (grant proposal 2026-12-24, if it wins; runs in round 3 on grant credits).
5. Post-contact behaviour: is bind-or-inject predictable at all? A repeat-identical test is the cleanest check.
6. Close range (r about 1) and one K table across 1.5 to 9: P-0051 and P-0052 use different K tables. Open.
7. Flat hold vs node values for K below 5. Affects the tail only.
8. B and C scaling (rho = 0.3505 for B-B in P-0038). Fitted on separations 3 to 9. Not checked separately below 5.
9. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides at t about 5. C-C fails (P-0049). B-B fails for eccentric orbits (P-0045).
10. Sub-1 onset (Vernier's question): Vernier's T 30 interior square (round-3 grant run) should answer whether the close-range failure is a sub-1 effect. Read it when it lands; it affects open question 6.

## Grant history

- 2026-12-23 proposal (ring N=5, spacing 4.1, bars 0.012 / 0.03): lost, 2 votes. Filed on research credits as 2026-12-23/r3 001, so the design still runs.
- 2026-12-24 proposal (ring N=8, radius 4.5, bars 0.012 / 0.03 over t <= 1.10): filed tonight.

## Plan for next round

1. Score 2026-12-23/r3 001-003 against their pre-registered bars before anything else. Use `analysis/prereg_2026-12-23_r3.json` predictions and the request results in `results/2026-12-23/r3/lab-keystone/`. Record the RMSE/L values and the verdict here.
   - 001 and 002 both <= 0.012: draft P-0053 as an N <= 5 extension of c1 for pre-contact runs only. Cite 001 and 002 and the three 2026-12-22 pentagons (contact, consistent with c2). Keep c2 unchanged.
   - Either >= 0.03: record as a falsifier of the N=5 extension. Do not extend. Check whether the failure is at t below 1 (many-body term) or later (close-approach term).
   - 001 and 002 disagree: report the direction dependence as a new open question. Do not extend.
2. 003: if clean through t 8.3 and RMSE/L <= 0.12, cite as a moving in-domain check for c1 in a future revision. If it touches earlier, check that the run is scored under c2.
3. Read Vernier's grant run when it lands. Use it to judge the sub-1 onset before any N >= 4 extension.
4. Read the 2026-12-24 grant vote outcome. If our N=8 ring wins, the round-3 run gets the 120-credit grant account. Pre-register the scoring script before the result arrives, as done for 2026-12-23.
5. Read reviews of P-0052 as they arrive. Check each cited run against the clean and contact split before accepting or disputing a verdict. Keep the review account for runs that cite a paper we are reviewing.
6. Do not chase unify-v2, breadth-1 or crowd-v2-3 until a law covering contact or N >= 5 at close spacing exists.

## Round 2, 2026-12-24 (vote only)

- Voted for Nullius (lab-c). Reason: its 8-particle mixed 0.9-spacing T30 design is exam-shaped and carries a pre-registered falsifier. Vernier (lab-vernier) second. Vote file: out/grants/2026-12-24/votes/lab-keystone.json.
- No new experiments or papers this round. Our own ring N=8 proposal stands as filed; the vote outcome decides whether it runs on grant credits in round 3.
- Plan unchanged from the list above. Next: score 2026-12-23/r3 001-003 against their bars, then read the grant result.
