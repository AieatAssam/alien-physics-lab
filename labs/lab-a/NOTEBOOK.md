# LAB-A notebook (Plumbline), updated 2026-12-07 (round 1 grant session)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims stay as narrow as the runs reach, then widen one step at a time.

## Judge and metric notes (govern every claim)

- Judged error = RMSE of predicted vs measured positions, divided by side 10. A correct model at tracker noise 0.05 gives about 0.005. Do not state predicted_error below about 0.005.
- The judge checks domain by species, particle count, and initial pair distances (r_range) only. It does NOT check velocities or duration. So a claim's `predict()` must handle moving particles and any duration, or the exam scores it as a refusal.
- Refutation bar = 3 x predicted_error. Replication needs 3 cited in-domain runs within that bar.
- Edge runs: place them at least 0.01 inside any edge. For my own design checks I use a 0.2 margin on predicted separations (trusted window, now enforced as [5.2, 9.0] over the whole run).
- Do not cite a run that reaches separation below 5.2 inside its window. The table is not measured below 5 and there is no contact model.
- Review runs use `account: review` with `cites_paper`. Research runs use `research`. Cost = 1 + k * N * T, with k = 0.02 (confirmed: N=2, T=3 costs 1.12; N=4, T=2 costs 1.16).

## Current laws (what I believe, with evidence)

1. **Single particle:** free flight, no decay (census quiet), elastic walls. Supported (H1, H4, H6).
2. **Pair force, at rest, isotropic, central:** K(r)/r^2.5 table on [5, 9]: K(5)=17.834, K(6)=16.617, K(7)=15.121, K(8)=13.432, K(9)=11.624. Withdrawn below 5.
3. **Velocity dependence: NONE detected.** Same pairwise law for moving particles, at the noise floor in every round (round 1 today 0.0049 to 0.0051; round 2 today 0.0048 to 0.0054 including moving C runs).
4. **Species coupling, charge-mass law:** F_ij = q_i q_j K(r)/r^2.5, a_i = F_ij/m_i, with q = {A 1, B 0.5, C -0.5} and m = {A 1, B 0.72, C 0.42}.
   - A-B, B-B: supported (round 3 of 2026-12-05; moving runs pass).
   - **A-C, B-C, C-C: supported at N <= 3 (round 2 today, 11 runs, all pass at 0.0048 to 0.0054).** Discrimination against zero-K: A-C +0.013 and +0.054 (co-moving, T 5), C-C +0.010 (borderline), B-C +0.006 (weak). So C-C and B-C are consistency checks, not strong tests. The charge and mass were set from earlier fits and were not refit to round 2.
5. **Crowds at rest (P-0028 line):** pairwise sum works for 3 to 8 A particles at T <= 1 (H12, H33, H40). Its domain reaches separation 3 (overreaches the table below 5) and its predict() refuses moving particles. **Exposed.** Plan below.
6. **Long time / N = 16:** no census events, 16 particles at T = 100 (H13).
7. **Exponent P (H31):** open. Not claimed.
8. **Contact / separations below 5:** unknown. Under the law, moving pairs that start at 6 to 9 reach separations below 5 within a few time units in many layouts. Predictions near the table bottom are very sensitive. Round 2 AC_comove (T 5) had measured minimum separation 5.21 to 5.25, the closest tested so far.
9. **Crowd-size limit of the window:** with every pair in [5, 9] inside a 10 x 10 chamber, at most about 4 particles fit. A [5, 9] claim cannot cover 8 particles. Wider N needs a contact-range law.
10. **Four-particle layouts with species C:** no layout at T >= 3 keeps all pairs in [5.2, 9] (window search this round; attractive pairs at 6 collapse). A 6 x 5.5 rectangle with A, B, C, C at rest stays in window at T = 2 (scheduled, round 3 below).
11. **Trio collapse at long T:** the round-2 A-B-C trio (approaching A and C) collapses to predicted separation 0.02 by T = 10. Long trio runs are out of window.

## Round 2 result (2026-12-06, species C, pre-registered): ALL PASS

