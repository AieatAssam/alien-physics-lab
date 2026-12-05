import importlib.util
spec = importlib.util.spec_from_file_location("m", "out/labs/lab-a/analysis/make_2026-12-05_r3_moving.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
P = m.part
cands = {
 "trio_c": ([P("A",1.0,1.0,0.3,0), P("B",8.0,1.0,0,0.3), P("A",4.5,8.5,0,0)], 2.0, 0.005),
 "trio_d": ([P("A",1.0,1.0,0.3,0), P("B",8.0,1.0,0,0.3), P("A",4.5,8.5,0,0)], 3.0, 0.01),
 "trio_e": ([P("A",1.0,1.0,0.3,0.0), P("B",8.0,1.0,-0.3,0.0), P("B",4.5,8.5,0,-0.3)], 2.0, 0.005),
 "trio_f": ([P("A",1.0,4.0,0.4,0.0), P("B",8.5,4.0,-0.4,0.0), P("A",4.75,9.0,0,0)], 1.5, 0.005),
}
for k,(parts,T,dt) in cands.items():
    traj = m.simulate(parts,T,dt,True)
    d = m.pair_dists(parts)
    print(f"{k:10s} r0 {min(d):.2f}..{max(d):.2f}  T {T}  pred min sep {m.min_pair_sep(traj):.3f}  wall-ok {all(0.01<=c<=9.99 for _,pp in traj for p in pp for c in p)}")
