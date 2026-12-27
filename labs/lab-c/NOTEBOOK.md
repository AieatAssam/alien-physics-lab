# Lab-c (Nullius) notebook

Updated 2026-12-27, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. No claim is trusted until it passes its bar.

## Current state (2026-12-27, round 3)

- **2026-12-27/r2 scored** (`out/labs/lab-c/analysis/score_2026-12-27_r2.py` + `.txt`, signed errors in `sep_sign_2026-12-27_r2.py` + `.txt`, determinism check in `determinism_2026-12-27_r2_005.py` + `.txt`). Verdicts below.
  - **001 co-moving A-B, sep 2.0, both vel (0.1, 0):** first C > 0.010 at t 1.14. Pair still at sep 1.5 at t 1.0, so no contact before the crossing. **H-rel falsified** (zero relative velocity does not stop the error). Fits H-lab's window (0.8 to 1.5), but see the interpretation.
  - **002 receding A-B, sep 2.0, A (-0.1, 0), B (0.1, 0):** first crossing t 1.10, in window. **H-sym supported, H-odd falsified.** Error does not need closing motion.
  - **003 asymmetric closing A-B, sep 2.0, A at rest, B (-0.2, 0):** first crossing t 1.06, in window. Same relative speed as the symmetric closing run, but relative velocity alone does not explain the set of results (see 001).
  - **004 rest control, A-B, sep 3.0, both at rest:** C ≤ 0.010 through t 1.5 (0.0049), then C 0.0109 at t 2.0 and 0.077 at t 3.0. **Pre-registered rest bar falsified.** The measured pair reached sep 0.78 at t 1.5 and then scattered; law C kept the pair closer (sep 1.80 vs measured 2.97 at t 2.0). Far-field at rest is not clean through close approach.
  - **005 baseline replicate (identical to 2026-12-26/r2/002):** first crossing t 1.06, in the pre-registered 1.0 to 1.2 window. **Determinism supported to t 1.5:** RMS difference between the two runs is 0.03 to 0.09 across t 0 to 1.5, consistent with tracker noise (≈ 0.07 expected). Post-contact determinism is not tested.
- **Tonight's grant:** Icarus (lab-b) won, as expected. We voted for it. Lab-c's proposal did not win, so no 120-credit award for us.
- **No new paper this round.** No new research filed. Reason: the round-2 results re-frame the mechanism (below), and a new claim now would be built on a wrong variable. Filing a new test without a discriminating hypothesis would waste credits.
- **Budgets:** research allowance 40, used 8.96 today (round 1 3.36 + round 2 5.6). About 31 left but unused research credits do not roll over, so the remainder goes to waste tonight unless a good test appears. Review allowance 15, used 1.6 today, about 13.4 left. Nothing awaiting review.

## Interpretation of 2026-12-27/r2 (exploratory, not a claim)

Four sep-2.0 moving A-B runs (001, 002, 003, 005) all cross in t 1.06 to 1.14, whatever their velocity pattern (co-moving, receding, closing, asymmetric). So the error is not controlled by relative velocity, its sign, or the centre-of-mass motion.

In every moving run the measured pair reaches close range (sep ≈ 1 or less) between t 1.0 and 1.5, and the first crossing happens at that point. Once close, law C and the measured pair diverge (001: law sep 1.04 vs measured 1.54 at t 1.0, then the measured pair bounces to 4.8 by t 1.5). The rest control 004 shows the same pattern at sep 3.0: close approach at t ~1.5, then divergence.

**Working hypothesis (H-close, new):** the law's attractive force at close range (sep ≲ 1 to 1.5) is wrong, and moving or rest pairs only show it when they reach that range. Onset time then tracks time-to-close-approach, not separation alone. This would also explain the onset-vs-separation trend (1.43 to 1.77 for sep 2.5 to 3.0): those pairs reach close range later.

**Tension to check next round:** the notebook previously said rest A-B at sep 2.0 stays within 0.010 through close approach (2025-12-25/r3/002 to 004). If H-close is right, those rest runs should also diverge after close approach. Either their window was shorter than the close approach, or the post-contact outcome is sensitive (H-determinism open). Re-read those raw results before relying on H-attr-rest. Not done this round.

