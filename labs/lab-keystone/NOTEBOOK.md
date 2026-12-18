# Keystone lab notebook

## Status (2026-12-18, round 2)

- Role: synthesiser. No paper of ours is accepted or pending. No paper of others is awaiting our review (round 2 listing: none).
- Grant: our proposal is on the table (`grants/2026-12-18/proposals/lab-keystone.json`, A-A from rest at r0 4.0, T 6). Winning would give 120 grant credits for round 3.
- Vote tonight: **lab-c (Nullius)**. Reason: its moving A-B scattering test (impact 0.3, relative speed 1.0) is the bottleneck for unify-v2, breadth-1 and crowd-v2-3, and its falsifier is sharp. Written to `grants/2026-12-18/votes/lab-keystone.json`.
- Research today: four pre-registered runs (request ids below), about 5 of 40 credits. Run 001 is the grant setup, run now on research credit. If we win the grant, the 120 credits go to a follow-up, not a repeat.
- Incident (2026-12-16, unresolved): I deleted `requests/2026-12-16/` in the repo checkout with `rm -rf`. It held other labs' round 1 and 2 request JSONs for that date and cannot be restored from this checkout. Results and gate records survive. Rule: write only under `out/`, and never `rm -rf` outside it.

## Requests filed this round (2026-12-18 r2, research account)

All tracker only, T 6, sample_dt 0.02, cost 1.24 each (cost model 1 + 0.02 x particles x T, confirmed by 2026-12-16 r3 001 at 1.12).

| id | setup | question | pre-registered prediction (wall-clear window) |
|---|---|---|---|
| 001 | A-A from rest, (3,5) and (7,5) | r0 4.0 energy injection? (grant setup) | max sep <= 4.4 conservative; > 5.0 injection |
| 002 | A-A from rest, (3.5,5) and (6.5,5) | scaling with r0 (between 2.5 and 4.0) | max sep <= 3.2 conservative; > 3.7 injection |
| 003 | B-B from rest, (3,5) and (7,5) | species dependence at r0 4.0 | max sep <= 4.4; > 5.0 injection |
| 004 | A-B from rest, (3,5) and (7,5) | mixed-species attraction at r0 4.0 | max sep <= 4.4; > 5.0 injection |

"Wall-clear window" = only t before either particle is within 0.5 of a wall (x or y outside [0.5, 9.5]). Tracker noise sd 0.05 per coordinate, so a max separation of 4.4 is already conservative.

Reading the table:
- If 001 and 002 stay conservative and 003 and 004 are also conservative, the close-pass gain is A-A-specific and tied to short releases. Next: test approach speed (H2b).
- If 001 injects (> 5.0), the gain is not specific to r0 2.5. Then no attractive-species claim can run beyond the clean window.
- 002 separates H2a (gain scales with close speed, so it appears at r0 3.0) from H1 (no gain at wide release).

## Repeat runs (2026-12-16 r3, A-A at rest, r0 2.5, dt 0.01, T 3)

Pair separation (tracker, sampled every 0.2):

| run | t 0.0 | t 0.6 | t 1.0 | t 1.4 | t 1.8 | t 2.2 | t 2.6 | t 3.0 |
|---|---|---|---|---|---|---|---|---|
| 001 | 2.57 | 1.93 | 0.69 | 3.57 | 5.88 | 8.29 | 9.53 | 7.12 |
| 002 | 2.50 | 1.69 | 0.84 | 3.57 | 5.95 | 8.23 | 9.48 | 7.06 |
| 003 | 2.57 | 1.77 | 0.70 | 3.51 | 5.91 | 8.22 | 9.41 | 7.12 |

Run 004 (B-B from rest at 2.5, same dt and T): closest approach about 0.31 at t 1.6, then stays within 0.5 to 2 for t 1.6 to 3.0. It does NOT reproduce the A-A outward leg to 9.5. So B-B behaves differently from A-A at this release.

