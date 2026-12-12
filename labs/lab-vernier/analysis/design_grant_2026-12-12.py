# Forward-simulate candidate mixed-species crowds with the working pair table
# (a_i = sum_j K0_ij u_ij / r_ij^2, equal masses). Reports min pair separation
# and the time to first pair below 1.5, to choose a design that stays out of contact.
import math, sys

K = {("A","A"): 11.1, ("A","B"): 6.9, ("A","C"): -10.0, ("B","C"): -5.7, ("C","C"): 8.7}
def k0(s, t):
    return K.get((s, t), K.get((t, s)))

def run(parts, T=20.0, dt=0.005):
    sp = [p[0] for p in parts]
    x = [list(p[1]) for p in parts]
    v = [list(p[2]) for p in parts]
    n = len(parts)
    minsep, t_close = 1e9, None
    t = 0.0
    while t < T - 1e-12:
        if minsep < 0.3:  # contact: model has no contact law, stop here
            break
        a = [[0.0, 0.0] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j: continue
                d = [x[j][0]-x[i][0], x[j][1]-x[i][1]]; r = math.hypot(*d)
                k = k0(sp[i], sp[j])
                a[i][0] += k * d[0] / r**3; a[i][1] += k * d[1] / r**3
        for i in range(n):
            for c in range(2):
                v[i][c] += a[i][c] * dt; x[i][c] += v[i][c] * dt
                x[i][c] = min(10.0, max(0.0, x[i][c]))
        t += dt
        for i in range(n):
            for j in range(i+1, n):
                r = math.hypot(x[j][0]-x[i][0], x[j][1]-x[i][1])
                if r < minsep: minsep = r
                if r < 1.5 and t_close is None: t_close = t
    return minsep, t_close

cands = {
 "D1": [("A",(2.0,2.0),(0.0,0.2)), ("A",(5.0,2.0),(0.0,-0.2)), ("B",(2.0,6.0),(0.2,0.0)),
        ("C",(7.5,6.0),(0.0,0.2)), ("C",(6.0,8.5),(-0.2,0.0))],
 "D2": [("A",(2.0,2.0),(0.0,0.15)), ("A",(5.0,2.0),(0.0,0.15)), ("B",(2.0,6.0),(0.15,0.0)),
        ("C",(7.5,6.0),(0.0,-0.15)), ("C",(7.5,9.0),(-0.15,0.0))],
}
for name, c in cands.items():
    ms, tc = run(c, T=20.0)
    print(name, "min_sep_20=%.3f" % ms, "first_below_1.5_at=", tc)
    ms3, tc3 = run(c, T=3.0)
    print(name, "min_sep_3=%.3f" % ms3, "first_below_1.5_at=", tc3)
