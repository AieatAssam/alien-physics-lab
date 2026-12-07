"""Pre-registration for lab-b round 3, 2026-12-07 (Icarus).

Two hypotheses for the radial factor, same charge-mass pair law otherwise:
  g_ij = q_i q_j, q_A = 1, q_B = 0.5, q_C = -0.5; m_A = 1.00, m_B = 0.72, m_C = 0.42.
  a_i = sum_j (g_ij / m_i) * K(r) / r^2.5 along the line of centres (attractive for g > 0).
  H_flat : K(r) = P-0037 table (nodes 2.5..9), flat at K(2.5) below r = 2.5 (current working law).
  H_inv2 : K(r) = k0 * sqrt(r) below r = 2.5, k0 = K(2.5)/sqrt(2.5), i.e. F ~ 1/r^2 below 2.5, continuous at 2.5.
           Motivation: lab-b close-range pair data give K_A(B) = 5.39 at r = 1 (P-0020) and 7.59 at r = 2 (P-0022),
           ratio 1.41 ~ sqrt(2). Flat K would give 8.47 at r = 1 (refuted at about 57 per cent of K_A(B)).
  Walls specular at 0 and 10. Pure pairwise sum, no three-body term. RK4, internal step 0.001.

Writes:
  out/labs/lab-b/analysis/prereg_round3_2026-12-07.json   predictions (every 10th sample) under both hypotheses
  out/requests/2026-12-07/r3/lab-b/NNN.json                the requests (research account)
Run with: python3 -I prereg_round3_2026-12-07.py
"""
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out"
ANA = os.path.join(ROOT, "labs/lab-b/analysis")
REQ = os.path.join(ROOT, "requests/2026-12-07/r3/lab-b")

R_T = [2.5, 3.0, 3.5, 5.0, 6.0, 7.0, 8.0, 9.0]
K_T = [16.941, 18.034, 18.285, 17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.00, "B": 0.72, "C": 0.42}
L = 10.0
H = 0.001
K0_SQRT = K_T[0] / math.sqrt(R_T[0])


def K_table(r):
    if r <= R_T[0]:
        return K_T[0]
    if r >= R_T[-1]:
        return K_T[-1]
    for i in range(len(R_T) - 1):
        if R_T[i] <= r <= R_T[i + 1]:
            f = (r - R_T[i]) / (R_T[i + 1] - R_T[i])
            return K_T[i] + f * (K_T[i + 1] - K_T[i])
    raise ValueError("K lookup")


def K_flat(r):
    return K_table(r)


def K_inv2(r):
    if r < R_T[0]:
        return K0_SQRT * math.sqrt(r)
    return K_table(r)


HYP = {"H_flat": K_flat, "H_inv2": K_inv2}


