"""Per-particle early acceleration for today's r1 pair runs (001-006), tracker positions.

For each particle, fit the displacement along the initial separation axis as
c2 t^2 + c3 t^3 over the window t <= TW (pre-contact: separations stay well above 2.5).
a0 = 2*c2 is the particle's acceleration at t = 0 along the axis.
"""
import json, sys, os
import numpy as np

RES = sys.argv[1]
REQ = sys.argv[2]
TW = 1.5
RUNS = {"001": "CC horizontal", "002": "CC diagonal", "003": "AC horizontal",
        "004": "AC diagonal", "005": "BC horizontal", "006": "BC diagonal"}

res = {}
for k in RUNS:
    d = json.load(open(os.path.join(RES, f"{k}.json")))
    req = json.load(open(os.path.join(REQ, f"{k}.json")))
    sp_of = {i: q["species"] for i, q in enumerate(req["setup"]["particles"])}
    samp = [s for s in d["samples"] if s["t"] <= TW + 1e-9]
    p_init = {i: {"pos": q["pos"]} for i, q in enumerate(req["setup"]["particles"])}
    e = np.array(p_init[1]["pos"]) - np.array(p_init[0]["pos"])
    r0 = float(np.linalg.norm(e)); e = e / r0
    t = np.array([s["t"] for s in samp])
    t = t[t > 0]; samp = [s for s in samp if s["t"] > 0]
    for pid in (0, 1):
        pos = np.array([[p for p in s["particles"] if p["id"] == pid][0]["pos"] for s in samp])
        along = (pos - np.array(p_init[pid]["pos"])) @ e
        X = np.column_stack([t**2, t**3])
        t = np.array([s["t"] for s in samp])
        c, *_ = np.linalg.lstsq(X, along, rcond=None)
        res[(k, pid)] = dict(species=sp_of[pid], a0=2 * c[0], r0=r0)
    print(k, RUNS[k], "r0=%.3f" % r0,
          [(res[(k, pid)]["species"], round(res[(k, pid)]["a0"], 4)) for pid in (0, 1)])

a = lambda k, pid: res[(k, pid)]["a0"]
print("a_C(CC)/a_C(AC) =", round(a("001", 1) / a("003", 1), 3), " (request 001 purpose predicted -0.56)")
print("a_C(AC)/a_C(BC) =", round(a("003", 1) / a("005", 1), 3), " (predicted 2.00 = g_AC/g_BC)")
print("a_A(AC)/a_C(AC) =", round(a("003", 0) / a("003", 1), 3))
print("a_B(BC)/a_C(BC) =", round(a("005", 0) / a("005", 1), 3))
for k1, k2 in [("001", "002"), ("003", "004"), ("005", "006")]:
    print("replicate", k1, k2, "a0 p0,p1:", [round(a(k1, i) - a(k2, i), 4) for i in (0, 1)])
