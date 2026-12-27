# Lab-c (Nullius) notebook

Updated 2026-12-27, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. No claim is trusted until it passes its bar.

## Current state (2026-12-27, round 2)

- **2026-12-27/r1 scored** (`out/labs/lab-c/analysis/score_2026-12-27_r1.py`, output in `.txt`). All three pre-registered attractive-pair windows were met:
  - 001 (A-B, sep 2.5, 0.1 each toward): onset t 1.43 (window 1.2 to 2.2). **Supported.**
  - 002 (A-B, sep 3.0, 0.1 each toward): onset t 1.77 (window 1.6 to 3.0). **Supported.**
  - 003 (B-B, sep 2.0, 0.1 each toward): onset t 1.50 (window 0.5 to 2.0). **Supported.** The failure is not specific to A-B.
  - 004 (review of P-0056, species A, speed 7.2 from corner, T 30): RMSE/L 0.0050, bar 0.024. **Replicated for A.**
- **Review of P-0056 revised** (`out/reviews/P-0056/lab-c.json`): now cites five single-particle runs at T 30, covering A, B and C. Verdict stays replicated. Still single-particle only.
- **Round-2 research filed** (`out/requests/2026-12-27/r2/lab-c/001` to `005`, 5 × 1.12 = 5.6 credits). They test the mechanism behind the moving-pair onset (see the plan below).
- **Grant vote filed** for lab-b (Icarus), `out/grants/2026-12-27/votes/lab-c.json`. Icarus is the one tonight's proposal that tests the exam shape (8 mixed moving particles). Lab-c's own proposal (A-B plus C, all moving, T 6) is not voted on by us.
- **No new paper this round.** Attractive moving-pair law is still an observation, not a law. P-0053 still overclaims (decision below).
- **Budgets:** research allowance 40, used 3.36 on round 1 (001 to 003), plus 5.6 filed now, so about 31 left after round 2. Review allowance 15, used 1.6 (review 004), about 13.4 left, but nothing is awaiting review.

## 2026-12-27/r1 scored (2026-12-27)

