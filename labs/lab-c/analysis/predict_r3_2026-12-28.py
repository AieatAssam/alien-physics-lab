"""Pre-registered predictions for 2026-12-28/r3 lab-c requests (written before results exist).
Current law (floor 0.5, bounded scale, P-0036 K). For each setup: model first contact (min pair sep < 0.1 at model time)
and H-contact onset prediction = contact + 0.3. Also prints the model's own time of first sep < 0.5.
Usage: python3 -I predict_r3_2026-12-28.py <repo_root>"""
import json, math, os, sys
root = sys.argv[1]
src = open(os.path.join(root, "labs/lab-c/analysis/nbody_pairlaw_stdlib.py")).read().replace("\nmain()\n", "\n")
ns = {}; exec(compile(src, "nb", "exec"), ns)
K0 = ns["K"]
ns["K"] = lambda r: min(1.0, 0.39 + 0.30 * r) * K0(r)

def run(parts, dur, dt, h=0.001):
    sp = [p["species"] for p in parts]
    pos = [list(map(float, p["pos"])) for p in parts]; vel = [list(map(float, p["vel"])) for p in parts]
    t = 0.0; rows = [(0.0, math.dist(pos[0], pos[1]))]
    for i in range(1, int(round(dur / dt)) + 1):
        tg = i * dt
        while t < tg - 1e-12:
            hh = min(h, tg - t); pos, vel = ns["step"](pos, vel, hh, sp); t += hh
        rows.append((tg, math.dist(pos[0], pos[1])))
    return rows

SETUPS = {
    "001": [{"species": "A", "pos": [4.0, 5.0], "vel": [0.0, 0.0]}, {"species": "A", "pos": [4.8, 5.0], "vel": [0.0, 0.0]}],
    "002": [{"species": "A", "pos": [4.0, 5.0], "vel": [0.0, 0.0]}, {"species": "B", "pos": [4.8, 5.0], "vel": [0.0, 0.0]}],
}
for rid, parts in SETUPS.items():
    rows = run(parts, 1.5, 0.01)
    c = next((t for t, d in rows if d < 0.1), None)
    h05 = next((t for t, d in rows if d < 0.5), None)
    print(f"{rid} species={[p['species'] for p in parts]} sep0=0.80 model first sep<0.5 at {h05}, first sep<0.1 at {c}, "
          f"H-contact onset (first C>0.010) predicted at {None if c is None else round(c + 0.3, 2)}")
    print("   sep(t) at 0.1 steps:", [round(d, 3) for t, d in rows if abs(t * 10 - round(t * 10)) < 1e-9])
