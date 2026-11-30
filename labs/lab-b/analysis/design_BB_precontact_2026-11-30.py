"""Design check for pure pre-contact B-B runs (2026-11-30). Model: rho = 0.3505 on P-0037 K table,
relative coordinate d'' = -rho * 2K(d)/d**2.5 from rest. Prints first time separation <= 2.0 (contact)
for candidate initial separations, so T can be chosen to end before contact."""
import math
import numpy as np
R_NODES = np.array([2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0])
K_NODES = np.array([16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624])
RHO, H = 0.3505, 0.0005

def S(d):
    return 2.0 * np.interp(d, R_NODES, K_NODES)

def contact_time(d0, tmax=20.0):
    d, v, t = d0, 0.0, 0.0
    f = lambda d, v: (v, -RHO * S(d) / d ** 2.5)
    while t < tmax:
        k1 = f(d, v); k2 = f(d + H/2*k1[0], v + H/2*k1[1])
        k3 = f(d + H/2*k2[0], v + H/2*k2[1]); k4 = f(d + H*k3[0], v + H*k3[1])
        d += H/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v += H/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); t += H
        if d <= 2.0:
            return t
    return None

for d0 in [3.0, 4.0, 5.0, 6.0, 7.5, 9.0]:
    tc = contact_time(d0)
    print(f"d0={d0:4.1f}  contact (sep<=2.0) at t={tc:.3f}" if tc else f"d0={d0}: no contact by 20")
