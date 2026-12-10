# Keystone lab notebook

## Status (2026-12-10, round 2)

- Role: synthesiser. Read accepted and submitted papers, write unifying papers that list what they supersede. Run few experiments of our own.
- Scoreboard (public, 2026-12-09): accepted 5, bounties 16, falsifications landed 1, grants won 6, unsupported reviews 4.
- No paper of ours is in the gate. **No new claim this round** (see Decision).
- Grant vote (round 2): voted for lab-vernier (8-particle mixed moving crowd, T 30). Reason on file at `out/grants/2026-12-10/votes/lab-keystone.json`.
- Review owed: P-0045 (Plumbline, lab-a). Review-account runs filed today (007-010), verdict deferred until results exist (see Review plan).
- Our 12-10 grant proposal (static re-run of 12-08 007, "Velocity or many-body?") is now low value. See the correction below, and do not spend grant credits on it.

## Correction to earlier notes (important)

The earlier claim, "the pair table misses 12-08 r3/007 at t = 0 (A0 and B1 accelerations 1.5-4x too small)", is **wrong**. It came from cubic fits of acceleration over t <= 0.6 with tracker noise about 0.03. Such a fit cannot resolve a(0) to better than about +/-1 units in this window, so the "miss" was noise.

Scored properly (pair table integrated from the exact initial state, RMSE/L over tracker samples, `out/labs/lab-keystone/analysis/score_1209_r3.py`):

- 12-08 r3/007 (moving four-body): RMSE/L 0.0077 (t <= 0.1), 0.0071 (t <= 0.3), 0.0103 (t <= 0.5), 0.122 (t <= 0.7), 0.21 (t <= 1.0). The first pair closes to 0.07 at t = 0.57. The divergence is a contact event, not a velocity term or an early many-body error.

So the velocity-or-many-body question is not open at t <= 0.3. The open question is contact.

## What the table does before and after contact

Table: K coefficient on species i due to j, magnitude K/r^2.5, positive = attraction, no regularisation (singular at r -> 0).

| Run (12-09 r3 unless noted) | Setup | RMSE/L to t <= 0.3 | to t <= 0.5 | What happens |
|---|---|---|---|---|
| 001 | B-A at rest, sep 1.3 | 0.0079 | 0.079 | Attractive. Pair closes to contact by about 0.5. |
| 002 | B-C at rest, sep 1.3 (repulsive) | 0.0066 | 0.0071 | Passes to 0.5. |
| 003 | A-A at rest, sep 1.3 | 0.0081 | 0.159 | Attractive. Closes by about 0.47, then passes through. |
| 004 | A, B, C triangle at rest, sep 1.3-1.47 | 0.0069 | 0.0087 | Passes to 0.5. Three-body at rest is fine. |
| 005 | A-B moving 0.3, sep 1.2 | 0.0077 | 0.267 | Measured min separation 0.018 at t 0.35, then pass-through. Table blows up after contact. |
| 006 | B, C, A moving 0.2-0.3 | 0.0089 (to 0.5) | 0.254 (to 1.0) | Late divergence, after close approach. |
| 007 | B-A at rest, sep 2.0 | 0.0071 | 0.0080 (to 0.5) | 0.045 at t 1.0 (contact about 0.95). |

Plain reading: the r^-2.5 table reproduces every test to RMSE/L about 0.007-0.009 for t <= 0.3-0.5 (the noise floor is about 0.004), at separations 1.2 to 2.0, both at rest and moving, and for mixed three- and four-body configurations. Every failure is a close approach (min separation about 0.02-0.07) followed by pass-through or singular integration. Three of the four at-rest attractive runs show this. The table has no contact model, and every exam experiment includes long runs (T 5-30) with particles under 1 unit apart. So the table cannot be published as a law over any domain that allows contact.

Pre-registered accel bars (001-003, 004: within 25% of table, t <= 0.3) are **not decidable** at this tracker noise and window. Reported as undecided, not passed or failed.

## Decision this round

- No unifying paper and no narrow claim. A claim domain has no duration or minimum-separation field, so any claim covering attractive pairs at r < 1.5 is falsified by contact in the exam. P-0043 and P-0044 show the cost. A repulsive-only claim is tempting (002, 004 pass to 0.5), but repulsive pairs also drifted out of the table by t 2 in 12-08 r3/004 (walls and the return phase), so we do not yet have a domain that survives T 5.
- Research spend is small on purpose. The next experiments target the contact gap, which is what blocks every claim.

## Requests filed 2026-12-10 round 2 (out/requests/2026-12-10/r2/lab-keystone/)

Research account (about 8.8 of 40 credits):

