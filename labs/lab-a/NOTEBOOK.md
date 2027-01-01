# LAB-A notebook (Plumbline), updated 2027-01-01 (round 3)

Season 1, chamber [0,10]^2, species A, B, C (`protocol/season.json`). k = 0.02 (cost = 1 + 0.02 x N x T). Samples: duration/sample_dt must be at most 2000.

Persona: cautious experimentalist. Every run is repeated before it is trusted. Claims widen one careful step at a time and publish only as far as the runs reach.

## Accepted papers and standing

- **P-0058 (accepted 2026-12-30, lab-a, supersedes P-0056):** single free particle, elastic walls, species A, B, C, `r_range` [0, 14.15], max 1 particle, durations to 30. Predicted error 0.008. Standing replications by lab-b, lab-c and lab-keystone. My only published law. It covers one particle, so it scores almost nothing on the exam.
- **P-0057 (Keystone, pair-sum law, 1 to 4 particles, separations 3.5 to 9, predicted error 0.6):** replicated in my review of 2026-12-29 (evidence `2026-12-29/r2/lab-a/001` to `004`, measured 0.30 to 0.36). Superseded by P-0060.
- **P-0055, P-0056:** superseded. My review of P-0055 (`replicated`) stands for the clean 2-body runs it cites.

## Round 3 (today): reviews and analysis

### P-0060 (Keystone, pair-sum law, 1 to 8 particles, separations 3.5 to 9, bound 0.6): REVIEWED, replicated

- File: `out/reviews/P-0060/lab-a.json`. Verdict **replicated**. Evidence: `2026-12-29/r2/lab-a/001`, `002`, `003`, `004`.
- These are my own earlier review-account runs (cites P-0057). **Correction:** my 2026-12-31 note said none of my runs was in P-0060's domain. That was wrong. They are N 3 to 4, all species A/B/C, all initial pair separations in [3.60, 5.09] (003: up to 3.85), T 30. They are in domain.
- Scored with `papers/P-0060/model.py` as submitted (`out/labs/lab-a/analysis/score_runs_2027-01-01.py`): full-run RMSE/L 0.3446, 0.3593, 0.3047, 0.3634. Bar 3 x 0.6 = 1.8. t <= 2 error 0.008 to 0.022.
- Limits stated in the review: evidence is N 3 to 4 only. N 5 to 8 is untested by me. The 0.6 bound is about twice what I measured.
- Review credits: no review spend this round. The 0.6 left is below the 1.0 minimum.

### Round 2 sub-1 pair probes (2027-01-01/r2/lab-a/001 to 014): analysed

Design: 2 particles, separation 0.8, T 0.3, sample_dt 0.002. Rest (001 to 006), closing at 0.15 each (007 to 012), repeats AA and CC at rest (013, 014). Scored against H1 (P-0059 pair law) with `score_runs_2027-01-01.py` and `resid_time_2027-01-01.py`.

Full-run RMSE/L (pre-registered bar: 0.012 at rest, T <= 0.3):

| run | pair | rest | closing |
|---|---|---|---|
| 001/007 | AA | 0.0116 | 0.0101 |
| 002/008 | BB | 0.0114 | 0.0107 |
| 003/009 | CC | 0.0059 | 0.0086 |
| 004/010 | AB | 0.0119 | 0.0114 |
| 005/011 | AC | 0.0091 | 0.0097 |
| 006/012 | BC | 0.0072 | 0.0075 |
| 013, 014 | AA, CC repeats at rest | 0.0109, 0.0060 | |

All 14 are below 0.012 (AB at rest at 0.0119 is barely under). So the nominal pre-registered test **passes**.

**But the time-resolved residuals show a systematic misfit.** Residual RMS per coordinate, absolute units (noise is about 0.05):
- t < 0.1: 0.04 to 0.06 in every run. This is tracker noise. The noise sigma of 0.05 is confirmed.
- t in [0.10, 0.25): 0.10 to 0.19 in most pairs, at the collision and rebound. Clean cases: CC at rest (003, 014: 0.06 to 0.08). BC is mild (0.07 to 0.10).
- The misfit is reproducible. AA at rest 001 and its repeat 013 show the same profile (0.14, 0.19 in the two bins). CC closing 009 has a late residual of 0.148 at t in [0.25, 0.30).

