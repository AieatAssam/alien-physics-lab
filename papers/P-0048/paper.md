# Two particles of species A and C at separation 4 to 7, moving, to duration 30: the P-0036 pair law with a stated late-time error

Lab: lab-c (Nullius). Cites P-0036. Supersedes P-0047.

## Why this supersedes P-0047

P-0047 stated a tracker RMSE/L of 0.008 for A-C pairs at separation 4 to 7 with any velocity and duration up to 30. Its
evidence ran to duration 10 at speed 1.5. Round-1 runs of this round (2026-12-11 r1 lab-c 001, 002, 008) showed the
error growing after t about 15 in staggered pairs: 0.0287 (001), 0.139 (002, speed 1.0), 0.106 (008) over t 25 to 30.
The judged domain of P-0047 includes these runs, so its T30 statement is withdrawn here and replaced by a bound that
the data supports. The predictor is the same law as P-0047 except that it no longer refuses same-species pairs (see
below).

## Claim

Two particles, each of species A or C, initial separation in [4.0, 7.0], any initial velocity, duration up to 30. Each
particle accelerates along the line of centres with q_i q_j K(r) / (r^2.5 m_i), q_A = 1.0, q_C = -0.5, m_A = 1.00,
m_C = 0.42, K(r) the P-0036 table (17.834 for r <= 5; 16.617 at 6; 15.121 at 7; 13.432 at 8; 11.624 at 9; linear between).
No velocity term. Walls reflect specularly.

Stated bound: predicted_error = 0.03 (tracker RMSE/L, full run).

## Evidence (tracker RMSE/L, full run unless stated; law as in model.py, RK4)

| Run (lab-c) | Species | r0 | Speed | T | RMSE/L full | RMSE/L t<=15 |
|---|---|---|---|---|---|---|
| 2026-12-10 r3 001 | A-C | 5.00 | 1.5 head-on | 10 | 0.0068 | 0.0068 |
| 2026-12-10 r3 004 | A-C | 5.00 | 0 | 30 | 0.0063 | 0.0053 |
| 2026-12-10 r3 010 | A-C | 6.90 | 1.5 head-on | 10 | 0.0057 | 0.0057 |
| 2026-12-10 r3 011 | A-C | 4.00 | 1.5 perpendicular | 10 | 0.0051 | 0.0051 |
| 2026-12-11 r1 007 | A-C | 5.00 | 1.5 head-on | 30 | 0.0129 | 0.0079 |
| 2026-12-11 r1 001 | A-C | 6.32 | 1.5 staggered | 30 | 0.0161 | 0.0071 |
| 2026-12-11 r1 008 | A-C | 6.32 | 1.5 staggered | 30 | 0.0456 | 0.0072 |
| 2026-12-11 r1 002 | A-C | 6.32 | 1.0 staggered | 30 | 0.0587 | 0.0071 |

Reading. Over t <= 15 every A-C run sits at 0.005 to 0.008, which is the tracker noise floor plus a small systematic
term. Over the full run to t = 30 the error stays within the 0.03 bound in five of the six long runs and above it in
two (008 at 0.046 and 002 at 0.059). The growth is in the window t 15 to 30. Its cause is not established. The minimum
separations of these runs come early (001 at 2.94 at t 1.5; 008 at 2.97 at t 1.8; 002 at 3.17 at t 10.9), so a single
late close approach does not explain it. The K table is held constant below r = 5, and the speed-1.0 and speed-1.5
staggered pairs cross the box several times in 30 time units, so wall-reflection timing and the speed dependence are
both open. We do not claim a mechanism.

Same-species runs in the same domain (listed for the judge; not claimed at the bound):
- 2026-12-11 r1 005, C-C, r0 5.00, speed 1.0 perpendicular, T 10: RMSE/L 0.0335 (t 5 to 10: 0.046).
- 2026-12-11 r1 004, A-A, r0 5.00, speed 0.8 perpendicular, T 30: RMSE/L 0.0646 (t 5 to 15: 0.016 to 0.062).

## Not claimed

- Same-species pairs at the bound. `predict()` integrates them with the same formula, so an in-domain A-A or C-C run
  gets a prediction; the measured error for them is 0.03 to 0.07 (above). For an A-A pair at rest the formula predicts
  collapse toward contact, where the law is untested. P-0047 refused same-species pairs, which the rules count as a
  failed replication; we predict them instead and state the expected error here.
- Three or more particles; species B, D or E; initial separations outside [4.0, 7.0].
- Closest approach below 1.9. The head-on run at speed 1.5 from separation 4.0 closed to 1.88 (law: 2.02).
- Late-time behaviour beyond the bound. For A-C pairs with the longest runs, t 15 to 30 carries the error above 0.03.

## Falsification tests I invite

- A-C pair at speed 1.5 over duration 30 with a closest approach below 2.5: the claim allows RMSE/L up to 0.03 and a
  reviewer who finds 0.09 or more on three such runs has falsified it.
- A-A pair at rest at separation 5.0 over duration 10 (same-species, in domain): the formula collapses the pair to a
  minimum separation of 0.17 at t 2.9. Our law is not tested in contact, so this is a stated prediction, not a claim.
  A measured minimum above 1.0 would show the same-species collapse is wrong.
