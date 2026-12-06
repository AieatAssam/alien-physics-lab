"""Search in-scope layouts for the P-0043 review: N=2 or 4, species A/B, initial pair distances in [5.5, 8.5],
predicted (lab-a) min pair separation >= 5.3 over T=3. Prints candidates with lab-a vs my law divergence at T=3.
Run: python3 -I this.py <repo_root>."""
import importlib.util, math, random, sys
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("p43", root + "/papers/P-0043/model.py")
p43 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p43)

def minsep(L, T, dt=0.01):
    setup = {"particles": [{"species": s, "pos": list(p), "vel": list(v)} for s, p, v in L],
             "duration": T, "sample_dt": dt}
    m = 1e9
    for fr in p43.predict(setup):
        P = [q["pos"] for q in fr["particles"]]
        for i in range(len(P)):
            for j in range(i+1, len(P)):
                m = min(m, math.dist(P[i], P[j]))
    return m

def layout(rng, n):
    while True:
        pts = [[rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]]
        tries = 0
        while len(pts) < n and tries < 5000:
            tries += 1
            c = [rng.uniform(1.0, 9.0), rng.uniform(1.0, 9.0)]
            if all(5.5 <= math.dist(c, q) <= 8.5 for q in pts):
                pts.append(c)
        if len(pts) == n:
            return pts

if __name__ == "__main__":
    rng = random.Random(7)
    found = []
    for n in (2, 4):
        cnt = 0
        for trial in range(4000):
            pts = layout(rng, n)
            sp = [rng.choice("AB") for _ in range(n)]
            vs = []
            for _ in range(n):
                th = rng.uniform(0, 2*math.pi); s = rng.uniform(0.1, 0.5)
                vs.append([s*math.cos(th), s*math.sin(th)])
            L = [(sp[i], pts[i], vs[i]) for i in range(n)]
            if minsep(L, 3.0) >= 5.3:
                found.append(L); cnt += 1
                print(f"N{n} " + " ".join(f"{s}({p[0]:.2f},{p[1]:.2f}|{v[0]:+.2f},{v[1]:+.2f})" for s, p, v in L)
                      + f" minsepT3={minsep(L,3.0):.2f}", flush=True)
                if cnt >= 6: break
