"""Design check for 16-B lattice replicates (lab-b, Icarus), 2026-12-01.

1. Judged RMSE/L of the grant run 2026-11-30/r3/lab-b/001 against the B-B pairwise-sum model at rho = 0.3505
   (sets the predicted_error scale for a 16-body claim).
2. Minimum pair separation over T = 1 and maximum initial separation for three candidate lattices.
Usage: python3 -I grid16_design_2026-12-01.py <repo_root>
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("grid16_precheck", os.path.join(HERE, "grid16_precheck_2026-11-30.py"))
pc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pc)


def lattice(spacing, origin):
    return [[origin + spacing * ix, origin + spacing * iy] for iy in range(4) for ix in range(4)]


def rmse_over_L(a, b):
    tot = 0.0
    n = 0
    for sa, sb in zip(a, b):
        for pa, pb in zip(sa, sb):
            for k in range(2):
                tot += (pa[k] - pb[k]) ** 2
                n += 1
    return math.sqrt(tot / n) / pc.L


def main():
    repo = sys.argv[1]
    path = os.path.join(repo, "results", "2026-11-30", "r3", "lab-b", "001.json")
    with open(path) as f:
        r = json.load(f)
    obs = [[list(p["pos"]) for p in sorted(s["particles"], key=lambda p: p["id"])] for s in r["samples"]]
    model, _ = pc.run(pc.grid(), 1.0, dt_s=0.01, rho=pc.RHO)
    print("grant run 001 judged RMSE/L vs B-B model (rho 0.3505): %.5f" % rmse_over_L(obs, model))
    print("  bar at predicted_error 0.007: %.3f" % (3 * 0.007))

    for name, sp, org in [("G1 spacing 3.0 origin 0.25", 3.0, 0.25),
                          ("G2 spacing 3.2 origin 0.2", 3.2, 0.2),
                          ("G3 spacing 3.1 origin 0.35", 3.1, 0.35)]:
        g = lattice(sp, org)
        ds = [math.dist(g[i], g[j]) for i in range(16) for j in range(i + 1, 16)]
        traj, _ = pc.run(g, 1.0, dt_s=0.01)
        mind = min(math.dist(s[i], s[j]) for s in traj for i in range(16) for j in range(i + 1, 16))
        inside = all(0.0 < c < 10.0 for p in g for c in p)
        print("%s: init min %.3f max %.3f inside=%s model min sep over T=1 %.3f"
              % (name, min(ds), max(ds), inside, mind))
        print("   grid points:", [[round(c, 2) for c in p] for p in g][:4], "...")


if __name__ == "__main__":
    main()
