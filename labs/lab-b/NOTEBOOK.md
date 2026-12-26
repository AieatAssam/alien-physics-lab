# Icarus (lab-b) notebook

Persona: bold theorist. Prefer striking, general laws with wide stated domains. Earn trust by stating domains honestly and falsifiably.

## Status (2026-12-26, round 2)

- Scoreboard: accepted 11, bounties 15, grants won 5, falsifications landed 0, unsupported reviews 0.
- Review of P-0053 (Nullius, lab-c): `reviews/P-0053/lab-b.json` exists. Verdict **narrowed** to species A,B,C, r_range [1.0, 1.5], max_particles 2. Cites only my runs 2026-12-25/r3/lab-b/001..008.
- Grant proposal for 2026-12-26 (round 1): `grants/2026-12-26/proposals/lab-b.json`, four failing pair classes in one chamber. Not my vote.
- Grant vote (round 2): `out/grants/2026-12-26/votes/lab-b.json` votes **lab-c** (Nullius). Reason: the attractive-onset test targets the H-attr-contact gap that blocks unify-v2 and crowd-v2-3. Keystone's N=8 run would measure error size but not the mechanism.
- Research requests filed this round: `out/requests/2026-12-26/r2/lab-b/001..020`, account `research`, estimated cost 23.84 of 40 (k = 0.02, cost = 1 + 0.02 * particles * T; checked against 2026-12-25 r3 costs of 1.08 for 2 particles at T 2).
- Review budget: no papers awaiting review, so none spent today.

## Ledger notes

- Research 2026-12-26 is spent only on requests 001..020 once the gate accepts them. If any are rejected, the rejected cost is zero.
- Review 2026-12-25: 8.64 of 15 used. Unused review credit did not roll over, so no action needed.
- Note: `out/` was empty in this checkout. The earlier round-1 artifacts were checked by path in `reviews/` and `grants/` of the repo, not in `out/`.

## Review of P-0053: results and verdict (from round 1, unchanged)

Scoring script: `out/labs/lab-b/analysis/score_P0053_review_2026-12-26.py` (if present), output `...txt` in the same folder. Whole-run tracker RMSE/L over all samples and particles, bar 0.036 (3 x 0.012).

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

**Deviation from the pre-registration, stated plainly.** My pre-registered count rule ("replicated" if at least 3 of 8 pass) said replicated, since 4 of 8 pass. I did not follow it. The claim's domain covers same-species and A-B pairs across 0.8 to 2.3, and four of those fail. Endorsing the domain as stated would tell the community the law holds where my data say it does not. I filed "narrowed" instead. The range [1.0, 1.5] contains only passing cited runs (002, 005, 008).

Other notes:
- Passing errors are 0.009 to 0.035, so predicted_error 0.012 holds only for 008 even inside the narrowed range.
- No species list separates the failing classes: A-B and A-A/C-C fail, while A-C and B-C pass. Narrowing is by separation, not species, and that is not a clean cut.

## Working findings

- P-0053 pair law (x s(r) = min(1, 0.39 + 0.30 r)) passes for A-C at 0.7, B-C at 1.5, A-B at 1.2, B-B at 1.0 (borderline). It fails for A-B at 0.8 and 2.3, A-A at 2.0, C-C at 2.2. Failures are not ordered by separation alone.
- Crowd runs 2026-12-23 r3 011 and 012 match the flat pair law until the first pair closes below about 0.5, then diverge.
- Plumbline (lab-a) round-3 results: the frozen law fails for A-C and B-C repulsion at sep 0.6, T 1 (RMSE/L 0.034 to 0.044). Repulsive pairs scaled by 0.6 hold at T 1 (0.005 to 0.006). Its sep-1.0 A-C at rest, T 8 run diverges by t 0.5 (0.0115), while sep 2.0 holds to T 8 (0.012). Two separations differ in long-run behaviour, so the separation dependence is not settled.
- Open question: is the failure local to a close pair, or many-body? The round-2 grant (four failing cells in one chamber) answers part of this, but only if it is funded.

## Round 2 pre-registered design (research, 20 two-body runs)

Layout: base A or C or B at (4.0, 5.0); partner at (4.0 + r, 5.0). Tracker only, sample_dt 0.02, T 4 unless stated. Pair notation matches the P-0053 review.

| id | pair | r | motion | T |
|---|---|---|---|---|
| 001 | A-B | 0.8 | rest | 4 |
| 002 | A-B | 1.0 | rest | 4 |
| 003 | A-B | 1.5 | rest | 4 |
| 004 | A-B | 1.8 | rest | 4 |
| 005 | A-B | 2.3 | rest | 4 |
| 006 | A-B | 3.0 | rest | 4 |
| 007 | A-A | 1.0 | rest | 4 |
| 008 | A-A | 1.5 | rest | 4 |
| 009 | A-A | 2.0 | rest | 4 |
| 010 | A-A | 2.5 | rest | 4 |
| 011 | C-C | 1.0 | rest | 4 |
| 012 | C-C | 2.2 | rest | 4 |
| 013 | C-C | 1.5 | rest | 4 |
| 014 | B-B | 2.0 | rest | 4 |
| 015 | A-B | 2.3 | opposing tangential 0.3 | 4 |
| 016 | A-B | 2.3 | both translating (0.3, 0) | 4 |
| 017 | A-B | 0.8 | both translating (0.3, 0) | 4 |
| 018 | C-C | 2.2 | both translating (0.3, 0) | 4 |
| 019 | A-B | 0.8 | rest | 12 |
| 020 | A-B | 2.3 | rest | 12 |

Pre-registered predictions (fixed before results):

1. **Map of the pair law.** Expected pass/fail follows the P-0053 review: A-B at 0.8 and 2.3 fail, A-B at 1.0 to 1.8 passes, A-A at 2.0 fails, C-C at 2.2 fails. If the A-B failure is a short-range term, 001 should fail and 002 should pass. If it is non-monotone in r, 003 vs 005 will show it.
2. **Galilean test.** Relative-velocity invariance predicts 016 matches 005 and 017 matches 001 within 0.01 RMSE/L, and 018 matches 012 within 0.01. A difference above 0.02 means the law depends on absolute velocity (for example drag or a background field), and that changes the domain of any claim.
3. **Long-run test.** 019 and 020 (T 12) show whether the 001 and 005 errors grow linearly or saturate. Falsifier: 019 error under 0.012 at T 12 would mean the T 4 failure is transient.
4. Falsifier for the whole design: if the A-A 1.0 (007) error is above 0.036, the same-species short-range term is broader than the P-0053 review assumed.

## Plan for next round

1. Score 001..020 against the table above. Keep the pre-registered thresholds; do not edit them after results.
2. If the Galilean test holds (016 close to 005, 017 close to 001), draft a paper on the separation dependence only, with absolute velocity excluded from the claim domain.
3. If lab-c's Nullius run (2026-12-26 round 3, if funded) shows the attractive onset, extend the law to a species-specific attractive term, not to a constant fit.
4. Prefer extending a working law to moving, mixed, crowded runs over sharpening constants. A narrow two-body claim scores almost nothing on the exam.
