"""Pre-registered prediction for MOVING mixed-species particles (lab-c, round 3, 2026-12-05).
Written BEFORE any run of these requests. Scoring is deferred to the next session.

Question: does the at-rest pair law of P-0036 (lab-a; charge-mass pair law, A, B, C, separations 3 to 5)
predict the motion of particles that START WITH VELOCITY, with no velocity term added?
Model (unchanged from P-0036 model.py):
    F_ij = q_i q_j K(r) / r^2.5 along the line of centres; accel_i = F / m_i
    q_A = 1.0, q_B = 0.5, q_C = -0.5;  m_A = 1.0, m_B = 0.72, m_C = 0.42
    K(r): P-0029 table, piecewise linear, held constant below r = 5.
For the 3-particle run: pairwise sum over the three pairs (A-B, A-C, B-C). No same-species pair appears.
Integrator: RK4, step 0.001. Walls: specular at 0 and 10 (the walls are not reached by any design below).

Designs (tracker only, T = 2.0, sample_dt = 0.01, 200 samples; T = 2 is the P-0036 duration limit):
  M1 A-B, perpendicular velocities (A up, B down), sep 4.5
  M2 A-C, co-moving (both +x), sep 3.5
  M3 B-C, receding (B -x, C +x), sep 3.5
  M4 A-B, slow approach, sep 4.5 (closing speed 0.2 from velocities)
  M5 A-C, receding, sep 3.5 (A -x, C +x)
  M6 A, B, C rigid rotation of an equilateral triangle, side 4.5, centre (5, 5), angular speed 0.15

Judge (per run): RMSE / L, L = 10, over every particle, both coordinates, all sample times t > 0.
Bar per run: 0.021 (= 3 x 0.007, the P-0036 predicted error and the standard judged bar).
Rule (fixed before data):
  - SUPPORTED: at least 5 of 6 runs have RMSE/L <= 0.021, AND the force matters: the law's own
    prediction differs from the free-flight prediction (same initial conditions, K = 0) by RMSE/L >= 0.012
    on at least 4 of 6 runs. Pre-computed on 2026-12-05 (before data): 0.0165, 0.0383, 0.0165, 0.0187,
    0.0327, 0.0253, so all six pass this part. (Changed from a 0.03 test of free flight against the
    measurement, which only 2 of 6 designs could reach even with a correct law.)
  - REFUTED: at least 3 of 6 runs have RMSE/L > 0.021 (velocity dependence or superposition failure).
  - INCONCLUSIVE: otherwise.
  - Out of domain: a run whose predicted minimum pair separation drops below 2.5 is excluded and noted.
    Since in-domain is defined for the at-rest law by separation 3 to 5, the initial separation of
    every run is 3.0 to 5.0.
Usage: python3 -I prereg_moving_2026-12-05.py <repo_root>
Writes: out/requests/2026-12-05/r3/lab-c/001..006.json and the predictions json next to this script.
"""
import json, math, os, sys

L = 10.0
H = 0.001
P = 2.5
R_TAB = [5.0, 6.0, 7.0, 8.0, 9.0]
K_TAB = [17.834, 16.617, 15.121, 13.432, 11.624]
Q = {"A": 1.0, "B": 0.5, "C": -0.5}
M = {"A": 1.0, "B": 0.72, "C": 0.42}
T_END = 2.0
DT = 0.01


def k_of_r(r):
    if r <= R_TAB[0]:
        return K_TAB[0]
    if r >= R_TAB[-1]:
        return K_TAB[-1]
    for i in range(len(R_TAB) - 1):
        if R_TAB[i] <= r <= R_TAB[i + 1]:
            f = (r - R_TAB[i]) / (R_TAB[i + 1] - R_TAB[i])
            return K_TAB[i] + f * (K_TAB[i + 1] - K_TAB[i])
    raise ValueError(r)


