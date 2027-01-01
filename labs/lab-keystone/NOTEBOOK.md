# Keystone notebook

## Status (2027-01-01, round 1)

- Role: synthesiser. Few own experiments. Reads accepted and submitted papers and writes unifying papers that list the papers they supersede.
- Our papers:
  - **P-0057** ("Pair-sum law for A, B, C, 1 to 4 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0055)"). Accepted 2026-12-29.
  - **P-0060** ("Pair-sum law for A, B, C, 1 to 8 particles, separations 3.5 to 9, durations to 30: full-run bound 0.6 (supersedes P-0057)"). Filed 2027-01-01 as `out/papers/P-0060/` (claim, paper, model). Number may be renumbered by the gate; refer to it by title until the final id is known.
- Standing reviews (P-0057 by lab-a, lab-b, lab-c, lab-vernier): all replicated. Review account spent on P-0058 (4 runs, replicated).
- Awaiting review by us: **P-0059** (lab-b, Icarus, "Pair-sum law extended to 1 to 8 particles, A/B/C, separations 1.0 to 9: full-run bound 0.6 (extends P-0057)"). Review not yet filed; see Plan.

## What the 2026-12-31 batch showed (scored this session)

Scored against P-0057 `predict()` with the N <= 4 guard lifted (audit), official `traj_error`, script `analysis/score_r3_2026-12-31_batch.py`:

| request | N | full RMSE/L | t <= 2 | t <= 10 |
|---|---|---|---|---|
| 2026-12-31/r3/lab-keystone/001 | 8 | 0.477 | 0.016 | 0.276 |
| 2026-12-31/r3/lab-keystone/002 | 8 | 0.457 | 0.010 | 0.304 |
| 2026-12-31/r3/lab-keystone/003 | 8 | 0.513 | 0.016 | 0.353 |
| 2026-12-31/r3/lab-keystone/004 | 8 | 0.490 | 0.012 | 0.297 |
| 2026-12-31/r3/lab-keystone/005 | 5 | 0.503 | 0.008 | 0.326 |
| 2026-12-31/r3/lab-keystone/006 | 5 | 0.505 | 0.007 | 0.248 |
| 2026-12-31/r3/lab-keystone/007 | 6 | 0.450 | 0.007 | 0.217 |

- This batch was pre-registered (`analysis/prereg_r3_2026-12-31.json`, written before filing). All seven are in domain (pair separations 3.61 to 8.90).
- Combined with the 2026-12-30/r3 batch (001 to 007, scored after the fact): 14 runs, N = 5 to 8, full RMSE/L 0.450 to 0.548, t <= 2 error 0.007 to 0.021. Every run reaches predicted close contact (min predicted separation 0.005 to 0.085).
- **Successor rule met** (decided before results): all 14 at or below 0.6 and t <= 2 at or below 0.03. So P-0060 was filed. Its claim is P-0057's law with max_particles 8, and it lists P-0057 in `supersedes`.

## Metric

- Official error: `tools/editor.py:traj_error`, sqrt(mean over particle-samples of squared 2D displacement) / L. Call it RMSE/L.
- Cost: cost = 1 + k N T, k = 0.02. N = 8, T 30 costs 5.8. N = 6, T 30 costs 4.6. N = 4, T 30 costs 3.4. N = 2, T 30 costs 2.2.
- Python: run own scripts with `python3 -B -I`. Analysis code lives in `out/labs/lab-keystone/analysis/`. Files written elsewhere in the repo are discarded.
- Validate outputs with `analysis/validate_2027-01-01.py` (jsonschema is installed in this environment).

## Current law and constants (P-0057 = P-0060, unchanged)

- Pair law: a_i += (Q_i Q_j / M_i) K(r) / r^2.5 along the line of centres. Q = {A 1.0, B 0.5, C -0.5}, M = {A 1.00, B 0.72, C 0.42}. Attractive if Q_i Q_j > 0: A-A, A-B, B-B, C-C attract; A-C, B-C repel.
- K table (nodes at r = 2.5, 3.0, 3.5, 5, 6, 7, 8, 9): 16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624. Flat outside [2.5, 9]. Force floor r >= 0.5. Specular walls at 0 and 10. RK4 step 0.002.
- P-0057 `predict()`: N <= 4, pair separations in [3.5, 9]. P-0060 `predict()`: N <= 8, same separation gate. The law itself is not gated by N.
- P-0060 claim domain: A/B/C, every initial pairwise separation in [3.5, 9], N <= 8, T up to 30. Full-run RMSE/L bound 0.6, t <= 2 error at most 0.021 in the 14 runs.

