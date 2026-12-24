# Off-axis A-B pair: find tangential speed giving a target flat-law periapsis.
# Run: python3 -I <this file>. Uses lab-b's lawlib (read-only) for the flat law.
import sys, math
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-b/analysis")
import lawlib as L

def run(v, T=4.0, dt=0.01):
    pos = [[3.5, 5.0], [6.5, 5.0]]
    vel = [[0.0, -v], [0.0, v]]
    sp = ["A", "B"]
    t, h = 0.0, 0.002
    rmin, tmin = 1e9, 0.0
    while t < T - 1e-12:
        pos, vel = L.step(pos, vel, sp, h)
        t += h
        r = math.dist(pos[0], pos[1])
        if r < rmin:
            rmin, tmin = r, t
    return rmin, tmin

if __name__ == "__main__":
    for v in [0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3]:
        rmin, tmin = run(v)
        print(f"v={v:.2f} periapsis={rmin:.3f} at t={tmin:.3f}")
