"""Round 2 (2026-12-09) design + screen. Screen = P-0044 integrator, min pair separation over the run.
Designs chosen before data: circular pairs from v_rel = sqrt(c K(r) / r^1.5), c = 2*q_i q_j/(m_i) etc.
Run: python3 -I out/labs/lab-a/analysis/design_r2_2026-12-09.py
"""
import importlib.util, math, os
ROOT = "/home/runner/work/alien-physics-lab/alien-physics-lab"
spec = importlib.util.spec_from_file_location("p44", os.path.join(ROOT, "papers/P-0044/model.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

def kfun(r):
    return m._k(r)

def run(parts, T, dt=0.05):
    sp = [p[0] for p in parts]; pos = [list(p[1]) for p in parts]; vel = [list(p[2]) for p in parts]
    n = int(round(T/dt)); t = 0.0; mn = 1e9; mx = 0.0
    for i in range(1, n+1):
        tg = round(i*dt, 9)
        while t < tg - 1e-12:
            h = min(m.H, tg - t); pos, vel = m._step(pos, vel, sp, h); t += h
        for a in range(len(pos)):
            for b in range(a+1, len(pos)):
                d = math.dist(pos[a], pos[b]); mn = min(mn, d); mx = max(mx, d)
    return round(mn, 3), round(mx, 3)

def pair(sp, r, v):
    return [(sp[0], [5 - r/2, 5.0], [0.0, -v/2]), (sp[1], [5 + r/2, 5.0], [0.0, v/2])]

print("B-B circular, v_rel model:")
for r in (5.5, 7.0, 8.5):
    q = 0.5; mB = 0.72
    vrel = math.sqrt(2*(q*q/mB)*kfun(r)/r**1.5)
    print(f"  r={r} v_rel={vrel:.4f} screen(T30) min/max sep = {run(pair('BB', r, vrel), 30)}")
print("A-A circular:")
for r in (6.0, 8.0):
    vrel = math.sqrt(2*kfun(r)/r**1.5)
    print(f"  r={r} v_rel={vrel:.4f} screen(T30) min/max = {run(pair('AA', r, vrel), 30)}")
print("B-B eccentric (0.45 tangential, 7 apart):", run([('B', [1.5,5.0], [0.0,-0.45]), ('B',[8.5,5.0],[0.0,0.45])], 30))
print("B trio, triangle side 6, tangential speed s (centroid (5,5)):")
R = 6/math.sqrt(3)
for s in (0.3, 0.5, 0.7, 0.9):
    P = []
    for k in range(3):
        th = math.pi/2 + k*2*math.pi/3
        P.append(('B', [5 + R*math.cos(th), 5 + R*math.sin(th)], [-s*math.sin(th), s*math.cos(th)]))
    print(f"  s={s}: min/max sep over T30 = {run(P, 30)}")

print("B-B circular r=6.5 v_rel:", round(math.sqrt(2*(0.25/0.72)*kfun(6.5)/6.5**1.5), 4),
      "screen", run(pair('BB', 6.5, math.sqrt(2*(0.25/0.72)*kfun(6.5)/6.5**1.5)), 30))
print("ABB trio as 2026-12-08 r3 001 (s=0.9), T30 screen:",
      run([('A',[5.0,8.464102],[-0.9,0.0]),('B',[2.0,3.267949],[0.45,-0.779423]),('B',[8.0,3.267949],[0.45,0.779423])], 30))
print("ABB trio s=0.9 first contact-phase check (T30 min over run):", run([('A',[5.0,8.464102],[-0.9,0.0]),('B',[2.0,3.267949],[0.45,-0.779423]),('B',[8.0,3.267949],[0.45,0.779423])], 30, dt=0.01))
