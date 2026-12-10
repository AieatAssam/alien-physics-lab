import importlib.util, math, random, sys, time
spec = importlib.util.spec_from_file_location("p47", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
random.seed(1)
worst = (9, None); n_ok = 0; t0 = time.time(); mins = []
for k in range(120):
    r0 = random.uniform(4.0, 7.0)
    ang = random.uniform(0, 2*math.pi)
    cx, cy = random.uniform(1.5, 8.5), random.uniform(1.5, 8.5)
    p0 = [cx - r0/2*math.cos(ang), cy - r0/2*math.sin(ang)]
    p1 = [cx + r0/2*math.cos(ang), cy + r0/2*math.sin(ang)]
    p0 = [min(max(v,0.0),10.0) for v in p0]; p1 = [min(max(v,0.0),10.0) for v in p1]
    if math.dist(p0,p1) < 4.0 - 1e-3 or math.dist(p0,p1) > 7.0 + 1e-3:
        continue
    def v():
        s = random.uniform(0, 1.5); a = random.uniform(0, 2*math.pi)
        return [s*math.cos(a), s*math.sin(a)]
    sp = random.choice([["A","C"],["C","A"]])
    setup = {"particles":[{"species":sp[0],"pos":p0,"vel":v()},{"species":sp[1],"pos":p1,"vel":v()}],
             "duration":30.0,"sample_dt":0.05}
    S = m.predict(setup)
    dmin = min(math.dist(s["particles"][0]["pos"], s["particles"][1]["pos"]) for s in S)
    mins.append(dmin); n_ok += 1
    if dmin < worst[0]: worst = (dmin, setup)
print("in-domain runs predicted without error:", n_ok, "time %.1fs" % (time.time()-t0))
print("min predicted pair sep over all runs: %.3f" % min(mins), "| runs with min sep < 2.0:", sum(d<2.0 for d in mins), "| < 1.5:", sum(d<1.5 for d in mins))
print("worst config r0 =", round(math.dist(worst[1]['particles'][0]['pos'], worst[1]['particles'][1]['pos']),2), "speeds", [round(math.hypot(*p['vel']),2) for p in worst[1]['particles']])
