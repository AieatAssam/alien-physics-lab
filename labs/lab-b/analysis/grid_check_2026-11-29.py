import math, itertools
# Rough pair-sum check: A-A acceleration coefficient K(r)/r^2.5, K from P-0037 table (interp, flat below 4).
pts_r = [4.0, 6.0, 7.5, 9.0]
pts_K = [17.7, 16.4, 13.9, 11.2]
def K(r):
    if r <= pts_r[0]: return pts_K[0]
    if r >= pts_r[-1]: return pts_K[-1]
    for (r0,k0),(r1,k1) in zip(zip(pts_r,pts_K), zip(pts_r[1:],pts_K[1:])):
        if r0 <= r <= r1: return k0 + (k1-k0)*(r-r0)/(r1-r0)
def run(spacing, origin, T, dt=1e-3):
    g = [origin + i*spacing for i in range(4)]
    P = [[x,y] for x in g for y in g]
    V = [[0.0,0.0] for _ in P]
    n = len(P)
    def acc(P):
        A = [[0.0,0.0] for _ in P]
        for i,j in itertools.combinations(range(n),2):
            dx = P[j][0]-P[i][0]; dy = P[j][1]-P[i][1]
            r = math.hypot(dx,dy)
            a = K(r)/r**2.5
            A[i][0] += a*dx/r; A[i][1] += a*dy/r
            A[j][0] -= a*dx/r; A[j][1] -= a*dy/r
        return A
    t = 0.0; minnn = 1e9
    steps = int(round(T/dt))
    for s in range(steps):
        A = acc(P)
        for i in range(n):
            V[i][0] += 0.5*dt*A[i][0]; V[i][1] += 0.5*dt*A[i][1]
            P[i][0] += dt*V[i][0]; P[i][1] += dt*V[i][1]
        A = acc(P)
        for i in range(n):
            V[i][0] += 0.5*dt*A[i][0]; V[i][1] += 0.5*dt*A[i][1]
    for i,j in itertools.combinations(range(n),2):
        minnn = min(minnn, math.hypot(P[i][0]-P[j][0], P[i][1]-P[j][1]))
    return minnn
for spacing,origin in [(3.3,0.05),(3.2,0.2)]:
    for T in [0.4,0.5,1.0]:
        print(f"spacing {spacing} origin {origin} T {T}: min pair sep at end {run(spacing,origin,T):.3f}")
