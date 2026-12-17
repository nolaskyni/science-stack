# /// script
# requires-python = "==3.14.*"
# dependencies = []
# ///
"""Check the Science Stack package without calling an agent."""

import json
import re
import unittest
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_SKILLS = _ROOT / "skills"


class TestPackage(unittest.TestCase):
    """Check package metadata, skill discovery paths, and links."""

    def test_plugin_manifests_agree(self) -> None:
        manifests = {
            host: json.loads(
                (_ROOT / f".{host}-plugin/plugin.json").read_text(encoding="utf-8")
            )
            for host in ("claude", "codex", "cursor")
        }
        for host, manifest in manifests.items():
            self.assertEqual(manifest["name"], "science-stack")
            self.assertEqual(manifest["version"], manifests["claude"]["version"])
            self.assertEqual(manifest["license"], "MIT")
            if host != "claude" or "skills" in manifest:
                self.assertEqual(manifest["skills"], "./skills/")
        self.assertEqual(manifests["cursor"]["agents"], "./profiles/cursor/")

    def test_skill_catalog_covers_each_directory(self) -> None:
        readme = (_ROOT / "README.md").read_text(encoding="utf-8")
        linked = set(re.findall(r"\(skills/([a-z-]+)/SKILL\.md\)", readme))
        folders = {path.name for path in _SKILLS.iterdir() if path.is_dir()}
        self.assertTrue(folders)
        self.assertEqual(linked, folders)
        for name in folders:
            skill = (_SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(skill.startswith(f"---\nname: {name}\n"))

    def test_markdown_files_link_to_existing_paths(self) -> None:
        documents = [_ROOT / "README.md"]
        for directory in (
            "skills",
            "docs",
            "evals",
            "automations",
            "templates",
            "agents",
            "profiles",
        ):
            documents.extend((_ROOT / directory).rglob("*.md"))
        for document in documents:
            text = document.read_text(encoding="utf-8")
            targets = re.findall(r"\]\(([^)]+)\)", text)
            targets.extend(re.findall(r"^\[[^\]]+\]:\s+(\S+)", text, re.MULTILINE))
            for target in targets:
                if target.startswith(("https://", "#")):
                    continue
                path = (document.parent / target.split("#")[0]).resolve()
                with self.subTest(document=document, target=target):
                    self.assertTrue(path.is_relative_to(_ROOT))
                    self.assertTrue(path.exists())
                    if document.is_relative_to(_SKILLS):
                        skill = _SKILLS / document.relative_to(_SKILLS).parts[0]
                        self.assertTrue(path.is_relative_to(skill))

    def test_entry_point_links_all_playbooks_and_profiles(self) -> None:
        directory = _SKILLS / "science-mode"
        text = (directory / "SKILL.md").read_text(encoding="utf-8")
        for folder in ("profiles", "playbooks"):
            files = list((directory / folder).glob("*.md"))
            self.assertTrue(files)
            for path in files:
                self.assertIn(f"({path.relative_to(directory)})", text)


if __name__ == "__main__":
    unittest.main()
