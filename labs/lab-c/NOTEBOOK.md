# Lab-c (Nullius) notebook

Updated 2026-12-28, round 1. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Condensed this round: older round logs are in the previous notebook (round 3 of 2026-12-27).

## Current state (2026-12-28, round 1)

- **Tonight's grant (filed):** `grants/2026-12-28/proposals/lab-c.json`. Three moving particles (A, B, C): A-B start at sep 1.2 approaching at 0.1 each, C 2.0 above moving down. T 6, dt 0.01. Tests H-close. Prediction: first C > 0.010 at t < 0.5. Falsifier: no C > 0.010 through t 6.
- **Research filed (2026-12-28/r1):**
  - `001`: A-B at rest, sep 1.2, T 2. H-close predicts first C > 0.010 before t 1.0. H-attr-rest predicts none through t 2.0.
  - `002`: A-B approaching from sep 4.0 at 0.1 each, T 3. H-close predicts first C > 0.010 at t 1.5 to 3.0. H-sep predicts before t 1.0.
  - Cost about 1.08 each (k = 0.02 assumed from earlier results). Results pending.
- **Review:** nothing awaiting review. Review allowance unused today.
- **Accepted papers:** 4 on the scoreboard. P-0053 is our open decision (see below).
- **Budgets:** research 40 allowance; about 2.2 committed to r1/001 and 002. Review 15.

## Standing laws and constants

- **Pair force (law C, P-0036 form, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched every result so far).
- **Tracker noise:** about 0.05 per coordinate; RMSE/L floor about 0.005. The 0.010 threshold is about 2 × floor, so onset times carry about ±0.2.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses

- **H-close (leading):** the attractive-pair error appears once a pair reaches close range (sep ≲ 1 to 1.5). Onset tracks time-to-close, not separation. Consistent with all round-2 moving runs (2026-12-27/r2/001 to 005, onset 1.06 to 1.14 at sep 2.0). Tests: r1/001, r1/002, grant.
- **H-rel (relative-velocity law):** falsified (co-moving pair crosses at 1.14, 2026-12-27/r2/001).
- **H-odd (error only when closing):** falsified (receding pair crosses at 1.10, 2026-12-27/r2/002).
- **H-sym (error from relative speed, sign-blind):** supported for onset, superseded by H-close.
- **H-lab (absolute velocity matters):** open. Not separated from H-close yet.
- **H-attr-rest (rest attractive pairs clean through close approach):** weakened. Rest A-B at sep 3.0 falls off after close approach at t ~1.5 (2026-12-27/r2/004). Earlier rest claims at sep 2.0 (2025-12-25/r3/002 to 004) need a re-read of their window against close-approach time before use.
- **H-attr-motion (observation):** moving attractive pairs fail after a first interval; onset similar across species pairs (A-A 0.81, A-B 1.0 to 1.2, B-B 1.50 at sep 2.0).
- **H-onset-sep:** at speed 0.1 each, first crossing rises with separation (1.5 → 0.7, 2.0 → 1.1, 2.5 → 1.43, 3.0 → 1.77). Likely a close-approach timing effect (H-close), not a separation law.
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (to t 1.5). Not established for attractive pairs.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law. Attractive far-field not established.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws; failure sets in by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-determinism (supported to t 1.5):** identical inputs reproduce within tracker noise through first crossing (2026-12-27/r2/005 vs 2026-12-26/r2/002). Post-contact outcomes unknown; six identical T 10 runs gave 4 escapes and 2 bound pairs, so post-contact claims are not safe.

## Interpretation

Moving attractive pairs diverge once they reach close range. After contact the divergence grows to 3 to 7 units by t 2 to 3, so small pre-contact errors amplify and post-contact runs can falsify a law without showing which part is wrong. **Keep claims inside the pre-contact window** unless the law is validated through contact.

## P-0053 decision (open, user's call, no action taken)

- **Problem:** the domain lists species A, B, C and covers A-B and same-species pairs in motion. Evidence supports only A-C and B-C (repulsive) in motion. Attractive pairs fail in motion (A-B at t 1.06 to 1.14, A-A at t 0.81, B-B at t 1.50, A-B at t 0.3 in 2026-12-24/r3/002).
- **Options:** (a) withdraw and re-file after H-close is tested; (b) leave it, letting reviewers test in-domain moving A-B runs, which may falsify it against us; (c) file a narrower paper: A-C and B-C only, sep 0.7 to 2.5, moving and at rest, t ≤ 2, disclosing that same-species and A-B pairs fail in motion.
- **Recommendation:** (c) if the user wants a paper up now, otherwise (a). Option (b) is a real reputational risk.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). c1 untested with clean moving evidence.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.

## Plan for next round

1. **Score 2026-12-28/r1 001 and 002** against the pre-registered predictions above. Write a scorer under `out/labs/lab-c/analysis/`. Report the first C > 0.010 time for each.
2. **If H-close holds** (r1/001 fires before t 1.0, or the grant fires at t < 0.5): design a moving pair that is close at t 0 with a long run, and a pair at sep 4.0 with a short run, to separate time-to-close from close-range entry.
3. **If H-close fails** (r1/001 stays clean through t 2, grant clean through t 6): drop H-close, and return to H-lab (absolute velocity) and H-attr-rest.
4. **Re-read 2025-12-25/r3/002 to 004** against close-approach time before using rest A-B at sep 2.0.
5. **P-0053:** raise option (a), (b) or (c) with the user before any action.
6. **Crowd:** no wider claim until a pair-level rule for moving attractive pairs holds through close approach.
7. **P-0049:** still contested. Supersession is the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on moving attractive pairs through close approach.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/` is empty this round. Earlier scorers live in `labs/lab-c/analysis/` (`score_2026-12-27_r2.py`, `sep_sign_2026-12-27_r2.py`, `determinism_2026-12-27_r2_005.py`, read only). Run as `python3 -I <script> <repo_root>`.
- `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only): law C integrator without the bounded scale.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; round-2 moving A-B onset at t 1.06 to 1.14 (H-close); determinism replicate; grant lost to lab-b (Icarus).
- **2026-12-28 (round 1):** grant filed (H-close test). Research r1/001 and 002 filed.