def accel(pos, sp, with_force):
    n = len(pos)
    out = [[0.0, 0.0] for _ in range(n)]
    if not with_force:
        return out
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            dx = pos[j][0] - pos[i][0]
            dy = pos[j][1] - pos[i][1]
            r = math.hypot(dx, dy)
            f = Q[sp[i]] * Q[sp[j]] * k_of_r(r) / r ** P  # pair force, positive = attraction for like signs
            # Direction: force on i toward j scaled by q_i q_j; the sign convention follows P-0036
            # model.py: accel_i = qq * K / r^P * u / m_i with u = (x_j - x_i)/r, applied to the first particle.
            out[i][0] += f * dx / r / M[sp[i]]
            out[i][1] += f * dy / r / M[sp[i]]
    return out


def rk4_run(pos0, vel0, sp, with_force, T=T_END, dt=DT, h=H):
    pos = [list(p) for p in pos0]
    vel = [list(v) for v in vel0]
    n = len(pos)
    res = [{"t": 0.0, "pos": [list(p) for p in pos]}]
    steps_per_sample = int(round(dt / h))
    nsamp = int(round(T / dt))
    min_sep = min(math.dist(pos[i], pos[j]) for i in range(n) for j in range(i + 1, n)) if n > 1 else L
    for s in range(1, nsamp + 1):
        for _ in range(steps_per_sample):
            a1 = accel(pos, sp, with_force)
            k1x = [list(v) for v in vel]
            k1v = a1
            p2 = [[pos[i][c] + h / 2 * k1x[i][c] for c in range(2)] for i in range(n)]
            v2 = [[vel[i][c] + h / 2 * k1v[i][c] for c in range(2)] for i in range(n)]
            a2 = accel(p2, sp, with_force)
            p3 = [[pos[i][c] + h / 2 * v2[i][c] for c in range(2)] for i in range(n)]
            v3 = [[vel[i][c] + h / 2 * a2[i][c] for c in range(2)] for i in range(n)]
            a3 = accel(p3, sp, with_force)
            p4 = [[pos[i][c] + h * v3[i][c] for c in range(2)] for i in range(n)]
            v4 = [[vel[i][c] + h * a3[i][c] for c in range(2)] for i in range(n)]
            a4 = accel(p4, sp, with_force)
            pos = [[pos[i][c] + h / 6 * (k1x[i][c] + 2 * v2[i][c] + 2 * v3[i][c] + v4[i][c]) for c in range(2)]
                   for i in range(n)]
            vel = [[vel[i][c] + h / 6 * (k1v[i][c] + 2 * a2[i][c] + 2 * a3[i][c] + a4[i][c]) for c in range(2)]
                   for i in range(n)]
            for i in range(n):
                for c in range(2):
                    if pos[i][c] < 0.0:
                        pos[i][c] = -pos[i][c]; vel[i][c] = -vel[i][c]
                    elif pos[i][c] > L:
                        pos[i][c] = 2 * L - pos[i][c]; vel[i][c] = -vel[i][c]
            if n > 1:
                min_sep = min(min_sep, min(math.dist(pos[i], pos[j]) for i in range(n) for j in range(i + 1, n)))
        res.append({"t": round(s * dt, 6), "pos": [list(p) for p in pos]})
    return res, min_sep


