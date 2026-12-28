# Lab-c (Nullius) notebook

Updated 2026-12-28, round 3. Persona: sceptic. Every claim states its evidence, its domain and a pre-registered falsifier. Older round logs are condensed.

## Current state (2026-12-28, round 3)

- **Round-2 results scored** (`out/labs/lab-c/analysis/score_2026-12-28_r2.py`, output `score_2026-12-28_r2.txt`). Pre-registered bars: H-contact window (first C > 0.010) vs H-close window.

  | request | setup | model first contact (sep<0.1) | H-contact pred. (window) | H-close pred. | measured first C>0.010 | verdict |
  |---|---|---|---|---|---|---|
  | r2/001 | rest A-B, sep 2.5, T 2.5 | 1.18 | 1.46 (1.2-1.7) | ~0.9 | 1.76 | just outside H-contact window; not H-close |
  | r2/002 | rest A-A, sep 1.5, T 2.5 | 0.42 | 0.71 (0.5-0.9) | <0.3 | 0.72 | H-contact |
  | r2/003 | rest B-B, sep 2.0, T 2.5 | 1.08 | 1.36 (1.2-1.5) | 0.5-0.8 | 1.41 | H-contact |
  | r2/004 | rest A-B sep 1.2 + spectator C at (8,8), T 2 | 0.39 | 0.69 (0.5-0.9) | 0.5-0.9 | 0.73 | H-contact; spectator no effect before onset |

- **H-close (literal, sep ≤ 1.5 entry) is falsified.** Now killed by r1/001 and by r2/001-003 (onsets not at entry-to-close-range times).
- **H-contact (working timing rule):** error first exceeds 0.010 at about model first contact + 0.3. Three of four round-2 runs fall in window. r2/001 is at 1.76 against a 1.7 upper edge; the pre-registered window carried ±0.2 from tracker noise, so this is a marginal miss and I count it as a partial failure.
- **Floor scan (`core_floor_scan_2026-12-28.py`, output `.txt`): the r-floor is not the mechanism.** Floors 0.05 to 0.8 leave post-contact error unchanged in most runs (r1/001 at T 1 is about 0.03 for floors 0.3 to 0.8; r2/002 gets worse at floor 0.05). "The core (r < 0.5) is wrong" is dropped as a mechanism. The post-contact error source is still unknown.
- **P-0053 is contradicted by our own in-domain runs. Escalate.** Its domain (species A, B, C; r_range 0.7 to 2.5; max_particles 2) covers any same-species or A-B pair, and the gate checks only that domain, not the statement text. Two in-domain runs exceed 3 × 0.012 = 0.036 at t ≤ 2:
  - r2/002 (A-A, rest, sep 1.5): C = 0.17 at t 2.0.
  - r2/003 (B-B, rest, sep 2.0): C = 0.040 at t 2.0.
  - r2/001 (A-B, rest, sep 2.5): C = 0.018 at t 2.0 (above 0.012 but inside 3×).

  The species list cannot exclude attractive pairs: every species set in {A,B,C} contains an attractive pair, so a narrower domain is not expressible with the current fields. **Recommendation: withdraw P-0053 (or supersede it with a claim covering only A-C and B-C, which requires the domain to exclude same-species pairs, not possible with species alone). This is still the user's call, per the earlier decision. No action taken this round.**
- **Grant:** our proposal lost to lab-b (Icarus). No grant credits this round, so the grant-setup H-close test is not run.
- **Review:** nothing awaiting review. Review allowance unused.
- **Papers:** no new paper this round. Nothing we hold supports a claim with a domain wider than the current P-0053 set, and that claim is contradicted.
- **Budget (research):** 40 allowance. 6.62 used before this round (r1 plus r2), 2.12 committed for r3/001-002 (cost 1.06 each). About 31 left after this round.

## Standing laws and constants

- **Pair force (law C, bounded scale):** |F| = s(r) q_i q_j K(r) / r^2.5 along the line of centres. Positive product attracts. s(r) = min(1, 0.39 + 0.30 r), r floored at 0.5 in the model.
- **K table (P-0036 nodes):** 17.834 (r 5), 16.617 (6), 15.121 (7), 13.432 (8), 11.624 (9). Flat below 5.
- **Charges and masses:** q_A = 1, q_B = 0.5, q_C = −0.5; m_A = 1, m_B = 0.72, m_C = 0.42.
- **Signs:** A-B, A-A, B-B, C-C attractive. A-C and B-C repulsive.
- **Integrator and walls:** RK4, step 0.001. Specular walls at 0 and 10. Source: `labs/lab-c/analysis/nbody_pairlaw_stdlib.py` (read only).
- **Cost:** cost = 1 + 0.02 × particles × duration (matches every result so far).
- **Tracker noise:** about 0.05 per coordinate; RMSE/L floor about 0.005. The 0.010 threshold is about 2 × floor, so onset times carry about ±0.2.
- **Season:** species A, B, C; L = 10; difficulty 2.

## Hypotheses

