import importlib.util, json, math, os, sys
REPO = sys.argv[1]
sys.path.insert(0, os.path.join(REPO, "out/labs/lab-vernier/analysis"))
import importlib.util as u
spec = u.spec_from_file_location("sc", os.path.join(REPO, "out/labs/lab-vernier/analysis/wall_restitution_scan_2026-12-20.py"))
sc = u.module_from_spec(spec); spec.loader.exec_module(sc)
cm = sc.cm
def step_a(pos, vel, sp, h, a):
    k1p, k1v = vel, cm.accel(pos, sp)
    p2 = cm._shift(pos, k1p, h/2); v2 = cm._shift(vel, k1v, h/2); k2p, k2v = v2, cm.accel(p2, sp)
    p3 = cm._shift(pos, k2p, h/2); v3 = cm._shift(vel, k2v, h/2); k3p, k3v = v3, cm.accel(p3, sp)
    p4 = cm._shift(pos, k3p, h); v4 = cm._shift(vel, k3v, h); k4p, k4v = v4, cm.accel(p4, sp)
    np_, nv = [], []
    for i in range(len(pos)):
        pp, vv = [0.0, 0.0], [0.0, 0.0]
        for k in range(2):
            pp[k] = pos[i][k] + h/6*(k1p[i][k]+2*k2p[i][k]+2*k3p[i][k]+k4p[i][k])
            vv[k] = vel[i][k] + h/6*(k1v[i][k]+2*k2v[i][k]+2*k3v[i][k]+k4v[i][k])
            lo, hi = a, sc.L - a
            if pp[k] < lo: pp[k], vv[k] = 2*lo - pp[k], -vv[k]
            elif pp[k] > hi: pp[k], vv[k] = 2*hi - pp[k], -vv[k]
        np_.append(pp); nv.append(vv)
    return np_, nv
def pred_a(setup, a):
    parts = setup["particles"]; sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    dur, dt = float(setup["duration"]), float(setup["sample_dt"]); out = []; t = 0.0
    for i in range(int(round(dur/dt))+1):
        target = round(i*dt, 9)
        while t < target - 1e-12:
            h = min(cm.H, target - t); pos, vel = step_a(pos, vel, sp, h, a); t += h
        t = target; out.append([list(q) for q in pos])
    return out
def rmse_a(rid, a):
    req = json.load(open(os.path.join(REPO, "requests", rid+".json"))); res = json.load(open(os.path.join(REPO, "results", rid+".json")))
    pred = pred_a(req["setup"], a); se = cnt = 0
    for k, s in enumerate(res["samples"]):
        for x, y in zip(s["particles"], pred[k]):
            for c in range(2): se += (x["pos"][c]-y[c])**2; cnt += 1
    return math.sqrt(se/cnt)/sc.L
As = [0.0, 0.05, 0.1, 0.2]
print("run".ljust(30), *[f"a={a:<6}" for a in As])
for rid in sc.RUNS:
    print(rid.ljust(30), *[f"{rmse_a(rid, a):<8.4f}" for a in As])