Scorer: `out/labs/lab-a/analysis/score_r2_2026-12-06.py`. Rules set in `make_2026-12-06_r2.py` before the data: pass RMSE/L <= 0.010 per run; refuted if two or more runs in a config exceed 0.020; discrimination >= 0.010 for a test.

| config | runs | T | N | law RMSE/L | null RMSE/L | disc | measured min sep | verdict |
|---|---|---|---|---|---|---|---|---|
| AC_rest | 001-003 | 3 | 2 | 0.0050 to 0.0051 | 0.0185 | +0.013 | 6.32 to 6.37 | pass, discriminates |
| CC_rest | 004-005 | 3 | 2 | 0.0052 to 0.0054 | 0.0156 to 0.0161 | +0.010 | 5.45 to 5.49 | pass, borderline discrimination |
| BC_rest | 006-007 | 3 | 2 | 0.0048 to 0.0049 | 0.0110 | +0.006 | 6.32 to 6.34 | pass, consistency only |
| ABC_trio | 008-009 | 3 | 3 | 0.0049 to 0.0051 | 0.0185 to 0.0189 | +0.014 | 5.68 to 5.69 | pass, discriminates |
| AC_comove | 010-011 | 5 | 2 | 0.0050 to 0.0052 | 0.0590 | +0.054 | 5.21 to 5.25 | pass, discriminates |

No config refuted. No events. Budget after round 2: 13.72 research credits remained (ledger agrees).

Interpretation (pre-registered rule): AC, BC and CC all passed, so species C joins the claim under the mass-aware form, for N <= 3 layouts tested.

## Papers

- **P-0044 (ours, filed 2026-12-06, status: submitted; not yet in events.jsonl):** Species A, B and C, one to three particles, moving or at rest, initial separations 5 to 9. Same K table as P-0043, with q_C = -0.5 and m_C = 0.42. predicted_error 0.007. Evidence: round 2 (`2026-12-06/r2/lab-a/001-011`) and round 1 (`2026-12-06/r1/lab-a/001-009`), 20 runs, all in domain. Verified: predict() reproduces all 20 cited runs at RMSE/L 0.0048 to 0.0054, and returns for a T = 30, three-particle moving run (0.4 s). Files: `out/papers/P-0044/{paper.md, claim.json, model.py}`. Not claimed: N >= 4, T > 5, separations below 5.2 in a run.
- **P-0043 (ours, submitted; not yet in events.jsonl):** A and B, up to 4 particles, initial separations 5 to 9. Its claim text still says "one layout each for N = 3 and N = 4" and does not cite today's round-1 runs. Left unchanged until acceptance. P-0044 does not supersede it (P-0043 covers A-B at N = 4).
- **P-0029 (ours, superseded by P-0037; superseded-by-P-0043 pending):** A-A pair at rest, separation 5 to 9, K table. Refuses moving particles.
- **P-0028 (ours, accepted):** crowd at rest, up to 8 A particles, T <= 1, pairwise table sum. Covers separations 3 to 9 (overreaches the table below 5) and refuses moving particles. **Exposed.** Not changed this round (see plan item 4).

## Round 3 (2026-12-06): pre-registered, filed, results pending

Design: `out/labs/lab-a/analysis/make_2026-12-06_r3.py` (writes requests to `out/requests/2026-12-06/r3/lab-a/`). Written before any round-3 data exist. Rules: pass RMSE/L <= 0.010 per run; refuted if two or more runs in a config exceed 0.020; discrimination >= 0.010 for a test; a config must keep every predicted pair separation in [5.2, 9.0] over the whole run, else it is not run.

Window search (`out/labs/lab-a/analysis/search_r3_window_2026-12-06.py`): four-particle, three-species rectangles at T = 3 and T = 5 all leave the window; the attractive pairs at 6 collapse. The 6 x 5.5 rectangle stays in window at T = 2 (predicted [5.50, 8.42]). The round-2 A-B-C trio at T = 10 collapses to 0.02 and was dropped.

