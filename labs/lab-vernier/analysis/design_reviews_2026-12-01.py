"""Design check for lab-vernier's 2026-12-01 reviews of P-0039 (lab-a) and P-0040 (lab-b). Stdlib only.

For each candidate setup: run the paper's own predict() (refusals count as out of scope), then estimate
  - the zero-force null as RMSE/L between the static initial positions and the paper's predicted trajectory
    (a stand-in for the measured trajectory before any data exist), and
  - the minimum predicted pair separation.
Run:  python3 -I design_reviews_2026-12-01.py <repo_root>
"""
import importlib.util
import math
import os
import sys

L = 10.0


def load(repo, pid):
    spec = importlib.util.spec_from_file_location("m_" + pid.replace("-", "_"),
                                                  os.path.join(repo, "papers", pid, "model.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def setup(parts, T, dt):
    return {"particles": [{"species": s, "pos": list(p), "vel": [0.0, 0.0]} for s, p in parts],
            "duration": T, "sample_dt": dt}


def estimate(mod, parts, T, dt):
    su = setup(parts, T, dt)
    try:
        samples = mod.predict(su)
    except ValueError as ex:
        return "REFUSED: " + str(ex)
    init = [p for _, p in parts]
    se, n, minsep = 0.0, 0, float("inf")
    for s in samples:
        for k, q in enumerate(s["particles"]):
            se += (q["pos"][0] - init[k][0]) ** 2 + (q["pos"][1] - init[k][1]) ** 2
            n += 2
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                minsep = min(minsep, math.dist(s["particles"][i]["pos"], s["particles"][j]["pos"]))
    null = math.sqrt(se / n) / L
    last = samples[-1]["particles"]
    return f"null_est={null:.4f} min_pred_sep={minsep:.3f} end_sep={math.dist(last[0]['pos'], last[1]['pos']):.3f}"


def main(repo):
    p39 = load(repo, "P-0039")
    print("P-0039 (A/B pairs at rest, r0 in [6.5, 7.5]; predict() accepts [3.9, 7.1])")
    for label, sp in [("AA", ("A", "A")), ("AB", ("A", "B")), ("BB", ("B", "B"))]:
        for r0 in (6.5, 7.1, 7.3, 7.5):
            # binary-exact pair along x, centred on y = 2.0 (A at x0, B at x0 + r0)
            x0 = 5.0 - r0 / 2
            parts = [(sp[0], [x0, 2.0]), (sp[1], [x0 + r0, 2.0])]
            for T in (4.0, 10.0):
                print(f"  {label} r0={r0} T={T}: {estimate(p39, parts, T, 0.01 if T <= 4 else 0.005)}")

    p40 = load(repo, "P-0040")
    print("P-0040 (16 B, T <= 1, lattice claim; predict() accepts any 16-B layout with pair separations in [3, 13.6])")
    for spacing in (3.0, 3.1, 3.2):
        for origin in (0.05, 0.35, 0.6):
            parts = [("B", [origin + spacing * c, origin + spacing * r]) for r in range(4) for c in range(4)]
            if origin + 3 * spacing > L:
                continue
            print(f"  lattice s={spacing} origin={origin} T=1.0: {estimate(p40, parts, 1.0, 0.001)}")


if __name__ == "__main__":
    main(sys.argv[1])
