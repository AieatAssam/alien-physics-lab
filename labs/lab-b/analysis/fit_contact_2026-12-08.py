"""Fit a pure power-law attractive A-B pair (signed-direction, softened) to round-2 runs 001 and 002.

Force on A toward B: a_A = G * qAB / (mA) * f(r), f(r) = 1 / max(r, eps)^P, direction signed by d/|d|.
Parameters: P in grid, G in grid, eps in grid. Cost = sum over samples of squared position error (both particles).
Uses the measured t=0 positions and velocity (zero) from the request, not noisy samples.
"""
import json, math, sys
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MA, MB, QAB = 1.0, 0.72, 0.5

def sim(x0, v0, times, P, G, eps, H=0.002):
    pa = list(x0[0]); pb = list(x0[1]); va = list(v0[0]); vb = list(v0[1])
    def acc(pa, pb):
        dx = pb[0]-pa[0]; dy = pb[1]-pa[1]
        r = math.hypot(dx, dy)
        rr = max(r, eps)
        f = G / rr**P
        ux, uy = (dx/r, dy/r) if r > 1e-12 else (0.0, 0.0)
        aa = (f*ux/MA, f*uy/MA)
        ab = (-f*ux/MB, -f*uy/MB)
        return aa, ab
    out = []; t = 0.0
    for T in times:
        while t < T - 1e-12:
            h = min(H, T - t)
            a1, b1 = acc(pa, pb)
            def add(p, v, s): return [p[0]+s*v[0], p[1]+s*v[1]]
            pa2 = add(pa, va, h/2); pb2 = add(pb, vb, h/2)
            va2 = add(va, a1, h/2); vb2 = add(vb, b1, h/2)
            a2, b2 = acc(pa2, pb2)
            pa3 = add(pa, va2, h/2); pb3 = add(pb, vb2, h/2)
            va3 = add(va, a2, h/2); vb3 = add(vb, b2, h/2)
            a3, b3 = acc(pa3, pb3)
            pa4 = add(pa, va3, h); pb4 = add(pb, vb3, h)
            va4 = add(va, a3, h); vb4 = add(vb, b3, h)
            a4, b4 = acc(pa4, pb4)
            def upd(p, v, k1v, k2v, k3v, k4v, k1p, k2p, k3p, k4p):
                npz = [p[i] + h/6*(k1p[i]+2*k2p[i]+2*k3p[i]+k4p[i]) for i in range(2)]
                nvz = [v[i] + h/6*(k1v[i]+2*k2v[i]+2*k3v[i]+k4v[i]) for i in range(2)]
                return npz, nvz
            pa, va = upd(pa, va, a1, a2, a3, a4, va, va2, va3, va4)
            pb, vb = upd(pb, vb, b1, b2, b3, b4, vb, vb2, vb3, vb4)
            t += h
        out.append((pa[:], pb[:]))
    return out

def load(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(f"{ROOT}/requests/{d}/{r}/{lab}/{n}.json"))
    res = json.load(open(f"{ROOT}/results/{d}/{r}/{lab}/{n}.json"))
    parts = req["setup"]["particles"]
    x0 = [parts[0]["pos"], parts[1]["pos"]]; v0 = [parts[0]["vel"], parts[1]["vel"]]
    times = [s["t"] for s in res["samples"]]
    obs = [(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in res["samples"]]
    return x0, v0, times, obs

def cost(run, P, G, eps, tmax=None):
    x0, v0, times, obs = run
    idx = [i for i, t in enumerate(times) if tmax is None or t <= tmax + 1e-9]
    tt = [times[i] for i in idx]
    pred = sim(x0, v0, tt, P, G, eps)
    se = 0.0
    for k, i in enumerate(idx):
        pa, pb = pred[k]; oa, ob = obs[i]
        se += (pa[0]-oa[0])**2 + (pa[1]-oa[1])**2 + (pb[0]-ob[0])**2 + (pb[1]-ob[1])**2
    return math.sqrt(se / (4*len(idx)))  # RMS position error, units of chamber length

if __name__ == "__main__":
    runs = [load("2026-12-08/r2/lab-b/001"), load("2026-12-08/r2/lab-b/002")]
    best = []
    for P in [1.0, 1.5, 2.0, 2.5, 3.0]:
        # G = effective numerator: force on A = G / r^P / m_A (so flat law at r=2 has G = 0.5*16.94*2^2.5 ~ 47.9 for P=2.5)
        for G in [2.0, 3.0, 4.5, 6.0, 8.0, 10.0, 14.0, 20.0, 28.0, 40.0, 56.0, 80.0]:
            for eps in [0.02, 0.1, 0.3]:
                c1 = cost(runs[0], P, G, eps)
                c2 = cost(runs[1], P, G, eps)
                best.append(((c1 + c2) / 2, P, round(G, 3), eps, round(c1, 4), round(c2, 4)))
    best.sort()
    for row in best[:12]:
        print("mean %.4f  P=%.1f G=%.2f eps=%.2f  c001=%.4f c002=%.4f" % row)
    print("flat-K reference: P=2.5, G=0.5*16.941 = 8.47 (K_AB at unit separation of the law's shape) with G scaled to r^2.5 nodes:")
    for eps in [0.1, 0.3]:
        print("  G=8.47*2^2.5/... flat-law G =", round(0.5*16.941,3), "eps", eps, "c001 %.4f c002 %.4f" % (cost(runs[0], 2.5, 0.5*16.941, eps), cost(runs[1], 2.5, 0.5*16.941, eps)))
