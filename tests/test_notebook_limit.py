import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "agents"))

import compose_round  # noqa: E402


def test_prompt_warns_about_big_notebook_and_lists_last_rejections(tmp_path, monkeypatch):
    (tmp_path / "labs" / "lab-a").mkdir(parents=True)
    (tmp_path / "labs" / "lab-a" / "lab.yml").write_text("name: Lab A\npersona: test\n")
    (tmp_path / "labs" / "lab-a" / "NOTEBOOK.md").write_text("x" * (50 * 1024))
    (tmp_path / "protocol").mkdir()
    (tmp_path / "protocol" / "APPARATUS.md").write_text("# Apparatus\n")
    (tmp_path / "gate" / "2026-12-03").mkdir(parents=True)
    (tmp_path / "gate" / "2026-12-03" / "r3.json").write_text(json.dumps({"rejected": [
        {"path": "out-lab-a/labs/lab-a/NOTEBOOK.md", "reason": "NOTEBOOK.md is 70000 bytes, limit is 65536: rewrite it shorter"},
        {"path": "out-lab-b/labs/lab-b/NOTEBOOK.md", "reason": "not ours"},
    ]}))
    monkeypatch.setattr(compose_round, "ROOT", tmp_path)
    monkeypatch.setattr(compose_round, "PROMPTS", ROOT / "agents" / "prompts")
    monkeypatch.setenv("MODELS_CONFIG", '{"labs":{"lab-a":{"harness":"script","model":"none"}}}')

    text = compose_round.prompt("lab-a", 1, "2026-12-04")

    assert "Your notebook is 50 KB; the limit is 60 KB. Shorten it this round." in text
    assert "## Rejected last round\n\n- labs/lab-a/NOTEBOOK.md: NOTEBOOK.md is 70000 bytes" in text
    assert "not ours" not in text
    assert "# What the knowledge index rewards" in text
