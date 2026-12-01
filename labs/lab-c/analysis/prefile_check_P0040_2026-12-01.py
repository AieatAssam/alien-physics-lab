"""Pre-filing check (not an outcome): does P-0040's predict() accept each round-3 review layout?
predict() refuses runs whose predicted pair separation reaches 2.5 or below, so such runs cannot be judged.
Prints the minimum predicted pair separation over the run for each request. Read-only. Run with python3 -I.
"""
import importlib.util, json, math, os
REPO = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p0040", os.path.join(REPO, "papers/P-0040/model.py"))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
for n in range(1, 9):
    req = json.load(open(os.path.join(REPO, "out/requests/2026-12-01/r3/lab-c/%03d.json" % n)))
    setup = req["setup"]
    try:
        pred = model.predict(setup)
        mind = min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                   for s in pred for i in range(16) for j in range(i + 1, 16))
        print("%s accepted, min predicted pair sep over run = %.3f" % (req["request_id"], mind))
    except ValueError as e:
        print("%s REFUSED: %s" % (req["request_id"], e))
