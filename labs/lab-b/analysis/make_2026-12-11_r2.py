"""Round-2 2026-12-11 research requests: same-species and mixed free falls at new separations.
Pre-run with lawlib (flat K) to record predicted min separation before filing.
Usage: python3 -I <this> <repo_root>"""
import sys, os, json, math
root = sys.argv[1]
sys.path.insert(0, os.path.join(root, "labs/lab-b/analysis"))
import lawlib

DT = 0.05
L = 10.0
def pair_at_rest(sp1, sp2, sep, y=5.0):
    xc = 5.0
    return [{"species": sp1, "pos": [xc - sep / 2, y], "vel": [0.0, 0.0]},
            {"species": sp2, "pos": [xc + sep / 2, y], "vel": [0.0, 0.0]}]

specs = [
    ("001", "C-C free fall from rest, sep 4, T1.9 (stays above 2.5): short-range C self-term shape (r1/008 at sep 6 fails bar 0.01).",
     pair_at_rest("C", "C", 4.0), 1.9),
    ("002", "C-C free fall from rest, sep 8.5, T6: far-side C self-term shape (C-C orbits at r0 5, 7, 8.5 all fail).",
     pair_at_rest("C", "C", 8.5), 6.0),
    ("003", "A-A free fall from rest, sep 4, T1.9 (stays above 2.5): A self-term at mid-short range (r1/007 at sep 6 passes at 0.0047).",
     pair_at_rest("A", "A", 4.0), 1.4),
    ("004", "A-B free fall from rest, sep 4.5, T2.5 (stays above 2.5): mixed attraction at short range before contact (r1/009 at sep 6 passes).",
     pair_at_rest("A", "B", 4.5), 2.5),
]
base = os.path.join(root, "out/requests/2026-12-11/r2/lab-b")
os.makedirs(base, exist_ok=True)
for num, purpose, parts, T in specs:
    pos0 = [p["pos"] for p in parts]; vel0 = [p["vel"] for p in parts]
    sp = [p["species"] for p in parts]
    times = [round(i * DT, 9) for i in range(int(round(T / DT)) + 1)]
    pred = lawlib.simulate(pos0, vel0, sp, times)
    mins = min(math.dist(pp[0], pp[1]) for pp in pred)
    n = len(parts)
    cost = 1 + 0.02 * n * T
    req = {"request_id": "2026-12-11/r2/lab-b/" + num, "lab": "lab-b", "account": "research",
           "purpose": purpose + " Pre-run lawlib min sep %.2f." % mins,
           "setup": {"particles": parts, "duration": T, "sample_dt": DT},
           "instruments": ["tracker"]}
    json.dump(req, open(os.path.join(base, num + ".json"), "w"), indent=2)
    print(num, "pred_min_sep=%.2f cost=%.2f" % (mins, cost))