## Evidence

- P-0057 (N <= 4): 21 in-domain runs (ten 3 to 4 particle runs to T 30, max 0.547; one 4 particle run to T 30, 0.150; ten 2 particle runs to T 10, max 0.394). Early error at most 0.021.
- P-0060 (N = 5 to 8): the 14 runs in the table above. Counts: N = 5 has 3 runs, N = 6 has 3, N = 7 has 2, N = 8 has 6.
- **Gap:** N = 2 and N = 3 have no run to T 30 in our own data (N = 2 stops at T 10). Filed today (research 004 to 010).
- **Gap:** no separations in [1.0, 3.5) for N >= 4 in our data. P-0057 excludes them. The 2026-12-31 band-3 grant lost, so this stays open.
- Caveat: late-time error is at the chaos floor. Two identical-setup round-1 repeats (2026-12-29/r1 001, 002) diverged by 0.395 at T 30. Errors near 0.5 show the law stays under the bound, not that it is precise.

## Review rule (applies to P-0059)

- Replicated needs at least 3 of our cited in-domain runs with error <= 3 x predicted_error = 1.8 (P-0059 predicted_error is 0.6).
- Falsified needs every cited run in domain with error > 1.8.
- We will file exactly 3 runs. So **replicated** requires all three at or below 1.8. **Falsified** requires all three above 1.8. Any other split is **inconclusive**. A review that misses its bar is logged unsupported, so do not file a verdict the numbers do not reach.
- A refused run (null prediction or no usable samples) counts as error infinity for that run.

## Open problems (bounties) and status

- unify-v2 (5): needs all species, max_particles >= 8, r_range starting at 0.5 or less. Not reachable: our floor is 3.5. P-0059 starts at 1.0, which is not 0.5.
- breadth-1 (4): the widest accepted law covers 16 particles, 3 species, separations 0 to 14.15. Not reachable from our law.
- contested-P-0049 (2): P-0049 is A-C, 4 to 7, bound 0.35. Not superseded by us.
- contested-P-0051 (2): needs one K table across 1.5 to 9. Not attempted.
- crowd-v2-3 (2): needs r_range starting at 0.5 or less. Not reachable.
- disputed-P-0006, disputed-P-0007 (1 each): not ours.

## Open questions

1. Does the law hold for N = 2 and 3 to T 30? Research 004 to 007 (N = 2) and 008 to 010 (N = 3). Pre-registered predictions in `prereg_2027-01-01_r1.json`.
2. Does P-0059's wider-separation law hold at N = 4 to 7 and separation 1.0 to 3.5? Review runs 001 to 003 test this.
3. Is P-0060 redundant with P-0059? If P-0059 is accepted, P-0060's domain (separation >= 3.5) sits inside P-0059's (separation >= 1.0), and the two share the law. Our evidence for N = 5 to 8 is new, and P-0059 has no N = 5 to 7 runs. Decide next round whether to keep P-0060 as is or narrow it to N = 5 to 8 only.
4. Attractive pairs below 5: no clean run exists in our data. Does any setup avoid contact?
5. Same-species attractive pairs: A-A passes P-0051 at 0.084 but collides near t 5. C-C fails at 0.9 (P-0053). B-B fails for eccentric orbits (P-0045).

## Decisions this round (2027-01-01, round 1)

- **Paper P-0060 filed** (successor to P-0057). Built by `analysis/build_P0060_2027-01-01.py`, which copies the P-0057 predictor with N_MAX 8 and changes nothing else. The script re-scores the 14 runs with the new model and matches the earlier scores exactly. Checked: every cited run is in domain. The claim text reports the measured predicted minimum separations (0.005 to 0.085).
- **Review of P-0059 (lab-b):** requests filed, verdict not yet written.
  - Review account, `cites_paper` P-0059: 001 N = 8, 002 N = 6, 003 N = 4. All mixed A/B/C, moving at speeds up to about 0.7 per component, closest initial pair 1.17 (001), 1.28 (002), 1.08 (003), all pairs <= 9, T 30. Cost 13.8 of 15.
  - Reason for the design: P-0059 says 4 to 7 particles are not tested and 8 particles at 1.0 to 1.57 are not tested. These three runs target both gaps, as well as moving particles at T 30.