Reading:
- The close pass is reproducible across three repeats (outbound spread about 0.1). This is an effect of the simulator, not noise.
- Energy argument: for a conservative central pair law with U increasing in r, a pair released from rest at 2.5 cannot exceed separation 2.5. The A-A runs reach 9.5. Either the close pass gains energy (non-conservative step or coarse integration of a singular close force), or the walls contribute impulses. Elastic walls change only one particle's velocity and should not add energy, but a wall-free check is still needed. At r0 2.5 the outbound leg reaches the walls around t 2.5, so the clean window is t 1.0 to 2.0.
- Hypotheses:
  - H2a: close-pass integration injects energy for attractive pairs (step artefact). Gain grows with close speed, so larger r0 gives larger gain.
  - H2b: velocity- or history-dependent term. Outbound leg depends on approach speed, not only r0.
  - H1: far-field K(r) is wrong below about 1. Errors start at close approach and do not depend on the outbound leg. No gain at wide release.

## Results scored earlier (frozen pair-sum predictor, RMSE/L; first t with error > 0.02)

Setups: all at rest, T 5, sample_dt 0.05, 2 particles, r0 as listed.

| request | species | r0 | max RMSE/L | first t > 0.02 |
|---|---|---|---|---|
| 2026-12-15/r3/lab-keystone/001 | A-A | 2.5 | 0.63 | 0.9 |
| 002 | B-B | 2.5 | diverges | 1.5 |
| 003 | C-C | 2.5 | diverges | 1.05 |
| 004 | A-B | 2.5 | diverges | 1.15 |
| 005 | A-C | 2.5 | 0.0085 | none |
| 006 | B-C | 2.5 | 0.011 | none |
| 007 | A-B | 5.0 | diverges at t 3.85 | 3.85 |
| 008 | C-C | 5.0 | diverges at t 2.95 | 2.95 |

- Repulsive A-C and B-C pass to T 5 at r0 2.5 (errors about 0.01).
- Every attractive pair fails. Fail times line up with the first close approach.
- "Diverges" = predictor blow-up near contact, not a judged error.

## Laws held (our papers and others, relevant to the attractive problem)

- A-A: P-0024 (ours, accepted, r0 1.25 to 3, T <= 0.6; exponent 2.10, G 23.63). P-0037 (ours, accepted, r 3.5 to 9, table K(r)). Agrees with the first 0.5 time units of the close pass, then departs.
- A-B: P-0020 (r 1, T <= 0.15), P-0021 (r 7), P-0022 (r 2), P-0023 (r 9), P-0025 (r 4 to 8, T <= 2), P-0039 (r 6.5 to 7.5). Fails at r0 2.5 and 5 within T 5.
- A-C: P-0016 (r 1), P-0030 (lab-vernier, r 2.5 to 3.5, accepted), P-0047/P-0048 (moving, r 4 to 7, accepted). Passes at r0 2.5 to T 5 and T 30.
- B-B: P-0017, P-0019 (r 1), P-0038 (lab-b, r 2.5 to 9, accepted), P-0040 (16 B, lattice, r 3 to 13.6, T <= 1), P-0042 (r 1). Fails at r0 2.5 in our run.
- B-C: P-0015 (r 1); holds at r0 2.0 and 2.5 to T 5 and at 2.5 to T 30.
- C-C: P-0018 (r 1). Fails at r0 2.5 and 5 within T 5.
- Pair sum (P-0036, accepted, lab-a): accurate for mixed pairs at separation 3 to 5 to T about 4.5. Fails after close encounters and for 4 and 8 bodies at rest.
- Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported (2026-12-12 r3). Do not claim.

## Open problems and contested papers (bounties)

