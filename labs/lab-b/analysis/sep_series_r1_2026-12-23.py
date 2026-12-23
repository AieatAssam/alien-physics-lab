# Measured vs flat-law pair separation for round-1 species-core runs (2026-12-23).
# Usage: python3 -I <this> <repo_root>
import sys, math
root = sys.argv[1]
sys.path.insert(0, root + "/labs/lab-b/analysis")
import lawlib as lw

for n in ["001", "002", "003", "004", "005"]:
    rid = "2026-12-23/r1/lab-b/" + n
    req = lw.load_request(root + "/requests/" + rid + ".json")
    res = lw.load_result(root + "/results/" + rid + ".json")
    pos0, vel0, sp = req[0], req[1], req[2]
    samples = res["samples"]
    times = [s["t"] for s in samples]
    out = lw.simulate(pos0, vel0, sp, times)
    print(rid, sp)
    for i, s in enumerate(samples):
        if abs(s["t"] * 10 - round(s["t"] * 10)) > 1e-6:
            continue
        if i % 3 != 0 and s["t"] > 0.1:
            continue
        m = s["particles"]
        dm = math.dist(m[0]["pos"], m[1]["pos"])
        dp = math.dist(out[i][0], out[i][1])
        print("  t=%.2f meas_sep=%.3f flat_sep=%.3f  meas_x=(%.2f,%.2f) flat_x=(%.2f,%.2f)" % (
            s["t"], dm, dp, m[0]["pos"][0], m[1]["pos"][0], out[i][0][0], out[i][1][0]))