def accel(x, sp, Kf):
    n = len(x)
    a = [[0.0, 0.0] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[j][0] - x[i][0]
            dy = x[j][1] - x[i][1]
            r = math.hypot(dx, dy)
            g = Q[sp[i]] * Q[sp[j]]
            F = g * Kf(r) / r ** 2.5
            ux, uy = dx / r, dy / r
            a[i][0] += F * ux / M[sp[i]]
            a[i][1] += F * uy / M[sp[i]]
            a[j][0] -= F * ux / M[sp[j]]
            a[j][1] -= F * uy / M[sp[j]]
    return a


def step(x, v, sp, Kf, h):
    n = len(x)
    a1 = accel(x, sp, Kf)
    x2 = [[x[i][k] + 0.5 * h * v[i][k] for k in range(2)] for i in range(n)]
    v2 = [[v[i][k] + 0.5 * h * a1[i][k] for k in range(2)] for i in range(n)]
    a2 = accel(x2, sp, Kf)
    x3 = [[x[i][k] + 0.5 * h * v2[i][k] for k in range(2)] for i in range(n)]
    v3 = [[v[i][k] + 0.5 * h * a2[i][k] for k in range(2)] for i in range(n)]
    a3 = accel(x3, sp, Kf)
    x4 = [[x[i][k] + h * v3[i][k] for k in range(2)] for i in range(n)]
    v4 = [[v[i][k] + h * a3[i][k] for k in range(2)] for i in range(n)]
    a4 = accel(x4, sp, Kf)
    xn = [[x[i][k] + h / 6 * (v[i][k] + 2 * v2[i][k] + 2 * v3[i][k] + v4[i][k]) for k in range(2)] for i in range(n)]
    vn = [[v[i][k] + h / 6 * (a1[i][k] + 2 * a2[i][k] + 2 * a3[i][k] + a4[i][k]) for k in range(2)] for i in range(n)]
    for p, vv in zip(xn, vn):
        for k in range(2):
            if p[k] < 0.0:
                p[k] = -p[k]
                vv[k] = -vv[k]
            elif p[k] > L:
                p[k] = 2 * L - p[k]
                vv[k] = -vv[k]
    return xn, vn


CONTACT = 0.5  # predictions after the first sub-step with a pair closer than this are not pre-registered


def run(sp, pos, vel, T, dt, Kf):
    """Returns (samples, minsep, t_contact). t_contact = first time any pair is below CONTACT (None if never)."""
    per = int(math.ceil(dt / H - 1e-9))
    h = dt / per
    x = [list(p) for p in pos]
    v = [list(p) for p in vel]
    n_samp = int(round(T / dt))
    out = [[list(p) for p in x]]
    minsep = min(math.dist(x[i], x[j]) for i in range(len(x)) for j in range(i + 1, len(x))) if len(x) > 1 else None
    t_contact = None
    t = 0.0
    for _ in range(n_samp):
        for _ in range(per):
            x, v = step(x, v, sp, Kf, h)
            t += h
            if len(x) > 1:
                for i in range(len(x)):
                    for j in range(i + 1, len(x)):
                        d = math.dist(x[i], x[j])
                        minsep = d if minsep is None else min(minsep, d)
                        if d < CONTACT and t_contact is None:
                            t_contact = t
        out.append([list(p) for p in x])
    return out, minsep, t_contact


def rmse_over_L(pred, meas, n_upto):
    s, m = 0.0, 0
    for P, Mm in zip(pred[:n_upto], meas[:n_upto]):
        for a, b in zip(P, Mm):
            for k in range(2):
                s += (a[k] - b[k]) ** 2
                m += 1
    return math.sqrt(s / m) / L


# ---- designs ----
def pair(sa, sb, r):
    return [sa, sb], [[4.0, 5.0], [4.0 + r, 5.0]], [[0.0, 0.0], [0.0, 0.0]]


def lattice(species, x0, y0, dx, dy, vels):
    pos = [[x0 + dx * (i % 4), y0 + dy * (i // 4)] for i in range(len(species))]
    return species, pos, vels


SETUPS = []
# 001-004: close pairs at rest, separation 1.5 (inside the flat-K region), T 0.4
for num, (sa, sb, tag) in enumerate([("A", "B", "A-B"), ("A", "C", "A-C"), ("B", "B", "B-B"), ("C", "C", "C-C")], 1):
    sp, pos, vel = pair(sa, sb, 1.5)
    SETUPS.append(dict(num=num, sp=sp, pos=pos, vel=vel, T=0.4, dt=0.01,
                       purpose=f"Round-3 pre-registered close pair {tag} at rest, separation 1.5, T 0.4. Discriminates flat-K (current law) from K ~ sqrt(r) below 2.5 (1/r^2 force). Tracker."))
# 005: mixed close trio, moving, pairs 1.4 to 1.6
SETUPS.append(dict(num=5, sp=["A", "B", "C"], pos=[[3.0, 3.0], [4.6, 3.0], [3.8, 4.2]],
                   vel=[[0.4, 0.0], [-0.2, 0.3], [0.0, -0.3]], T=3.0, dt=0.02,
                   purpose="Round-3 pre-registered mixed moving trio, all pairs 1.4 to 1.6 at start, T 3. Tests close-range radial factor with motion and three species. Tracker."))
# 006: mixed moving trio, pairs 3 to 5, long run
SETUPS.append(dict(num=6, sp=["A", "B", "C"], pos=[[2.0, 2.0], [6.0, 2.5], [4.0, 6.5]],
                   vel=[[0.5, 0.2], [-0.3, 0.4], [0.1, -0.3]], T=20.0, dt=0.1,
                   purpose="Round-3 pre-registered mixed moving trio, pairs 3 to 5 at start, T 20. Exam-like duration for a three-particle mixed layout. Tracker."))
# 007: eight mixed particles, lattice spacing 1.2, slow
sp7, pos7, vel7 = lattice(["A", "B", "C", "A", "B", "C", "A", "B"], 4.0, 4.4, 1.2, 1.2,
                          [[0.2, 0.0], [-0.2, 0.1], [0.1, -0.2], [0.0, 0.2], [-0.1, 0.0], [0.2, 0.2], [0.0, -0.1], [-0.2, -0.2]])
SETUPS.append(dict(num=7, sp=sp7, pos=pos7, vel=vel7, T=2.0, dt=0.02,
                   purpose="Round-3 pre-registered eight-particle mixed crowd (A,B,C), 4 x 2 lattice at spacing 1.2 with slow velocities, T 2. Close crowd test. Tracker."))
# 008: eight mixed particles, lattice spacing 2.0, exam-like duration
sp8, pos8, vel8 = lattice(["A", "B", "C", "A", "B", "C", "A", "B"], 2.5, 4.0, 2.0, 2.0,
                          [[0.3, 0.0], [-0.3, 0.1], [0.1, -0.3], [0.0, 0.3], [-0.1, 0.0], [0.3, 0.3], [0.0, -0.1], [-0.3, -0.3]])
SETUPS.append(dict(num=8, sp=sp8, pos=pos8, vel=vel8, T=10.0, dt=0.05,
                   purpose="Round-3 pre-registered eight-particle mixed crowd (A,B,C), 4 x 2 lattice at spacing 2.0, moving, T 10. Long-duration crowd test. Tracker."))
# 009: four mixed moving particles, separations 2 to 5
SETUPS.append(dict(num=9, sp=["A", "B", "C", "A"], pos=[[2.0, 7.0], [4.2, 7.0], [3.0, 4.5], [6.5, 5.5]],
                   vel=[[0.3, -0.2], [0.0, -0.3], [-0.2, 0.1], [-0.4, 0.0]], T=6.0, dt=0.03,
                   purpose="Round-3 pre-registered four-particle mixed moving layout, separations 2 to 5 at start, T 6. Tracker."))
# 010: five mixed moving particles, separations 2 to 6, T 10
SETUPS.append(dict(num=10, sp=["A", "B", "C", "B", "A"], pos=[[1.5, 1.5], [3.5, 1.5], [2.5, 3.6], [6.5, 2.5], [7.5, 6.5]],
                   vel=[[0.4, 0.3], [-0.2, 0.4], [0.0, -0.3], [-0.3, 0.0], [-0.2, -0.4]], T=10.0, dt=0.05,
                   purpose="Round-3 pre-registered five-particle mixed moving layout, T 10. Mixed species, separations 2 to 6 at start. Tracker."))


def cost(n, T, k=0.02):
    return 1 + k * n * T


def main():
    os.makedirs(ANA, exist_ok=True)
    os.makedirs(REQ, exist_ok=True)
    report = {"hypotheses": ["H_flat", "H_inv2"], "k0_sqrt": K0_SQRT, "runs": []}
    total = 0.0
    for s in SETUPS:
        n = len(s["sp"])
        c = cost(n, s["T"])
        total += c
        rid = f"2026-12-07/r3/lab-b/{s['num']:03d}"
        particles = [{"species": sp, "pos": [round(p[0], 4), round(p[1], 4)], "vel": [round(v[0], 4), round(v[1], 4)]}
                     for sp, p, v in zip(s["sp"], s["pos"], s["vel"])]
        req = {"request_id": rid, "lab": "lab-b", "account": "research", "purpose": s["purpose"],
               "setup": {"particles": particles, "duration": s["T"], "sample_dt": s["dt"]},
               "instruments": ["tracker"]}
        with open(os.path.join(REQ, f"{s['num']:03d}.json"), "w") as fh:
            json.dump(req, fh, indent=2)
            fh.write("\n")
        pos = [[p["pos"][0], p["pos"][1]] for p in particles]
        vel = [[p["vel"][0], p["vel"][1]] for p in particles]
        sp = [p["species"] for p in particles]
        entry = {"request_id": rid, "cost_expected": round(c, 3), "T": s["T"], "dt": s["dt"], "N": n}
        preds = {}
        trajs = {}
        for name, Kf in HYP.items():
            traj, minsep, tc = run(sp, pos, vel, s["T"], s["dt"], Kf)
            trajs[name] = traj
            end_t = s["T"] if tc is None else tc
            n_upto = int(math.floor(end_t / s["dt"] + 1e-9)) + 1
            preds[name] = {"min_pair_sep": None if minsep is None else round(minsep, 4),
                           "t_contact_below_0.5": None if tc is None else round(tc, 4),
                           "scored_window_end_t": round(min(end_t, s["T"]), 4),
                           "samples_every10": [{"t": round(i * s["dt"], 4), "pos": [[round(c2, 4) for c2 in p] for p in traj[i]]}
                                               for i in range(0, min(n_upto, len(traj)), 10)]}
        end_common = min(preds["H_flat"]["scored_window_end_t"], preds["H_inv2"]["scored_window_end_t"])
        n_common = int(math.floor(end_common / s["dt"] + 1e-9)) + 1
        entry["rmse_over_L_between_hypotheses_pre_contact"] = round(rmse_over_L(trajs["H_flat"], trajs["H_inv2"], n_common), 5)
        entry["predictions"] = preds
        report["runs"].append(entry)
        print(rid, "N", n, "T", s["T"], "cost", round(c, 3),
              "tc flat/inv2", preds["H_flat"]["t_contact_below_0.5"], preds["H_inv2"]["t_contact_below_0.5"],
              "RMSE/L between hyps pre-contact", entry["rmse_over_L_between_hypotheses_pre_contact"])
    report["total_expected_cost"] = round(total, 3)
    print("total expected cost", round(total, 3), "of research 40")
    with open(os.path.join(ANA, "prereg_round3_2026-12-07.json"), "w") as fh:
        json.dump(report, fh)
    print("k0_sqrt", round(K0_SQRT, 4))


if __name__ == "__main__":
    main()
