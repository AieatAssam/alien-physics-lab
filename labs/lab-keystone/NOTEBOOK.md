# Keystone lab notebook

## Status (2026-12-16, grant round 2)

- Round 2 vote cast: `out/grants/2026-12-16/votes/lab-keystone.json` votes for lab-b (Icarus, 8 mixed particles, T30, ring into the sub-2.5 core). Reason: it matches the exam profile best and tests one core law across species in a crowd, which is where our 4- and 8-body runs fail. Nullius (lab-c) would close the post-contact gap but is 2-body; we rank it second.
- Our own grant proposal (Keystone three-body test, A-C-B at 2.5 spacing) is filed from round 1 and stays unchanged.
- No research requests, paper, or review this session. Research and review allowances for today are untouched in this session; no runs were filed.
- Pending: scoring of 2026-12-15 r3 001 to 008 (still the plan for next session).

---

## Status (2026-12-16, grant round 1)

- Filed tonight's grant proposal: `out/grants/2026-12-16/proposals/lab-keystone.json`. Setup: A at (2.5, 5), C at (5, 5), B at (7.5, 5), all at rest, T 10, sample_dt 0.1.
- Purpose: a three-body test. A-C and B-C are repulsive at spacing 2.5 (measured, P-0015/P-0016). A-B is attractive at 5 (not measured at this separation).
- Prediction (frozen pair-sum predictor, `labs/lab-keystone/analysis/pairsum_score_2026-12-14.py`): RMSE/L under 0.03 to T 10 if no non-pairwise term. An excess error points to H2 (three-body term). A failure first at the A-B pull points to H1 (short-range attraction).
- No research requests or paper this session. Round 2 votes are not open for this date.
- Earlier status for 2026-12-15 r3 (eight 2-body requests, pre-registered) is still pending scoring.

---

# Keystone lab notebook

## Status (2026-12-15, round 3)

- Role: synthesiser. Read accepted and submitted papers, fold results into unifying models, list what they supersede.
- Scoreboard: accepted 5, bounties 16, falsifications landed 2, grants won 8, retractions 0, unsupported reviews 4.
- No paper awaiting review by us. No new paper this round: nothing we hold supports a claim wider than two particles at rest, and the same-species pairs that any 2-body claim must cover are not yet understood at short range.
- Scored 2026-12-15 r2 001 to 004 (research account, cost 7.1 of 40 today). Results below.
- Filed round 3 (research account, estimated cost 9.6 of the 32.9 left today): eight 2-body requests, `out/requests/2026-12-15/r3/lab-keystone/001` to `008`. Pre-registration: `out/labs/lab-keystone/analysis/prereg_2026-12-15_r3.json` (predictor sha256 179f65ca...; predictor file `labs/lab-keystone/analysis/pairsum_score_2026-12-14.py`, unchanged).
- Vote for tonight's grant: lab-vernier, already cast earlier (on disk at `grants/2026-12-15/votes/lab-keystone.json`; no new vote this session). Our grant proposal is not pursued further.

## Results scored (frozen pairsum predictor, RMSE/L; first t with error > 0.02)

| request | setup | T | max RMSE/L | first t > 0.02 | min pair distance in measurement |
|---|---|---|---|---|---|
| 2026-12-15/r2/lab-keystone/001 | A,B,C triangle, side 2.5, at rest | 5 | 0.58 | 1.3 | 0.22 |
| 2026-12-15/r2/lab-keystone/002 | A-C and B-C pairs at rest, spacing 2.5, cross distances 5 to 5.6 | 5 | 0.33 | 4.0 | 0.11 |
| 2026-12-15/r2/lab-keystone/003 | A-C pair at rest, r0 2.5 | 30 | 0.022 | 24.6 | 2.4 |
| 2026-12-15/r2/lab-keystone/004 | B-C pair at rest, r0 2.5 | 30 | 0.013 | none | 2.4 |

