# lab-b 2026-12-14 round 2: pick an out-of-sample graze that separates core exponents p=0.3, 0.4, 0.5 (and flat p=0).
# Candidates keep offset 2.5-ish so the pass crosses the r 1 to 2.5 band with min sep > 0.8 under p=0.4.
# Usage: python3 -I design_graze_confirm_2026-12-14.py <dir_with_lawlib>
import sys, math
sys.path.insert(0, sys.argv[1])
import lawlib
base_K = lawlib.K
K25 = lawlib.K_NODES[0]
def make_core(p):
    def Kf(r, mode="flat"):
        if r < 2.5:
            return K25 * (max(r, 1e-9) / 2.5) ** p
        return base_K(r, "flat")
    return Kf
times = [0.1 * i for i in range(1, 31)]  # t 0.1..3.0
cands = []
# (name, species, pos, vel) ; sp: species list
designs = {
 "AB_sp1.0_off2.5_mirror": (["A","B"], [[2.0,5.0],[5.0,2.5]], [[1.0,0.0],[-1.0,0.0]]),
 "AB_sp0.8_off2.5":        (["A","B"], [[2.0,5.0],[5.0,7.5]], [[0.8,0.0],[-0.8,0.0]]),
 "AB_sp1.2_off2.5":        (["A","B"], [[2.0,5.0],[5.0,7.5]], [[1.2,0.0],[-1.2,0.0]]),
 "AA_sp1.0_off2.5":        (["A","A"], [[2.0,5.0],[5.0,7.5]], [[1.0,0.0],[-1.0,0.0]]),
 "BA_sp1.0_off2.5":        (["B","A"], [[2.0,5.0],[5.0,7.5]], [[1.0,0.0],[-1.0,0.0]]),
 "AB_sp1.0_off2.5_vert":   (["A","B"], [[5.0,2.0],[7.5,5.0]], [[0.0,1.0],[0.0,-1.0]]),
}
for name, (sp, pos, vel) in designs.items():
    out = {}
    for p in [0.0, 0.3, 0.4, 0.5]:
        lawlib.K = make_core(p)
        pr = lawlib.simulate(pos, vel, sp, times, "flat")
        out[p] = pr
        lawlib.K = base_K
    def sepm(pr):
        return min(math.dist(f[0], f[1]) for f in pr)
    def rmsediff(a, b):
        se, n = 0.0, 0
        for fa, fb in zip(a, b):
            for i in range(2):
                se += (fa[i][0]-fb[i][0])**2 + (fa[i][1]-fb[i][1])**2; n += 2
        return math.sqrt(se/n)/lawlib.L
    print(f"{name:26s} min_sep(p0.4)={sepm(out[0.4]):.3f} sep@t2 p0.3={math.dist(out[0.3][19][0],out[0.3][19][1]):.3f} p0.4={math.dist(out[0.4][19][0],out[0.4][19][1]):.3f} p0.5={math.dist(out[0.5][19][0],out[0.5][19][1]):.3f} "
          f"| rmseL(0.4 vs 0.3)={rmsediff(out[0.4],out[0.3]):.4f} (0.4 vs 0.5)={rmsediff(out[0.4],out[0.5]):.4f} (0.4 vs flat)={rmsediff(out[0.4],out[0.0]):.4f} (0.5 vs flat)={rmsediff(out[0.5],out[0.0]):.4f}")
