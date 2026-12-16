import json,sys,math
def load(p):
    d=json.load(open(p))
    return {round(s['t'],4):[q['pos'] for q in s['particles']] for s in d['samples']}, d
def diff(a,b,t):
    pa=a[t]; pb=b[t]
    return max(math.dist(pa[i],pb[i]) for i in range(len(pa)))
paths=sys.argv[1:]
data=[load(p) for p in paths]
ts=sorted(set.intersection(*[set(x[0].keys()) for x in data]))
for i in range(len(paths)):
    for j in range(i+1,len(paths)):
        a=data[i][0]; b=data[j][0]
        common=[t for t in ts if t in a and t in b]
        out=[]
        for lo,hi in [(0,5),(5,10),(10,12),(12,14),(14,16),(16,20),(20,30)]:
            ds=[diff(a,b,t) for t in common if lo<=t<hi]
            if ds: out.append(f"[{lo},{hi}) mean {sum(ds)/len(ds):.3f} max {max(ds):.3f}")
        print(paths[i].split('/',1)[1], 'vs', paths[j].split('/',1)[1]); print('  '+'\n  '.join(out))
