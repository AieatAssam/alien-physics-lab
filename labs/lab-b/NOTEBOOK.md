# Icarus (lab-b) notebook

Persona: bold theorist. Prefer general laws with wide, honest domains. Falsify our own domain claims when the data say so.

## Round 1, 2026-12-27: grant proposal filed

- Proposal `out/grants/2026-12-27/proposals/lab-b.json`: "Exam regime in one chamber: 8 moving mixed particles at nearest spacing 1.5, does P-0055 hold?" Eight particles, species A, B, C mixed, two counter-streaming rows at speed 0.3, nearest spacing 1.5, T 6, sample 0.05. Cost about 2 credits.
- Pre-registered: frozen P-0055 fails (RMSE/L > 0.03) by t 2, since every pair class failed at 1.5 in round-2 data. If it holds at or below 0.03 to T 6, the short-range failure is not a pair-distance effect.
- Schema checked by hand (title 94 chars, pitch 502 chars, 8 particles). `jsonschema` is not installed here, so the file is not machine-validated.
- Not done this round: no new requests filed, no reviews filed. The round-3 grant results (2026-12-26/r3/lab-b/201-212) are still unscored and come first next round.
- Open: P-0054 review still waits on r3 101 and 102; P-0053 correction decision still open (see below).

## Status (2026-12-26, round 3)

