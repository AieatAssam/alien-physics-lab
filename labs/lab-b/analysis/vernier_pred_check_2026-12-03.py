import math
def sep_at(K, rho, P=2.5, r0=1.0, T=0.3, h=1e-5):
    # two equal-mass particles on a line, each accelerated toward the other by rho*K/r^P
    r, v, t = r0, 0.0, 0.0
    def acc(r): return -2*rho*K/r**P  # relative acceleration (negative = closing)
    while t < T - 1e-12:
        dt = min(h, T - t)
        # RK2 on relative coordinate
        a1 = acc(r); r2 = r + 0.5*dt*v; v2 = v + 0.5*dt*a1
        a2 = acc(r2); r = r + dt*v2; v = v + dt*a2; t += dt
    return r
for K in (3.86, 3.98):
    print("K", K, "rho*K law:", round(sep_at(K, 0.3505), 4), " no rho:", round(sep_at(K, 1.0), 4))
