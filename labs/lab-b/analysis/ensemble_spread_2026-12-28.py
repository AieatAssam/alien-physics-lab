import json,glob,sys,math
files=sorted(glob.glob(sys.argv[1]+'/*.json'))
runs=[]
for f in files:
    d=json.load(open(f))
    if d.get('status')!='ok': continue
    runs.append(d)
T=min(len(r['samples']) for r in runs)
t=[s['t'] for s in runs[0]['samples'][:T]]
# P[run][t][particle] = (x,y)
P=[[ [tuple(p['pos']) for p in r['samples'][k]['particles']] for k in range(T)] for r in runs]
n=len(runs); N=len(P[0][0])
spread=[]
for k in range(T):
    mean=[ (sum(P[r][k][j][0] for r in range(n))/n, sum(P[r][k][j][1] for r in range(n))/n) for j in range(N)]
    s=0.0
    for r in range(n):
        for j in range(N):
            dx=P[r][k][j][0]-mean[j][0]; dy=P[r][k][j][1]-mean[j][1]
            s+=dx*dx+dy*dy
    spread.append(math.sqrt(s/(n*N))/10.0)
for k in [0,1,5,10,25,50,100,200,300,500,750,1000,1499]:
    if k<T: print(f"t={t[k]:6.2f} spread_rms/L={spread[k]:.4f}")
print("n runs",n,"T samples",T)
