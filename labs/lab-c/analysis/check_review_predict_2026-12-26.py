"""Confirm P-0054 and P-0055 predict() accept every lab-c round-3 review setup (no refusal) and report end positions."""
import importlib.util, json, sys, glob, os
root = sys.argv[1]
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
m54 = load(os.path.join(root, "papers/P-0054/model.py"), "p54")
m55 = load(os.path.join(root, "papers/P-0055/model.py"), "p55")
for f in sorted(glob.glob(os.path.join(root, "out/requests/2026-12-26/r3/lab-c/*.json"))):
    req = json.load(open(f))
    if req.get("cites_paper") not in ("P-0054", "P-0055"): continue
    mod = m54 if req["cites_paper"] == "P-0054" else m55
    st = req["setup"]
    try:
        S = mod.predict(st)
        last = S[-1]["particles"]
        print(os.path.basename(f), req["cites_paper"], "samples", len(S), "end", [p["pos"] for p in last])
    except Exception as e:
        print(os.path.basename(f), "REFUSED:", e)