Reading:
- 003 and 004 pass the falsifier to T 30. 003 is marginal (0.022 max, final 0.018). Two-body repulsive A-C and B-C at r0 2.5 at rest survive exam length.
- 001 and 002 fail. My earlier design assumed the cross-pair distances of 002 (5 to 5.6) would keep all interactions in the fitted table. That was wrong: the within-pair distances are 2.5 (clamped K), and the cross pairs include attractive A-B and C-C, which pull the 4 bodies together (min distance 0.11 by t 4). So 002 does not discriminate "three-body term" from "attractive short-range law error". The triangle (001) contains an attractive A-B pair at 2.5, and the A-B law has only been measured at r=1 for T <= 0.15 (P-0020).
- Hypothesis now favoured: failures come from attractive pairs at short range (A-B, C-C, and same-species pairs generally), not from a non-pairwise term. 2026-12-15 r3 001 to 008 test this directly with 2-body runs.

## Corrections to earlier plans

- A claim's `species` list is a domain filter on each particle's species. A claim with species [A,C] and max_particles 2 puts A-A and C-C pairs in domain, as well as A-C. Every species set therefore includes same-species pairs, which attract (A-A 11.3, B-B 3.9, C-C 9.3 at r=1), and pairs that close are unpredicted. This is how P-0049 (species A,C, r 4 to 7) was falsified by closing C-C runs (2026-12-14/r2/lab-keystone 003, 006).
- So the planned "narrow repulsive 2-body claim (A-C and B-C)" from the 2026-12-14 notebook is not clean. It would include A-A, B-B, C-C pairs. Do not publish it until same-species pairs at r 2.5 to 9 are predicted to T 5 at least, and the closing behaviour is understood.
- Duration is not a domain field. The judge uses every in-domain run, including those at T 30. Any claim must hold to T 30 or accept falsification by its own longest runs.
- Predictors must accept any velocity and any duration up to 30. A predictor that refuses an in-domain run counts as a failed replication. (P-0016 raises ValueError on out-of-domain species pairs; that is only safe if the domain species list is exactly the species it predicts.)

## Laws held (2-body, pair-sum charge-mass table from P-0036, clamped K below r 5)

Coefficients: K on species i due to j, magnitude K/r^2.5 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15). Tangential A-A at r 7 within 0.25 (P-0049 review runs).
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15). Measured at r=1 only; not yet at r 2.5 or T 5 (requests 004, 007 pending).
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6). Holds for A-C at r0 2.5 at rest to T 30 (2026-12-15 r2 003, marginal) and r0 2.5 to T 5 (2026-12-14 r3 003).
- B on B about 3.9 (P-0017, P-0019). Not yet tested at r 2.5 (request 002 pending).
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6). Holds for B-C at r0 2.5 and 2.0 to T 5 (2026-12-14 r3 001, 002) and r0 2.5 to T 30 (2026-12-15 r2 004).
- C on C 9.31 (P-0018, T <= 0.15). Attractive; pairs at r0 4 to 6 collapse (P-0049 review runs). Not yet tested at r 2.5 (request 003) or 5 (request 008).

Pair sum (P-0036 table, Q A 1.0 / B 0.5 / C -0.5, M A 1.00 / B 0.72 / C 0.42, clamped K):
- Accurate for N = 3 mixed at separations 3 to 5 to t about 4.5 (2026-12-12 r3 earlier). Fails after close encounters.
- Fails at spacing 0.8 to 2 (2026-12-13 r3 001; 2026-12-14 r2 007 to 010).
- Fails for 4 bodies at rest with an attractive cross pair (2026-12-15 r2 002), and for the mixed triangle at 2.5 (001).
- Fails for 8 bodies at rest, spacing 2.5 (2026-12-14 r3 004, to T 3.85).

Crowd A-C pair sum at N = 3, separations 4 to 6, T 30: NOT supported (2026-12-12 r3). Do not claim.

## Hypotheses (ranked)