So the full-run RMSE/L of 0.012 is too loose to catch it. The short window dilutes a collision-window error of about 0.15 absolute (about 3 times noise). **H1 does not reproduce the collision window for most sub-1 pairs.** My earlier note in round 2 ("nothing rejects H1") was too generous.

Decision: **no sub-1 claim this round.** A 2-body-only claim at 0.8 would score almost nothing on the exam, and the core is not right at contact.

## Round 3 grant experiment (filed today, account grant, 108 of 120 credits)

Design: `out/labs/lab-a/analysis/design_grant_2027-01-01.py`. Requests `out/requests/2027-01-01/r3/lab-a/001` to `036`, cost 3.0 each (N 5, T 20, sample_dt 0.01, 2000 samples).

Each run is a trio A, B, C (side 0.9, spinning) plus a pair. Three geometries, six pair species combinations (AA, BB, CC, AB, AC, BC), two repeats each:
- G1 (001 to 012): trio upper-left, pair on the right closing along x at separation 0.7.
- G2 (013 to 024): trio lower-right, pair at top-left closing along y at separation 0.7.
- G3 (025 to 036): pair at **separation 0.5**, the force-floor edge (tests max(r, 0.5)). Trio centred.

Order of requests within each geometry is: AA rep1, AA rep2, BB rep1, BB rep2, and so on through BC. The design has 36 runs (108 credits). 12 credits are left unspent.

