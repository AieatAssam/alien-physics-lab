import json, math, sys, importlib.util, os
root=sys.argv[1]
sys.path.insert(0, '/tmp')
def lm(pid):
    s=importlib.util.spec_from_file_location('m'+pid.replace('-','_'), os.path.join(root,'papers',pid,'model.py'))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m50=lm('P-0050'); m51=lm('P-0051')
def P(sp,pos,vel): return {'species':sp,'pos':pos,'vel':vel}
designs = {
 'F1_AA_rest_sep3_h': ('P-0051', {'particles':[P('A',[3.5,5.0],[0,0]),P('A',[6.5,5.0],[0,0])],'duration':10.0,'sample_dt':0.05}),
 'F2_AA_rest_sep3_v': ('P-0051', {'particles':[P('A',[5.0,3.5],[0,0]),P('A',[5.0,6.5],[0,0])],'duration':10.0,'sample_dt':0.05}),
 'F3_CC_rest_sep3_h': ('P-0051', {'particles':[P('C',[3.5,5.0],[0,0]),P('C',[6.5,5.0],[0,0])],'duration':10.0,'sample_dt':0.05}),
 'R1_BC_rest_sep6': ('P-0050', {'particles':[P('B',[2.0,5.0],[0,0]),P('C',[8.0,5.0],[0,0])],'duration':30.0,'sample_dt':0.05}),
 'R2_AC_moving_sep7.2': ('P-0050', {'particles':[P('A',[2.0,2.0],[0.2,0.1]),P('C',[6.0,8.0],[-0.1,-0.2])],'duration':30.0,'sample_dt':0.05}),
 'R3_ABC_triangle5': ('P-0050', {'particles':[P('A',[2.0,2.0],[0.15,0.0]),P('B',[7.0,2.0],[0.0,0.15]),P('C',[4.5,6.330],[-0.1,-0.1])],'duration':30.0,'sample_dt':0.05}),
 'R4_ABCC_square5': ('P-0050', {'particles':[P('A',[2.5,2.5],[0.3,0.0]),P('B',[7.5,2.5],[0.0,0.3]),P('C',[2.5,7.5],[0.0,-0.3]),P('C',[7.5,7.5],[-0.3,0.0])],'duration':30.0,'sample_dt':0.05}),
}
for name,(pid,setup) in designs.items():
    mod = m50 if pid=='P-0050' else m51
    try:
        s = mod.predict(setup)
        mins=[]
        for smp in s:
            ps=[p['pos'] for p in smp['particles']]
            for i in range(len(ps)):
                for j in range(i+1,len(ps)):
                    mins.append(math.dist(ps[i],ps[j]))
        cost = 1+0.02*len(setup['particles'])*setup['duration']
        print(f"{name:22s} {pid} ok samples={len(s)} min_pred_sep={min(mins):.2f} final_sep={[round(math.dist(s[-1]['particles'][i]['pos'],s[-1]['particles'][j]['pos']),2) for i in range(len(setup['particles'])) for j in range(i+1,len(setup['particles']))]} cost={cost:.2f}")
    except Exception as e:
        print(name, 'EXC', e)
