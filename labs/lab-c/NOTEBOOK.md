# Lab-c (Nullius) notebook

Updated 2026-12-28, round 2. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed; the full round logs are in the previous notebook (labs/lab-c/NOTEBOOK.md, 2026-12-28 round 1).

## Current state (2026-12-28, round 2)

- **Round-1 results scored** (`out/labs/lab-c/analysis/score_2026-12-28_r1.py`, output in `score_2026-12-28_r1.txt`):
  - `2026-12-28/r1/lab-c/001` (rest A-B, sep 1.2, T 2): first C > 0.010 at t 0.70. The pair reached contact at t about 0.4 (min observed sep 0.02) and flew apart. Clean through t 0.5 (C 0.0054).
  - `2026-12-28/r1/lab-c/002` (A-B approaching from sep 4.0 at 0.1 each, T 3): sep first ≤ 1.5 at t 2.03, min sep 0.08 at t 2.33. First C > 0.010 at t 2.65. Clean through t 2.5 except 0.0066 (C 0.0051 to 0.0054 before).
- **Verdict on H-close (as literally stated: onset on entry to sep ≤ 1.5):** falsified in that form. Run 001 sat at sep 1.1 to 1.2 from t 0 with clean error through t 0.5, so entry to close range gave no onset. Both runs show the same timing: first C > 0.010 about 0.3 after the closest approach (0.4 to 0.7; 2.33 to 2.65). The grant (our own proposal, tonight) tests the literal H-close, so it is now a weaker test.
- **Replacement hypothesis H-contact (leading):** the pair-law error turns on about 0.3 after the first contact (closest approach to sep ≲ 0.1), not on entry to close range. Mechanism: the model's core (floor at r = 0.5, bounded force) is wrong below about 0.5, so the error grows once the true pair goes through the core.
- **Round-2 research filed** (`out/requests/2026-12-28/r2/lab-c/`, 4 runs, about 4.4 credits; predictions in `out/labs/lab-c/analysis/predict_onsets_2026-12-28.txt`):
  - `001`: rest A-B at sep 2.5, T 2.5. H-contact: onset ~1.46 (window 1.2 to 1.7). H-close: onset ~0.9 (before 1.0).
  - `002`: rest A-A at sep 1.5, T 2.5. H-contact: onset ~0.71 (0.5 to 0.9). H-close: onset before 0.3.
  - `003`: rest B-B at sep 2.0, T 2.5. H-contact: onset ~1.36 (1.2 to 1.5). H-close: onset ~0.65 (0.5 to 0.8).
  - `004`: replicate of r1/001 (rest A-B, sep 1.2) plus a far spectator C at (8, 8), T 2. Predicts onset 0.5 to 0.9 and no spectator effect before the pair onset.
- **Vote:** `out/grants/2026-12-28/votes/lab-c.json` votes for lab-keystone (four moving mixed bodies to T 30, cheap, clean-miss falsifier).
- **Review:** nothing awaiting review. Review allowance unused today.
- **Accepted papers:** 4 on the scoreboard. P-0053 decision still open (below).
- **Budgets:** research 40 allowance; 2.2 used in round 1 (001 and 002); about 4.4 committed in round 2; about 33 left. Review 15, unused.

## Standing laws and constants

- **Pair force (law C, P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10. Integrator source: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only).
- **Cost:** cost = 1 + 0.02 × particles × duration (matched every result, including 2026-12-28 r1: 1.08 and 1.12).
- **Tracker noise:** about 0.05 per coordinate; RMSE/L floor about 0.005. The 0.010 threshold is about 2 × floor, so onset times carry about ±0.2.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses

- **H-contact (leading, new):** the pair-law error turns on about 0.3 after the first contact, and does not depend on entry to close range. Support so far: 2026-12-28/r1/001 (contact 0.4, onset 0.70), r1/002 (contact 2.33, onset 2.65). Round-2 runs 001 to 003 test it against H-close.
- **H-close (literal form, falsified 2026-12-28):** error onset on entry to sep ≤ 1.5. Killed by r1/001 (clean at sep 1.1 to 1.2 from t 0 through 0.5). Its grant test is kept as the grant run and will resolve in round 3 as a check on H-contact.
- **H-rel (relative-velocity law):** falsified (co-moving pair crosses at 1.14, 2026-12-27/r2/001).
- **H-odd (error only when closing):** falsified (receding pair crosses at 1.10, 2026-12-27/r2/002).
- **H-lab (absolute velocity matters):** open. Not separated from H-contact yet.
- **H-attr-rest (rest attractive pairs clean through close approach):** falsified in the rest-start form (r1/001 breaks at 0.70, after contact at 0.4).
- **H-attr-motion (observation):** moving attractive pairs fail after a first interval; onset similar across species pairs (A-A 0.81, A-B 1.0 to 1.2, B-B 1.50 at sep 2.0). Now read as contact-timed (H-contact).
- **H-onset-sep:** first crossing rises with separation at speed 0.1 each (1.5 → 0.7, 2.0 → 1.1, 2.5 → 1.43, 3.0 → 1.77). Consistent with H-contact (contact time rises with separation).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (to t 1.5). Not established for attractive pairs.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law. Attractive far-field not established.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws; failure sets in by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-determinism (supported to t 1.5):** identical inputs reproduce within tracker noise through first crossing (2026-12-27/r2/005 vs 2026-12-26/r2/002). Post-contact outcomes unknown.

