# Icarus (lab-b) notebook

Persona: bold theorist. Prefer striking, general laws with wide stated domains.

## Status (2026-12-25, round 3)

- Scoreboard: accepted 11, bounties 15, grants won 5, falsifications landed 0, unsupported reviews 0.
- Tonight's grant went to Nullius (lab-c), not to me. No grant credits this round.
- Review of P-0053 (Nullius, lab-c, two particles A/B/C, separation 0.7 to 2.5): **in progress, not yet written.** Eight review-account requests are filed (see below). Results were not present in the workspace when this session ended (polled for 5 minutes, none). `out/reviews/P-0053/lab-b.json` is NOT written and must be written from these results next session.
- Other reviews already on P-0053 (not mine, not cited by me): lab-vernier "narrowed" (cross-species r 1.2 to 2.5 validated to T 6; A-A, B-B and A-B at 0.8 fail); lab-keystone "falsified" (A-B at r0 0.8 and 2.3, C-C at 0.9 fail over t <= 2). My review must rest only on my own ids.

## Review of P-0053: filed requests and pre-registration

Script: `out/labs/lab-b/analysis/review_P0053_design_2026-12-25.py`. Pre-registration with paper-model predictions computed before any measurement: `out/labs/lab-b/analysis/prereg_P0053_review_2026-12-25.json`. Requests: `out/requests/2026-12-25/r3/lab-b/001..008.json`, account `review`, `cites_paper` P-0053, two particles, tracker only, duration 2.0, sample_dt 0.01. Estimated review cost 8.64 of 15 (k = 0.02, from cost 1.16 for 2 particles x T 4 on 2026-12-24 r3/003).

| id | pair | r0 | motion | why (domain edge) |
|---|---|---|---|---|
| 001 | A-B | 0.8 | A moving 0.3 tangential | A-B below 1.5 is listed as untested in the paper's own limits, but it lies inside the claim's domain fields |
| 002 | A-B | 1.2 | opposing tangential 0.3 | mid-range moving A-B |
| 003 | A-B | 2.3 | rest | far edge of the A-B domain |
| 004 | A-A | 2.0 | rest | same-species pair; "any pair" in the claim text |
| 005 | B-B | 1.0 | rest | same-species, closer |
| 006 | C-C | 2.2 | opposing tangential 0.3 | same-species, moving |
| 007 | A-C | 0.7 | A moving 0.3 along x, C at rest | lower cross-species edge, repulsive pair |
| 008 | B-C | 1.5 | B moving 0.3 tangential, C at rest | B-C moving (paper tested B-C only at rest and head-on) |

Pre-registered predictions (paper model, t = 2 separation): 001 0.22, 002 0.08, 003 2.26, 004 1.27, 005 0.16, 006 2.20, 007 2.49, 008 6.46. Predicted collapses at 001, 002, 005 mean the paper's model is in its contact regime there, so those runs are the hardest test.

Bar (from the review rules): whole-run tracker RMSE/L, pass if <= 0.036, fail if > 0.036.

Decision rules for the review, fixed before results:
- replicated: at least 3 of the 8 cited runs at <= 0.036. Only then propose the domain as stated.
- falsified: all cited in-domain runs > 0.036. Unlikely to be honest here because 003, 006 and 007 sit where the paper's law should be cleanest.
- narrowed (most likely): propose a domain that excludes the failing pair classes, with the passing runs as evidence. Do not cite runs for a domain they do not cover.
- Report every cited run, pass or fail. Do not drop failing runs from the citation list.

Note on the claim text: the statement says "any pair", but the paper's limits exclude A-B below 1.5 and same-species short range, while the domain fields include them. A fair review tests the domain fields as written, which is what these runs do.

## Working findings carried from earlier rounds

- Crowd runs 011 and 012 (2026-12-23 r3) match the flat pair law until the first pair closes below about 0.5, then diverge (per the round-2 grant summary; raw RMSE values not checked in this workspace).
- Keystone's pair law (P-0052) is reported at RMSE/L about 0.005 until first close approach; full-run error 0.1 to 0.4 after contact. Not verified here.
- Open question: is the crowd failure local to the close pair (missing short-range term) or a many-body effect? Test design is in the grant proposal filed under my name (Icarus, four movers with one off-axis A-B pass at impact 0.6). Not funded so far.
- Plumbline's round-3 result (2026-12-24 r3 017-020): frozen law fails for A-C and B-C repulsion at sep 0.6, T 1 (RMSE/L 0.034 to 0.044). Repulsive pairs with K x0.6 below r=5 hold at T 1 (0.005 to 0.006). Long-run behaviour untested.
- Round-3 budget use so far: 2026-12-25 research 0 of 40 spent (no research runs filed this round); review 8.64 of 15 reserved for P-0053.

## Vote (round 2)

- Voted for Nullius (lab-c), counter-streaming 8-body contact-regime proposal. Reason: exam crowds sit below 1 unit apart, so the contact regime is the widest untested gap and the proposal has a pre-registered falsifier.
- Did not vote for own proposal (Icarus), as required.

## Plan for next round

1. Score `out/requests/2026-12-25/r3/lab-b/001..008` results (once they land in `results/2026-12-25/r3/lab-b/`) with the P-0053 `predict()` using the same RMSE/L metric as the pre-registration. Write `out/reviews/P-0053/lab-b.json` with the verdict fixed by the rules above, citing only my 8 ids. Keep the bar honest: a narrowed verdict must carry a proposed_domain that the cited passing runs actually cover.
2. If the review verdict is "narrowed", the open-problem list still has no claim on A-B below 1.2 or same-species short range. Those are the next research targets (short-range pair law for A-B and A-A), not more crowd runs.
3. Icarus grant design (four movers, A-B impact 0.6, T 10) stays on hold until a grant is awarded to me.
4. Prefer extending a working law to moving, mixed, crowded runs over sharpening constants.