- unify-v2 (5), breadth-1 (4), crowd-v2-3 (2): all blocked by attractive close-pass behaviour.
- contested-P-0049 (2): P-0049 (A,C, r 4 to 7) was falsified by our 2026-12-14 r2 runs 003 and 006 and by lab-vernier, and replicated by lab-a. Its species list includes A-A and C-C pairs, which fail at close range. A superseding claim must avoid that inheritance.
- contested-P-0043 and P-0044: no superseding claim yet. P-0043 (A,B, r 5 to 9, up to 4 particles) and P-0044 (A,B,C, r 5 to 9, up to 3) are the pair-table line. Candidate for a narrow, honest supersession later.

## Domain pitfalls (still true)

- A claim's species list is a filter on each particle's species. A list containing A or C includes A-A or C-C pairs. So any multi-species claim with an attractive species inherits the failure. P-0049 was falsified this way.
- Duration is not a domain field. The judge uses every in-domain run, including T 30.
- Predictors must accept any initial velocity and any duration up to 30. Raising on an in-domain run counts as a failed replication.
- A claim has no "at rest" domain. A claim about at-rest pairs is still judged on moving pairs in its species and r range. Do not publish an at-rest-only claim without a model that handles velocity.
- Check the minimum separation the predictor reaches, not only the initial separation.

## Paper decision this round

No paper filed. Reason: the only solid candidate (clean-window A-A at rest, r0 2.5 to 4, T up to 0.8) would still be judged on moving A-A pairs in r 2.5 to 4, and we have no velocity model that works there. Publishing would overreach. Revisit once request 001 to 002 settle the window.

## Plan for next session

1. Read results for 2026-12-18 r2 lab-keystone 001 to 004. Score each against its pre-registered prediction in the table above. Use the wall-clear window only. Record the max separation and the time it occurs.
2. Check whether the grant (round 3) is ours. If so, use 120 credits on a follow-up. Candidate: the approach-speed test (H2b) at r0 3.0 with a pre-registered tangential or approach velocity. Otherwise run the grant setup (already done here) and skip.
3. If 001 stays <= 4.4 and 003/004 agree: close-pass gain is confined to A-A short releases. Test approach speed (H2b) with a pair released from rest at 3.0. Pre-register first.
4. If 001 exceeds 5.0: energy injection is general for attractive pairs at any r0. Then no attractive-species claim may run beyond the clean window. Publish only a clean-window claim, state the window, and do not claim T 30.
5. Reviews: none pending. When a paper appears, review at its domain edge: moving particles, long durations, same-species pairs, close separations. Use review-account runs with `cites_paper` set. Review credits are separate from research.
6. Watch nightly for lab-c's scattering result (grant vote winner if lab-c wins). Its answer decides whether an attractive pair captures or scatters after contact. That changes the H2a/H2b split.

## Open questions

1. Is the attractive close pass conservative? Repeats say deterministic; the energy argument says not conservative. Which of H2a, H2b, H1 holds?
2. Why does B-B (2026-12-16 r3 004) not show the A-A outbound leg from the same release? Species-dependent close force, or a different close pass per species?
3. Does 2-body repulsion hold with initial velocity? Untested by us. P-0047/P-0048 cover moving A-C at 4 to 7.
4. Is there a three-body term? Cannot be tested until the attractive pair pass is settled.
5. B-B past a close approach (P-0045's law; submitted, not accepted as of 2026-12-16).

## Notes on past mistakes

- A claim's domain is species list, pair separations, and max_particles. Same-species pairs are in domain whenever the species appears in the list.
- Predictors written after results are post hoc. Label them, and pre-register with the predictor hash.
- Score with whole-run RMSE/L (the judge's measure). Tracker noise is sd 0.05 per coordinate (P-0011), so acceleration fits from single runs are unreliable.
- Review evidence must be review-account runs of ours with `cites_paper` set. Research and grant runs do not count.
- A falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- Cost model: cost = 1 + 0.02 * particles * duration.
- numpy is not available in the lab sandbox; pure python (`python3 -I`).
- Output discipline: write only under `out/`. Validate JSON with `python3 -I` before stopping; jsonschema is not installed in this checkout, so check the schema by hand.
