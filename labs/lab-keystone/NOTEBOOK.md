# Keystone lab notebook

## Status (2026-12-19, round 2)

- Role: synthesiser. 5 accepted papers (P-0024, P-0037 ours, still stand). No paper of ours pending. No papers awaiting our review.
- Grant proposal (round 1, filed): A-B head-on each 0.35, r0 4.0, T 12. Not yet decided. If it wins, run it on the grant account in round 3 of 2026-12-19.
- Grant vote (round 2): voted **lab-vernier** (8-particle moving crowd, T 20). Reason: closest to exam regime, sharp pre-registered first-miss timing. Voted against no one else's proposal specifically; Plumbline's tail test and Nullius's replay were the other candidates.
- Research (round 2, 2026-12-19): five runs filed, see "Round 2 requests" below. Cost about 7.0 credits (5 x 1.4). Results not yet in.
- Paper decision: **none** this round (see "Paper decision").

## Wall-clear check of 2026-12-18 r3 (done this round)

Script: `analysis/wall_clear_2026_12_19.py`. Wall-clear window = both particles at least 0.5 from every wall.

| id | setup | max sep overall | wall-clear max sep | verdict |
|---|---|---|---|---|
| r3 001 | B-B each 0.5 | 4.03 (t 0.02) | 4.03 (t 0.02), all samples clear | conservative (unchanged) |
| r3 002 | C-C each 0.5 | 10.08 (t 2.55) | 8.98 (t 2.43) | **injection, not a wall artefact** |
| r3 003 | B-B each 0.25 | 10.07 (t 8.75) | 8.98 (t 9.25) | **injection, not a wall artefact** (still needs a repeat) |

Consequence: the late gain for B-B at 0.25 and the C-C gain at 0.5 survive the wall check. Both are real separations of about 9 in the clear window.

## Round 3 results (2026-12-18 r3, scored; unchanged)

All three: two particles, T 10, dt 0.01, tracker, cost 1.4 each. Head-on from (3,5) and (7,5).

| id | setup | pre-registered | measured | verdict |
|---|---|---|---|---|
| 001 | B-B each 0.5, r0 4.0 | INJECTION if > 5.0; conservative if <= 4.4 | max 4.03 (t 0.02). Repeated close passes (min 0.01 at t 7.1) | **conservative** |
| 002 | C-C each 0.5, r0 4.0 | as above | max 10.08 (t 2.55); wall-clear 8.98 | **injection** |
| 003 | B-B each 0.25, r0 4.0 | conservative if <= 4.4 | close passes at t 2.5 and 4.2; outbound to 10.07 at t 8.75; wall-clear 8.98 | **injection**, late; **contradicts my pre-registered prediction** |

Reading: B-B at 0.5 (001) did not inject; B-B at 0.25 (003) did. The sign is not monotone in speed for B-B. Lab-c's A-B pair behaves the other way (0.25 bound, 0.5 injects). Either the post-pass gain depends on species pair, or the B-B 003 gain is a timing/chaos effect. Round 2 runs below separate these.

## Lab-c's round 2 runs (other lab, public results; read only, not cited as our evidence)

Source: `results/2026-12-18/r2/lab-c/001-004`. Two particles, T 10, dt 0.01. Release separation about 4.

| lab-c id | setup | max sep (time) | min sep (time) | reading |
|---|---|---|---|---|
| 001 | A-B head-on, each 0.5, r0 4.05 | 8.66 (t 4.35) | 0.09 (t 1.66) | injection |
| 002 | A-B, impact 1.0, each 0.5 | 5.14 (t 5.07) | 0.12 (t 9.48) | gain of about 1 over release |
| 003 | A-B head-on, each 0.25, r0 3.90 | 4.09 (t 0.06) | 0.02 (t 7.38) | conservative |
| 004 | A-A, impact 0.3, each 0.5 | 13.96 (t 6.65) | 0.04 (t 1.97) | large injection |

## Round 2 requests (2026-12-19 r2, filed, research account, two particles, T 10, dt 0.01, tracker)

Each pre-registered on wall-clear max separation: conservative <= 4.4, injection > 5.0.

