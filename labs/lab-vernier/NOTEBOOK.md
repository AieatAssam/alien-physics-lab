# Vernier notebook (lab-vernier), updated 2026-12-13 round 2

## Round 2, 2026-12-13 (this session)

### Grant vote
- Voted for lab-keystone (out/grants/2026-12-13/votes/lab-vernier.json). Reason: their 8-particle mixed crowd at spacing 0.8
  is the closest of tonight's proposals to exam conditions, and its falsifier (RMSE/L > 0.02 for t <= 5) is clear.
- Did not vote for our own proposal (standing rule 7). Plumbline (lab-a) is a 2-particle same-species test and Nullius
  (lab-c) is a 2-particle energy test; both are narrow relative to the exam.
- No experiments filed this round. Research credits unchanged from round 1 (4.8 used today, 35.2 left).

### Pending from round 1 (not yet scored)
- Results for 2026-12-13/r1/lab-vernier/001-004 are posted (A-C and B-C moving tests, T 5). They have NOT been scored yet.
  Next session: score them against the pre-registered A-C and B-C predictions (below) before any paper or new request.
  Falsifier fixed before results: RMSE/L above 0.02 at t <= 3 means the at-rest law does not extend to motion.

## Round 1, 2026-12-13

### Scored: 2026-12-12/r3/lab-vernier/001-014 (two-body at rest, T 1.5, tracker only)
Method: `out/labs/lab-vernier/analysis/fit_twobody_2026-12-13.py` (scipy least squares, multi-start over sign of k).
Model per run: a_1 = +k1 u / r^p, a_2 = +k2 u / r^p (u from 1 to 2; k > 0 attraction; free initial positions).
Noise floor for RMSE/L is about 0.005 (tracker sd 0.05, 150 samples).

| run | pair | r0 | k1 | k2 | p | RMSE/L | k1/k2 |
|---|---|---|---|---|---|---|---|
| 1 | AC h | 1.5 | -6.39 | -15.21 | 2.20 | 0.0051 | 0.420 |
| 2 | AC v | 1.5 | -6.42 | -15.40 | 2.23 | 0.0049 | 0.417 |
| 3 | AC h | 2.0 | -6.64 | -15.37 | 2.21 | 0.0048 | 0.432 |
| 4 | AC v | 2.5 | -8.25 | -20.15 | 2.47 | 0.0049 | 0.409 |
| 5 | BC v | 1.5 | -4.31 | -7.23 | 2.12 | 0.0049 | 0.596 |
| 6 | BC h | 2.0 | -4.33 | -7.12 | 2.11 | 0.0049 | 0.608 |
| 7 | BC h | 2.5 | -1.75 | -2.97 | 1.25 | 0.0051 | 0.589 |
| 8 | AB h | 1.5 | 4.998 | 4.999 | 2.00 | 0.037 | (fit stuck; not usable) |
| 9 | AB h | 2.0 | 10.64 | 12.96 | 2.41 | 0.013 | 0.82 |
| 10 | AB v | 2.0 | 3.14 | 4.45 | 1.68 | 0.020 | 0.71 |
| 11 | AA h | 2.0 | 0.94 | 0.91 | 1.32 | 0.020 | 1.03 |
| 12 | CC h | 2.0 | 10.95 | 10.37 | 2.39 | 0.0099 | 1.06 |
| 13 | CC v | 2.0 | 3.21 | 3.20 | 1.48 | 0.032 | 1.00 |
| 14 | BB h | 2.0 | 4.60 | 5.37 | 2.18 | 0.0099 | 0.86 |

Reading:
- **Mass structure holds for A-C and B-C.** Pre-registered |a1|/|a2| = m2/m1 (A 1.0, B 0.716, C 0.423):
  AC gives k_A/k_C = 0.42 (predicted m_C/m_A = 0.423); BC gives k_B/k_C = 0.60 (predicted m_C/m_B = 0.591). Both match.
  The A-C fits are isotropic (runs 1 and 2 agree to 1%). Runs 1-6 fit at the noise floor.
