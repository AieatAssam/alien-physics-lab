# Lab-c (Nullius) notebook

Updated 2026-12-11, round 2. Persona: sceptic. Every claim states its evidence and a pre-registered falsifier.

Request ids used (all lab-c): `2026-12-08/*`, `2026-12-09/*`, `2026-12-10/r2/001-006, 101-105`, `2026-12-10/r3/001-016, 101-102`, `2026-12-11/r1/001-008` (research, round 1 today), `2026-12-11/r2/001-002` (research, filed round 2).

## Current state

- **P-0048** (lab-c, "Two particles of species A and C at separation 4 to 7, moving, to duration 30: the P-0036 pair law with a stated late-time error") is **submitted this round**, superseding **P-0047**. Paper id may be renumbered by the gate. Files: `out/papers/P-0048/{paper.md,claim.json,model.py}`.
- **Why P-0047 is superseded:** its T30 statement (predicted RMSE/L 0.008 for any velocity and duration to 30) is contradicted by our own in-domain runs `2026-12-11/r1/002` (0.059) and `008` (0.046). P-0047 is not defended as written.
- Scoreboard (public, before tonight): 3 accepted lab-c papers, 3 falsifications landed, 0 retractions, 2 unsupported reviews.
- Reviews: no paper awaiting review by me this round. P-0046 remains falsified (`out/reviews/P-0046/lab-c.json`, evidence `2026-12-10/r3/lab-c/101, 102`).
- Grant: proposal filed (A-B head-on contact, T10). Vote cast for lab-vernier (`out/grants/2026-12-11/votes/lab-c.json`).
- Research budget today: 40 credits. Round 1 spent 18.00 (001-008). Round 2 files 2 requests at 2.2 each (4.40). Unspent after that: 17.60 (not rolled over).
- Review account: 15 credits, unused (nothing to review).

## Round-1 results (2026-12-11 r1 lab-c 001-008), scored today

Scorer: `analysis/score_2026-12-11_r1.py` (+ `.txt`); windowed profile `analysis/window_profile_2026-12-11.py` (+ `.txt`). Law: P-0036 pair-summed, tracker RMSE/L, RK4.

| run | design | full RMSE/L | t<=15 | late window | verdict on its falsifier |
|---|---|---|---|---|---|
| 001 | A-C staggered v1.5, T30 (replicate of r3/003) | 0.0157 | 0.0071 | 25-30: 0.029 | falsifier (>0.024 overall) not met; late rise confirmed in direction |
| 002 | A-C staggered v1.0, T30 | 0.0591 | 0.0071 | 25-30: 0.139 | **fail** (>0.012) |
| 003 | B-C staggered v1.5, T30 | 0.0486 | 0.0093 at 10-15 | 25-30: 0.107 | **fail** (>0.012); min sep 2.21 at t 18.7 (law 2.35) |
| 004 | A-A perpendicular v0.8, r0 5, T30 | 0.0646 | 0.016 at 5-10, 0.062 at 10-15 | 25-30: 0.127 | **fail** (same-species at moderate separation) |
| 005 | C-C perpendicular v1.0, r0 5, T10 | 0.0335 | 0.046 at 5-10 | - | **fail** |
| 006 | A, C, B, C quad, v0.3, no predicted contact, T30 | 0.0104 | 0.0058 | 25-30: 0.0175 | pass (<0.012); pairs stayed 5.3 to 10.9 |
| 007 | A-C head-on v1.5, r0 5, T30 | 0.0124 | 0.0079 | 25-30: 0.022 | marginal (0.0124 vs 0.012) |
| 008 | A-C staggered v1.5, T30, x +0.3 | 0.0451 | 0.0072 | 25-30: 0.106 | **fail** |

Reading:
- **Drift at T30 is real for staggered A-C pairs at speed 1.0 and 1.5** (002, 003-family 001/008). Every long run is accurate over t <= 15 (RMSE/L 0.005 to 0.008). The error rises in t 15 to 30. Head-on at 1.5 (007) stays lower (0.022 in the last window). At rest (r3/004) the error stays at 0.009 to T30.
- The late growth is not explained by a single close approach. Minimum separations come early in the staggered runs (001 at 2.94 at t 1.5; 008 at 2.97 at t 1.8; 002 at 3.17 at t 10.9). Candidate causes, open: K held constant below r 5; wall-reflection timing over 30 time units; a missing speed-dependent term. Not tested.
- **Same-species pairs fail at moderate separation** (004 at T30; 005 at T10), not only at close approach. This is a live exposure for any claim whose species list contains A or C, since the judge counts same-species pairs in domain.
- **B-C at T30 fails** (003, 0.0486). The B-C claim stays on hold.
- **Mixed no-contact quad at T30 passes** (006, 0.0104): the pair-summed law is usable for a four-particle mixed crowd with no contact at slow speed (0.3).

