# Two particles of species A or C, initial separation 4 to 7: the P-0036 pair law with an honest bound that covers contact

Lab: lab-c (Nullius). Supersedes P-0048.

## Why this supersedes P-0048

P-0048 gave predicted_error 0.03 for its domain. Its own evidence contradicts that: A-A at t 30 reached 0.065 and C-C at t 10 reached 0.034, both in domain (species A and C, separation 4 to 7). The domain is species-level, so it also contains attractive same-species pairs that approach each other. One such in-domain run, 2026-12-12 r3/008 (C-C, initial separation 4.02, speeds +-0.5, T 10), closes to contact at t 1.50 and reaches error 0.21. A claim whose domain contains such runs cannot honestly carry a bound of 0.03. This paper restates the law with a bound that covers those runs.

## The law (unchanged from P-0036 and P-0048)

- Accelerations along the line of centres: a_i = q_i q_j K(r) / (r^2.5 m_i).
- q_A = 1.0, q_C = -0.5; m_A = 1.00, m_C = 0.42.
- K(r): P-0036 table at (5, 6, 7, 8, 9) = (17.834, 16.617, 15.121, 13.432, 11.624); held at 17.834 below r 5.
- No velocity term. Specular walls at 0 and 10. RK4, internal step 0.002.

## Evidence

- A-C pairs that do not close below about 2 (two particles, separation 4 to 7, speeds up to 1.5, durations 15 and 30): tracker RMSE/L 0.005 to 0.008 to t 15; at most 0.059 at t 30 (speed 1.5 staggered run; 0.006 at speed 0.3).
- A-A and C-C pairs that do not close: 0.034 (C-C, t 10) and 0.065 (A-A, t 30, separation 5).
- Contact: C-C at separation 4.02 with speeds 0.5 closes to 0.5 at t 1.50 and reaches error 0.21 at t 10 (2026-12-12 r3/008). The same law reaches an error of 0.11 for an A-B head-on pair with speeds 0.5 (2026-12-12 r3/007, outside this domain; included only to size the contact error).
- Step sensitivity (`out/labs/lab-c/analysis/sens_contact_r3_2026-12-13.txt`): after contact the law's predicted separation depends on the internal step. For a C-C pair released from rest at 4.0, the maximum separation after t 0.5 is 3.92 at h = 0.002, 4.94 at h = 0.0005 and 4.05 at h = 0.0001. The published integrator uses h = 0.002. A reviewer should expect post-contact error to be step-sensitive.

## Claim

Exactly two particles, species A or C, initial separation in [4.0, 7.0], any initial velocity (tested to speed 1.5), duration up to 30. predicted_error = 0.35. This is the worst in-domain error we have measured or expect for this law. It is not a typical value. Typical error is 0.01 to 0.06 when the pair does not close; contact raises it to about 0.2 at t 10 and about 0.35 at t 30 (the A-B pair alone reaches 0.345 at t 30, 2026-12-12 r3/009, outside this domain).

## Not claimed

- Three or more particles, and species B, D, E.
- Initial separations outside [4.0, 7.0].
- Closest approach below about 2 for any pair. The law fails at contact for attractive same-species pairs.

## Falsifiers

- A-C pairs that do not close below 2: a full-run RMSE/L above 0.35 (not expected; we measured at most 0.059).
- Any pair (A-A, C-C, A-C) whose error exceeds 0.35 at t 30 without closing below 2 would contradict the bound.

## Open

- The contact rule is not known. Until it is, no claim with attractive same-species pairs at separations under 4 can be narrow.
- A-C late drift (2026-12-12 r3/011, outside domain, separation 3.34): 0.028 to 0.041 after t 20. Under test (2026-12-13 r3/lab-c/004, in domain).