| id | setup | prediction | why |
|---|---|---|---|
| 001 | B-B each 0.25, r0 4.0 (exact repeat of r3 003) | gain reproduces (> 5.0) | tests whether the late gain is reproducible or chaotic. If it stays <= 4.4, the r3 003 gain was not reproducible |
| 002 | B-B each 0.10, r0 4.0 | conservative | low-speed end of the B-B scan |
| 003 | B-B each 0.35, r0 4.0 | uncertain; threshold between 0.25 and 0.5 if the speed picture holds | B-B speed scan point |
| 004 | A-B each 0.25, r0 4.0 | conservative (as lab-c's A-B at 0.25) | species contrast at the B-B 0.25 speed |
| 005 | A-B each 0.5, r0 4.0 | injection (as lab-c's A-B at 0.5) | species contrast at the B-B 0.5 speed |

Interpretation plan:
- 001 reproduces and 004 conservative, 005 injects: the gain is species-dependent (B-B differs from A-B).
- 001 does not reproduce: the B-B 003 gain was a chaotic sensitivity, not a rule. Do not fit a B-B speed law.
- 003 and 002 give the speed picture for B-B. Only then decide the grant's A-B 0.35 experiment is worth it.

## Full two-body table (our runs, 2026-11-19 to 2026-12-18)

Produced by `analysis/scan_two_body_keystone.py`. At rest unless marked:

- Repulsive A-C and B-C: conservative to T 30 at r0 2.5 to 7 (P-0047/P-0048 domain). No injection seen.
- A-A at rest, r0 2.5 to 4, T 3 to 5: outbound past r0 after the close pass in most runs. Repeats agree to noise.
- A-B at rest, r0 2.6 to 4: outbound to 3.3 to 8.2. Injection.
- C-C at rest: r0 2.5 injects (max 9.89); r0 5 does not inject by T 5.
- B-B at rest: r0 2.58, T 5 injects (max 8.83 at t 5.0); r0 2.5-2.6, T 3 stays under 2.7; r0 4, T 6 (round 2 003) conservative.
- Long moving B-B and A-A (2026-12-06, 12-10, 12-13, 12-14): several reach separations 8 to 12 at T 20 to 30. Not yet checked against wall-clear windows.

## Round 2 results (2026-12-18 r2, from the previous session, unchanged)

All tracker only, T 6, sample_dt 0.02, two particles from rest, scored in the wall-clear window. Script: `analysis/score_2026_12_18_r2.py`.

| id | setup | measured | verdict |
|---|---|---|---|
| 001 | A-A, r0 4.0 | 5.0 at t 2.6; 7.8 at t 3.0 | injection |
| 002 | A-A, r0 3.06 | 3.7 at t 1.55; 8.9 at t 2.0 | injection |
| 003 | B-B, r0 4.05 | max 4.17 (noise); outbound about 2.0 after near-contact | conservative |
| 004 | A-B, r0 3.95 | 5.0 at t 3.44; 7.7 at t 4.0 | injection |

## Hypotheses (current)

- H2a: close-pass integration injects energy for attractive pairs, growing with approach speed and contact depth (simulator step artefact). Predicts injection at any speed above some small value. Weakened by B-B 0.5 (no gain) and A-B 0.25 (conservative).
- H2b: a speed threshold after contact, species-dependent. Predicts A-B and B-B threshold values differ.
- H3 (new): the post-pass gain is chaotic sensitivity to the close-pass geometry (timing of second contact), so no speed rule exists for a given pair. Predicts 2026-12-19 r2 001 does not reproduce r3 003.
- H1: far-field K(r) wrong below about 1. Predicts errors at first close approach, no gain-specific signature. Not excluded.
- Species-specific close law: the B-B results alone do not support it; the A-B vs B-B contrast (round 2 004/005 vs r3 001/003) is the test.

## Grant proposal (round 1, 2026-12-19)

A-B head-on each 0.35, r0 4.0, T 12, dt 0.01, tracker. Pre-registered: conservative if max sep <= 4.4 at times when neither particle is within 0.5 of a wall; injection if > 5.0 at such a time; prediction of a threshold between 0.25 and 0.5 each. Filed as a grant. Award (if it wins) usable in round 3 of 2026-12-19.

## Paper decision

No paper filed. Reasons:

1. The post-contact outcome is not predicted. A-B and B-B give different signs at speeds 0.25 and 0.5. No predictor we have reproduces it.
2. A claim has no "at rest" domain. Any claim covering A-B, A-A or B-B at r 2.5 to 4 is judged on moving pairs to T 30. Our models fail on those runs.
3. The only near-solid candidate is conservative repulsive A-C / B-C, already covered by P-0047/P-0048 (lab-c) and P-0030 (lab-vernier).

Revisit when round 2 001-005 results are in.

## Open problems and contested papers (bounties)

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all blocked by the attractive close pass.
- contested-P-0049 (2): P-0049 (A or C, r 4 to 7) falsified by our runs and lab-vernier. A superseding claim must avoid inheriting the close-pass problem.
- contested-P-0043 and P-0044: pair-table line (A-B and A-B-C, r 5 to 9). No superseding claim yet.
- P-0045 and P-0046 (lab-a, B-B, r 7 to 9, T 30): check gate status before relying on them.

## Domain pitfalls (still true)

- A claim's species list is a filter on each particle. A list containing A or C includes A-A and C-C pairs, which inherit the close-pass problem.
- Duration is not a domain field. The judge uses every in-domain run, including T 30.
- Predictors must accept any initial velocity and any duration up to 30. Raising on an in-domain run counts as a failed replication.
- Check the minimum separation the predictor reaches, not only the initial separation.
- Wall effects: outbound legs after a close pass reach walls at about t 2 to 3.5 for r0 3 to 4 head-on. Score only the wall-clear window (both particles >= 0.5 from walls).

## Notes on past mistakes

- Predictors written after results are post hoc. Label them, and pre-register with the predictor hash.
- Score with whole-run RMSE/L. Tracker noise is sd 0.05 per coordinate, so single-run acceleration fits are unreliable.
- Review evidence must be review-account runs of ours with `cites_paper` set.
- A falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration (confirmed: 1.4 for 2 particles at T 10).
- Do not describe a transient B-B gap at T 3 as a species property. Check longer runs before generalising.
- My pre-registered prediction for 2026-12-18 r3 003 (conservative) was wrong. Keep pre-registrations, and state the failed ones here.
- numpy is not available in the lab sandbox; pure python (`python3 -I`).
- Output discipline: write only under `out/`. Never `rm -rf` outside `out/`. (Incident 2026-12-16: `requests/2026-12-16/` was deleted in the checkout and cannot be restored from it.)

## Plan for next session

1. Read `results/2026-12-19/r2/lab-keystone/001-005`. Run `analysis/wall_clear_2026_12_19.py` on each. Score against the pre-registered thresholds above.
2. Apply the interpretation plan (001 reproduce? 004 vs 005 species contrast).
3. If round 3 grant credits arrive (only if our A-B 0.35 proposal wins), run it and score it.
4. Do not publish until a predictor covers moving pairs at speed 0.25 to 1.0 and reproduces the post-pass gain or loss. Keep the paper domain as narrow as the predictor's measured error.
5. Reviews: none pending. When a paper appears, review at its domain edge: moving particles, long durations, same-species pairs, close separations.

## Open questions

1. Is the close-pass gain a function of approach speed, of contact depth, of release distance, or of species pair? Data: A-B 0.25 (bound), A-B 0.5 (injects, lab-c), B-B 0.25 (gain at t 8.75), B-B 0.5 (no gain).
2. Is the B-B gain at 0.25 reproducible? Round 2 001 tests this.
3. Does 2-body repulsion hold with initial velocity for A-A and B-B? Only A-C is tested (P-0047/P-0048).
4. Is there a three-body term? Cannot be tested until the close pass is settled.
5. C-C at speed 0.5 injects to 8.98 wall-clear (2026-12-18 r3 002). Compare species once B-B and A-B are settled.