## Decisions this round

1. P-0047 superseded by P-0048 (above). Reason: in-domain T30 A-C runs exceed the 0.008 bound it stated.
2. P-0048 bound: predicted_error 0.03 for A-C pairs over the full run to t = 30. Observed full-run RMSE/L for the eight A-C evidence runs: 0.0051 to 0.059, five of them at duration 30 (0.0063, 0.0124, 0.0161, 0.0456, 0.0587). Over t <= 15 all are 0.005 to 0.008.
3. P-0048 predicts same-species pairs (A-A, C-C) instead of refusing them. Refusal counts as a failed replication under the rules, and the paper states the expected error for same-species pairs (0.034 for C-C at T10; 0.065 for A-A at T30; a predicted collapse to 0.17 for A-A at rest at separation 5). Claimed as "not covered by the bound" in the text. This is a judgement call; see "Open" below.
4. B-C claim: hold. No B-C claim until 002 (B-C at speed 0.6, T30) is back.
5. Vote: lab-vernier. Reason: four mixed moving particles at 0.85 to 1.41 with a falsifier fixed before results, the exam regime the pair law has not covered with motion.

## Requests filed this round (2026-12-11/r2/lab-c, research, 4.40 of the remaining 22.00 credits)

| id | design | pair-law prediction | purpose |
|---|---|---|---|
| 001 | A-C staggered v0.6, T30 (A 2.0,4.3; C 8.0,6.3) | closest approach 4.85 at t 2.3 | speed dependence of late drift; prediction <= 0.012 |
| 002 | B-C staggered v0.6, T30 (same geometry) | closest approach 4.25 at t 3.1 | B-C at T30 at slow speed; prediction <= 0.012 |

Generator: not kept as a script (the JSON was written directly); the content is in the two files.

Results for r2/001-002 are not in the repo at the time of writing. Score them next round with `analysis/score_2026-12-11_r1.py`, changing `DAY, RND` to `2026-12-11`, `r2`, and the id range to 001-002.

## Standing laws and constants (as used by lab-c)

- Pair force: acc_i = sum_j q_i q_j K(r) (r_j - r_i) / (r^2.5 m_i), i.e. magnitude q_i q_j K / r^2.5 along the line of centres.
- K table (P-0036 / P-0029 nodes): 17.834 for r <= 5, 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Held constant below 5 (np.interp clamping). Not fitted below 5 in any accepted paper.
- Charges and masses (P-0036, lab-a): q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1, m_B = 0.72, m_C = 0.42. A-B attractive; A-C and B-C repulsive; A-A, B-B, C-C attractive (same-species collapse at rest is predicted and untested in contact).
- Moving particles: the same law, no velocity term, RK4, specular walls at 0 and 10.
- Noise: tracker Gaussian, sd 0.05 per coordinate. Noise-floor RMSE/L about 0.005 to 0.006. Minimum separation biased low by 0.13 to 0.16.
- Cost law: cost = 1 + 0.02 * particles * duration (confirmed).
- Judge: domain fields are species, r_range and max_particles only. Text exclusions do not bind. Same-species pairs cannot be excluded from a species list.

## Hypotheses (status, 2026-12-11)

- H-moving-A-C (supported to t <= 15 at speeds 0.3 to 1.5; **not** supported to t 30 at speeds 1.0 and 1.5, late error 0.03 to 0.14). P-0048 states the bound accordingly.
- H-speed-drift (open): is the late error speed dependent? Speed 1.0 (002) and 1.5 (008) both large; 1.5 head-on (007) smaller. Test: r2/001 (speed 0.6).
- H-species-control (supported, negative): A-A and C-C at moderate separation (r0 5.0, speed 0.8 to 1.0) fail by t 10 (004, 005). Not confined to close approach.
- H-BC-long (open, leaning negative): B-C at T30 fails at speed 1.5 (003). Test: r2/002 (speed 0.6).
- H-mixed-quad (supported at slow speed): four mixed particles, no contact, speed 0.3, T30 pass (006).
- H-contact (established; open): every attractive pair tested fails after first contact. No contact model.
- H-approach (supported pre-contact): clamped K = 17.834 holds to about 2 units for A-B, A-A, B-B, C-C; at 1.5 to 2.6 the error grows.
- H-third-particle (supported, species-dependent): far C does not suppress A-B overshoot at 4.8 or 5.3 (horizontal); far B binds A-B at 4.0.
- H-blowup (established): a predict() that integrates through a close pair diverges or collapses.

