"""Search for in-domain long-duration moving designs (law predicts min sep >= 2.5, coords in [1, 9]).
Used only to pick pre-registration candidates; the pre-registration file fixes the final designs."""
import importlib.util, math, sys
spec = importlib.util.spec_from_file_location("prereg", sys.argv[1])
pr = importlib.util.module_from_spec(spec); spec.loader.exec_module(pr)

def check(pos, vel, sp, T):
    law, msep = pr.rk4_run(pos, vel, sp, True, T=T, dt=0.05)
    allp = [p for s in law for p in s["pos"]]
    lo = min(min(p) for p in allp); hi = max(max(p) for p in allp)
    return msep, lo, hi

cands = []
# A-B attractive: perpendicular or co-moving, sep 4 or 5, speeds 0.3..1.0
for sep in (4.0, 4.5, 5.0):
    for sp_ in (0.3, 0.5, 1.0):
        cands.append(("AB-perp", ["A","B"], 5.0, [[5-sep/2, 5.0],[5+sep/2, 5.0]], [[0,sp_],[0,-sp_]]))
        cands.append(("AB-comove", ["A","B"], 5.0, [[5-sep/2, 3.0],[5+sep/2, 3.0]], [[0,sp_],[0,sp_]]))
        cands.append(("AB-comove-x", ["A","B"], 5.0, [[3.0, 5-sep/2],[3.0, 5+sep/2]], [[sp_,0],[sp_,0]]))
# A-C / B-C repulsive, T 10 and 5
for sep in (3.0, 3.5, 4.0):
    for sp_ in (0.0, 0.1, 0.2):
        cands.append(("AC-rep-T10", ["A","C"], 10.0, [[5-sep/2, 5.0],[5+sep/2, 5.0]], [[0,sp_],[0,-sp_]]))
        cands.append(("BC-rep-T10", ["B","C"], 10.0, [[5-sep/2, 5.0],[5+sep/2, 5.0]], [[0,sp_],[0,-sp_]]))
        cands.append(("AC-rep-T5", ["A","C"], 5.0, [[5-sep/2, 5.0],[5+sep/2, 5.0]], [[0,sp_],[0,-sp_]]))
# triple and quad
for side in (3.5, 4.5):
    for w in (0.05, 0.15):
        R = side/math.sqrt(3); angs=[math.pi/2, math.pi/2+2*math.pi/3, math.pi/2+4*math.pi/3]
        pos=[[5+R*math.cos(a),5+R*math.sin(a)] for a in angs]; vel=[[-w*(p[1]-5), w*(p[0]-5)] for p in pos]
        cands.append((f"tri-{side}-{w}-T10", ["A","B","C"], 10.0, pos, vel))
        cands.append((f"tri-{side}-{w}-T5", ["A","B","C"], 5.0, pos, vel))
for s in (3.5,):
    pos=[[5-s/2,5-s/2],[5+s/2,5-s/2],[5+s/2,5+s/2],[5-s/2,5+s/2]]
    for w in (0.1,0.3):
        vel=[[-w*(p[1]-5), w*(p[0]-5)] for p in pos]
        cands.append((f"square-{s}-{w}-T5", ["A","B","C","B"], 5.0, pos, vel))
for name, sp, T, pos, vel in cands:
    msep, lo, hi = check(pos, vel, sp, T)
    ok = msep >= 2.5 and lo >= 1.0 and hi <= 9.0
    print(f"{'OK ' if ok else '-- '}{name:22s} sp={''.join(sp)} minsep={msep:6.3f} coords=[{lo:6.2f},{hi:6.2f}]")