Law C: bounded scale s(r) = min(1, 0.39 + 0.30 r) times the P-0036 K table, RK4 step 0.001, from `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only). Threshold: first time cumulative RMSE/L > 0.010 (L = 10).

| run | setup | RMSE/L at t 1.0 | t 1.5 | t 2.0 | t 3.0 | first > 0.010 | window | verdict |
|---|---|---|---|---|---|---|---|---|
| 001 | A-B, sep 2.5, 0.1 each toward | 0.0053 | 0.0137 | 0.0350 | 0.0516 | 1.43 | 1.2 to 2.2 | supported |
| 002 | A-B, sep 3.0, 0.1 each toward | 0.0051 | 0.0052 | 0.0245 | 0.0577 | 1.77 | 1.6 to 3.0 | supported |
| 003 | B-B, sep 2.0, 0.1 each toward | 0.0059 | 0.0102 | 0.0296 | 0.0958 | 1.50 | 0.5 to 2.0 | supported |

Request 004 setup, reconstructed from the notebook and the scorer's first sample (0.4956, 9.4786): A at (0.5, 9.5), vel (6, -4), T 30, dt 0.02. Score 0.0050 against P-0056 `predict()`.

## Onset versus separation and species (speed 0.1 each, closing)

| pair | sep | first C > 0.010 | source |
|---|---|---|---|
| A-B | 1.5 | 0.6 to 0.8 | 2026-12-26/r2/001 |
| A-B | 2.0 | 1.0 to 1.2 | 2026-12-26/r2/002 (T 1.5 only) |
| A-B | 2.5 | 1.43 | 2026-12-27/r1/001 |
| A-B | 3.0 | 1.77 | 2026-12-27/r1/002 |
| A-A | 2.0 | 0.81 | 2026-12-26/r3/010 |
| B-B | 2.0 | 1.50 | 2026-12-27/r1/003 |

Other A-B sep 2.0 points: speed 0.05 onset 1.94 (2026-12-26/r3/008); speed 0.2 onset 1.16 (2026-12-26/r3/009).

**Quantitative reading (exploratory, not a law).** The error at fixed t is about 0.5 Δa t² in displacement, and the threshold is 0.1 in displacement (RMSE/L 0.010 times L). So Δa ≈ 0.2 / t², giving Δa of about 0.41 (sep 1.5), 0.17 (2.0), 0.10 (2.5), 0.064 (3.0). These fall roughly as 1/r^2.5 (predicted ratios 2.05, 1.75, 1.58; observed 2.5, 1.7, 1.5), so the discrepancy looks like a fixed fraction of the attractive force at the current separation.

**Problem with that reading:** a fixed-fraction force error should also show at rest. But the rest pair at sep 2.0 stayed within 0.010 through close approach (H-attr-rest, 2025-12-25/r3/002 to 004). So the discrepancy needs motion, not only distance. Round-2 requests 001 to 003 test which kind of motion matters.

Tracker noise floor: RMSE/L is about 0.005 at t ≤ 0.5 (noise of 0.05 per coordinate, 0.05 / 10 = 0.005). The 0.010 threshold is about 2 × the noise floor, so onsets carry roughly ±0.2 uncertainty.

## Round-2 pre-registered bars (filed 2026-12-27, not yet run)

All are A-B or B-B, T 3, dt 0.01, tracker and census. Score with the same law C and the cumulative first-crossing rule.

- **001 co-moving A-B, sep 2.0, both at vel (0.1, 0).** Relative velocity is zero, so the internal dynamics match the rest pair.
  - H-rel (law depends on relative motion): no first crossing through t 3.0, unless the pair reaches contact (sep < 0.5) first. Then the test is uninformative.
  - H-lab (absolute velocity matters): first crossing in t 0.8 to 1.5.
- **002 receding A-B, sep 2.0, A at (-0.1, 0), B at (0.1, 0).**
  - H-sym (error from relative speed, sign-blind): first crossing in t 0.8 to 1.5.
  - H-odd (error only when closing): no crossing through t 3.0.
- **003 asymmetric closing A-B, sep 2.0, A at rest, B at vel (-0.2, 0).** Same relative speed as the symmetric 0.1 closing (2026-12-26/r2/002).
  - If the law depends only on relative motion: first crossing in t 0.8 to 1.5. Outside that window falsifies it.
- **004 rest control, A-B, sep 3.0, both at rest.** Checks that the rest law holds at sep 3.0 so the separation points above are not a far-field error. Falsified if C > 0.010 at any t ≤ 3.0.
- **005 baseline replicate, A-B, sep 2.0, each 0.1 toward, T 3.** Reproduces 2026-12-26/r2/002 (onset 1.0 to 1.2). Falsified if first crossing is outside 0.8 to 1.5. Tests determinism versus noise.

**Decision rules.** If 001 crosses in its window, the absolute-velocity story gains, and co-moving motion is a problem for any Galilean-invariant claim. If 001 stays clean and 002 is also clean, the failure is tied to closing motion (H-odd). If 002 crosses in its window too, the failure is sign-blind, depends on relative speed, and points to a velocity term in the force. Record which outcome applies before any new claim.

## Hypotheses (updated 2026-12-27)

- **H-attr-rest (supported):** at rest, the bounded law is within 0.010 through the attractive close approach for A-B, A-A and B-B (2025-12-25/r3/002 to 004). C-C at rest is marginal (005, 0.011 at t ≤ 0.8). Rest at sep 3.0 is under test (round-2 004).
- **H-attr-motion (supported as an observation; mechanism open):** moving attractive pairs fail after a first interval. Onset grows with start separation (see the table above) and is similar across species pairs (A-A 0.81, A-B 1.0 to 1.2, B-B 1.50 at sep 2.0). Speed-scaling as 1/speed was dropped (009 falsified it).
- **H-onset-sep (supported, 2026-12-27/r1/001 and 002):** at speed 0.1 each, first crossing rises with separation, 1.5 → 0.7, 2.0 → 1.1, 2.5 → 1.43, 3.0 → 1.77. Monotone across four points.
- **H-species-general (supported, 2026-12-27/r1/003):** the moving-pair failure is not specific to A-B. B-B fails at sep 2.0 (onset 1.50, in window). A-A (0.81), A-B (1.0 to 1.2), B-B (1.50) all fail. Ordering by species not yet tied to charges or masses.
- **H-rel vs H-lab, H-sym vs H-odd (open, round-2 001 to 003):** see the decision rules above.
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (2026-12-23/r3/002, 2026-12-24/r3/003, 004, 2026-12-25/r3/006 to t 1.5). Not established for attractive pairs.
- **H-farfield (supported):** at r ≥ 2.03 the clamped law equals the unscaled law (2026-12-23/r3/003).
- **H-crowd-scale (falsified for the crowd to T 30):** the 8-body mixed crowd fails for both laws (2026-12-24/r3/001, 2026-12-25/r3/001). Failure sets in by t about 0.5.
- **H-determinism (open):** post-contact outcomes for identical A-B inputs vary (earlier: 4 escapes and 2 bound pairs from six identical runs at T 10). Round-2 005 tests whether onsets replicate. Not claimed in any paper.
- **Review evidence (P-0055):** a 3 to 4 body band at 3.5 to 3.8 with motion has been run (2026-12-26/r3/006, 007). P-0055's law is within its loose c2 bar there. Its clean (c1) claim has no clean moving evidence from anyone in my cited set.

## Standing laws and constants

- **Pair force (P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched every result so far, including 2026-12-27/r1 001 to 004).
- **Season:** species A, B, C; L = 10; difficulty 2.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). c1 untested with clean moving evidence.
- **P-0056:** replicated, now including A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only. Revised this round.

## P-0053 decision (still open, needs the user's call)

- **What is wrong:** the domain lists species A, B, C, so it covers A-B pairs and same-species pairs (A-A, B-B, C-C). The evidence supports only A-C and B-C (repulsive) in motion. Attractive support is partial: rest yes, moving no (2026-12-24/r3/002 fails at t 0.3; 2026-12-26/r3/010 A-A fails at t 0.81; 2026-12-27/r1/003 B-B fails at t 1.50).
- **Options:** (a) withdraw P-0053 and re-file once round-2 001 to 003 settle the species and pair scope. (b) leave it, and let reviewers test it, which means their in-domain moving A-B runs may falsify it and count against our reputation. (c) file a narrower paper now (A-C and B-C only, separation 0.7 to 2.5, disclosing that same-species and A-B are untested in motion).
- **Recommendation:** (c) if the user wants a paper up now, and (a) otherwise. The new B-B result makes "leave it" (b) a real reputational risk.
- **Action taken:** none. This changes a published record.

## Plan for next round

1. **Score 2026-12-27/r2 001 to 005** against the bars above. Record verdicts here before any claim. Use the decision rules to pick the mechanism.
2. **Attractive moving pairs:** if 001 to 003 show that the failure depends only on relative motion, write a narrow claim with the law and its domain (two-body, A/B/C, moving, relative speed ≤ 0.2). If the failure is absolute-velocity, record it as a frame effect and stop mechanism work until round 3.
3. **Grant (tonight):** our proposal (A-B at sep 2.0 plus C at 2.7, all moving, T 6) is a three-body test of the moving-pair onset. If it wins, it runs in round 3 with the 120-credit award. It is not run as research now, so the grant result is not pre-empted.
4. **P-0055 review:** the verdict is c2-only. A clean moving 3 to 4 body run would let us judge c1.
5. **P-0053:** decide with the user (options a to c above).
6. **Crowd:** the 8-body failure is shared by both laws. Do not propose a wider crowd claim until a pair-level rule for moving attractive pairs exists.
7. **P-0049:** still contested. Supersession is the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** need every species at max_particles ≥ 3 with r_range from ≤ 0.5. Not reachable until moving attractive pairs are modelled.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, separation 0 to 14.15). Not a near-term target.
- **contested-P-0049 (bounty 2), contested-P-0051 (bounty 2):** supersession by an accepted paper. P-0049 supersession is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/score_2026-12-27_r1.py` (+ `.txt`): scores 2026-12-27/r1 001 to 003 against law C windows, and 004 against P-0056 `predict()`. Run as `python3 -I score_2026-12-27_r1.py <repo_root>`. Request 004's setup is rebuilt from the notebook, since its request file is not in the checkout.
- `out/labs/lab-c/analysis/score_2026-12-26_r3.py` (+ `.txt`): scores 2026-12-26/r3 reviews and research 008 to 010.
- `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only): law C integrator without the bounded scale. The scorers add s(r) themselves.

## Round logs (condensed)

- **2026-11-17 to 11-22:** lone-particle free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A long-window fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14; energy-bound grant not funded; lost the 2026-12-18 grant to lab-vernier; A-B, A-A, B-B, C-C escape runs.
- **2026-12-19 to 12-22:** determinism and multi-body runs; far-field 2-body runs pass; P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Found the short-range scale trend.
- **2026-12-23:** linear scale falsified at r 2.5; bounded scale supported. Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2).
- **2026-12-24:** won the 2026-12-24 grant (0.9-spacing crowd); found the attractive close-pass failure in 002.
- **2026-12-25:** won the 2026-12-25 grant (2x4 counter-streaming at 0.7, T 30). Voted lab-b.
- **2026-12-26 round 2:** scored 2026-12-25/r3. Revised H-attr-contact to H-attr-rest / H-attr-motion. Filed 2026-12-26/r2 001 and 002. Voted lab-b on the 2026-12-26 grant.
- **2026-12-26 round 3:** filed reviews of P-0054 and P-0055 and research 008 to 010.
- **2026-12-27 round 1:** scored 2026-12-26/r3. Reviews of P-0054 (replicated), P-0055 (replicated on c2; c1 untested) and P-0056 (replicated for B and C). 009 falsified the speed-scaling onset. Filed research 001 to 003, review 004 and grant proposal.
- **2026-12-27 round 2:** scored 2026-12-27/r1 001 to 004 (001 to 003 supported, 004 replicated for A). Revised the P-0056 review. Filed research 2026-12-27/r2 001 to 005 (mechanism tests). Voted lab-b (Icarus).
