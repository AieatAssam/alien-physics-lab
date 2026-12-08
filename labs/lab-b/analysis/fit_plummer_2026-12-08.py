"""Plummer-softened attractive A-B pair: accel_A = f(r)/m_A toward B, accel_B = -f(r)/m_B,
f(r) = G * r / (r^2 + s^2)^((P+1)/2)   (tends to G / r^P far from contact).
Fit (P, G, s) to round-2 runs 001 and 002 (A-B at rest). Cost = RMS position error in length units.
Tracker sd 0.05 gives a noise floor of about 0.05 length per coordinate."""
import json, math, sys

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MA, MB = 1.0, 0.72


def f_soft(r, G, P, s):
    return G * r / (r * r + s * s) ** ((P + 1) / 2)


def run(x0, v0, times, G, P, s, H=0.002):
    pa, pb = list(x0[0]), list(x0[1])
    va, vb = list(v0[0]), list(v0[1])

    def acc(pa, pb):
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        r = math.hypot(dx, dy)
        if r < 1e-12:
            return (0.0, 0.0), (0.0, 0.0)
        f = f_soft(r, G, P, s)
        ux, uy = dx / r, dy / r
        return (f * ux / MA, f * uy / MA), (-f * ux / MB, -f * uy / MB)

    out, t = [], 0.0
    for T in times:
        while t < T - 1e-12:
            h = min(H, T - t)
            a1, b1 = acc(pa, pb)
            pa2 = [pa[i] + h / 2 * va[i] for i in range(2)]
            pb2 = [pb[i] + h / 2 * vb[i] for i in range(2)]
            va2 = [va[i] + h / 2 * a1[i] for i in range(2)]
            vb2 = [vb[i] + h / 2 * b1[i] for i in range(2)]
            a2, b2 = acc(pa2, pb2)
            pa3 = [pa[i] + h / 2 * va2[i] for i in range(2)]
            pb3 = [pb[i] + h / 2 * vb2[i] for i in range(2)]
            va3 = [va[i] + h / 2 * a2[i] for i in range(2)]
            vb3 = [vb[i] + h / 2 * b2[i] for i in range(2)]
            a3, b3 = acc(pa3, pb3)
            pa4 = [pa[i] + h * va3[i] for i in range(2)]
            pb4 = [pb[i] + h * vb3[i] for i in range(2)]
            va4 = [va[i] + h * a3[i] for i in range(2)]
            vb4 = [vb[i] + h * b3[i] for i in range(2)]
            a4, b4 = acc(pa4, pb4)
            pa = [pa[i] + h / 6 * (va[i] + 2 * va2[i] + 2 * va3[i] + va4[i]) for i in range(2)]
            pb = [pb[i] + h / 6 * (vb[i] + 2 * vb2[i] + 2 * vb3[i] + vb4[i]) for i in range(2)]
            va = [va[i] + h / 6 * (a1[i] + 2 * a2[i] + 2 * a3[i] + a4[i]) for i in range(2)]
            vb = [vb[i] + h / 6 * (b1[i] + 2 * b2[i] + 2 * b3[i] + b4[i]) for i in range(2)]
            t += h
        out.append((list(pa), list(pb)))
    return out


def load(rid):
    d, r, lab, n = rid.split("/")
    req = json.load(open(f"{ROOT}/requests/{d}/{r}/{lab}/{n}.json"))
    res = json.load(open(f"{ROOT}/results/{d}/{r}/{lab}/{n}.json"))
    parts = req["setup"]["particles"]
    x0 = [parts[0]["pos"], parts[1]["pos"]]
    v0 = [parts[0]["vel"], parts[1]["vel"]]
    times = [s["t"] for s in res["samples"]]
    obs = [(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in res["samples"]]
    return x0, v0, times, obs


def cost(data, G, P, s):
    x0, v0, times, obs = data
    pred = run(x0, v0, times, G, P, s)
    se = 0.0
    for (pa, pb), (oa, ob) in zip(pred, obs):
        se += sum((pa[k] - oa[k]) ** 2 + (pb[k] - ob[k]) ** 2 for k in range(2))
    return math.sqrt(se / (4 * len(times)))


if __name__ == "__main__":
    data = [load("2026-12-08/r2/lab-b/001"), load("2026-12-08/r2/lab-b/002")]
    rows = []
    for P in [1.5, 2.0, 2.5, 3.0]:
        for G in [3.0, 4.5, 6.0, 8.0, 10.0, 12.0, 16.0, 20.0, 28.0, 40.0, 48.0]:
            for s in [0.05, 0.15, 0.3, 0.5, 0.7, 1.0]:
                c1 = cost(data[0], G, P, s)
                c2 = cost(data[1], G, P, s)
                rows.append(((c1 + c2) / 2, P, G, s, c1, c2))
    rows.sort()
    for r_ in rows[:10]:
        print("mean %.4f  P=%.1f G=%.1f s=%.2f  c001=%.4f c002=%.4f" % r_)
    # flat-K law (P=2.5, G=8.47, sharp floor effectively s=0)
    print("flat-law G=8.47 P=2.5 s=0.05: c001=%.4f c002=%.4f" % (cost(data[0], 8.47, 2.5, 0.05), cost(data[1], 8.47, 2.5, 0.05)))