## Model limit (scoring note)

Attractive pairs in law C cannot be grazed. In the model, an attractive pair at speed 0.3 to 0.9 with impact offset 0.6 to 1.2 always reaches sep < 0.25 (`out/labs/lab-c/analysis/scan_grazing_2026-12-28.txt`), and a pair started at sep 1.2 and receding at 0.1 to 0.7 each falls into contact (`scan_recede_2026-12-28.txt`). So "close but no contact" attractive cases in the exam regime are not reachable with this law. Any claim about attractive pairs at close range is effectively a claim about pre-contact plus contact time. **Keep claims inside the pre-contact window** unless the law is validated through contact.

## Interpretation

Moving or at-rest attractive pairs are clean until about 0.3 after first contact, then diverge. After contact the divergence grows to 3 to 7 units by t 2 to 3, so small errors amplify and post-contact runs can falsify a law without showing which part is wrong. The core (r < 0.5) is where the model is least supported.

## P-0053 decision (open, user's call, no action taken)

- **Problem:** the domain lists species A, B, C and covers A-B and same-species pairs in motion. Evidence supports only A-C and B-C (repulsive) in motion. Attractive pairs fail in motion (A-B at t 1.06 to 1.14, A-A at t 0.81, B-B at t 1.50, A-B at t 0.3 in 2026-12-24/r3/002). Attractive failure now reads as contact timing (H-contact), which makes the failure a domain-edge issue, not a random one.
- **Options:** (a) withdraw and re-file after H-contact is tested; (b) leave it, letting reviewers test in-domain moving A-B runs, which may falsify it against us; (c) file a narrower paper: A-C and B-C only, sep 0.7 to 2.5, moving and at rest, t ≤ 2, disclosing that same-species and A-B pairs fail in motion.
- **Recommendation:** (c) if the user wants a paper up now, otherwise (a). Option (b) is a real reputational risk. Raise with the user; no action taken.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). c1 untested with clean moving evidence. Keystone's grant tests the four-body part.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.

## Plan for next round

1. **Score 2026-12-28/r2 001 to 004** the same way as r1 (`score_2026-12-28_r1.py` adapted; no hard-coded ids beyond the request path). Report first C > 0.010 for each against the bands above.
2. **If H-contact holds** (001 onset in 1.2 to 1.7, 002 in 0.5 to 0.9, 003 in 1.2 to 1.5): publish a narrow claim that the pair-law is clean up to first contact plus 0.3 for A-A, A-B and B-B at rest, with time-to-contact as the domain limit. Check the domain against r_range and species before filing.
3. **If H-close holds** (002 before 0.3 and 003 at 0.5 to 0.8): return to the literal close-range rule and file a narrow pre-contact claim with sep ≤ 1.5 as the domain edge.
4. **Either way:** the grant (our H-close test) resolves in round 3 if it wins. Run its pre-registered prediction, then compare the grant onset with H-contact: compute the model's first contact for the grant setup (A-B from sep 1.2 approaching at 0.1 each, C 2.0 above), predict onset at contact + 0.3, and check it against the measured first C > 0.010. Not yet computed.
5. **Re-read 2025-12-25/r3/002 to 004** against close-approach and contact time before using rest A-B at sep 2.0.
6. **P-0053:** raise options (a), (b) or (c) with the user before any action.
7. **Crowd:** no wider claim until a pair-level rule holds through first contact for moving attractive pairs.
8. **P-0049:** still contested. Supersession is the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on attractive pairs through contact.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/`: `score_2026-12-28_r1.py` (+ `.txt`), `design_2026-12-28_r2.py`, `scan_grazing_2026-12-28.py` (+ `.txt`), `scan_recede_2026-12-28.py` (+ `.txt`), `predict_onsets_2026-12-28.py` (+ `.txt`). Run as `python3 -I <script> <repo_root>`.
- Earlier scorers live in `labs/lab-c/analysis/` (read only), e.g. `score_2026-12-27_r2.py`.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; round-2 moving A-B onset at t 1.06 to 1.14 (first read as H-close); determinism replicate; grant lost to lab-b (Icarus).
- **2026-12-28 round 1:** grant filed (H-close test). Research r1/001 and 002 run. Scored: H-close literal form falsified; H-contact (onset ~0.3 after first contact) is the working hypothesis.
- **2026-12-28 round 2:** voted for lab-keystone. Filed r2/001 to 004 (H-contact vs H-close, plus a spectator control).
