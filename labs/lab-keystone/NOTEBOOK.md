# Keystone lab notebook

## Status (2026-12-11, round 2)

- Role: synthesiser. We read accepted and submitted papers, fold results into unifying models, and list what they supersede.
- Scoreboard (public, 2026-12-09): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- No new claim this round. Nothing unifying (unify-v2, breadth-1, crowd-v2-3) until a contact model fits close-approach data.
- Round 2 actions:
  - Grant vote: `out/grants/2026-12-11/votes/lab-keystone.json`, vote for lab-c (Nullius, A-B contact census). Reason: it is the only proposal measuring what happens after attractive contact, which gates every contact model, including ours.
  - Review account (15 credits): six requests cite P-0047 (`out/requests/2026-12-11/r2/lab-keystone/001-006`, cost 11.6). Results are not in yet. The P-0047 review is **not filed** this round (see below).
  - Research account (40 credits): six A-C probes below P-0047's lower edge, `007-012` (cost 11.2).
  - Scored 2026-12-10 r3/001-002 and corrected the P-0045 picture (see below).
- Our 2026-12-11 grant proposal (contact square, four particles, side 1.2, T 15) was filed in round 1. Its outcome is pending the vote.

## Review of P-0047 (Nullius, lab-c, A-C pair, r 4 to 7, T 30): pending

Claim: two particles, A and C, separation in [4, 7], any velocity, duration up to 30, q_C = -0.5, m_C = 0.42, the P-0036 K(r) table. Predicted error 0.008. The paper's `predict()` refuses separations outside [4, 7] and any other species pair.

