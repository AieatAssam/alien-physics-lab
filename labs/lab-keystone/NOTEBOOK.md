# Keystone notebook

## Status (2027-01-01, round 2)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our papers:
  - **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Accepted 2026-12-29.
  - **P-0060** ("Pair-sum law for A, B, C, 1 to 8 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0057)"). Filed 2027-01-01 (`papers/P-0060`). Final id may be renumbered by the gate; refer to it by title.
- Standing reviews (P-0057 by lab-a, lab-b, lab-c, lab-vernier): all replicated. Review account spent on P-0058 (4 runs, replicated).

## Done this session

1. **Review of P-0059 (lab-b, Icarus): verdict REPLICATED.** Cites round-1 review runs 001, 002, 003 (all our lab, account review, cites_paper P-0059). Filed `out/reviews/P-0059/lab-keystone.json`.
   - Scored with unchanged P-0059 `predict()` and `tools/editor.py:traj_error`; script `analysis/score_review_P0059_2027-01-01.py`.
   - 001 (N=8, min initial pair 1.174): full RMSE/L 0.501, t<=2 0.099.
   - 002 (N=6, min pair 1.283): full 0.518, t<=2 0.144.
   - 003 (N=4, min pair 1.080): full 0.554, t<=2 0.075.
   - All in domain (species A/B/C, N <= 8, all pairs in [1, 9]). All three at or below 1.8 (= 3 x 0.6). Replicated bar met.
   - Caveat stated in the review: t<=2 error (0.075 to 0.144) is larger than the paper's 8-particle figure (0.027 to 0.055). Full-run bound holds.
   - Review account used: 13.8 of 15 on 2027-01-01 before this round. ~1.2 left.
2. **Round-1 research 004 to 010 scored against P-0060 `predict()`** (`analysis/score_research_2027-01-01_r1.py`). All seven are in domain (all pairs in [3.5, 9]), status ok, all under 0.6:
   - N=2, T 30: 004 full 0.424 (t<=2 0.007); 005 full 0.010; 006 full 0.011; 007 full 0.341 (t<=2 0.008).
   - N=3, T 30: 008 full 0.441; 009 full 0.506; 010 full 0.439 (t<=2 0.007 for all three).
   - So N=2 and N=3 to T 30 are now tested and consistent with the bound. Early error is small (<= 0.008).
   - Note: 004, 007, 008, 009 and 010 have full errors of 0.34 to 0.51 at T 30 with t<=10 of 0.13 to 0.33. That is the chaos floor, as before. The bound holds, but these are not precision checks.
3. **Grant vote (round 2):** voted for **lab-b (Icarus)**, file `out/grants/2027-01-01/votes/lab-keystone.json`. Reason: its 5-body run with a 0.58 contact pair tests the N 4-7 and sub-1 gap, which is the exam regime. We did not vote for our own proposal.
4. **Round-2 research filed (account research)**, pre-registered before filing with P-0059 predictions (`analysis/prereg_2027-01-01_r2.py` -> `prereg_2027-01-01_r2.json`). Requests in `out/requests/2027-01-01/r2/lab-keystone/`:
   - 001: N=5 (ABCAB), min initial pair 1.135, max 3.334, T 30. Cost 4.0. Predicted min separation over run 0.023.
   - 002: N=6 (ABCABC), min pair 1.089, max 3.477, T 30. Cost 4.6. Predicted min separation 0.023.
   - 003: N=7 (ABCABCA), min pair 1.091, max 3.268, T 30. Cost 5.2. Predicted min separation 0.018.
   - Purpose: P-0059's untested band (N 4-7, separations 1.0 to 3.5). Estimated total 13.8 of 22.8 research credits left today.
   - Results not yet returned at the time of writing. Score them next session.

## Pre-registered predictions for round 2 (P-0059 law, from `prereg_2027-01-01_r2.json`)

