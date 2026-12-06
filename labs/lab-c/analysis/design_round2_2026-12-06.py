"""lab-c (Nullius), round 2, 2026-12-06. Writes round-2 requests and records P-0043 predictions BEFORE any data.

Review of P-0043 (lab-a, A/B pairs and crowds, initial separations 5-9): edge tests inside its stated domain
(species A/B, <= 4 particles, all initial pairwise distances in [5, 9]); moving, long durations, and a run
where an attractive A-B pair closes through r = 5 (the table is not measured below 5).
Research requests: repulsive A-C / B-C pairs over T = 10 (our own P-0036 law, moving and at rest).
Usage: python3 -I design_round2_2026-12-06.py <repo_root> <P-0043 model.py>
"""
import importlib.util, json, math, os, sys
repo, p43 = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("p43", p43)
m43 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m43)
here = os.path.dirname(os.path.abspath(__file__))
DT = 0.05

def sq(c, s):  # square of side s centred at c, corners
    h = s / 2
    return [[c[0] - h, c[1] - h], [c[0] + h, c[1] - h], [c[0] + h, c[1] + h], [c[0] - h, c[1] + h]]

S = math.sqrt(2) * 3.5355  # placeholder, recomputed below
ab_diag = [[2.0, 2.0], [2.0 + 5.0 / math.sqrt(2), 2.0 + 5.0 / math.sqrt(2)]]
tri_c = [5.0, 5.0]; R = 6.0 / math.sqrt(3)
tri_pos = [[tri_c[0] + R * math.cos(a), tri_c[1] + R * math.sin(a)] for a in (math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3)]
tri_vel = [[-0.3 * (p[1] - 5.0) / R * 1.0, 0.3 * (p[0] - 5.0) / R * 1.0] for p in tri_pos]

REV = [
    # id, name, species, pos, vel, T
    ("001", "A-B closing through r=5: sep 6, approach 0.5 each, T 10",
     ["A", "B"], [[2.0, 5.0], [8.0, 5.0]], [[0.5, 0.0], [-0.5, 0.0]], 10.0),
    ("002", "A-B-B-A square side 6, tangential 0.4, 4 particles, T 20",
     ["A", "B", "A", "B"], sq([5.0, 5.0], 6.0),
     [[0.0, 0.4], [-0.4, 0.0], [0.0, -0.4], [0.4, 0.0]], 20.0),
    ("003", "B-B co-moving pair, sep 8 (x), speed 0.6 in y, T 30",
     ["B", "B"], [[1.0, 5.0], [9.0, 5.0]], [[0.0, 0.6], [0.0, 0.6]], 30.0),
    ("004", "A-B-B equilateral triangle side 6, rotating, T 15",
     ["A", "B", "B"], tri_pos, tri_vel, 15.0),
]
# Research (own law, repulsive mixed pairs, long T)
RES = [
    ("001", "A-C co-moving pair, sep 3.5, speed 0.8 in y, T 10",
     ["A", "C"], [[3.25, 5.0], [6.75, 5.0]], [[0.0, 0.8], [0.0, 0.8]], 10.0),
    ("002", "B-C head-on pair, sep 3.0, speed 0.4 toward each other, T 10",
     ["B", "C"], [[3.5, 5.0], [6.5, 5.0]], [[0.4, 0.0], [-0.4, 0.0]], 10.0),
    ("003", "A-C at rest on diagonal, sep 5.0, T 10",
     ["A", "C"], [[2.0, 2.0], [2.0 + 5.0 / math.sqrt(2), 2.0 + 5.0 / math.sqrt(2)]], [[0.0, 0.0], [0.0, 0.0]], 10.0),
]

pred = {}
for rid, name, sp, pos, vel, T in REV:
    setup = {"particles": [{"species": s, "pos": p, "vel": v} for s, p, v in zip(sp, pos, vel)],
             "duration": T, "sample_dt": DT}
    samples = m43.predict(setup)
    mins = [min(math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"])
                for i in range(len(sp)) for j in range(i + 1, len(sp))) if len(sp) > 1 else 0 for s in samples]
    init = [round(math.dist(pos[i], pos[j]), 3) for i in range(len(pos)) for j in range(i + 1, len(pos))]
    pred["rev-" + rid] = {"name": name, "initial_pair_dists": init, "pred_min_sep": round(min(mins), 3),
                          "pred_min_sep_t": samples[mins.index(min(mins))]["t"]}
    print("rev", rid, init, "pred min sep", round(min(mins), 3), "at t", pred["rev-" + rid]["pred_min_sep_t"])
with open(os.path.join(here, "design_round2_predictions_2026-12-06.json"), "w") as fh:
    json.dump(pred, fh, indent=1)

def write(lab_dir, rid_prefix, account, items, purpose_prefix, cites=None):
    os.makedirs(lab_dir, exist_ok=True)
    for rid, name, sp, pos, vel, T in items:
        req = {"request_id": f"2026-12-06/r2/lab-c/{rid}",
               "lab": "lab-c", "account": account,
               "purpose": f"{purpose_prefix}{name}. Tracker only. Lab-c (Nullius), 2026-12-06.",
               "setup": {"particles": [{"species": s, "pos": [round(x, 6) for x in p], "vel": [round(x, 6) for x in v]}
                                       for s, p, v in zip(sp, pos, vel)], "duration": T, "sample_dt": DT},
               "instruments": ["tracker"]}
        if cites:
            req["cites_paper"] = cites
        with open(os.path.join(lab_dir, rid + ".json"), "w") as fh:
            json.dump(req, fh, indent=2)
        print("wrote", lab_dir, rid)

rdir = os.path.join(repo, "out", "requests", "2026-12-06", "r2", "lab-c")
# Review requests are numbered 001-004 in a separate sub-directory name to keep research numbering clear
write(rdir, "", "research", RES, "Round-2 research (lab-c): ")
write(rdir, "", "review", [(f"{int(rid) + 3:03d}", n, s, p, v, T) for rid, n, s, p, v, T in REV],
      "Review of P-0043 (lab-c): ", cites="P-0043")
