"""Score lab-c round-1 (2026-12-21) results against P-0050, P-0051, P-0052 predictors.

Usage: python3 -I score_r1_2026-12-21.py <repo_root>
Prints per run: in-domain flags, RMSE/L (pooled over sample, particle, coordinate; L = 10),
min observed pair separation over all samples (clean if >= 2.5, the P-0052 c1 split).
"""
import importlib.util
import json
import math
import os
import sys

ROOT = sys.argv[1]
L = 10.0
DOMS = {
    "P-0050": ({"A", "B", "C"}, (5.0, 9.0), 4),
    "P-0051": ({"A", "C"}, (1.5, 7.0), 2),
    "P-0052": ({"A", "B", "C"}, (5.0, 9.0), 4),
}
IDS = ["2026-12-21/r1/lab-c/%03d" % i for i in range(1, 10)]


def load(pid):
    path = os.path.join(ROOT, "papers", pid, "model.py")
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def in_dom(setup, dom):
    species, (lo, hi), nmax = dom
    parts = setup["particles"]
    if len(parts) > nmax or any(p["species"] not in species for p in parts):
        return False
    return all(lo - 1e-9 <= math.dist(parts[i]["pos"], parts[j]["pos"]) <= hi + 1e-9
               for i in range(len(parts)) for j in range(i + 1, len(parts)))


def rmse_L(pred, obs):
    se = n = 0
    for ps, os_ in zip(pred, obs):
        pm = {p["id"]: p["pos"] for p in ps["particles"]}
        for o in os_["particles"]:
            px, py = pm[o["id"]]
            se += (px - o["pos"][0]) ** 2 + (py - o["pos"][1]) ** 2
            n += 2
    return math.sqrt(se / n) / L


def min_sep(obs):
    best = float("inf")
    for s in obs:
        ps = s["particles"]
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                best = min(best, math.dist(ps[i]["pos"], ps[j]["pos"]))
    return best


models = {pid: load(pid) for pid in DOMS}
for rid in IDS:
    date, rnd, lab, num = rid.split("/")
    req = json.load(open(os.path.join(ROOT, "requests", date, rnd, lab, num + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", date, rnd, lab, num + ".json")))
    setup, obs = req["setup"], res["samples"]
    sp = "".join(sorted(p["species"] for p in setup["particles"]))
    ms = min_sep(obs)
    parts = [f"{rid[-3:]} acct={req['account']:8s} N={len(setup['particles'])} sp={sp:4s} "
             f"T={setup['duration']:4.1f} minsep={ms:5.2f} {'clean' if ms >= 2.5 else 'contact'}"]
    for pid, dom in DOMS.items():
        try:
            e = "%.4f" % rmse_L(models[pid].predict(setup), obs)
        except ValueError:
            e = "refused"
        parts.append(f"{pid}: in={in_dom(setup, dom)!s:5s} err={e}")
    print("  |  ".join(parts))


def rmse_L_upto(pred, obs, tmax):
    se = n = 0
    for ps, os_ in zip(pred, obs):
        if os_["t"] > tmax + 1e-9:
            break
        pm = {p["id"]: p["pos"] for p in ps["particles"]}
        for o in os_["particles"]:
            px, py = pm[o["id"]]
            se += (px - o["pos"][0]) ** 2 + (py - o["pos"][1]) ** 2
            n += 2
    return math.sqrt(se / n) / L


print("\n-- short-range B-C runs (pre-registered t<=1 test, model = P-0051 K table)")
for num in ("008", "009"):
    rid = "2026-12-21/r1/lab-c/" + num
    req = json.load(open(os.path.join(ROOT, "requests", "2026-12-21", "r1", "lab-c", num + ".json")))
    res = json.load(open(os.path.join(ROOT, "results", "2026-12-21", "r1", "lab-c", num + ".json")))
    obs = res["samples"]
    pred = models["P-0051"].predict(req["setup"])
    first = next((s["t"] for s in obs if math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) < 1.5), None)
    print(f"{num}: t<=1 RMSE/L={rmse_L_upto(pred, obs, 1.0):.4f}  t<=0.5 RMSE/L={rmse_L_upto(pred, obs, 0.5):.4f}"
          f"  first sep<1.5 at t={first}  sep0={math.dist(obs[0]['particles'][0]['pos'], obs[0]['particles'][1]['pos']):.3f}")