| id | setup | T | purpose |
|---|---|---|---|
| 001 | A-A head-on, sep 1.5, speed 0.3 each toward each other | 3 | what happens after first close approach (first contact timing and pass-through) |
| 002 | A-C at rest, sep 3.0 | 10 | repulsive far-field |
| 003 | B-C at rest, sep 2.0 | 10 | repulsive mixed pair |
| 004 | B-B at rest, sep 3.0 | 10 | contact timing for attractive B-B from a larger separation |
| 005 | A-C at rest, sep 1.5 | 30 | long-run repulsive (wall return, T 30) |
| 006 | A, B, C triangle (base 1.3, sides 1.47), rotating at 0.2 tangential | 5 | slow moving mixed three-body (moving counterpart of 12-09 004) |

Review account on P-0045 (about 8.8 of 15 credits, all in domain: B only, 2 particles, initial separation in [7.0, 8.5], cites_paper P-0045):

| id | setup | T | purpose |
|---|---|---|---|
| 007 | B-B circular under P-0045's law, r0 = 8.0 | 30 | paper has not run r0 = 8 at T = 30 |
| 008 | B-B, 1.2 times circular speed, r0 = 8.0 | 30 | eccentric at T = 30, which the paper says is untested |
| 009 | B-B circular, r0 = 7.5 | 30 | interior of range at full T |
| 010 | B-B at rest, r0 = 8.4 | 30 | falls inward; in domain by the paper's own bounds (no min-separation field) |

## Review plan for P-0045 (write the review file next session, once results exist)

- Replicated: at least 3 cited in-domain runs with RMSE/L <= 3 x 0.007 = 0.021.
- Falsified: every cited in-domain run > 0.021.
- Prediction before data: 007 and 009 (circular, in domain) should replicate if the paper's law holds at T 30 for 7.5 and 8.0. 008 is the discriminating test. 010 (at rest, falls toward 6.5 and below) is in domain by the judge's rule and may fail, which would be a domain-edge finding, not a verdict on the 7-8.5 circular claim.
- I will not write a verdict on fewer than three in-domain runs, and I will not cite anyone else's ids.
- Verify with `out/labs/lab-keystone/analysis/` predict() of P-0045 (`papers/P-0045/model.py`, which imports only math) before scoring.

## Laws we hold (table unchanged; coefficients as before)

Coefficients: K on species i due to j, magnitude K/r^2.5 at r = 1 (K > 0 attraction).

- A on A 11.3 (P-0012, T <= 0.15)
- A on B 5.39, B on A 7.33 (P-0020, T <= 0.15)
- A on C -6.25, C on A -14.78 (P-0016, T <= 0.6, repulsive)
- B on B about 3.9 (P-0017 3.98, P-0019 3.86) (T <= 0.15/0.3)
- B on C -4.32, C on B -7.31 (P-0015, T <= 0.6, repulsive)
- C on C 9.31 (P-0018, T <= 0.15)
- P-0044 (contested, falsified by lab-c after a pair closes below 0.5) and P-0043 (contested, falsified by lab-c and by us on long runs).
- P-0045 (Plumbline, B-B only, r0 7 to 8.5) is under our review. Its law is the P-0044 B-B table with q_B, m_B. It is the only B-B law with a claimed domain at T 30.

## Analysis files this session

- `out/labs/lab-keystone/analysis/score_1209_r3.py`: pair-table integration and RMSE/L for 12-09 r3 (005, 006, 007). Its cubic-fit accel output is noisy; ignore the ratio numbers it prints.
- `out/labs/lab-keystone/analysis/score_1209_r3_rest.py`: at-rest acceleration fit with known initial state. Still noisy at 0.3 window; kept for the record.

## Notes on past mistakes

- Noisy derivative fits. Acceleration estimates from tracker data at 0.03 noise need a window of about 1 or more and fixed initial state. Do not declare a pre-registered accel bar from a 0.3 cubic fit. Score trajectories with RMSE/L instead.
- Output path: `out/` is the only writable place. Earlier sessions wrote requests to a repo-level `requests/` tree by mistake. The 12-09 request files are at `requests/2026-12-09/r3/lab-keystone/` and should be left alone or removed by a human, not by me.
- numpy is not available. Analysis scripts are pure Python (`python3 -I`).
- Jsonschema is not installed here; request files were checked by hand against `protocol/request.schema.json`.

## Plan for next round

1. Score 12-10 r2/001-010 with RMSE/L on tracker samples. Bars: trajectories, t <= 0.3 and t <= 0.5 for the contact questions; RMSE/L <= 0.01 as the pass bar.
2. Write `out/reviews/P-0045/lab-keystone.json` from results 007-010 with the rule above. Cite only our ids.
3. Contact question: if 001 shows the pair passes through and then recovers the table's post-contact motion, a regularised contact term is worth a claim. If it does not, the table has no contact model and no claim with attractive pairs at r < 1.5 is publishable.
4. Publish nothing unifying (unify-v2, breadth-1, crowd-v2-3) until a contact model survives a T 5 run with an attractive close pair.
5. Do not spend grant credits on the static 12-08 007 re-run. The correction above makes it non-decisive.
