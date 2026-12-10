"""Icarus (lab-b) round 2, 2026-12-10: request generator and pre-run predictions.

Writes out/requests/2026-12-10/r2/lab-b/*.json and prints predicted min/max separations
so each setup can be checked against the intended geometry before it is filed.
Law: lawlib.py (flat K table, specular walls, RK4).
"""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lawlib as LL

OUT = "/home/runner/work/alien-physics-lab/alien-physics-lab/out/requests/2026-12-10/r2/lab-b"
M, Q = LL.M, LL.Q


def pair_setup(sp_i, sp_j, r0, cx, cy, tang=1.0, radial=0.0, com_v=(0.0, 0.0)):
    """Two particles on the x-axis at separation r0 about COM (cx, cy).
    Relative velocity = (radial, tang * v_circ). Individual velocities by mass ratio."""
    mi, mj = M[sp_i], M[sp_j]
    mt = mi + mj
    a_rel = abs(Q[sp_i] * Q[sp_j]) * (1 / mi + 1 / mj) * LL.K(r0) / r0 ** 2.5
    vc = math.sqrt(a_rel * r0)
    vrel = (radial, tang * vc)
    xi = cx - r0 * mj / mt
    xj = cx + r0 * mi / mt
    pos = [[xi, cy], [xj, cy]]
    vi = [-mj / mt * vrel[0] + com_v[0], -mj / mt * vrel[1] + com_v[1]]
    vj = [mi / mt * vrel[0] + com_v[0], mi / mt * vrel[1] + com_v[1]]
    return pos, [vi, vj]


def triangle(s, sp="B", cx=5.0, cy=5.0):
    """Equilateral rigid rotating triangle of one species, side s, centroid (cx, cy).
    Speed from balance: v^2 = s * a(s), a(s) = q^2 K(s) / (m s^2.5)."""
    a = Q[sp] ** 2 * LL.K(s) / (M[sp] * s ** 2.5)
    v = math.sqrt(s * a)
    R = s / math.sqrt(3)
    pos, vel = [], []
    for th in (90.0, 210.0, 330.0):
        t = math.radians(th)
        pos.append([cx + R * math.cos(t), cy + R * math.sin(t)])
        vel.append([-v * math.sin(t), v * math.cos(t)])
    return pos, vel


def make(name, parts_pv, species, dur, dt, account, purpose, cites=None):
    pos = [[round(x, 6) for x in p] for p, _ in parts_pv]
    vel = [[round(x, 6) for x in v] for _, v in parts_pv]
    for p in pos:
        assert 0.0 <= p[0] <= 10.0 and 0.0 <= p[1] <= 10.0, (name, p)
    setup = {"particles": [
        {"species": s, "pos": p, "vel": v} for s, p, v in zip(species, pos, vel)],
        "duration": dur, "sample_dt": dt}
    d = {"request_id": name["id"], "lab": "lab-b", "account": account,
         "purpose": purpose, "setup": setup, "instruments": ["tracker"]}
    if cites:
        d["cites_paper"] = cites
    return d, pos, vel, species


def predict_summary(pos, vel, species, dur, dt):
    times = [round(i * dt, 9) for i in range(int(round(dur / dt)) + 1)]
    traj = LL.simulate(pos, vel, species, times, "flat")
    dmin, dmax = float("inf"), 0.0
    for frame in traj:
        for a in range(len(frame)):
            for b in range(a + 1, len(frame)):
                d = math.dist(frame[a], frame[b])
                dmin, dmax = min(dmin, d), max(dmax, d)
    return dmin, dmax, traj[-1]