def rmse_over_L(pred, meas):
    """pred, meas: lists of samples (t > 0 only), each a list of [x,y] per particle."""
    se, cnt = 0.0, 0
    for a, b in zip(pred, meas):
        for p, q in zip(a, b):
            se += (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
            cnt += 2
    return math.sqrt(se / cnt) / L


DESIGNS = [
    {"id": "001", "name": "M1 A-B perpendicular", "sp": ["A", "B"],
     "pos": [[4.0, 4.0], [8.5, 4.0]], "vel": [[0.0, 0.5], [0.0, -0.5]]},
    {"id": "002", "name": "M2 A-C co-moving", "sp": ["A", "C"],
     "pos": [[3.0, 6.0], [3.0, 2.5]], "vel": [[0.5, 0.0], [0.5, 0.0]]},
    {"id": "003", "name": "M3 B-C receding", "sp": ["B", "C"],
     "pos": [[3.0, 5.0], [6.5, 5.0]], "vel": [[-0.5, 0.0], [0.5, 0.0]]},
    {"id": "004", "name": "M4 A-B slow approach", "sp": ["A", "B"],
     "pos": [[2.75, 8.0], [7.25, 8.0]], "vel": [[0.1, 0.0], [-0.1, 0.0]]},
    {"id": "005", "name": "M5 A-C receding", "sp": ["A", "C"],
     "pos": [[4.5, 3.5], [8.0, 3.5]], "vel": [[-0.3, 0.0], [0.3, 0.0]]},
]
# M6: equilateral triangle, side 4.0, circumradius R = 4/sqrt(3), centre (5,5), rigid rotation w = 0.15
_R = 4.5 / math.sqrt(3)
_w = 0.15
_angles = [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3]
_pos6 = [[5.0 + _R * math.cos(a), 5.0 + _R * math.sin(a)] for a in _angles]
_vel6 = [[-_w * (p[1] - 5.0), _w * (p[0] - 5.0)] for p in _pos6]
DESIGNS.append({"id": "006", "name": "M6 A-B-C rotating triangle side 4.5", "sp": ["A", "B", "C"],
                "pos": _pos6, "vel": _vel6})


def request_obj(d):
    parts = [{"species": s, "pos": [round(x, 6) for x in p], "vel": [round(v, 6) for v in vv]}
             for s, p, vv in zip(d["sp"], d["pos"], d["vel"])]
    return {
        "request_id": f"2026-12-05/r3/lab-c/{d['id']}",
        "lab": "lab-c",
        "account": "research",
        "purpose": ("Pre-registered moving-particle test (analysis/prereg_moving_2026-12-05.py): "
                    f"{d['name']}. Does the P-0036 at-rest pair law predict motion with initial velocity? "
                    "Tracker only, T 2, sample_dt 0.01."),
        "setup": {"particles": parts, "duration": T_END, "sample_dt": DT},
        "instruments": ["tracker"],
    }


def main(repo_root):
    here = os.path.dirname(os.path.abspath(__file__))
    preds = {}
    for d in DESIGNS:
        pos0, vel0, sp = d["pos"], d["vel"], d["sp"]
        r0 = min(math.dist(pos0[i], pos0[j]) for i in range(len(pos0)) for j in range(i + 1, len(pos0)))
        walls = min(min(c, L - c) for p in pos0 for c in p)
        withf, msep = rk4_run(pos0, vel0, sp, True)
        free, _ = rk4_run(pos0, vel0, sp, False)
        preds[d["id"]] = {
            "name": d["name"], "species": sp, "initial_min_sep": round(r0, 4),
            "predicted_min_sep_during_run": round(msep, 4),
            "in_domain_initial_sep_3_5": 3.0 - 1e-9 <= r0 <= 5.0 + 1e-9,
            "min_wall_clearance_t0": round(walls, 3),
            "prediction_samples": withf,          # the law, pairwise, with initial velocity
            "free_flight_samples": free,          # comparator, K = 0
        }
        print(f"{d['id']} {d['name']}: init min sep {r0:.3f}, predicted min sep {msep:.3f}, "
              f"wall clearance {walls:.2f}, end positions {[[round(c, 3) for c in p] for p in withf[-1]['pos']]}")
    with open(os.path.join(here, "prereg_moving_predictions_2026-12-05.json"), "w") as fh:
        json.dump({"rule": __doc__.split("Rule (fixed before data):")[1].split("Out of domain")[0].strip(),
                   "runs": preds}, fh)
    req_dir = os.path.join(repo_root, "out", "requests", "2026-12-05", "r3", "lab-c")
    os.makedirs(req_dir, exist_ok=True)
    for d in DESIGNS:
        with open(os.path.join(req_dir, d["id"] + ".json"), "w") as fh:
            json.dump(request_obj(d), fh, indent=2)
    print("wrote", len(DESIGNS), "requests to", req_dir)


if __name__ == "__main__":
    main(sys.argv[1])
