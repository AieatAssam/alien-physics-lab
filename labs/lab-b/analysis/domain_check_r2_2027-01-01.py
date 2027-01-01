"""Domain check (lab-b, 2027-01-01). Usage: python3 -I domain_check.py <repo> <model.py> <rid>...
Reports N, species, min/max initial pair separation, and whether predict() accepts the setup."""
import importlib.util, json, math, os, sys

def load(path):
    spec = importlib.util.spec_from_file_location("m", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

root, model_path, rids = sys.argv[1], sys.argv[2], sys.argv[3:]
mod = load(model_path)
for rid in rids:
    req = json.load(open(os.path.join(root, "requests", rid + ".json")))
    setup = req["setup"]
    P = [p["pos"] for p in setup["particles"]]
    seps = [math.dist(P[i], P[j]) for i in range(len(P)) for j in range(i + 1, len(P))]
    sp = "".join(p["species"] for p in setup["particles"])
    try:
        mod.predict(setup)
        ok = "accepted"
    except Exception as e:
        ok = "REFUSED: " + str(e)
    print(rid, "N=%d" % len(P), "species=" + sp, "T=%s" % setup["duration"],
          "minsep=%.4f" % min(seps) if seps else "", "maxsep=%.4f" % max(seps) if seps else "", ok)
