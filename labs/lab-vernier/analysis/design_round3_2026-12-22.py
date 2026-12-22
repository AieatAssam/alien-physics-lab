"""Round-3 designs (lab-vernier, 2026-12-22). Pre-registered; written before any round-3 result exists.
Run: python3 -I design_round3_2026-12-22.py <repo_root>
Checks each design against the frozen charge-mass model (read-only): initial min pair spacing, model min pair
separation over the run, and the closest approach of any particle to a wall (wall contact is a separate effect).
"""
import importlib.util, json, math, os, sys
REPO = sys.argv[1]
spec = importlib.util.spec_from_file_location("cm", os.path.join(REPO, "labs/lab-vernier/analysis/charge_mass_model_2026-12-14.py"))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

P = lambda sp, pos, vel: {"species": sp, "pos": pos, "vel": vel}
DESIGNS = {
    # Grant run: copied verbatim from the awarded proposal (grants/2026-12-22/proposals/lab-vernier.json)
    "grant_8body_T20": dict(account="grant", duration=20.0, particles=[
        P("A", [1.5, 1.5], [0.3, 0.0]), P("B", [5.0, 1.5], [0.0, 0.3]), P("C", [8.5, 1.5], [-0.3, 0.0]),
        P("A", [1.5, 5.0], [0.0, -0.3]), P("B", [5.0, 5.0], [0.3, 0.3]), P("C", [8.5, 5.0], [-0.2, 0.2]),
        P("A", [1.5, 8.5], [0.3, -0.2]), P("B", [5.0, 8.5], [0.0, -0.3])]),
    # P-0051 domain-edge probe (A-C, species and r_range 1.5 to 7, max 2 particles): head-on, moving, from sep 1.5.
    # Closing speed 0.6; the model turns the pair at sep ~1.48 near t 1.1 and pushes particles to the walls at t 1.79, so T is set to 1.7 (before wall contact). Samples with model separation < 0.3 are excluded.
    "research_AC_headon_sep1.5_T1.7": dict(account="research", duration=1.7, particles=[
        P("A", [4.25, 5.0], [0.3, 0.0]), P("C", [5.75, 5.0], [-0.3, 0.0])]),
}
SAMPLE_DT = {k: None for k in DESIGNS}

def min_sep(ps):
    return min(math.dist(ps[i], ps[j]) for i in range(len(ps)) for j in range(i + 1, len(ps)))

if __name__ == "__main__":
    for name, d in DESIGNS.items():
        T = d["duration"]; sdt = round(T / 2000, 9)
        setup = {"particles": d["particles"], "duration": T, "sample_dt": sdt}
        pred = cm.predict(setup)
        pos_all = [[p["pos"] for p in s["particles"]] for s in pred]
        init = min_sep(pos_all[0])
        msep = min(min_sep(ps) for ps in pos_all)
        wall = min(min(min(x, 10 - x, y, 10 - y) for x, y in ps) for ps in pos_all)
        infall = next((s["t"] for s in pred if min_sep([p["pos"] for p in s["particles"]]) < 2.0), None)
        print(f"{name}: n={len(d['particles'])} T={T} sample_dt={sdt} init_min_sep={init:.3f} "
              f"model_min_sep={msep:.3f} model_min_wall_clear={wall:.3f} first_sub2_t={infall} cost={1+0.02*len(d['particles'])*T:.2f}")

def first_wall_t(pred, eps=0.05):
    for s in pred:
        for p in s["particles"]:
            x, y = p["pos"]
            if min(x, 10 - x, y, 10 - y) < eps:
                return s["t"]
    return None

if __name__ == "__main__":
    for name, d in DESIGNS.items():
        T = d["duration"]; sdt = round(T / 2000, 9)
        pred = cm.predict({"particles": d["particles"], "duration": T, "sample_dt": sdt})
        print(f"  {name}: first_wall_contact_t(model, eps 0.05)={first_wall_t(pred)}")
