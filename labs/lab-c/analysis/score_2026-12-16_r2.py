# Score lab-c research results with the P-0036 pair-summed law (2026-12-16 r2 001-007 by default).
# Reuses the integrator and report helpers from labs/lab-c/analysis/score_2026-12-11_r3.py (read-only),
# loaded by path because the filename has hyphens.
# Usage: /tmp/labvenv/bin/python -I score_2026-12-16_r2.py <repo_root> [<day> <round> [<n_last>]]
import sys, os, importlib.util
ARGS = list(sys.argv)
REPO = ARGS[1]
DAY = ARGS[2] if len(ARGS) > 2 else "2026-12-16"
RND = ARGS[3] if len(ARGS) > 3 else "r2"
N = int(ARGS[4]) if len(ARGS) > 4 else 7
spec = importlib.util.spec_from_file_location(
    "h", os.path.join(REPO, "labs/lab-c/analysis/score_2026-12-11_r3.py"))
sys.argv = [sys.argv[0], REPO]
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
h.DAY, h.RND, h.LAB = DAY, RND, "lab-c"
if __name__ == "__main__":
    for rid in [f"{i:03d}" for i in range(1, N + 1)]:
        h.research(rid)
