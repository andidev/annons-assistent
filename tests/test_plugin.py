"""Strukturtest för pluginen: manifest och skills hänger ihop."""
import json
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent


def test_manifest_ar_giltig_json():
    plugin = json.loads((ROT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    marketplace = json.loads((ROT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    mcp = json.loads((ROT / ".mcp.json").read_text(encoding="utf-8"))

    assert plugin["name"] == "annons-assistent"
    assert marketplace["name"] == "annons-assistent"
    assert [p["name"] for p in marketplace["plugins"]] == ["annons-assistent"]
    assert mcp["mcpServers"]["snaptocursor"]["url"] == "http://127.0.0.1:47801/mcp"


def _skills():
    return sorted((ROT / "skills").glob("*/SKILL.md"))


def test_skills_har_frontmatter():
    for skill in _skills():
        text = skill.read_text(encoding="utf-8")
        assert text.startswith("---\n"), skill
        huvud = text.split("---", 2)[1]
        assert re.search(r"^name: \S", huvud, re.M), skill
        assert re.search(r"^description: \S", huvud, re.M), skill


def test_skill_lankar_finns():
    for skill in _skills():
        text = skill.read_text(encoding="utf-8")
        for lank in re.findall(r"referens/[\w-]+\.md", text):
            assert (skill.parent / lank).exists(), f"{skill}: {lank} saknas"


def test_version_fas_2():
    plugin = json.loads((ROT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert plugin["version"] == "0.3.0"
