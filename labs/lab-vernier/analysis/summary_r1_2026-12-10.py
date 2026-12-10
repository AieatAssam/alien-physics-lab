"""Summarise 2026-12-10/r1 lab-vernier 001-010: species, initial seps, min pair separation (tracker) and time of first sub-1.0 and sub-0.3 approach, final separations."""
import json, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_results import load
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
for i in range(1, 11):
    rid = f"2026-12-10/r1/lab-vernier/{i:03d}"
    p = f"{ROOT}/results/{rid}.json"
    rq = json.load(open(p.replace("/results/", "/requests/")))
    parts = rq["setup"]["particles"]
    sp = "".join(q["species"] for q in parts)
    res = load(p)
    t = res["t"]; ids = sorted(res["pos"])
    seps = {}
    for a in range(len(ids)):
        for b in range(a+1, len(ids)):
            seps[(a, b)] = np.linalg.norm(res["pos"][ids[a]] - res["pos"][ids[b]], axis=1)
    s0 = {k: round(float(v[0]), 2) for k, v in seps.items()}
    summ = []
    for k, v in seps.items():
        v = np.where(np.isnan(v), np.inf, v)
        mn = float(np.min(v)); tmn = float(t[int(np.argmin(v))])
        tfc = next((float(t[j]) for j in range(len(v)) if v[j] < 0.3), None)
        summ.append(f"{sp[k[0]]}{sp[k[1]]}{k}: sep0={s0[k]} min={mn:.2f}@{tmn:.2f} first<0.3={tfc} final={float(v[-1]):.2f}")
    print(rid, sp, f"T={t[-1]:.1f} cost={res['cost']}", "| events:", len(res["events"]))
    for x in summ: print("   ", x)