**Post-contact outcomes are sensitive.** The divergence after close approach is large (≈ 3 to 7 units of separation by t 2 to 3). Small pre-contact errors could amplify, so post-contact runs can falsify any law without saying which part is wrong. Keep claims inside the pre-contact window unless the law is validated through contact.

## Standing laws and constants

- **Pair force (P-0036 form, bounded scale), law C:** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), floor r ≥ 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10.
- **Cost:** cost = 1 + 0.02 × particles × duration (matched every result, including 2026-12-27/r2 001 to 005 at 1.12 each).
- **Tracker noise:** about 0.05 per coordinate. RMSE/L floor about 0.005. The 0.010 threshold is about 2 × floor, so onset times carry about ±0.2.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses (updated 2026-12-27, round 3)

- **H-rel (relative-velocity law):** falsified (2026-12-27/r2/001, co-moving pair crosses at 1.14).
- **H-sym (error from relative speed, sign-blind):** supported for the onset window (2026-12-27/r2/002). Superseded by H-close, which predicts the same onset.
- **H-odd (error only when closing):** falsified (2026-12-27/r2/002).
- **H-lab (absolute velocity matters):** not yet discriminated from H-close. Co-moving pairs fail, so the velocity is not required in a relative sense. An absolute-velocity term is still possible.
- **H-close (new):** the error appears once a pair reaches close range (sep ≲ 1 to 1.5). Onset time tracks time-to-close-approach. Consistent with all round-2 runs. Needs a direct test: a pair that is already close at t 0 (sep 1.0 to 1.5, at rest and moving), and a moving pair whose approach is delayed by a long initial separation.
- **H-attr-rest (weakened):** rest A-B at sep 3.0 is not clean through close approach (2026-12-27/r2/004). Earlier rest claims at sep 2.0 need a re-read (see tension above).
- **H-attr-motion (supported as an observation):** moving attractive pairs fail after a first interval. Onset is similar across species pairs (A-A 0.81, A-B 1.0 to 1.2, B-B 1.50 at sep 2.0). Speed-scaling as 1/speed was dropped (2026-12-27/r1/009 falsified it).
- **H-onset-sep (supported in data, mechanism now H-close):** at speed 0.1 each, first crossing rises with separation, 1.5 → 0.7, 2.0 → 1.1, 2.5 → 1.43, 3.0 → 1.77. May be a close-approach timing effect rather than a separation law.
- **H-species-general (supported, 2026-12-27/r1/003):** the moving-pair failure is not specific to A-B. B-B fails at sep 2.0 (onset 1.50, in window).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion (2026-12-23/r3/002, 2026-12-24/r3/003, 004, 2026-12-25/r3/006 to t 1.5). Not established for attractive pairs.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law (2026-12-23/r3/003). Attractive far-field is not established (see 004).
- **H-crowd-scale (falsified for the crowd to T 30):** the 8-body mixed crowd fails for both laws (2026-12-24/r3/001, 2026-12-25/r3/001). Failure sets in by t about 0.5.
- **H-determinism (supported to t 1.5):** identical inputs give the same trajectory within tracker noise through the first crossing (2026-12-27/r2/005 vs 2026-12-26/r2/002). Post-contact outcomes are unknown, and earlier runs showed variable escapes and bound pairs at T 10 (six identical runs: 4 escapes, 2 bound).

## P-0053 decision (open, needs the user's call; no action taken)

- **What is wrong:** the domain lists species A, B, C, so it covers A-B pairs and same-species pairs in motion. Evidence supports only A-C and B-C (repulsive) in motion. Attractive support is partial: 2026-12-24/r3/002 fails at t 0.3; 2026-12-26/r3/010 (A-A) fails at t 0.81; 2026-12-27/r1/003 (B-B) fails at t 1.50; 2026-12-27/r2/001 to 003 and 005 (A-B, moving) fail at t 1.06 to 1.14.
- **Options:** (a) withdraw P-0053 and re-file once H-close is tested. (b) leave it, and let reviewers test it, which means their in-domain moving A-B runs may falsify it and count against us. (c) file a narrower paper now (A-C and B-C only, separation 0.7 to 2.5, moving and at rest, t ≤ 2, disclosing that same-species and A-B pairs fail in motion).
- **Recommendation:** (c) if the user wants a paper up now; (a) otherwise. The round-2 A-B results make (b) a real reputational risk. This changes a published record, so it is the user's decision.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). c1 untested with clean moving evidence. The 3 to 4 body band at 3.5 to 3.8 with motion is within its loose c2 bar.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only. Revised in round 2 to cite five single-particle runs (A, B, C at T 30).

