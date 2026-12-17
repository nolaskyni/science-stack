# /// script
# requires-python = "==3.14.*"
# dependencies = []
# ///
"""Check the evaluated-models report without calling an agent."""

import contextlib
import importlib.util
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location(
    "check_evaluated_models", _ROOT / "scripts" / "check_evaluated_models.py"
)
assert _SPEC is not None and _SPEC.loader is not None
_SCRIPT = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_SCRIPT)


def _skill(root: Path, name: str, metadata: str = "") -> None:
    directory = root / "skills" / name
    directory.mkdir(parents=True)
    (directory / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: >-\n  Example.\n{metadata}---\n\n# {name}\n",
        encoding="utf-8",
    )


def _models(root: Path, text: str) -> None:
    (root / "evals").mkdir(exist_ok=True)
    (root / "evals" / "target-models.txt").write_text(text, encoding="utf-8")


def _run(root: Path, *flags: str, github: bool = False) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    environment = {"GITHUB_ACTIONS": "true" if github else "false"}
    with (
        mock.patch.dict(os.environ, environment),
        contextlib.redirect_stdout(out),
        contextlib.redirect_stderr(err),
    ):
        code = _SCRIPT.main(["--root", str(root), *flags])
    return code, out.getvalue(), err.getvalue()


class TestEvaluatedModels(unittest.TestCase):
    """Check which target models the report names for each skill."""

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def test_fully_evaluated_skill_is_not_reported(self) -> None:
        _models(self.root, "model-a\nmodel-b\n")
        _skill(self.root, "alpha", "metadata:\n  evaluated-models: model-b model-a\n")
        self.assertEqual(_run(self.root), (0, "", ""))
        self.assertEqual(_run(self.root, "--strict"), (0, "", ""))

    def test_only_the_missing_model_is_reported(self) -> None:
        _models(self.root, "model-a\nmodel-b\n")
        _skill(self.root, "alpha", "metadata:\n  evaluated-models: model-a\n")
        code, out, _ = _run(self.root)
        self.assertEqual((code, out), (0, "alpha: not evaluated on model-b\n"))

    def test_skill_without_metadata_lacks_every_target(self) -> None:
        _models(self.root, "model-a\nmodel-b\n")
        _skill(self.root, "alpha")
        code, out, _ = _run(self.root)
        self.assertEqual((code, out), (0, "alpha: not evaluated on model-a model-b\n"))

    def test_strict_exit_codes(self) -> None:
        _models(self.root, "model-a\n")
        _skill(self.root, "alpha", "metadata:\n  evaluated-models: model-a\n")
        self.assertEqual(_run(self.root, "--strict")[0], 0)
        _skill(self.root, "beta")
        self.assertEqual(_run(self.root, "--strict")[0], 1)
        self.assertEqual(_run(self.root)[0], 0)

    def test_comments_and_blank_lines_are_ignored(self) -> None:
        _models(self.root, "# header\n\nmodel-a  # newest\n   \n# model-b\n")
        _skill(self.root, "alpha", "metadata:\n  evaluated-models: model-a\n")
        self.assertEqual(_run(self.root, "--strict"), (0, "", ""))

    def test_prefix_model_id_is_not_a_match(self) -> None:
        _models(self.root, "gpt-6.2-sol\n")
        _skill(self.root, "alpha", "metadata:\n  evaluated-models: gpt-6.2-sol-mini\n")
        code, out, _ = _run(self.root)
        self.assertEqual((code, out), (0, "alpha: not evaluated on gpt-6.2-sol\n"))
        _models(self.root, "gpt-6.2-sol-mini\n")
        _skill(self.root, "beta", "metadata:\n  evaluated-models: gpt-6.2-sol\n")
        self.assertIn("beta: not evaluated on gpt-6.2-sol-mini", _run(self.root)[1])

    def test_github_actions_emits_warning_annotation(self) -> None:
        _models(self.root, "model-a\n")
        _skill(self.root, "alpha")
        _, out, _ = _run(self.root, github=True)
        self.assertEqual(
            out,
            "alpha: not evaluated on model-a\n"
            "::warning file=skills/alpha/SKILL.md::alpha: not evaluated on model-a\n",
        )

    def test_malformed_input_exits_two(self) -> None:
        _skill(self.root, "alpha")
        self.assertEqual(_run(self.root)[0], 2)  # no target list
        _models(self.root, "# only a comment\n\n")
        code, _, err = _run(self.root)
        self.assertEqual(code, 2)
        self.assertIn("at least one model ID", err)
        _models(self.root, "model-a\n")
        (self.root / "skills" / "alpha" / "SKILL.md").write_text("no frontmatter\n")
        code, _, err = _run(self.root)
        self.assertEqual(code, 2)
        self.assertIn("frontmatter", err)
        (self.root / "skills" / "alpha" / "SKILL.md").write_text("---\nname: a\n")
        self.assertEqual(_run(self.root)[0], 2)


if __name__ == "__main__":
    unittest.main()