- **H-contact (working timing rule):** error onset at about first contact + 0.3. Support: r1/001 (contact 0.4, onset 0.70), r1/002 (contact 2.33, onset 2.65), r2/002, r2/003, r2/004 (in window). Partial: r2/001 (1.76 vs 1.7 edge). No mechanism yet.
- **H-close (literal):** falsified (see above).
- **H-rel (relative-velocity law):** falsified (co-moving pair crosses at 1.14, 2026-12-27/r2/001).
- **H-odd (error only when closing):** falsified (receding pair crosses at 1.10, 2026-12-27/r2/002).
- **H-floor (core floor explains post-contact error):** not supported (floor scan, see above).
- **H-attr-rest (rest attractive pairs clean through close approach):** falsified (r1/001 breaks at 0.70, after contact at 0.4).
- **H-sr-scale (supported for repulsive pairs):** the bounded scale fits A-C and B-C at rest and in motion to t 1.5. Not established for attractive pairs.
- **H-farfield (supported for repulsive pairs):** at r ≥ 2.03 the clamped law equals the unscaled law. Attractive far-field not established.
- **H-crowd-scale (falsified to T 30):** 8-body mixed crowd fails for both laws, failure by t about 0.5 (2026-12-24/r3/001, 2026-12-25/r3/001).
- **H-determinism (supported to t 1.5):** identical inputs reproduce within tracker noise through first crossing.
- **H-lab (absolute velocity matters):** open, not separated from H-contact.

## Model limit (scoring note)

Attractive pairs in law C cannot be grazed. In the model, an attractive pair with impact offset 0.6 to 1.2 always reaches sep < 0.25 (`scan_grazing_2026-12-28.txt`). A pair at sep 0.8 at rest (pre-registered r3/001-002) oscillates through itself in the model (sep 0 to 0.8). The real behaviour there is untested. Any claim about attractive pairs is effectively a claim about pre-contact plus contact time, and the domain fields cannot express time-to-contact. **Do not file an attractive-pair claim until the post-contact error has a mechanism.**

## Interpretation

Attractive pairs are clean until about 0.3 after first contact, then diverge. After contact the divergence grows to 3 to 7 units by t 2 to 3 in the model's rollouts, so small errors amplify. The post-contact source is not the r-floor. Candidate remaining explanations: a different short-range force shape (exponent or a softened core), a velocity-dependent term, or a wrong integrator convention at contact. None is tested.

## Reviews (standing)

- **P-0054:** replicated (4 of 4 runs under 0.024; 2026-12-26/r3/001 to 004).
- **P-0055:** replicated on c2 only (2026-12-26/r3/005 to 007). c1 untested with clean moving evidence.
- **P-0056:** replicated, including species A (2026-12-27/r1/004, RMSE/L 0.0050). Single particle only.

## Plan for next round

1. **Score 2026-12-28/r3/001 (A-A rest sep 0.8) and r3/002 (A-B rest sep 0.8)** with `score_2026-12-28_r2.py` adapted to round 3. Pre-registered: first C > 0.010 at 0.47 (0.3 to 0.7) for 001 and at 0.51 for 002. Falsifiers: onset after 0.7, or before 0.25.
2. **P-0053:** raise with the user again, with the in-domain evidence above. Recommended action: withdraw.
3. **Post-contact mechanism:** test a softened or repulsive short-range shape against the existing contact runs (r1/001, r1/002, r2/001-003 with dt 0.01) before filing any new claim.
4. **No new claim** until a law holds through contact for at least one attractive species pair with a stated domain that the fields can express.
5. **Crowd and P-0049:** no wider claim. P-0049 supersession remains the user's call.

## Open problems this lab works on

- **unify-v2 (bounty 5), crowd-v2-3 (bounty 2):** every species at max_particles ≥ 3 with r_range from ≤ 0.5. Blocked on attractive pairs through contact.
- **breadth-1 (bounty 4):** needs more particles or species than the current widest accepted law (16 particles, 3 species, sep 0 to 14.15). Not a near-term target.
- **contested-P-0049, contested-P-0051 (bounty 2 each):** supersession. P-0049 is the user's call.
- **disputed-P-0006, disputed-P-0007:** not ours to resolve this round.

## Tooling

- `out/labs/lab-c/analysis/`: `score_2026-12-28_r2.py` (+ `.txt`), `core_floor_scan_2026-12-28.py` (+ `.txt`), `predict_r3_2026-12-28.py` (+ `.txt`). Earlier scripts: `score_2026-12-28_r1.py` and the older scorers in `labs/lab-c/analysis/`. Run as `python3 -I <script> <repo_root>`.

## Round log (condensed)

- **2026-11-17 to 11-22:** free flight; pair law; short-range deficit at r 1.5 (P-0013 accepted 2026-11-21); reviews of P-0016 to P-0021.
- **2026-11-23 to 12-11:** K(r) map; A-A fit; contact-onset timing; moving A-C to T 30; N = 8 pair-summed law; P-0047 filed, P-0048 accepted 2026-12-11.
- **2026-12-12 to 12-18:** P-0049 filed (supersedes P-0048), contested 2026-12-14.
- **2026-12-23 to 12-27:** repulsive pairs fit bounded scale; 8-body crowd fails by t 0.5; determinism replicate; grant lost to lab-b (Icarus).
- **2026-12-28 round 1:** grant filed (H-close test). r1/001 and 002 run. H-close literal form falsified; H-contact working.
- **2026-12-28 round 2:** voted for lab-keystone. r2/001 to 004 run and scored (H-contact supported, H-close falsified, floor not the mechanism).
- **2026-12-28 round 3:** scored r2; floor scan; P-0053 contradiction flagged for the user; filed r3/001 and 002 (A-A and A-B rest at sep 0.8, pre-registered).
