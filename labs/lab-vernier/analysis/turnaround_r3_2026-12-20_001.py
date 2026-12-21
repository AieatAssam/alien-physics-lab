"""Turnaround separation for 2026-12-20/r3/lab-vernier/001 (A-C head-on, speed 3) from a local quadratic fit
to the measured pair separation around its minimum (read-only). Bar: turnaround sep in [0.80, 0.90] (pre-registered).
Run: python3 -I turnaround_r3_2026-12-20_001.py <repo_root>
"""
import importlib.util, json, math, os, sys
import_root = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(import_root, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
rid = "2026-12-20/r3/lab-vernier/001"
req = json.load(open(os.path.join(import_root, "requests", rid + ".json")))
res = json.load(open(os.path.join(import_root, "results", rid + ".json")))
seps = [(s["t"], math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"])) for s in res["samples"]]
k = min(range(len(seps)), key=lambda i: seps[i][1])
win = seps[max(0, k - 4): k + 5]
# least-squares quadratic s(t) = a t^2 + b t + c over the window; vertex gives the turnaround
n = len(win); St = sum(t for t, _ in win); St2 = sum(t * t for t, _ in win); St3 = sum(t ** 3 for t, _ in win); St4 = sum(t ** 4 for t, _ in win)
Ss = sum(s for _, s in win); Sts = sum(t * s for t, s in win); St2s = sum(t * t * s for t, s in win)
M = [[St4, St3, St2], [St3, St2, St], [St2, St, n]]; v = [St2s, Sts, Ss]
def solve(M, v):
    import copy
    A = [row[:] + [v[i]] for i, row in enumerate(M)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]
        for r in range(3):
            if r != i:
                f = A[r][i] / A[i][i]
                for c in range(i, 4): A[r][c] -= f * A[i][c]
    return [A[i][3] / A[i][i] for i in range(3)]
a, b, c = solve(M, v)
t_vertex = -b / (2 * a)
sep_vertex = a * t_vertex ** 2 + b * t_vertex + c
raw_min = seps[k]
pred = cm.predict(req["setup"])
pmin = min(((math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]), s["t"]) for s in pred))
print(json.dumps({"rid": rid, "raw_min": [round(raw_min[1], 3), raw_min[0]], "quad_vertex": [round(sep_vertex, 3), round(t_vertex, 3)],
                  "model_min": [round(pmin[0], 3), pmin[1]], "bar": [0.80, 0.90],
                  "pass": 0.80 <= sep_vertex <= 0.90}))