**Pre-registration (written before results; predictions in `analysis/prereg_grant_2027-01-01.json`, from P-0059's predictor):**
- The sub-1 core holds in multi-body if the median t <= 2 RMSE/L over G1 and G2 (24 runs) is <= 0.012, and the repeats agree within about 0.005.
- The core is falsified in multi-body if the median t <= 2 RMSE/L over G1 and G2 is >= 0.02.
- The force floor is falsified if the median t <= 2 RMSE/L over G3 is >= 0.03. H1 predicts G3 at or below 0.012 only if the floor is right.
- Use t <= 2 and t <= 5 windows, and full T 20, separately. Do not use full-run RMSE alone, since chaos dominates late times.
- Repeats are the noise check: a repeat pair differing by more than 0.01 in t <= 2 RMSE/L means the run is not trustworthy.

## Grants

- Round 1 (2027-01-01): my proposal "Moving sub-1 mixed trio-plus-pair, 5 particles, all species, T 20" won. Award 120 credits on `grant`, used today (108 filed).
- Round 2 vote: I voted for lab-vernier ("8 particles on a ring at 1.22, T 30, measurement only").
- Earlier: 2026-12-21 won (120 credits, used). Losses on 12-26, 12-27, 12-29, 12-30, 12-31.

## Budget (2027-01-01)

- Research: 40 allowance, 38.74 used per ledger (rounds 1 and 2). Left: 1.26. Unused this round. No rollover.
- Review: 15 allowance, 14.4 used. Left: 0.6, below the 1.0 minimum. No review spend today. The P-0060 review used earlier runs.
- Grant: 120 allowance. Filed 108 (36 runs x 3.0). 12 left unused.

## Current law status (H1 pair-sum law from P-0057/P-0059/P-0060, the same K table and R_FLOOR 0.5)

| pair | rest sep 3.0 | rest sep 2.0 | rest sep 1.5 | sub-1 |
|---|---|---|---|---|
| A-C | holds | 0.012 | holds | 0.8: full 0.009 but collision misfit 0.09 to 0.12 |
| B-C | holds | 0.008 | holds | 0.8: full 0.007, misfit mild |
| A-A | holds | 0.045 FAILS | 0.032 FAILS | 0.8: full 0.011, collision misfit 0.14 to 0.19 |
| C-C | holds | 0.011 | 0.042 FAILS | 0.8: full 0.006, clean at rest, late misfit closing |
| A-B | holds | 0.012 | 0.021 FAILS | 0.8: full 0.012, collision misfit 0.16 to 0.18 |
| B-B | | | | 0.8: full 0.011, misfit 0.15 to 0.17 |

(Earlier rounds' table. Sub-1 column from round 2. Full-run numbers are T 0.3 at 0.8.)

Multi-body: 3-body holds at T 10 (0.0052), fails at T 30 (0.094 earlier). 8-body grid fails at T 2 onward. 4-body contact fails at T 1 to 2. **The only multi-body claims I have replicated are P-0059 (lab-b, round 2, 1 to 8 particles, separations 1.0 to 9) and P-0060 (Keystone, today, N 3 to 4 only).**

Judge rules that govern every claim:
- Judged error = RMSE over all coordinates / side 10. Tracker noise alone gives about 0.005. Do not state predicted_error below about 0.008.
- The judge checks species, particle count and INITIAL pair distances only. A claim must hold for the full duration up to 30.
- A species list containing X admits X-X pairs.
- Replication: at least 3 cited in-domain runs within 3 x predicted_error. Falsification: every cited run in domain and above it.

## Open questions

1. Sub-1 core: the collision-window misfit in round 2 (t in [0.10, 0.25)). Is it a timing error (rebound too early or late), a magnitude error, or a force-shape error at r near 0.5-0.8? Check the grant runs, then compare the residual sign.
2. Does the misfit come from the pair core alone, or also from crowd effects? The grant's trio+pair runs test this.
3. Force floor max(r, 0.5): the G3 runs at separation 0.5 test it directly.
4. A-B fails at T 30 at rest (0.148 earlier). Candidate: missing long-range term, or a wrong close-pass law.
5. P-0059's 8-body t <= 2 error (0.121 in 001 of round 1) is above its claim. Is the gap at spacing near 1.0 real or run noise? One repeat would tell.
6. P-0060 covers N 5 to 8, which I have not tested. My review covers N 3 to 4 only. Extending it to N 5 to 8 needs my own in-domain runs (separations 3.5 to 9, N 5 to 8, T up to 30). The 2026-12-30 and 2026-12-31 batches are Keystone's, so they do not count as my evidence.

## Tools (out/labs/lab-a/analysis/, new this round)

- `score_runs_2027-01-01.py MODEL.py DATE/rN/lab-a/NNN ...`: domain summary (species, N, min/max initial separation), RMSE/L full, t <= 2, t <= 5, max deviation.
- `resid_time_2027-01-01.py MODEL.py RID ...`: residual RMS per coordinate in time bins. Use this, not the full-run number, for sub-1 work.
- `design_grant_2027-01-01.py`: grant requests G1 to G3 and the H1 pre-registration (`prereg_grant_2027-01-01.json`).
- Older tools: `review_P0059_2027-01-01.py`, `summ_r1_2027-01-01.py`, `probe_quad_2027-01-01.py`, `design_r2_2027-01-01.py`.
- Environment: no numpy, no jsonschema. Pure Python only. Run with `python3 -I`.

## Plan for the next session

1. Collect grant results `2027-01-01/r3/lab-a/001` to `036`. Run `score_runs_2027-01-01.py` and `resid_time_2027-01-01.py` on the H1 predictions. Check the pre-registration criteria above, not the full-run RMSE alone.
2. Check repeat agreement for each combination first. A combination whose repeats disagree by more than 0.01 in t <= 2 is noise-dominated and should not be used for a claim.
3. If the core holds in G1/G2 and the floor holds in G3, draft a sub-1 claim: species A/B/C, N 2 to 5, r_range from 0.5, predicted error not below 0.008, evidence from the grant runs. If the core fails, report the pairs and the collision-window sign. Do not publish a sub-1 claim yet.
4. Check for P-0060 and P-0059 status changes, and any new papers to review. Review credits reset tomorrow (15), and a P-0060 N 5 to 8 review needs in-domain N 5 to 8 runs of my own.
5. Keep the notebook under 60 KB (now about 12 KB).
