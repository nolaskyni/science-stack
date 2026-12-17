# /// script
# requires-python = "==3.14.*"
# dependencies = []
# ///
"""Report skills not evaluated against no skill on every target model."""

import os
import re
import sys
from argparse import ArgumentParser
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_TARGETS = _ROOT / "evals" / "target-models.txt"


class InputError(Exception):
    """Raised when the target list or a skill's frontmatter is malformed."""


def main(argv: list[str] | None = None) -> int:
    """Print the target models each skill lacks from `evaluated-models`.

    Parameters
    ----------
    argv
        Command-line arguments. Defaults to `sys.argv[1:]`.

    Returns
    -------
    int
        Zero by default, one with `--strict` if any model is missing, or two
        if the target list or a skill's frontmatter is malformed.
    """
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict",
        dest="is_strict",
        action="store_true",
        help="Exit with one if any skill lacks a target model",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=_ROOT,
        help="Repository root holding `skills/` (default: this repository)",
    )
    parser.add_argument(
        "--targets",
        type=Path,
        default=None,
        help="Target model list (default: `evals/target-models.txt` in the root)",
    )
    arguments = parser.parse_args(argv)
    root = arguments.root.resolve()
    targets_path = arguments.targets or root / "evals" / "target-models.txt"
    is_github = os.environ.get("GITHUB_ACTIONS") == "true"

    try:
        targets = _read_targets(targets_path)
        has_missing = False
        for path in sorted((root / "skills").glob("*/SKILL.md")):
            evaluated = _evaluated_models(path)
            missing = [model for model in targets if model not in evaluated]
            if not missing:
                continue
            has_missing = True
            message = f"{path.parent.name}: not evaluated on {' '.join(missing)}"
            print(message)
            if is_github:
                print(f"::warning file={path.relative_to(root)}::{message}")
    except InputError as error:
        print(error, file=sys.stderr)
        return 2
    return int(arguments.is_strict and has_missing)


def _read_targets(path: Path) -> list[str]:
    if not path.is_file():
        raise InputError(f"expected a target model list at {str(path)!r}, got none")
    targets: list[str] = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        text = line.split("#", 1)[0].strip()
        if not text:
            continue
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]*", text):
            raise InputError(
                f"{str(path)!r} line {number}: expected one model ID, got {text!r}"
            )
        if text not in targets:
            targets.append(text)
    if not targets:
        raise InputError(f"expected at least one model ID in {str(path)!r}, got none")
    return targets


def _evaluated_models(path: Path) -> set[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise InputError(f"{str(path)!r}: expected frontmatter to start with `---`")
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        raise InputError(f"{str(path)!r}: expected closing `---`, got none") from None
    frontmatter = lines[1:end]

    models: set[str] = set()
    in_metadata = False
    for line in frontmatter:
        if re.fullmatch(r"metadata:\s*", line):
            in_metadata = True
        elif re.match(r"\S", line):
            if re.match(r"metadata:", line):
                raise InputError(
                    f"{str(path)!r}: expected `metadata` to be a map, got {line!r}"
                )
            in_metadata = False
        elif in_metadata and line.strip():
            match = re.fullmatch(r"\s+([\w-]+):\s*(.*?)\s*", line)
            if match is None:
                raise InputError(
                    f"{str(path)!r}: expected `key: value` in `metadata`, got {line!r}"
                )
            if match[1] == "evaluated-models":
                models = set(match[2].strip("\"'").split())
    return models


if __name__ == "__main__":
    sys.exit(main())
