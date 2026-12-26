"""Generic scorer (lab-b). Runs a paper's predict(setup) against our own result files.

Error = RMSE over all (sample, particle) pairs of |pred - measured| / L, with L = 10.
Usage as a library:
    import score_lib as sl
    sl.score(model_path, request_id, root, t_max=None)  -> dict(rmse_over_L, n, in_domain_note)
"""
import importlib.util
import json
import math
import os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
L = 10.0
_cache = {}


def load_model(path):
    if path in _cache:
        return _cache[path]
    spec = importlib.util.spec_from_file_location("model_" + str(abs(hash(path))), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _cache[path] = mod
    return mod


def load_request(rid, root=ROOT):
    # request ids look like 2026-12-26/r2/lab-b/001
    p = os.path.join(root, "requests", rid + ".json")
    return json.load(open(p))


def load_result(rid, root=ROOT):
    p = os.path.join(root, "results", rid + ".json")
    return json.load(open(p))


def score(model_path, rid, root=ROOT, t_max=None):
    """Returns dict with rmse_over_L over samples with t <= t_max (all if None), and status."""
    req = load_request(rid, root)
    res = load_result(rid, root)
    setup = req["setup"]
    mod = load_model(model_path)
    try:
        pred = mod.predict(setup)
    except ValueError as e:
        return {"status": "refused", "reason": str(e)}
    se, n = 0.0, 0
    # predict() returns a list of {"t": ..., "particles": [{"id", "species", "pos"}, ...]}
    for smp, psmp in zip(res["samples"], pred):
        if t_max is not None and smp["t"] > t_max + 1e-9:
            break
        pmap = {q["id"]: q["pos"] for q in psmp["particles"]}
        for obs in smp["particles"]:
            pp = pmap[obs["id"]]
            dx = pp[0] - obs["pos"][0]
            dy = pp[1] - obs["pos"][1]
            se += dx * dx + dy * dy
            n += 1  # 2-D RMSE: mean of squared Euclidean error per particle-sample (matches logged P-0053 review numbers)
    return {"status": "ok", "rmse_over_L": math.sqrt(se / n) / L if n else float("nan"), "n": n}


def species_and_r(rid, root=ROOT):
    setup = load_request(rid, root)["setup"]
    sp = "".join(p["species"] for p in setup["particles"])
    pos = [p["pos"] for p in setup["particles"]]
    rs = []
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            rs.append(math.dist(pos[i], pos[j]))
    vmax = max(math.hypot(*p["vel"]) for p in setup["particles"])
    return sp, rs, vmax, setup["duration"]