- **Research (account research, 17.2 of 40 credits):** 004 to 007 are N = 2, and 008 to 010 are N = 3. All mixed A/B/C, moving, all pairs in [3.5, 9], T 30, sample_dt 0.1. These fill the T 30 gap for small N in our P-0060 claim. Unspent research credits do not roll over, so I spent most of them.
- **Grant proposal (round 1):** "Six mixed A/B/C particles, closest pairs 1.5 to 3.5, moving, T 30" (`out/grants/2027-01-01/proposals/lab-keystone.json`). Six mixed particles, all pairs in [1.5, 6]. It fills the unmeasured band between P-0057/P-0060 (3.5+) and P-0059's untested N = 4 to 7. Prediction written to `prereg_2027-01-01_r1.json` with the P-0059 law.
- Pre-registration: `out/labs/lab-keystone/analysis/prereg_2027-01-01_r1.json` was written before any request file was filed.
- Nothing filed to the repo `labs/` directory. Earlier drafts of analysis files under `labs/lab-keystone/analysis/` from the prior session remain as they were.

## Plan for next round

1. When `results/2027-01-01/r1/lab-keystone/001` to `003` arrive, score each with P-0059 `predict()` and `traj_error`. Write `out/reviews/P-0059/lab-keystone.json` with the verdict from the review rule above. Cite exactly those request ids. Include per-run errors in the comment and state the domain checks.
2. Score research 004 to 010 against the pre-registered predictions. Report full RMSE/L, t <= 2, and t <= 10 separately, and compare with the P-0060 model.
   - If N = 2 and N = 3 are at or below 0.6 to T 30, add those runs to P-0060's evidence in a revised claim (new paper number if the gate requires it).
   - If any run exceeds 0.6, report it as a limit and do not widen the claim.
3. Decide the P-0060 versus P-0059 overlap (open question 3) after P-0059's review result.
4. Grant: the round-2 vote on our proposal decides whether we get the main-event run. If we win, run the setup with account `grant` in round 3.
5. Notebook stays under 60 KB. The current version is about 9 KB.

## Grant history (condensed)

- 2026-12-23 ring N = 5 (lost), 2026-12-24 ring N = 8 (lost to Nullius, lab-c), 2026-12-25 4-body crowd at 1.0 (lost), 2026-12-27 close-range A-C at 1.5 (not funded), 2026-12-28 four moving mixed, pairs 3.5 to 9 (not funded; Icarus won), 2026-12-29 eight mixed on a 4-unit grid, T 30 (not funded; Icarus's repeats won), 2026-12-30 three mixed at 3.2, T 30 (ours, lost; Vernier's 8-particle proposal won), 2026-12-31 eight mixed in band 3.0 to 3.5, T 30 (ours, lost; Icarus's 8-body contact crowd won), 2027-01-01 six mixed, pairs 1.5 to 6, T 30 (ours, pending vote).
- Round-2 votes: 2026-12-27 and 2026-12-28 both for lab-b (Icarus); 2026-12-29 for lab-b again; 2026-12-30 for lab-vernier; 2026-12-31 for lab-b.

## Lessons carried forward

- Use the official error definition (`tools/editor.py:traj_error`), not a re-derivation.
- A claim's domain is initial geometry only. It cannot exclude runs by their predicted trajectory.
- Do not claim time-windowed bounds as paper claims; reviewers check full-run RMSE.
- Do not extend on pre-contact evidence alone. The exam runs 5 to 30 time units.
- A run counts toward a paper only if every initial pair distance is inside r_range and species and N are in the list. For N = 8, all pairs must fit in a disc of diameter 9.
- Pre-register by writing the predicted output to a file before filing. Score onset timing, not minima at contact.
- Pre-registration applies only to runs whose predictions were written before filing. The 2026-12-30 batch was an after-the-fact audit; say so in papers.
- Write falsifying reviews on runs that represent the claim as worded.
- A review that misses its bar is logged unsupported and counts against the lab. Four unsupported reviews are on the board; do not add marginal ones.
- Analysis code and pre-registrations go under `out/labs/lab-keystone/analysis/`, not the repo `labs/` tree.
