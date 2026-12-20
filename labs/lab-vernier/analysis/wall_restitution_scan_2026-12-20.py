"""Offline scan of the wall rule for the frozen A-C pair law (read-only, no new requests).
Replaces specular reflection (restitution e=1) by v_normal -> -e * v_normal at each wall, and reports whole-run
RMSE/L for the A-C runs that reach a wall. Run: python3 -I wall_restitution_scan_2026-12-20.py <repo_root>
"""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
L = 10.0
RUNS = ["2026-12-11/r2/lab-vernier/00%d" % i for i in range(1, 7)] + \
       ["2026-12-13/r3/lab-vernier/001", "2026-12-13/r3/lab-vernier/002", "2026-12-13/r3/lab-vernier/006"]


def step(pos, vel, sp, h, e):
    k1p, k1v = vel, cm.accel(pos, sp)
    p2 = cm._shift(pos, k1p, h / 2); v2 = cm._shift(vel, k1v, h / 2)
    k2p, k2v = v2, cm.accel(p2, sp)
    p3 = cm._shift(pos, k2p, h / 2); v3 = cm._shift(vel, k2v, h / 2)
    k3p, k3v = v3, cm.accel(p3, sp)
    p4 = cm._shift(pos, k3p, h); v4 = cm._shift(vel, k3v, h)
    k4p, k4v = v4, cm.accel(p4, sp)
    np_, nv = [], []
    for i in range(len(pos)):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h / 6 * (k1p[i][k] + 2 * k2p[i][k] + 2 * k3p[i][k] + k4p[i][k])
            vv[k] = vel[i][k] + h / 6 * (k1v[i][k] + 2 * k2v[i][k] + 2 * k3v[i][k] + k4v[i][k])
            if pp[k] < 0.0:
                pp[k], vv[k] = -pp[k], -e * vv[k]
            elif pp[k] > L:
                pp[k], vv[k] = 2 * L - pp[k], -e * vv[k]
        np_.append(pp); nv.append(vv)
    return np_, nv


def predict_e(setup, e):
    parts = setup["particles"]
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]
    vel = [list(map(float, p["vel"])) for p in parts]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"])
    out = []
    t = 0.0
    for i in range(int(round(dur / dt)) + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(cm.H, target - t)
            pos, vel = step(pos, vel, sp, h, e)
            t += h
        t = target
        out.append([list(q) for q in pos])
    return out


def rmse(rid, e):
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    pred = predict_e(req["setup"], e)
    se = cnt = 0
    for k, s in enumerate(res["samples"]):
        for a, b in zip(s["particles"], pred[k]):
            for c in range(2):
                se += (a["pos"][c] - b[c]) ** 2; cnt += 1
    return math.sqrt(se / cnt) / L


if __name__ == "__main__":
    es = [1.0, 0.95, 0.9, 0.8, 0.7, 0.5, 0.0]
    print("run".ljust(30), *[f"e={e:<5}" for e in es])
    for rid in RUNS:
        print(rid.ljust(30), *[f"{rmse(rid, e):<7.4f}" for e in es])