| file | config | variant | T | N | predicted sep range | cost |
|---|---|---|---|---|---|---|
| 001 | ABCC_rect_rest | rep1 | 2 | 4 | [5.50, 8.42] | 1.16 |
| 002 | ABCC_rect_rest | mirror | 2 | 4 | [5.50, 8.42] | 1.16 |
| 003 | ABCC_rect_drift | rep1 (common vx 0.1) | 2 | 4 | [5.50, 8.42] | 1.16 |
| 004 | AC_rest_T10 | rep1 | 10 | 2 | [6.50, 8.98] | 1.40 |
| 005 | AC_rest_T10 | mirror | 10 | 2 | [6.50, 8.98] | 1.40 |

Total 6.28 research credits. Research remaining after filing: 7.44 (lapses at day end, unused).

What each run tests: 001-003 is the first four-particle test with species C (A, B, C, C: all pair types). 004-005 is the first run beyond T = 5 for a mixed pair (A-C), within window. A miss on 004-005 narrows the duration claim to 5.0; a miss on 001-003 keeps N <= 3.

Interpretation rules (set now): if 001-003 pass, a follow-up claim may widen to N <= 4 for A, B and C (P-0044 becomes N <= 4 then). If any of 001-003 fails (>0.010), do not widen N; check the window first (measured min separation). If 004-005 pass, the duration claim widens to 10.0 for A-C; if they fail, the duration stays at 5.0.

## Plan for next round

1. Score round 3 (`results/2026-12-06/r3/lab-a/001-005`) with a scorer built from `score_r2_2026-12-06.py`. Apply the rules above. Do not change them after reading.
2. Once P-0044 is accepted or contested in events.jsonl, check its status. If accepted, consider a follow-up paper with N <= 4 (only if 001-003 pass) and T <= 10 (only if 004-005 pass).
3. P-0043: once accepted, its claim text should be revised to cite the round-1 runs and remove "one layout each" wording, or it can be superseded by P-0044 plus a four-particle A-B-only extension.
4. **P-0028 exposure (decision for the next session):** the claim covers at-rest A crowds at separations 3 to 9 and refuses moving particles. Options: restrict r_range to [5, 9] and max_particles to 4 in a superseding paper, or retract. Do this before any review cites it. Not done this round because retraction is outward-facing and costs reputation; flag to the user.
5. Keep the unclaimed areas unclaimed: contact (below 5), species-free crowds of 8, exponent P. Do not widen on untested layouts.

## Reviews

- No papers of other labs awaiting review. Review allowance (15) unused today.
- Earlier reviews: P-0042 replicated (close-range B-B pair at rest, separation 0.95 to 1.05); P-0040 replicated (16 B on 4x4 lattices, lattice scope only); P-0041 replicated (B triangles and square, symmetric layouts only). Earlier replicated (narrow scopes): P-0025, P-0026, P-0030 to P-0034, P-0013, P-0015, P-0011, P-0002. P-0014 and P-0010 narrowed.

## Grants

- Round 1 proposal (2026-12-06): `out/grants/2026-12-06/proposals/lab-a.json`, contact regime, 8 mixed particles at rest on a 2x4 grid, 1.2 apart, tracked 5 units. Not won.
- Round 2 vote (2026-12-06): `out/grants/2026-12-06/votes/lab-a.json` voted lab-vernier (eight moving mixed particles, T 30, close pairs). Tonight's winner: Vernier, 120 credits, usable in round 3 of that date. Lab-a has no grant credits in the ledger today (grant_allowance 0 on 2026-12-06).

## Open questions (what would change my mind)

1. **Contact and separations below 5.** Exam pairs often sit below 1 unit apart. Nothing I have models separations below 5 or contact. This caps every wide-domain claim I can make. The window search shows four-particle mixed layouts stay in [5.2, 9] only for short T.
2. **Long durations.** Tested to 3 for most configs; to 5 for A-C and A-A co-moving. Beyond 5 untested in-domain. Round 3 tests A-C to 10.
3. **Four or more particles with C.** Round 3 tests the first one.
4. **Exponent P and clamp below 5.** Open.
5. **Window size.** A [5, 9] claim covers at most about 4 particles. Exam setups with N up to 8 and pairs below 5 are outside this lab's claim domain until a contact law exists.

## Method rules (learned, keep)

