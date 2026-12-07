"""Start-value RMSE/L of the constant-K P=2.5 model at integrator steps 0.005, 0.001, 0.0002 for crowd runs 021, 022.
Shows the model is step-size dependent near contact (singular 1/r^2.5 attraction). Usage: python3 -I integrator_step_check_2026-12-07.py
"""
import sys, math
sys.path.insert(0, "/home/runner/work/alien-physics-lab/alien-physics-lab/labs/lab-vernier/analysis")
import fit_tools as ft
ROOT="/home/runner/work/alien-physics-lab/alien-physics-lab"
START = {("A","A"):10.7,("B","B"):3.86,("C","C"):9.2,("A","B"):6.5,("B","A"):6.5,("A","C"):-9.7,("C","A"):-9.7,("B","C"):-5.5,("C","B"):-5.5}
for run in ("021","022"):
    req=ft.load_json(f"{ROOT}/requests/2026-12-07/r1/lab-vernier/{run}.json")
    res=ft.load_json(f"{ROOT}/results/2026-12-07/r1/lab-vernier/{run}.json")
    s=dict(req["setup"]); s["sample_dt"]=0.02
    obs=ft.observed_by_t(res)
    for h in (0.005,0.001,0.0002):
        sim=ft.simulate(s,START,2.5,h_max=h)
        tot=n=0; per=[]
        for t in sorted(obs):
            if t not in sim: continue
            e=0
            for p in obs[t]:
                e+=(obs[t][p][0]-sim[t][p][0])**2+(obs[t][p][1]-sim[t][p][1])**2
            tot+=e; n+=2*len(obs[t]); per.append((t,round(math.sqrt(e/(2*len(obs[t])))/10,4)))
        print(run,"h",h,"RMSE/L",round(math.sqrt(tot/n)/10,4),"at t=0.5,1,2:",[x for x in per if x[0] in (0.5,1.0,2.0)])