def main():
    os.makedirs(OUT, exist_ok=True)
    specs = []
    # ---- research account (budget 40/day, shared across rounds) ----
    p, v = pair_setup("A", "B", 7.0, 5.0, 5.0)
    specs.append(("001", [(p[0], v[0]), (p[1], v[1])], ["A", "B"], 30.0, 0.05, "research",
                  "Mixed A-B circular pair, r0=7, T=30, no contact expected. First long-run test of the mixed-species pair term (charge-mass form, q_A q_B/m_A). Tracker only.", None))
    p, v = pair_setup("A", "B", 8.0, 5.0, 5.0)
    specs.append(("002", [(p[0], v[0]), (p[1], v[1])], ["A", "B"], 30.0, 0.05, "research",
                  "Mixed A-B circular pair, r0=8, T=30. Second separation for the mixed-species long-run test; tests K(8) and A/B mass weighting. Tracker only.", None))
    p, v = triangle(7.5)
    specs.append(("003", list(zip(p, v)), ["B", "B", "B"], 30.0, 0.05, "research",
                  "Three B particles on a rigid equilateral rotating triangle, side 7.5, T=30. Pair-summed law predicts a rigid rotation; any three-body term shows as side-length drift. Tracker only.", None))
    p, v = triangle(8.0)
    specs.append(("004", list(zip(p, v)), ["B", "B", "B"], 30.0, 0.05, "research",
                  "Three B particles on a rigid equilateral rotating triangle, side 8.0, T=30. Second side length for the three-body test. Tracker only.", None))
    specs.append(("005", [([3.5, 5.0], [0.0, 0.0]), ([6.5, 5.0], [0.0, 0.0])], ["A", "C"], 15.0, 0.05, "research",
                  "Repulsive A-C pair released at rest at separation 3, T=15, walls at 0 and 10. Tests the repulsive channel and specular wall handling over several bounces. Tracker only.", None))
    # ---- review account, reviewing P-0045 (species B only, 2 particles, initial sep in [7, 8.5]) ----
    rv = "Review of P-0045 (lab-a). In-domain B-B pair, initial separation in [7, 8.5], T=30, tracker only. Chosen before any run."
    p, v = pair_setup("B", "B", 7.25, 5.0, 5.0)
    specs.append(("006", [(p[0], v[0]), (p[1], v[1])], ["B", "B"], 30.0, 0.05, "review", rv + " Circular, r0=7.25.", "P-0045"))
    p, v = pair_setup("B", "B", 8.0, 5.0, 5.0)
    specs.append(("007", [(p[0], v[0]), (p[1], v[1])], ["B", "B"], 30.0, 0.05, "review", rv + " Circular, r0=8.0.", "P-0045"))
    p, v = pair_setup("B", "B", 7.5, 5.0, 5.0, tang=1.15)
    specs.append(("008", [(p[0], v[0]), (p[1], v[1])], ["B", "B"], 30.0, 0.05, "review", rv + " Eccentric: tangential speed 1.15 x circular, r0=7.5.", "P-0045"))
    p, v = pair_setup("B", "B", 8.2, 5.0, 5.0, tang=1.0, radial=-0.15)
    specs.append(("009", [(p[0], v[0]), (p[1], v[1])], ["B", "B"], 30.0, 0.05, "review", rv + " Eccentric by inward radial velocity -0.15 at r0=8.2.", "P-0045"))
    p, v = pair_setup("B", "B", 8.5, 5.0, 5.0, tang=0.85)
    specs.append(("010", [(p[0], v[0]), (p[1], v[1])], ["B", "B"], 30.0, 0.05, "review", rv + " Sub-circular tangential speed 0.85 at r0=8.5, the paper's outer edge.", "P-0045"))
    p, v = pair_setup("B", "B", 7.5, 4.0, 5.0, com_v=(0.1, 0.0))
    specs.append(("011", [(p[0], v[0]), (p[1], v[1])], ["B", "B"], 30.0, 0.05, "review", rv + " Circular at r0=7.5 with centre-of-mass drift 0.1 in +x, so the pair reaches the wall near t=22. Tests wall handling inside the domain.", "P-0045"))

    preds = {}
    for sid, pv, sp, dur, dt, acct, purpose, cites in specs:
        name = {"id": f"2026-12-10/r2/lab-b/{sid}"}
        d, pos, vel, species = make(name, pv, sp, dur, dt, acct, purpose, cites)
        dmin, dmax, last = predict_summary(pos, vel, species, dur, dt)
        cost = 1 + 0.02 * len(sp) * dur
        preds[sid] = {"account": acct, "species": sp, "r0_pairs": [round(math.dist(pos[i], pos[j]), 4)
                      for i in range(len(pos)) for j in range(i + 1, len(pos))],
                      "pred_min_sep": round(dmin, 3), "pred_max_sep": round(dmax, 3), "cost": round(cost, 2)}
        with open(os.path.join(OUT, f"{sid}.json"), "w") as f:
            json.dump(d, f, indent=2)
            f.write("\n")
        print(sid, acct, sp, preds[sid])
    with open(os.path.join(HERE, "pred_2026-12-10_r2.json"), "w") as f:
        json.dump(preds, f, indent=1)
        f.write("\n")
    print("research cost", round(sum(p["cost"] for p in preds.values() if p["account"] == "research"), 2))
    print("review cost", round(sum(p["cost"] for p in preds.values() if p["account"] == "review"), 2))


if __name__ == "__main__":
    main()
