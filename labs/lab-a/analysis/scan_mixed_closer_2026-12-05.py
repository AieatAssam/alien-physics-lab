import importlib.util
spec = importlib.util.spec_from_file_location("m", "out/labs/lab-a/analysis/make_2026-12-05_r3_moving.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
P = m.part
cands = {
 "AB_c6.3_T3": ([P("A",2.0,2.0,0.3,0.3), P("B",7.5,2.0,-0.1,0.5)], 3.0, 0.01),
 "AB_c6_T2.5": ([P("A",2.0,5.0,0.4,0.0), P("B",8.0,5.0,-0.3,0.0)], 2.5, 0.005),
 "AB_c6.5_T3": ([P("A",1.5,3.0,0.5,0.0), P("B",8.0,3.0,-0.4,0.0)], 3.0, 0.01),
 "BB_c6_T3": ([P("B",2.0,5.0,0.6,0.0), P("B",8.0,5.0,-0.4,0.0)], 3.0, 0.01),
 "BB_c6_T2": ([P("B",2.0,4.0,0.5,0.0), P("B",8.0,4.0,0.0,0.0)], 2.0, 0.005),
 "trio_g": ([P("A",2.0,2.0,0.4,0.0), P("B",7.5,2.0,-0.4,0.0), P("B",4.75,8.0,0,-0.2)], 2.0, 0.005),
}
for k,(parts,T,dt) in cands.items():
    law = m.simulate(parts,T,dt,True); free = m.simulate(parts,T,dt,False)
    d = m.pair_dists(parts)
    print(f"{k:12s} r0 {min(d):.2f}..{max(d):.2f} T {T} minsep {m.min_pair_sep(law):.3f} law-vs-free {m.rmse_over_L(law,free):.4f}")
