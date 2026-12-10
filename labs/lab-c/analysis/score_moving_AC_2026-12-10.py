import importlib.util, sys, io, contextlib
spec = importlib.util.spec_from_file_location("s", "out/labs/lab-c/analysis/score_2026-12-10_r2.py")
s = importlib.util.module_from_spec(spec)
sys.argv = ["x", sys.argv[1]]
spec.loader.exec_module(s)
for day, rnd, rids in [
    ("2026-12-09", "r2", ["003"]),
    ("2026-12-09", "r3", ["001"]),
    ("2026-12-10", "r2", ["002", "006"]),
    ("2026-12-06", "r2", ["001"]),
    ("2026-12-05", "r3", ["002", "005"]),
]:
    s.DAY, s.RND = day, rnd
    for rid in rids:
        s.research(rid)
