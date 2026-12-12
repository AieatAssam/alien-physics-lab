# For candidate configs: time of first pairwise sep < 2.5 and < 1.0 under lawlib (T up to 10), and min sep.
import sys, math, json
sys.path.insert(0, sys.argv[1])
import lawlib

def trace(pos, vel, sp, T, dt=0.05):
    t, out = 0.0, {"t2.5": None, "t1.0": None, "min": (1e9, None)}
    for _ in range(int(round(T / dt))):
        pos, vel = lawlib.step(pos, vel, sp, dt)
        t += dt
        for i in range(len(pos)):
            for j in range(i + 1, len(pos)):
                d = math.dist(pos[i], pos[j])
                if d < out["min"][0]:
                    out["min"] = (d, round(t, 2))
                if out["t2.5"] is None and d < 2.5:
                    out["t2.5"] = round(t, 2)
                if out["t1.0"] is None and d < 1.0:
                    out["t1.0"] = round(t, 2)
    out["min"] = (round(out["min"][0], 2), out["min"][1])
    return out

cands = {
 "4mix_sq6_rest": ([[2,2],[8,2],[8,8],[2,8]], ["A","B","C","A"]),
 "4mix_sq6_rest_alt": ([[2,2],[8,2],[2,8],[8,8]], ["A","C","B","B"]),
 "8mix_quads_s3": ([[1.5,1.5],[4.5,1.5],[1.5,4.5],[4.5,4.5],[5.5,5.5],[8.5,5.5],[5.5,8.5],[8.5,8.5]], ["A","B","C","A","B","C","A","B"]),
 "8mix_grid_s3.5": ([[1.0,1.0],[4.5,1.0],[8.0,1.0],[1.0,4.5],[8.0,4.5],[1.0,8.0],[4.5,8.0],[8.0,8.0]], ["A","B","C","A","B","C","A","B"]),
 "8mix_grid_s3.5_b": ([[1.0,1.0],[4.5,1.0],[8.0,1.0],[1.0,4.5],[8.0,4.5],[1.0,8.0],[4.5,8.0],[8.0,8.0]], ["B","C","A","C","A","B","A","C"]),
}
for name, (pos, sp) in cands.items():
    vel = [[0.0, 0.0] for _ in pos]
    print(name, trace(pos, vel, sp, 10.0))