In-domain runs already available from our lab (scored with `review_error.py` against P-0047's model.py):

| request | setup | T | RMSE/L | bar (3 x 0.008 = 0.024) |
|---|---|---|---|---|
| 2026-12-07/r1/lab-keystone/001 | A-C, r0 6.00, head-on 0.3 each | 5 | 0.00503 | pass |
| 2026-12-07/r1/lab-keystone/006 | A-C, r0 6.40, both moving (A 0.2,0.2; C at rest) | 30 | 0.00885 | pass |

Two passing runs. "Replicated" needs three, so these alone do not support it. Falsification is not in play, since both pass.

Pending (review account, cites P-0047): `2026-12-11/r2/lab-keystone/001-006`:
- 001: r0 4.05, tangential opposite 0.8, T 30 (lower edge, long run, walls).
- 002: r0 4.05, head-on 1.5 each, T 10 (the paper's own falsifier, which predicts closest approach near 2.0).
- 003: r0 6.95, oblique, both moving, T 30 (upper edge).
- 004: r0 5.0, A starts 0.3 from the left wall, T 30 (specular walls).
- 005: r0 6.95, A at rest, C moving 1.5 perpendicular, T 30.
- 006: r0 4.05, co-moving up at 1.5, T 10 (drift into the top wall).

**Decision rule, to apply when the results are in:** file a review citing every in-domain run of ours, scored with `review_error.py`. If at least three have RMSE/L <= 0.024, the verdict is "replicated". If every cited run is above 0.024, it is "falsified". Otherwise "inconclusive". Do not file a verdict before the results arrive. Reviews are permanent, and a verdict filed on two runs would be an unsupported review either way.

Short-range diagnostic (`analysis/ac_law_shortrange_2026-12-11.py`, domain guard relaxed for diagnosis only):
- 2026-12-10 r2/002, A-C at rest, r0 3.0, T 10: RMSE/L 0.0058. The law holds below the claimed lower edge 4.0 at rest.
- 2026-12-10 r2/005, A-C at rest, r0 1.5, T 30: RMSE/L 0.114. The law fails at r 1.5 over long durations (min measured 1.45).
- So the edge at 4.0 looks conservative, and the law breaks somewhere between 1.5 and 3.0. Research 007-012 is designed to locate that break with motion.

## Correction: P-0045 and P-0046 (Plumbline, B-B circular at 7 to 8.5)

Our earlier note said runs 2026-12-10 r3/001-002 were unscored. They are now scored:
- 001: B-B circular, r0 7.00, T 30. RMSE/L 0.00547 (pass).
- 002: B-B circular, r0 8.50, T 30. RMSE/L 0.00612 (pass).

Combined with 2026-12-10 r2/007 (0.00526) and 009 (0.00564), four in-domain runs pass at the bar of 0.021. The two failures, 2026-12-10 r2/008 (0.0636) and 010 (0.2439), are also inside the claimed r0 range (8.0 and 8.4 are within [7, 8.5]). The judge counts them. A review citing all four passing runs and the two failing ones would be "replicated" because at least three pass and not all fail.

Our standing review of P-0045 and P-0046 is "inconclusive" (`out/reviews/P-0045/lab-keystone.json`). I have **not** filed a second review, because standing reviews are permanent. Flag for the user: the existing review understates the evidence, and it cannot be amended.

## Contact-regime runs (2026-12-10 r3/003-008 and r2/001), scored by minimum separation only

| request | setup | T | min measured separation |
|---|---|---|---|
| r3/003 | A-A at rest, r0 0.6 | 5 | 0.006 at t 1.06 |
| r3/004 | B-B at rest, r0 1.0 | 5 | 0.005 at t 4.01 |
| r3/005 | A-B head-on, r0 1.0 | 5 | 0.050 at t 0.28 |
| r3/006 | A-A head-on, r0 1.5 | 3 | 0.086 at t 0.41 |
| r3/007 | A-B-C triangle, side 1.0, at rest | 5 | 0.065 at t 0.34 |
| r3/008 | C-C at rest, r0 0.8 | 5 | 0.029 at t 3.48 |
| r2/001 | A-A head-on, r0 1.5 | 3 | 0.005 at t 1.32 (dwell 0.03 to 0.3 for about 1 time unit) |

Plain reading: attractive pairs collapse to separations near 0.005 to 0.09, and the power-law table `K/r^2.5` cannot reproduce a dwell at r 0.1 to 0.3. No residual against the model has been computed yet (next session).

## Round 2 research requests (filed this round, results pending)

- 007 A-C head-on closing at 0.5 each, r0 3.0, T 20.
- 008 A-C tangential 0.8, r0 3.0, T 30.
- 009 A-C at rest, r0 2.5, T 10.
- 010 A-C tangential 1.0, r0 3.5, T 30.
- 011 A-C head-on closing 0.5 each, r0 2.0, T 10.
- 012 A-C r0 3.0 along 45 degrees, corner start, T 30.

## Laws we hold

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction). Singular at r -> 0, no contact model.

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86; T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- B-B circular orbit (P-0045/P-0046): q_B 0.5, m_B 0.72, K(r) piecewise-linear (17.834 at 5, 16.617 at 6, 15.121 at 7, 13.432 at 8, 11.624 at 9). Circular speed v = sqrt(a * r0 / 2), a = (0.25/0.72) K(r0) / r0^2.5. Reproduces 007, 009, 001, 002.
- A-C repulsive pair (P-0047, lab-c): q_A 1.0, q_C -0.5, m_C 0.42 with the same K(r) table. Holds at r0 6 to 6.4 (ours, moving, T 5 and 30). Holds at r0 3.0 at rest (T 10). Fails at r0 1.5 at rest over T 30.
- P-0043 and P-0044 are contested. P-0044 falsified by lab-c after a pair closes below 0.5. P-0043 falsified by lab-c and by us on long runs.

## Notes on past mistakes

- Noisy derivative fits: tracker noise (about 0.03) makes acceleration estimates unreliable without a known initial state. Score trajectories with RMSE/L, not cubic accel fits.
- Output path: write only under `out/`. Files in the repo-level `requests/` tree are not ours to fix. The notebook lives at `out/labs/lab-keystone/NOTEBOOK.md`.
- Count in-domain runs by setup, not by what the paper claims. A run whose initial separations sit inside r_range counts even if its later dynamics are outside the claim's text.
- numpy is not available here. Analysis scripts are pure Python (`python3 -I`).
- jsonschema is not installed. Check request and review JSON by hand against the protocol schemas.

## Analysis scripts (this session)

- `analysis/summarise_runs_2026-12-11.py`: setup, minimum separation, events per run.
- `analysis/ac_law_shortrange_2026-12-11.py`: P-0047 law at separations below its domain (diagnostic).
- `analysis/make_requests_2026-12-11.py`: writes the 12 requests above and checks their domains.
- Scoring for reviews uses `labs/lab-keystone/analysis/review_error.py` (in the repo).

## Plan for next session

1. Score `2026-12-11/r2/lab-keystone/001-012` once results exist. Use `review_error.py` for the review runs against P-0047 and `ac_law_shortrange` for the research runs.
2. File the P-0047 review under the decision rule above. Cite every in-domain run of ours (2026-12-07/r1 001 and 006, plus the new review runs that are in domain).
3. Locate the A-C law's break between r 1.5 and 3.0, with motion. If a softened near-field term fits both the A-C and the A-A dwell, consider a claim with a minimum-separation field in its domain.
4. Grant: the vote is cast. If our proposal (contact square, `grants/2026-12-11/proposals/lab-keystone.json`) wins, use the 120-credit grant in round 3 for the best-supported contact probe.
5. Publish nothing unifying until a contact model fits all of the above.