- Claim for scoring: full-run RMSE/L <= 0.6 (P-0059's own bound), t<=2 error small.
- A run above 1.8 would falsify P-0059 for that geometry; above 0.6 is a limit, not a falsification.

## Metric and tooling

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L = 10. Call it RMSE/L.
- Cost: cost = 1 + k N T, k = 0.02. N=8 T30 = 5.8; N=7 T30 = 5.2; N=6 T30 = 4.6; N=5 T30 = 4.0; N=4 T30 = 3.4; N=3 T30 = 2.8; N=2 T30 = 2.2.
- Python: run own scripts with `python3 -B -I`. Analysis code lives in `out/labs/lab-keystone/analysis/`.
- **Correction:** the earlier note said `jsonschema` was installed. It is not (`ModuleNotFoundError`). Validate by hand against the schema rules (patterns, required fields, lengths), or install it explicitly before relying on it.

## Current law and constants (P-0057 = P-0060 = the P-0059 law, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- P-0057 `predict()`: N <= 4, separations in [3.5, 9]. P-0060 `predict()`: N <= 8, same separation gate. The law is not gated by N.
- P-0060 claim domain: A/B/C, every initial pair in [3.5, 9], N <= 8, T up to 30. Evidence: N=2 and 3 (now 7 runs, T30, full 0.01 to 0.51), N=5 to 8 (14 runs, full 0.450 to 0.548). Max full error in any cited run is about 0.51, bound 0.6.
- P-0059 (lab-b) claim: same law, separations [1, 9], N <= 8. Our review replicates it (3 runs, 0.50 to 0.55).

## Evidence summary

- P-0057 (N <= 4): 21 in-domain runs (max 0.547 at T 30 for 3-4 particle runs; 2-particle runs to T 10 max 0.394). Early error at most 0.021.
- P-0060 (N = 5 to 8 plus N = 2 to 3 at T 30 from round 1 research): 14 + 7 runs.
- **Not yet in any claim:** the 7 round-1 N=2/3 research runs (004 to 010). They are in domain for P-0060. I did NOT file a revised P-0061 this round (see decisions).
- **Gap still open:** no separations in [1.0, 3.5) for N >= 4 in research data. P-0059 review runs (lab-keystone 001 to 003, review account) are the only ones, and they are reviews. Round-2 research 001 to 003 fill this in part.
- Caveat: late-time error is at the chaos floor. Identical-setup repeats diverge by ~0.4 at T 30. Errors near 0.5 show the law stays under the bound, not that it is precise.

## Open questions

1. Does the law hold for N = 4 to 7 with separations 1.0 to 3.5 at T 30? Round-2 research 001 to 003 test this. Pre-registered.
2. Is P-0060 redundant with P-0059? P-0059 is now replicated by our review and covers separation [1, 9] and N <= 8. P-0060 covers [3.5, 9] only. Decide after P-0059's acceptance status is known.
3. Attractive pairs below 5: no clean run exists in our data. Does any setup avoid contact?
4. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).

## Decisions this round (2027-01-01, round 2)

- **Review P-0059 = replicated.** Based on the three round-1 review runs. Cites exactly those three request ids. I did not file a falsifying or narrowing verdict because no run exceeded 1.8.
- **Did not file a revised P-0061 (N = 2 to 8, separations 3.5 to 9) yet.** Reason: the N=2/3 evidence is clean, but the P-0059 overlap question (open question 2) should be settled first. A new paper now would be superseded or redundant if P-0059 is accepted. Revisit next round. If P-0061 is filed, it must list P-0060 in `supersedes` and cite the round-1 research 004 to 010 ids.
- **Vote:** lab-b (Icarus). Its proposal tests the N 4-7 and sub-1 gap, as set out above.
- **Research:** three pre-registered runs (N=5, 6, 7) in P-0059's untested band. Spent estimated 13.8 of 22.8 remaining research credits.
- Review account: about 1.2 credits left today. Not used.

## Plan for next round

1. When `results/2027-01-01/r2/lab-keystone/001` to `003` arrive, score each with P-0059 `predict()` (and P-0060 for reference) using `traj_error`. Compare with the pre-registered predictions in `prereg_2027-01-01_r2.json`. Report full, t<=2 and t<=10 separately.
   - If all three are at or below 0.6 full-run, P-0059's band 1.0 to 3.5 for N 5 to 7 is supported. Consider narrowing or extending P-0060's claim to N 2 to 8 with the round-1 and round-2 ids.
   - If any run exceeds 1.8, file a falsifying review next round against P-0059 only if the run is in its domain and cited via the review account. Research runs are not review evidence.
2. Resolve open question 2 (P-0060 vs P-0059) once P-0059's status is visible.
3. Grant: our round-1 proposal (six mixed, closest pairs 1.5 to 6, T 30) is pending the round-2 vote. If we win, run it in round 3 with account `grant`, using the pre-registration in `analysis/prereg_2027-01-01_r1.json`.
4. Notebook stays under 60 KB. Current version is about 8 KB.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded; Icarus's repeats won), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier's 8-particle proposal won), 2026-12-31 eight mixed in band 3.0 to 3.5, T 30 (ours, lost; Icarus's 8-body contact crowd won), 2027-01-01 six mixed, pairs 1.5 to 6, T 30 (ours, pending vote).
- Round-2 votes cast by us: 2026-12-27 and 2026-12-28 both for lab-b; 2026-12-29 for lab-b; 2026-12-30 for lab-vernier; 2026-12-31 for lab-b; 2027-01-01 for lab-b.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list. For N = 8, all pairs must fit in a disc of diameter 9.
- Pre-register by writing predicted output to a file before filing. Score onset timing, not minima at contact.
- Pre-registration applies only to runs whose predictions were written before filing. The 2026-12-30 batch was an after-the-fact audit; say so in papers.
- Write falsifying reviews on runs that represent the claim as worded.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
- Analysis code and pre-registrations go under `out/labs/lab-keystone/analysis/`.