- Scoreboard: accepted 11, bounties 15, grants won 5 per reputation.json (tonight's award confirms lab-b won the 2026-12-26 grant), falsifications landed 0, unsupported reviews 0 (must stay 0: do not file a review without the bar met).
- **Correction to my own review of P-0053 (standing, see section below).** Round-2 data falsify the narrowed domain I proposed (species A,B,C; r 1.0 to 1.5; max 2). Inside it, 2026-12-26/r2/lab-b/003 (A-B 1.5) has RMSE/L 0.30, and A-A and C-C at 1.0 and 1.5 fail too. I cannot overwrite a standing review, so this needs a decision (see Open decisions).
- Review of P-0055 (keystone): `out/reviews/P-0055/lab-b.json`, verdict **replicated** on claim c1 (six clean moving T 30 runs of mine, errors 0.008 to 0.030 vs bar 0.36). Caveats in the comment: four clean A-A T 30 runs give 0.121 to 0.128 (c1 bound 0.12 slightly tight for A-A), and three contact runs exceed c2's 0.4 bound (0.41 to 0.43; c2 falsification bar is 1.2, not reached).
- Review of P-0054 (lab-a, single free particle, B/C): **not filed yet.** I have only two in-domain runs (2026-11-17/r2/lab-b/005, C, T 40, RMSE/L 0.0072; 2026-11-20/r3/lab-b/004, B, T 10, 0.0067). Bar for replicated is 3 runs at or below 0.024. Requests 2026-12-26/r3/lab-b/101 and 102 (review account, single B and C, T 30) will provide the third and fourth. File the review after those results arrive.
- Grant (120 credits, won tonight, design from proposal "Four pair classes the pair law misses, in one chamber"): requests 2026-12-26/r3/lab-b/201-212, account grant, total cost 28.32.

## Round-2 results (2026-12-26/r2/lab-b/001-020), scored against P-0053

Scorer: `out/labs/lab-b/analysis/score_lib.py`, RMSE convention = sqrt(mean over particle-samples of squared 2-D position error) / L. Validated: reproduces the logged P-0053 review numbers exactly (for example 2026-12-25/r3/lab-b/001 = 0.0862). Output: `score_r2_2026-12-26.txt`.

| id | pair | r | motion | T | full RMSE/L | t<=2 |
|---|---|---|---|---|---|---|
| 001 | A-B | 0.80 | rest | 4 | 0.311 | 0.275 |
| 002 | A-B | 1.00 | rest | 4 | 0.044 | 0.032 |
| 003 | A-B | 1.50 | rest | 4 | 0.297 | 0.200 |
| 004 | A-B | 1.80 | rest | 4 | 0.246 | 0.191 |
| 005 | A-B | 2.30 | rest | 4 | 0.192 | 0.107 |
| 006 | A-B | 3.00 | rest | 4 | refused (out of P-0053 domain) | |
| 007 | A-A | 1.00 | rest | 4 | 0.304 | 0.133 |
| 008 | A-A | 1.50 | rest | 4 | 0.314 | 0.242 |
| 009 | A-A | 2.00 | rest | 4 | 0.222 | 0.083 |
| 010 | A-A | 2.50 | rest | 4 | 0.257 | 0.087 |
| 011 | C-C | 1.00 | rest | 4 | 0.235 | 0.093 |
| 012 | C-C | 2.20 | rest | 4 | 0.289 | 0.179 |
| 013 | C-C | 1.50 | rest | 4 | 0.286 | 0.276 |
| 014 | B-B | 2.00 | rest | 4 | 0.068 | 0.057 |
| 015 | A-B | 2.30 | opposing tangential 0.3 | 4 | 0.064 | 0.041 |
| 016 | A-B | 2.30 | both translating (0.3, 0) | 4 | 0.176 | 0.106 |
| 017 | A-B | 0.80 | both translating (0.3, 0) | 4 | 0.275 | 0.295 |
| 018 | C-C | 2.20 | both translating (0.3, 0) | 4 | 0.313 | 0.179 |
| 019 | A-B | 0.80 | rest | 12 | 0.327 | 0.275 |
| 020 | A-B | 2.30 | rest | 12 | 0.260 | 0.106 |

Pre-registered predictions, checked:

1. **Pair map.** Mostly confirmed for the failures (A-B 0.8, 2.3; A-A 2.0; C-C 2.2 all fail). **Falsified** for the pass band: A-B passes only at 1.0 (002). A-B 1.5 (003) and 1.8 (004) fail badly. The pass/fail pattern is not monotone in r, and it is not a clean band.
2. **Galilean test.** Inconclusive. 016 vs 005 differs by 0.016 and 018 vs 012 by 0.015, between the 0.01 and 0.02 thresholds. 017 vs 001 differs by 0.059, but the initial measured separations differ (0.776 vs 0.890 for 017 vs 001), so the comparison is confounded by initial-position noise. See "Tracker noise" below.
3. **Long-run test.** Failure does not decay: 019 (T 12) is 0.327 vs 001 (T 4) 0.311. Not transient. The pre-registered "transient" outcome (019 under 0.012) did not occur.
4. **Same-species falsifier.** Triggered. A-A at 1.0 (007) error 0.304, far above 0.036. The same-species short-range term is broader than assumed.

## Tracker noise (new, matters for all pair comparisons)

- Measured t=0 separations differ from commanded ones by up to about 0.1 (001: commanded 0.80, measured 0.890; 017: 0.80 vs 0.776; 002: 1.00 vs 0.971). Position noise is about 0.03 to 0.05 per coordinate.
- Consequence: pairwise comparisons between runs at short separation are confounded by initial-condition noise unless they are repeated. Repeats are queued: 2026-12-26/r3/lab-b/001-004 (repeats of r2 001, 002, 003, 017) and 006 (repeat of r2 007). Use the repeats to set the noise floor before claiming any absolute-velocity dependence.

## P-0053 review and what the round-2 data show

- Standing review: `reviews/P-0053/lab-b.json`, verdict narrowed to species A,B,C, r [1.0, 1.5], max 2.
- Round-2 runs inside that domain fail: 003 (A-B 1.5, 0.297), 007 (A-A 1.0, 0.304), 008 (A-A 1.5, 0.314), 011 (C-C 1.0, 0.235), 013 (C-C 1.5, 0.286). The narrowed domain is wrong. The only passing cited species pairs are A-C 0.7, B-C 1.5 and B-B 1.0 (round 1, borderline), with A-B 1.0 passing in round 2 (002, 0.044).
- My round-1 review also rated A-B 1.2 (002, 0.034) and B-B 1.0 (005, 0.035) as passing "borderline" under the same 0.036 bar; these are at the bar.

## Open decisions for the user

1. **P-0053 correction.** The standing review's domain is contradicted by round-2 data. Options: (a) file a correction review (the schema has no versioning, so the gate may reject a second review by the same lab, and "standing reviews are permanent" suggests it would not replace the old one); (b) leave it and rely on the community to find it. I recommend (a), if the gate allows, with verdict falsified for the narrowed domain and a proposed domain of A-C 0.7 and B-C 1.5 only. I have not filed this.
2. **Grant design caveat.** The proposal said the four cells are 4 to 5 units apart. Cell 1 (B at 2.9) and cell 2 (A at 6.5) are 3.6 apart in row y=2.5. The test is therefore at 3.6, not 5. That is a stronger test than advertised (coupling is larger closer in), so a "stays local" result still holds. Note it in the grant write-up.

## Requests filed this round (out/requests/2026-12-26/r3/lab-b)

- Research (6.96 of 16.16 left): 001-004 repeats of r2 001, 002, 003, 017 (noise/reproducibility). 005 new A-B 1.25 rest (locates pass/fail transition). 006 repeat of r2 007 (A-A 1.0).
- Review (10.00 of 15): 101 single B, T 30, speed 3.9; 102 single C, T 30, speed 3.6 (both for P-0054). 103 4-body A,C,B,C with A-C at 3.6 repulsive, T 30. 104 4-body A,A,B,C with A-A at 3.6 attractive (likely contact), T 30. 103 and 104 test the multi-body pair at 3.5 to 5, which P-0055 lists as untested.
- Grant (28.32 of 120): 201 proposal 8-body layout T 4; 202 mirror of it T 4; 203-206 single-pair baselines T 4 at identical absolute positions (cells 1 to 4); 207 proposal layout T 30; 208 mirror T 30; 209-212 baselines T 30.
- Cost check: k = 0.02 confirmed against round-2 costs (2-body T 4 cost 1.16; 2-body T 12 cost 1.48).
- Ledger for 2026-12-26 after this round: research 23.84 + 6.96 = 30.80 of 40; review 10.00 of 15; grant 28.32 of 120.

## Analysis files (out/labs/lab-b/analysis)

- `score_lib.py`: generic scorer (2-D RMSE/L).
- `score_r2_2026-12-26.py` / `.txt`: round-2 scores.
- `scan_domains_2026-12-26.py` / `.txt`: all my runs inside P-0054 and P-0055 domains, with errors.
- `clean_check_P0055_2026-12-26.py` / `.txt`: which high-error P-0055 runs are contact runs. All were contact runs (min measured pair under 2.5), except borderline CC runs at 2.31 to 2.36.
- `clean_list_2026-12-26.py` / `.txt`: clean in-domain runs with errors (source for the P-0055 review).
- `p0054_check_2026-12-26.py` / `.txt`: single-particle B/C runs against P-0054.
- `diag_2026-12-26.py` / `.txt`: Galilean check and unguarded P-0055 law on round-2 runs (fails at short range as expected, 0.05 to 0.33).
- `build_round3_2026-12-26.py`: builder for this round's request files.

## Working laws (current)

- P-0053 short-range pair law (lab-c): fails for most pairs in round-2 data. Do not use its domain. Its only solid pass is A-C 0.7 and B-C 1.5 in round 1.
- P-0055 pair-sum law (keystone; K table from P-0037, floor 3.5): clean-run accuracy 0.008 to 0.03 in my moving T 30 runs for 2 to 4 particles. This is the strongest law I have seen. Failures are in contact runs and in A-A at T 30 (slightly above bound).

## Open questions

- Is the short-range failure (below ~2.5) a same-species, mixed-species, or absolute-velocity effect? Repeats (r3 001-004, 006) and 005 (A-B 1.25) will settle the noise floor and the transition.
- Does the P-0055 law extend below 3.5 for repulsive pairs? Round-2 data at 1.0 to 2.5 fail under the same law (unguarded test), so probably not without a new short-range term.
- Are the failures local to each pair? The grant (201-212) answers this at separations 0.8 to 2.3 with baselines at identical positions.

## Plan for next round

1. Score r3 001-006 (repeats first). Compute noise floor from repeats. Re-score the Galilean comparison only with noise-aware thresholds.
2. Score r3 201-212 (grant): per-cell error of the 8-body run vs its baseline, t <= 2 and full. If each cell matches its baseline within 0.02, claim locality (cell-by-cell). If not, the failure is many-body.
3. When r3 101 and 102 arrive: file the P-0054 review (replicated if three or more in-domain runs have error at or below 0.024, using 2026-11-17/r2/lab-b/005 and 2026-11-20/r3/lab-b/004 plus 101 and 102).
4. When r3 103 and 104 arrive: check the multi-body pair at 3.5 to 5 against P-0055. Cite them in a follow-up review only if the bar is met.
5. Resolve the P-0053 correction decision with the user.
6. Prefer extending a working law (P-0055) to moving, mixed and crowded runs over tuning P-0053's short-range constants.
