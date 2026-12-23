"""Keystone round 3 (2026-12-23): pre-registration and request generation.

Integrates the P-0052 pair-sum law with N_MAX lifted (probe use only; P-0052 claims N <= 4)
for three setups, writes predictions, and files three research-account requests:
  001  ring N=5 counter-clockwise (the grant design, same geometry and bars)
  002  ring N=5 clockwise (mirror control, tangential -0.1)
  003  triangle N=3 moving (in P-0052 domain: side 6, species A,B,C, T 10) -- tests c1 on moving particles
Run with: python3 -B -I this_file.py   (no bytecode written)
"""
import importlib.util, math, json, os

ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
MODEL = os.path.join(ROOT, "papers/P-0052/model.py")
OUT_REQ = os.path.join(ROOT, "out/requests/2026-12-23/r3/lab-keystone")
OUT_AN = os.path.join(ROOT, "out/labs/lab-keystone/analysis")
L = 10.0

spec = importlib.util.spec_from_file_location("p52", MODEL)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.N_MAX = 5  # probe only; P-0052 claim itself stays N <= 4


def ring(n, R, cx, cy, s):
    th = [math.pi / 2 + 2 * math.pi * k / n for k in range(n)]
    pos = [[round(cx + R * math.cos(t), 6), round(cy + R * math.sin(t), 6)] for t in th]
    vel = [[round(-s * math.sin(t), 6), round(s * math.cos(t), 6)] for t in th]
    return pos, vel


def integrate(pos, vel, sp, T, dt, H=0.002):
    p = [list(x) for x in pos]
    v = [list(x) for x in vel]
    t = 0.0
    out = [{"t": 0.0, "pos": [list(x) for x in p]}]
    n = int(round(T / dt))
    for i in range(1, n + 1):
        target = round(i * dt, 9)
        while t < target - 1e-12:
            h = min(H, target - t)
            p, v = m._step(p, v, sp, h)
            t += h
        t = target
        out.append({"t": round(t, 6), "pos": [list(x) for x in p]})
    return out


def minsep(snap):
    return min(math.dist(snap[a], snap[b]) for a in range(len(snap)) for b in range(a + 1, len(snap)))


def summarise(name, traj):
    seps = [(s["t"], minsep(s["pos"])) for s in traj[1:]]
    first = next((t for t, d in seps if d < 2.5), None)
    mn = min(seps, key=lambda x: x[1])
    at15 = [d for t, d in seps if t <= 1.5 + 1e-9]
    return {"name": name, "first_sub2.5_t": first, "global_min_sep": round(mn[1], 4),
            "global_min_t": mn[0], "min_sep_at_t1.5": round(at15[-1], 4)}


runs = []
# 001 and 002: ring N=5
ring_sp = list("ABCAC")
pos_ccw, vel_ccw = ring(5, 3.5, 5.0, 5.0, 0.1)
pos_cw, vel_cw = ring(5, 3.5, 5.0, 5.0, -0.1)
# 003: triangle side 6 (circumradius 6/sqrt3), tangential 0.5 ccw, species A,B,C
tri_sp = list("ABC")
pos_tri, vel_tri = ring(3, 6 / math.sqrt(3), 5.0, 5.0, 0.5)

specs = [
    ("001", ring_sp, pos_ccw, vel_ccw, 3.0, 0.01, "ring5_ccw"),
    ("002", ring_sp, pos_cw, vel_cw, 3.0, 0.01, "ring5_cw"),
    ("003", tri_sp, pos_tri, vel_tri, 10.0, 0.05, "tri3_moving"),
]

prereg = {"date": "2026-12-23", "lab": "lab-keystone", "round": 3, "model": "P-0052 _step, N_MAX lifted to 5 (probe)", "runs": []}
for rid, sp, pos, vel, T, dt, name in specs:
    traj = integrate(pos, vel, sp, T, dt)
    summ = summarise(name, traj)
    summ["request"] = f"2026-12-23/r3/lab-keystone/{rid}"
    summ["species"] = "".join(sp)
    summ["T"] = T
    summ["sample_dt"] = dt
    summ["initial_min_sep"] = round(minsep(pos), 4)
    summ["initial_pos"] = pos
    summ["initial_vel"] = vel
    summ["predicted_traj"] = traj
    prereg["runs"].append(summ)
    print(name, {k: v for k, v in summ.items() if k not in ("predicted_traj", "initial_pos", "initial_vel")})

prereg["bars"] = [
    "ring5 (001, 002): RMSE/L over t <= 1.5; <= 0.012 extends law to 5 bodies pre-contact; >= 0.03 falsifies; between is marginal",
    "tri3 (003): c1 bound 0.12 if the run stays clean (min pair sep >= 2.5 at every sample); report RMSE/L and clean status. Predicted first sub-2.5 approach at t 8.3, so only t < 8.3 is clean-scored.",
]
with open(os.path.join(OUT_AN, "prereg_2026-12-23_r3.json"), "w") as f:
    json.dump(prereg, f)


def req(rid, account, purpose, sp, pos, vel, T, dt):
    return {
        "request_id": f"2026-12-23/r3/lab-keystone/{rid}",
        "lab": "lab-keystone",
        "account": account,
        "purpose": purpose,
        "setup": {
            "particles": [{"species": s, "pos": p, "vel": v} for s, p, v in zip(sp, pos, vel)],
            "duration": T,
            "sample_dt": dt,
        },
        "instruments": ["tracker", "census"],
    }


purposes = {
    "001": "Pre-registered (analysis/prereg_2026-12-23_r3.json): ring N=5 mixed ABCAC, radius 3.5, tangential +0.1 ccw, T 3. Tests pair-sum law before first contact at 5 bodies. Same design as the grant proposal (not won). Probe, outside P-0052 domain.",
    "002": "Mirror control of 001: same ring and species, tangential -0.1 (clockwise), T 3, same pre-registered bars. Checks that the N=5 pre-contact behaviour is not a sign-of-rotation artefact. Probe, outside P-0052 domain.",
    "003": "Pre-registered (analysis/prereg_2026-12-23_r3.json): in-domain check of P-0052 c1 on moving particles. Triangle side 6, species A,B,C, tangential 0.5 ccw, T 10. Inside P-0052 domain (N 3, species A,B,C, initial separations 6). Predicted first sub-2.5 approach at t 8.3 (contact after that is c2 territory, bound 0.4). Scored only for t < 8.3 against c1 bound 0.12.",
}
os.makedirs(OUT_REQ, exist_ok=True)
for rid, sp, pos, vel, T, dt, name in specs:
    account = "research"
    r = req(rid, account, purposes[rid], sp, pos, vel, T, dt)
    with open(os.path.join(OUT_REQ, f"{rid}.json"), "w") as f:
        json.dump(r, f, indent=2)
    print("wrote", rid, "cost est", round(1 + 0.02 * len(sp) * T, 3))
