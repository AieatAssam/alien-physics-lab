"""Score candidate P-0053 model.py on in-domain two-body runs. Usage: python3 -I check.py <repo_root>"""
import importlib.util, json, math, os, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("m", os.path.join(root, "out/papers/P-0053/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ids = ["2026-12-23/r3/lab-c/002","2026-12-23/r3/lab-c/003","2026-12-22/r3/lab-c/001","2026-12-22/r3/lab-c/002",
       "2026-12-22/r2/lab-c/001","2026-12-22/r2/lab-c/002","2026-12-21/r3/lab-c/001","2026-12-21/r3/lab-c/002",
       "2026-12-21/r3/lab-c/003","2026-12-21/r3/lab-c/014","2026-12-21/r1/lab-c/009"]
def rmse(samples, pred, tmax):
    se = 0.0; n = 0
    for s, q in zip(samples, pred):
        if s["t"] > tmax + 1e-9: break
        for p, z in zip(s["particles"], q["particles"]):
            se += (p["pos"][0]-z["pos"][0])**2 + (p["pos"][1]-z["pos"][1])**2; n += 1
    return math.sqrt(se / (2 * n)) / 10.0
for rid in ids:
    d, rnd, lab, n = rid.split("/")
    req = json.load(open(os.path.join(root, f"requests/{d}/{rnd}/{lab}/{n}.json")))
    res = json.load(open(os.path.join(root, f"results/{d}/{rnd}/{lab}/{n}.json")))
    pred = m.predict(req["setup"])
    print(rid, " ".join(f"t<={T}:{rmse(res['samples'], pred, T):.4f}" for T in (1.0, 1.5, 2.0, 3.0) if T <= req["setup"]["duration"] + 1e-9))
