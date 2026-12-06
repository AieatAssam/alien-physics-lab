"""For random in-domain N=4 A/B layouts, time the first pair crossing below 5 and below 2 under lab-a's predict().
Run: python3 -I this.py <repo_root>."""
import importlib.util, math, random, sys
sys.path.insert(0, sys.argv[1] + "/out/labs/lab-b/analysis")
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p43", root + "/papers/P-0043/model.py")
p43 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p43)
import importlib
rd = importlib.import_module("review_P0043_design_2026-12-06".replace("-", "_")) if False else None

def rand_layout(rng):
    while True:
        pts = [[rng.uniform(0.8, 9.2), rng.uniform(0.8, 9.2)]]
        tries = 0
        while len(pts) < 4 and tries < 5000:
            tries += 1
            c = [rng.uniform(0.8, 9.2), rng.uniform(0.8, 9.2)]
            if all(5.1 <= math.dist(c, q) <= 8.9 for q in pts):
                pts.append(c)
        if len(pts) == 4 and all(5.1 <= math.dist(pts[i], pts[j]) <= 8.9 for i in range(4) for j in range(i+1, 4)):
            break
    sp = [rng.choice("AB") for _ in range(4)]
    vs = []
    for _ in range(4):
        th = rng.uniform(0, 2*math.pi); s = rng.uniform(0.0, 0.5)
        vs.append([s*math.cos(th), s*math.sin(th)])
    return [(sp[i], pts[i], vs[i]) for i in range(4)]

def first_cross(L, thr, T=30.0, dt=0.01):
    setup = {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in L],
             "duration": T, "sample_dt": dt}
    traj = p43.predict(setup)
    for fr in traj:
        P = [q["pos"] for q in fr["particles"]]
        for i in range(len(P)):
            for j in range(i+1, len(P)):
                if math.dist(P[i], P[j]) < thr:
                    return fr["t"]
    return None

if __name__ == "__main__":
    rng = random.Random(20261206)
    for k in range(40):
        L = rand_layout(rng)
        c5 = first_cross(L, 5.0); c2 = first_cross(L, 2.0)
        print(f"L{k:02d} t<5={c5 if c5 is not None else '>30'} t<2={c2 if c2 is not None else '>30'} " +
              " ".join(f"{s}({p[0]:.2f},{p[1]:.2f}|{v[0]:+.2f},{v[1]:+.2f})" for s, p, v in L))
