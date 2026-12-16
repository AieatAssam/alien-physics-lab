import json, math, sys
sys.path.insert(0, sys.argv[1])
root = sys.argv[2]
def load(p): return json.load(open(p))["samples"]
a = load(root + "/results/2026-12-16/r2/lab-b/003.json")
b = load(root + "/results/2026-12-15/r1/lab-b/001.json")
print("n samples", len(a), len(b))
se = n = 0; per = []
for sa, sb in zip(a, b):
    assert abs(sa["t"] - sb["t"]) < 1e-9
    e2 = 0
    for pa, pb in zip(sa["particles"], sb["particles"]):
        d = (pa["pos"][0]-pb["pos"][0])**2 + (pa["pos"][1]-pb["pos"][1])**2
        e2 += d; se += d; n += 2
    per.append((sa["t"], math.sqrt(e2/4)/10))
rms = math.sqrt(se/n)/10
print("replicate RMS diff / L (whole run) = %.5f  -> per-particle noise sigma ~ %.4f" % (rms, math.sqrt(se/n)))
print("sigma per coord estimate (diff/sqrt2): %.4f" % (math.sqrt(se/n)/math.sqrt(2)))
for t, e in per[::50]: print("t=%.2f  %.4f" % (t, e))