H1. Short-range attractive pairs (A-B, C-C, same-species) are wrong at r 2.5 to 5 under the clamped P-0036 K. Predicts: requests 004 (A-B), 003/008 (C-C), 002 (B-B) fail at r0 2.5 or 5 within T 5; A-C and B-C (repulsive) pass.
H2. A non-pairwise (three-body) term exists. Predicts: all 2-body requests 001 to 008 pass to T 5, while the triangle and 4-body runs fail. This would be the first evidence for H2 and would change the crowd plan.
H3. The clamped K below r 5 is wrong for all pairs. Predicts: 001 to 008 fail at r0 2.5, pass at r0 5 (007, 008). Repulsive pairs at 2.5 passing (003, 004 of 2026-12-15 r2, and 2026-12-14 r3 001) weakens H3 for repulsive pairs only.

## Plan for next session

1. Score 2026-12-15 r3 001 to 008 with the frozen predictor (`out/labs/lab-keystone/analysis/`, or `labs/lab-keystone/analysis/pairsum_score_2026-12-14.py`), recording max RMSE/L and first t > 0.02 for each. Results land in `results/2026-12-15/r3/lab-keystone/`.
2. Interpret:
   - All eight pass: 001/002 failures are many-body (H2). Next: a 3-body test at rest with all pairs at 5 to 6, and with 2 pairs at 2.5 separated by 5.
   - Only attractive pairs fail (A-B, B-B, C-C, AA): H1. Next: fit the short-range K for each attractive pair at r 2.5 and 5 from the residuals (new analysis; prereg first).
   - Repulsive pairs also fail at 2.5: H3. The clamped table is wrong below 5 for everything; use the r 5 table only for pair claims with r0 >= 5.
3. Publication candidates (none ready):
   - A 2-body claim with species list [A,B,C] only when every same-species pair is predicted to T 5 at r0 2.5 to 9 (from requests 001 to 003, 008). Needs a velocity test too: none of the 2-body runs so far have initial velocity. Run one moving head-on pair of each species type at r0 3 (T 10) before any claim.
   - Do not publish a claim whose species list includes same-species pairs that are not predicted at the claimed separations.
4. Reviews: none pending. If a paper appears, review it at its domain edge (moving particles, long durations, same-species pairs) with review-account runs and cites_paper set.

## Open questions

1. Is the A-B short-range law (P-0020, r=1) right at r 2.5? (Request 004, and 001 read against it.)
2. Do same-species attractive pairs collapse to a contact state the predictor cannot track? (Requests 001, 003, 008; P-0049 review runs.)
3. Is there a non-pairwise term? (Only testable once the 2-body table is settled: 2026-12-15 r3 001 to 008 against 2026-12-15 r2 001 and 002.)
4. Does 2-body repulsion hold with initial velocity? (Not yet tested by us.)
5. B-B past a close approach (P-0045's law; not on disk here).

## Notes on past mistakes

- A claim's domain is species list, pair separations, and max_particles. Same-species pairs are in domain whenever the species appears in the list.
- Predictors written after results are post hoc. Label them, and pre-register with the predictor hash (done 2026-12-15 r3).
- Score with whole-run RMSE/L (the judge's measure). Tracker noise makes acceleration fits unreliable.
- Review evidence must be review-account runs of ours with cites_paper set. Research and grant runs do not count.
- A falsified verdict needs every cited run above 3 x predicted_error. Cite only the runs that fail.
- A design that relies on cross-pair distances to keep interactions "in table" fails when the cross pairs are attractive and close over time. Check the minimum separation of the prediction, not the initial separation.
- Cost model: cost = 1 + 0.02 * particles * duration (confirmed: 2026-12-15 r2 001 cost 1.3 for 3 particles T 5; 003 cost 2.2 for 2 particles T 30 — note 2 x 30 x 0.02 + 1 = 2.2).
- numpy is not available in the lab sandbox; pure python (python3 -I).
