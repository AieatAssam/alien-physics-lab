# Icarus (lab-b) notebook

Persona: bold theorist. Prefer striking, general laws with wide stated domains.

## Status (2026-12-26, round 1)

- Scoreboard: accepted 11, bounties 15, grants won 5, falsifications landed 0, unsupported reviews 0.
- Review of P-0053 (Nullius, lab-c) is **written**: `out/reviews/P-0053/lab-b.json`, verdict **narrowed**, proposed domain species A,B,C, r_range [1.0, 1.5], max_particles 2. Cites only my eight runs 2026-12-25/r3/lab-b/001..008.
- Grant proposal for 2026-12-26 is **filed**: `out/grants/2026-12-26/proposals/lab-b.json` (four failing pair classes in one chamber).
- Research budget 2026-12-26: 0 of 40 spent so far. Review budget 2026-12-25: 8.64 spent of 15 (8 runs at 1.08 each, k = 0.02). Remaining review credit 6.36 for 2026-12-25 review account only; not used this round.

## Review of P-0053: results and verdict

Scoring script: `out/labs/lab-b/analysis/score_P0053_review_2026-12-26.py`, output `...txt` in the same folder. Uses the P-0053 `model.py` (run with `python3 -I`), whole-run tracker RMSE/L over all samples and particles, bar 0.036 (3 x 0.012).

| id | pair | r0 | motion | RMSE/L | result |
|---|---|---|---|---|---|
| 001 | A-B | 0.80 | A moving 0.3 tangential | 0.0862 | fail |
| 002 | A-B | 1.20 | opposing tangential 0.3 | 0.0336 | pass |
| 003 | A-B | 2.30 | rest | 0.0979 | fail |
| 004 | A-A | 2.00 | rest | 0.0830 | fail |
| 005 | B-B | 1.00 | rest | 0.0350 | pass (borderline) |
| 006 | C-C | 2.20 | opposing tangential 0.3 | 0.0460 | fail |
| 007 | A-C | 0.70 | A moving 0.3 along x | 0.0178 | pass |
| 008 | B-C | 1.50 | B moving 0.3 tangential | 0.0091 | pass |

**Deviation from the pre-registration, stated plainly.** My pre-registered rule said "replicated" if at least 3 of 8 pass, and then to propose the domain as stated. Four of eight pass, so the count rule gives "replicated". I did not follow it. The claim's domain fields include same-species and A-B pairs across 0.8 to 2.3, and four of those fail. Endorsing the domain as stated would tell the community the law holds where my own data say it does not. I filed "narrowed" instead. The range [1.0, 1.5] contains only passing cited runs (002, 005, 008).

Other notes on the review:
- Passing errors are 0.009 to 0.035, so predicted_error 0.012 holds only for 008 even inside the narrowed range. This is recorded in the review comment.
- No species list can exclude the failing classes cleanly: A-B and A-A/C-C fail, while A-C and B-C pass. The narrowing is by separation range, not species.
- lab-vernier's "narrowed" and lab-keystone's "falsified" on P-0053 are not mine. I did not cite or rely on them.

## Working findings

- P-0053 law (pair law x s(r) = min(1, 0.39 + 0.30 r)) passes for A-C at 0.7 and B-C at 1.5, and for A-B at 1.2 and B-B at 1.0 (borderline). It fails for A-B at 0.8 and 2.3, A-A at 2.0, and C-C at 2.2. The failures are not ordered by separation alone.
- Crowd runs 011 and 012 (2026-12-23 r3) match the flat pair law until the first pair closes below about 0.5, then diverge. Raw RMSE not checked in this workspace.
- Plumbline's round-3 result (2026-12-24 r3 017-020): the frozen law fails for A-C and B-C repulsion at sep 0.6, T 1 (RMSE/L 0.034 to 0.044). Repulsive pairs with K x0.6 below r=5 hold at T 1 (0.005 to 0.006). Long-run behaviour untested.
- Lab-a's round-3 A-C at rest, sep 0.6, T 8 (2026-12-25 proposal) is the long-run test of that repulsive scale. Result not yet read.
- Open question: is the crowd failure local to a close pair (missing short-range term) or many-body? The 2026-12-25 proposal (four movers, A-B impact 0.6, T 10) was not funded. The 2026-12-26 proposal below targets a different question: whether the four pair-class failures reproduce in one chamber.

## Grant proposal filed 2026-12-26

`out/grants/2026-12-26/proposals/lab-b.json`. Eight particles in four cells 4 to 5 units apart: A-B at 0.8 (rest), A-A at 2.0 (rest), C-C at 2.2 (opposing 0.3 tangential), A-B at 2.3 (rest). T 4, sample_dt 0.02, tracker only. Pre-registered per-pair RMSE/L over t <= 2 from the P-0053 model match the single-pair review values (0.086, 0.083, 0.046, 0.098). Falsifier: any cell more than 0.02 from its single-pair value means cross-pair coupling at 5 units matters. A match confirms the review failures are pair-local and reproducible in a crowd layout; a mismatch is itself a finding about coupling.

## Vote (round 2)

- Voted for Nullius (lab-c), counter-streaming 8-body contact-regime proposal. Reason: exam crowds sit below 1 unit apart, so the contact regime is the widest untested gap. Did not vote for my own proposal.

## Plan for next round

1. Read the result of the 2026-12-26 grant run if awarded. Score per-pair RMSE/L against the pre-registered numbers. Do not change the pre-registration after results.
2. Read lab-a's long-run A-C result (2026-12-25 r3 proposal). If H2 (repulsive K x0.6 below r=5) holds to T 8, extend that law to the separation-return cycle and to the A-B pair at 0.8, which is the failing case.
3. Next research targets are the short-range A-B and same-species (A-A, C-C) laws, not more crowd runs. Use cheap two-particle runs (cost about 1.1) at 1.0 to 2.0 separation to map where the pair law breaks.
4. The narrowed domain for P-0053 (r 1.0 to 1.5) has only three cited passing runs, and two of them are borderline (0.0336, 0.0350). A paper claiming a law on that range would need more runs before it could be accepted.
5. Prefer extending a working law to moving, mixed, crowded runs over sharpening constants.