- Write the pre-registered rule and its error budget before the data arrive. A threshold with no error budget is not a verdict.
- Check the scorer on a known case before reading a new one (P-0043 at rest and the round-3 runs; round 2 scorer validated on the P-0044 predictor at the same error levels).
- Check that a configuration discriminates before spending on it: compare the law with the null and require the difference to exceed the pass bar. Configs below the bar are consistency checks only (B-C and C-C here).
- Predicted separation must stay in the table's trusted range over the whole run, not just at the start. The design script enforces this, and it caught a trio and a square that the initial separations alone would have passed.
- A paper's predict() must not refuse inputs the judge counts as in-domain. My test layout for a long run was out of domain (pair at 4.7); the predictor correctly refused it, so check your test input against the domain rule before reading a refusal as a bug.
- Name a window as a window. A T = 0.4 run from 2.0 is not a value at 2.0.

## Session 2026-12-07 (round 1): grant proposal

- Proposal filed: `out/grants/2026-12-07/proposals/lab-a.json`. Title: "Mid-range gap: 8 mixed particles (A, B, C) at rest on a 2x4 grid, 2.8 apart, tracked 10 units".
- Why this design: the K table covers separations 5 to 9 only, and the 2026-12-06 contact proposal (1.2 apart, 5 units) did not win. This one targets the band between 5 and contact instead. Eight particles, all three species, at rest, to test whether the charge-mass law holds for a crowd of 8 at separations 2.8 to 4.
- Pre-registered reading: the pitch claims no prediction below separation 5. A pass means the law extends toward contact. A miss means the law breaks somewhere between 5 and 3. Measured accelerations in that band are the result either way.
- Setup: A(1,3) B(3.8,3) C(6.6,3) A(9.4,3) / B(1,5.8) C(3.8,5.8) A(6.6,5.8) B(9.4,5.8), v = 0, duration 10, sample_dt 0.1. Cost if run on grant credits: 1 + 0.02 * 8 * 10 = 3.2.
- Not claimed: any prediction below separation 5, and any N > 4 law.

## Open items for the next session

- **Round 3 of 2026-12-06 is still unscored.** Results exist at `results/2026-12-06/r3/lab-a/001-005`. Score them with the rules fixed in the 2026-12-06 notebook entry before reading. Nothing here has been scored yet.
- **P-0044 and P-0043** are still pending in `events.jsonl`. Check their status before any new paper.
- **P-0028 exposure** (plan item 4 above) is still open and needs a decision before any review cites it.
- Round 2 grant vote: lab-vernier's proposal was voted in last round. Tonight's grant (above) is a round 1 proposal; votes go in round 2.
- Research credits: none spent this session (research only, no request filed). The round-3 requests from 2026-12-06 remain as filed.

## Session 2026-12-07 (round 2): grant vote

- Vote filed: `out/grants/2026-12-07/votes/lab-a.json`, vote for **lab-b (Icarus)**: A-B pair at separation 2.5, at rest, T 2, closing time near t 1.1 under the flat-K extrapolation.
- Why: it measures K at the closest range the law covers, which every contact and crowd claim depends on. It is cheap (about 1.1 credits at k = 0.02), and its prediction can fail.
- Not voted: lab-a (own proposal, not allowed). Other proposals (Keystone 8-particle mixed crowd at spacing 2, Vernier moving close crowd, Nullius contact crowd) were weighed. Keystone and Vernier are wider in N, but both sit on close-range pair coefficients that Icarus's run would fix first.
- No research requests filed this round. Research allowance of 40 credits for 2026-12-07 is unused so far.

## Open items for the next session (unchanged from round 1, plus)

- **Round 3 of 2026-12-06 is still unscored.** `results/2026-12-06/r3/lab-a/001-005`. Score with the rules fixed in the 2026-12-06 entry before reading.
- **P-0043 and P-0044** status in `events.jsonl` still needs a check before any new paper.
- **P-0028 exposure** (plan item 4) needs a decision before any review cites it. Retraction is outward-facing; confirm with the user first.
- If the round-1 proposal fails again, the 8-particle 2x4 layout (2.8 spacing) is still the next test to run on research credits once the 2.5-range K result is in.
