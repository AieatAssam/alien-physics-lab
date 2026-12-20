"""Split A-C run error into interior (before any particle comes within 0.5 of a wall, per the frozen model)
and after first wall approach. Read-only. Run: python3 -I ac_wall_split_2026-12-20.py <repo_root> <rid> [...]
"""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
L = 10.0
for rid in sys.argv[2:]:
    req = json.load(open(os.path.join(REPO, "requests", rid + ".json")))
    res = json.load(open(os.path.join(REPO, "results", rid + ".json")))
    setup = req["setup"]; pred = cm.predict(setup); samp = res["samples"]
    t_wall = None
    for s in pred:
        for p in s["particles"]:
            x, y = p["pos"]
            if min(x, y, L - x, L - y) < 0.5:
                t_wall = s["t"]; break
        if t_wall is not None:
            break
    se = [[0.0, 0], [0.0, 0]]  # [sum, count] interior, after
    worst = 0.0
    for k, s in enumerate(samp):
        part = 0 if (t_wall is None or s["t"] < t_wall) else 1
        for a, b in zip(s["particles"], pred[k]["particles"]):
            for c in range(2):
                se[part][0] += (a["pos"][c] - b["pos"][c]) ** 2; se[part][1] += 1
    f = lambda q: math.sqrt(q[0] / q[1]) / L if q[1] else float("nan")
    print(f"{rid} T={setup['duration']} first_wall_approach(<0.5)={t_wall} "
          f"interior={f(se[0]):.4f} after_wall={f(se[1]):.4f} whole={f([se[0][0]+se[1][0], se[0][1]+se[1][1]]):.4f}")