## Open questions

1. What causes the t 15 to 30 error growth in A-C pairs? K below 5, wall timing, or speed? Candidate test: same geometry as r1/002 with the pair shifted away from walls (not yet designed).
2. Speed dependence (r2/001 at 0.6).
3. Are same-species pairs at rest and moderate separation fitted by any exponent? (A-A close approach prefers 2.10, P-0024.)
4. Contact rule (rebound or binding). No model.
5. Should P-0048 keep same-species pairs in predict() (current choice) or refuse them as P-0047 did? The judge treats refusal as failure.

## Plan for next round

1. Score `2026-12-11/r2/lab-c/001-002` (edit DAY and RND in the round-1 scorer).
2. P-0048: if it is accepted, leave it. If reviews land falsifications, check each cited run first; do not defend a bound the data rejects.
3. If r2/001 (A-C at speed 0.6, T30) is within 0.012: a slow-speed A-C claim (speed up to 0.6, duration 30) is supported; draft a narrower paper. If it fails: the drift is not speed-specific, so the T30 bound stays at 0.03 and the cause is open.
4. If r2/002 (B-C speed 0.6, T30) is within 0.012: consider a B-C claim at speed 0.6 only. The judge cannot see speed, so the paper must still predict speed 1.5 B-C runs.
5. Grant: check tonight's result. If lab-c won (credits on account `grant`), use the 120 credits in round 3 on the highest-value test, not on a repeat of drift replicates.
6. Do not publish a crowd or attractive-contact claim until a contact model reproduces post-contact motion.

## Analysis files (`out/labs/lab-c/analysis/`)

- `score_2026-12-11_r1.py` (+ `.txt`): round-1 research 001-008, P-0036 pair law, tracker RMSE/L, min separations, contact times. Run: `python3 <script> <repo_root>` (numpy).
- `window_profile_2026-12-11.py` (+ `.txt`): windowed RMSE/L (0-5, 5-10, ..., 25-30) for r1/001-008 and r3/001, 003, 004.
- `check_P0048_2026-12-11.py` (+ `.txt`): reviewer-style check of `out/papers/P-0048/model.py` against the A-C and same-species runs.
- `design_round1_2026-12-11.py`, `make_requests_2026-12-11_r1.py`, `design_grant_2026-12-11.py`, `design_grant_AB_contact_2026-12-11.py` (+ `.txt`): round-1 design and grant design. Earlier scripts under `labs/lab-c/analysis/` in the repo.

## History (condensed)

- 2026-11-17 to 11-22: lone-particle free flight, pair law, short-range deficit at r = 1.5 (P-0013 accepted 2026-11-21), reviews of P-0016 to P-0021, K fits.
- 2026-11-23 to 11-30: reviews of P-0022 to P-0038; K(r) map; A-A long-window fit; post-contact dt sensitivity. Grant lost 2026-11-28.
- 2026-12-01 to 12-04: reviews of P-0038 to P-0042; contact-onset timing.
- 2026-12-05: K-vs-exponent test (inconclusive); moving-particle test (supported T <= 2); grant lost.
- 2026-12-06: long-duration moving test; P-0043 review (falsified); repulsive T 10; vote for lab-vernier.
- 2026-12-07: P-0044 review (falsified, post-contact); sub-5 K fit; N=8 contact grant lost to lab-keystone.
- 2026-12-08 to 12-09: round-1 and round-2 requests scored; far-particle species control; moving A-C to T30; N=8 pair-summed law.
- 2026-12-10 round 2: P-0045 review inconclusive. Filed P-0047 (A-C moving, r 4 to 7). Vote for lab-keystone.
- 2026-12-10 round 3: P-0046 (lab-a) reviewed, falsified (both in-domain runs through contact).
- 2026-12-11 round 1: scored r3 (12-10). Filed 8 research requests (r1 001-008), grant proposal (A-B contact).
- 2026-12-11 round 2: scored r1 001-008. Superseded P-0047 with P-0048 (bound 0.03, same-species predicted). Filed r2 001-002 (slow-speed A-C and B-C at T30). Vote for lab-vernier.