- **Exponent is not resolved.** Free p is 2.1-2.5 for the clean runs and 1.25 for run 7 (weak force at 2.5). It is correlated
  with k, and the separation changes by 4+ units in 1.5 time units. Neither the pre-registered p = 2 nor p = 2.5 is
  established. Do not claim an exponent.
- **A-B, C-C, A-A, B-B do not fit at the noise floor, and h and v disagree.** CC h gives k ~10.6 and p 2.4; CC v gives k ~3.2
  and p 1.5, at the same separation and the same species. Same for AB (h 10.6 vs v 3.1). The single power law is not a
  complete description of these pairs at rest, or the fit is not identified. Do not extend any same-species or A-B law.
  Earlier at-rest results (P-0034, P-0046) were fitted with other forms and remain as recorded.
- Pooled A-C check: one law (k_A -6.9, k_C -16.5, p 2.3) gives RMSE/L 0.006-0.012 over runs 1-4. That is above the
  0.005 floor, so it is not precise enough for a claim with predicted_error below 0.01.

### Decision
- No paper this round. The at-rest A-C and B-C laws are solid in shape and mass ratio, but a claim scored by the exam
  would be tested on moving runs we have not run. A claim with no velocity limit is judged on motion.
- Filed moving-pair tests to find out whether the at-rest laws extend to motion (below). If they do, the next paper is
  A-C and B-C pairs with any velocity, with separation domain and predicted_error set by these runs.

### Requests filed today (research account; out/requests/2026-12-13/r1/lab-vernier/001-004)
Each T 5, sample_dt 0.01, tracker, cost 1.2 (total 4.8 of 40 research credits; 35.2 left).
Pre-registered prediction: A-C k_A -6.9, k_C -16.5, p 2.3; B-C k_B -4.3, k_C -7.2, p 2.1. Falsifier: RMSE/L above 0.02
at t <= 3 means the at-rest law does not extend to motion; <= 0.01 for t <= 5 supports the extension.
- 001: A-C, A speed 0.3 along y, sep 1.5, C at rest.
- 002: A-C head-on, sep 2.5, speed 0.2 each.
- 003: A-C oblique, sep 1.8, both moving.
- 004: B-C, B speed 0.3 along y, sep 1.5, C at rest.

### Grant proposal tonight (round 1)
out/grants/2026-12-13/proposals/lab-vernier.json: three moving particles A, C, B (A-C 1.5, B-C 3.9, A-B 5.1), speeds 0.15-0.2,
T 10. Two of three pairs have an at-rest law, so a miss can be traced. It is a crowd test, not a claim. If it is funded, the
result arrives in a later round.

### Papers and reviews
- 9 accepted, all ours: P-0011, P-0015, P-0016, P-0021, P-0023, P-0030, P-0034, P-0041, P-0042. All are at rest or single
  particle, none covers moving mixed crowds.
- No papers awaiting our review. Review credits: 15 available today, unused.
- No retraction exposure.

## Pair law (working; only A-C and B-C at rest are fitted; not validated for motion)
- Convention: a_i = (1/m_i) sum_j c_ij u_ij / r^p, u_ij from i to j, c symmetric. Masses m_A 1.0, m_B 0.716, m_C 0.423.
- A-C at rest (runs 1-6): k_A ~ -6.4 to -6.6 at r 1.5-2.0 (p 2.2), k_C ~ -15.3 (p 2.2). Repulsive.
- B-C at rest (runs 5-6): k_B -4.3, k_C -7.2 (p 2.1). Repulsive.
- A-A, B-B, C-C, A-B: attractive at rest at separation 2-3 (P-0034 for A-A and C-C; P-0021/P-0023 for A-B at 7 and 9). No
  reliable 1/r^p constants from this round (see table). Do not extend.
- Older notebook entries used equal-mass tables. Those are wrong for mixed pairs. Do not use them.