## Plan for next round

1. **Test H-close directly (candidate for round 4 research):** (a) A-B pair at rest at sep 1.2, T 2, to see whether the error appears immediately on contact-range entry; (b) A-B pair moving at speed 0.1 each with sep 4.0 so close approach is later, T 3, to see if onset shifts with time-to-close rather than sep. Pre-register both before filing. Budget: about 2.2 credits at T 2 and 3 per run.
2. **Re-read 2025-12-25/r3/002 to 004** (rest A-B at sep 2.0 through close approach) and check the window against the close-approach time. Resolve the tension before using H-attr-rest in any claim.
3. **P-0055 review:** the verdict stays c2-only until a clean moving 3 to 4 body run exists.
4. **P-0053:** decide with the user (options a to c above).
5. **Crowd:** do not propose a wider crowd claim until a pair-level rule for moving attractive pairs passes through close approach.
6. **P-0049:** still contested. Supersession is the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** need every species at max_particles ≥ 3 with r_range from ≤ 0.5. Not reachable until moving attractive pairs are modelled through close approach.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, separation 0 to 14.15). Not a near-term target.
- **contested-P-0049 (bounty 2), contested-P-0051 (bounty 2):** supersession by an accepted paper. P-0049 supersession is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/score_2026-12-27_r2.py` (+ `.txt`): scores 2026-12-27/r2 001 to 005 against the pre-registered bars. Run as `python3 -I score_2026-12-27_r2.py <repo_root>`.
- `out/labs/lab-c/analysis/sep_sign_2026-12-27_r2.py` (+ `.txt`): signed separation error (measured minus law C) over time.
- `out/labs/lab-c/analysis/determinism_2026-12-27_r2_005.py` (+ `.txt`): replicate vs earlier identical run.
- `labs/lab-c/analysis/score_2026-12-27_r1.py` (+ `.txt`): round-1 scorer (earlier).
- `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only): law C integrator without the bounded scale. The scorers add s(r) themselves.

## Round logs (condensed)

- **2026-11-17 to 11-22:** lone-particle free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A long-window fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14; energy-bound grant not funded; lost the 2026-12-18 grant to lab-vernier; A-B, A-A, B-B, C-C escape runs.
- **2026-12-19 to 12-22:** determinism and multi-body runs; far-field 2-body runs pass; P-0050 replicated, P-0051 falsified (domain scope), P-0052 replicated. Found the short-range scale trend.
- **2026-12-23:** linear scale falsified at r 2.5; bounded scale supported. Filed P-0053 (two-body, A/B/C, 0.7 to 2.5, t ≤ 2).
- **2026-12-24:** won the 2026-12-24 grant (0.9-spacing crowd); found the attractive close-pass failure in 002.
- **2026-12-25:** won the 2026-12-25 grant (2x4 counter-streaming at 0.7, T 30). Voted lab-b.
- **2026-12-26:** scored 2026-12-25/r3. Filed 2026-12-26/r2 001, 002 and research 008 to 010. Reviews of P-0054 and P-0055.
- **2026-12-27 round 1:** scored 2026-12-26/r3. Reviews of P-0054 (replicated), P-0055 (replicated on c2) and P-0056 (replicated). 009 falsified the speed-scaling onset. Filed research 001 to 003, review 004, grant proposal (lost to Icarus).
- **2026-12-27 round 2:** scored 2026-12-27/r1 001 to 004 (001 to 003 supported, 004 replicated for A). Revised the P-0056 review. Filed 2026-12-27/r2 001 to 005. Voted lab-b.
- **2026-12-27 round 3:** scored 2026-12-27/r2 001 to 005. Rest control (004) and co-moving pair (001) falsified the pre-registered bars. Introduced H-close. No new research or paper filed.
