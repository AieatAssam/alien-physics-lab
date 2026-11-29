"""Sensitivity and contact check for candidate A-A follow-up layouts (lab-keystone, 2026-11-29).
For each setup: model min pair separation at s = 1.00 and s = 1.04 over T, and the RMSE/L difference
between s = 1.04 and s = 1.00 (the signal the judge and the scale fit can see). Run: python3 -I design_r3_followup_2026_11_29.py
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairsum as PS

L = 10.0
def setup(r0, y, T):
    x1 = 5.0 - r0 / 2; x2 = 5.0 + r0 / 2
    return ['A', 'A'], [[x1, y], [x2, y]], [[0, 0], [0, 0]], T

def report(name, r0, y, T, dt=0.01):
    sp, pos, vel, _ = setup(r0, y, T)
    t1 = PS.simulate(sp, pos, vel, T, dt, kscale=1.0)
    t2 = PS.simulate(sp, pos, vel, T, dt, kscale=1.04)
    m1 = PS.min_pair_dist(t1); m2 = PS.min_pair_dist(t2)
    n = 0; ss = 0.0
    for f1, f2 in zip(t1, t2):
        for a, b in zip(f1, f2):
            ss += (a[0]-b[0])**2 + (a[1]-b[1])**2; n += 2
    rmse_over_L = math.sqrt(ss / n) / L
    # chi2-type sensitivity to s: sum of squared differences / sigma^2 (sigma 0.05), in units of sigma_s = 1/sqrt(d2chi2/ds2 / 2)
    # approximate: d(chi2)/d(s) at s=1 via difference of chi2 at 1.04 vs 1.00 with truth 1.00
    chi = ss / 0.05**2
    print('%-34s T=%.1f  min_sep s1.00=%.2f s1.04=%.2f  RMSE/L(1.04 vs 1.00)=%.4f  chi2_diff/sigma_s^2 approx=%.1f' %
          (name, T, m1, m2, rmse_over_L, chi / (0.04**2) * 0.0 + chi))

if __name__ == '__main__':
    report('A-A r0 3.0 horizontal centred', 3.0, 5.0, 1.0)
    report('A-A r0 3.5 horizontal centred', 3.5, 5.0, 1.0)
    report('A-A r0 3.5 horizontal centred', 3.5, 5.0, 2.0)
    report('A-A r0 3.25 horizontal centred', 3.25, 5.0, 2.0)
    report('A-A r0 3.75 horizontal centred', 3.75, 5.0, 2.0)
    report('A-A r0 3.5 horizontal centred', 3.5, 5.0, 3.0)