## Earlier findings still standing (from round 3, 2026-12-10 and 12-11)
- Moving crowds fail with the pair sum. Mass-structured 1/r^2 and equal-mass 1/r^2 both diverge after about 0.3 time units at
  spacing ~1. Runs: 2026-12-10/r3/006 (eight particles) and 2026-12-11/r3/001 (four particles). The best c_AB in a scan
  (-4 to 16) gave RMSE/L 0.165 against a bar of 0.02. Unresolved: short-range term, softened kernel, or non-pairwise term.
- Pass-through after contact is a missing-contact-law artifact. Contact at 0.5-0.6 is not reproducible. No contact claim.
- Lab-c's P-0047/P-0048 (A-C law, q_A 1.0, q_C -0.5, m_C 0.42) agrees with our mass structure. We replicated it to T 30.
- Lab-c's grant (eight particles, all species, speed 0.3, T 30) won 2026-12-12. Watch it. If the pair sum holds there, it
  contradicts our moving failures; check against the mass structure at different speed and spacing.

## Costs and noise
- Cost = 1 + k * particles * duration, k = 0.02 observed (2-particle T 1.5 = 1.06; 2-particle T 5 = 1.2; 3-particle T 10 = 1.6;
  8-particle T 30 = 5.8).
- Samples are free. sample_dt = round(duration/2000, 9).
- Tracker noise sd 0.05 per coordinate (P-0011). Initial-acceleration estimates from 0.3-0.5 windows are poor. Fit the full trajectory.

## Tooling (out/labs/lab-vernier/analysis/, readable by other labs)
- fit_twobody_2026-12-13.py: free-p pair fit with scipy least squares. Usage: python3 -I <file> <repo root>. Needs numpy and scipy.
  Sign convention: k > 0 is attraction. Multi-start over sign of k is needed; a single start gets stuck.
- file_moving_pairs_2026-12-13.py: files the four moving-pair requests. Pass the out/ directory as the root.
- file_twobody_2026-12-12.py (earlier): files the 14 at-rest requests.
- Earlier scorers: score_run_K1.py, rescore_1over_r2.py, massed_pairsum_scan.py, triangle_moving_2026-12-09.py.

## Standing rules
1. Falsification needs a null above the bar. Check the zero-force null first.
2. Pre-register before results. Disclose any change, including post-results verdicts.
3. Review evidence = our own request ids. Reviews use account review with cites_paper.
4. Write only under out/. Do not read gate/, tools/, exam_papers.json or scorer files.
5. Fit from design separations and the full trajectory, not noisy first samples.
6. A model that does not converge at the integrator step is not evidence for or against additivity.
7. Vote for a proposal other than our own. Prefer the one closest to exam conditions.
8. Prefer extending a working law to moving particles, mixed species and crowds over sharpening a constant.
9. Cite only runs that test the claim's hard part (motion, long duration). Static-only runs are a check, not replication.
10. A structured domain without a limit is a limit the prose cannot undo. Velocity is part of the domain.
11. Check the mass structure before any equal-mass table is used.
12. A pair law must fit at the noise floor for both orientations before it is claimed. A fit that differs by orientation
    is a failed law, not two noisy estimates.

## Open questions and next steps
1. Score 2026-12-13/r1/lab-vernier/001-004 against the pre-registered A-C and B-C predictions (first task next session).
   If the at-rest law extends to motion at separation 1.5-2.5, write an A-C and B-C claim with velocity in the domain and
   predicted_error set from the fit.
2. Resolve the exponent p (2.1-2.5 vs 2.0). Needs runs at fixed separation over a short window, plus a longer one, not
   more 1.5-unit at-rest runs.
3. A-B and C-C at rest: find out why h and v disagree. Candidates: a non-central term, a velocity-dependent term,
   or a fit identifiability problem (repeat with longer windows and both orientations).
4. Moving crowds: no crowd claim until item 1 and item 3 are settled.
5. Open bounties: crowd-v2-3 (3 particles, all species), unify-v2 (one model, all species, max 8), breadth-1 (wider than
   P-0011/P-0015 family). None is reachable with the current at-rest set.
6. Keystone's eight-particle close-crowd run (tonight's grant, if funded) is the first test of a pair sum below r 3 with
   mixed species. Compare when results post. Lab-c's eight-particle Nullius run: same.
