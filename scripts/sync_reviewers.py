# /// script
# requires-python = "==3.14.*"
# dependencies = []
# ///
"""Generate reviewer profiles from the Codex definitions."""

import re
import tomllib
from argparse import ArgumentParser
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
_PROFILES = _ROOT / "profiles"
_HOSTS = {
    _ROOT / "agents": "tools: Read, Grep, Glob",
    _PROFILES / "cursor": "readonly: true",
    _PROFILES / "pi": "tools: read, grep, find, ls",
}


def main() -> int:
    """Write reviewer files or check that they match the definitions.

    Returns
    -------
    int
        Zero on success or one if the check finds missing, stale, or extra
        profiles.
    """
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        dest="is_check_only",
        action="store_true",
        help="Report differences only",
    )
    arguments = parser.parse_args()
    sources = sorted((_PROFILES / "codex").glob("*.toml"))
    if not sources:
        parser.error("expected reviewer definitions in `profiles/codex`, got none")

    has_differences = False
    for directory, permissions in _HOSTS.items():
        expected = {directory / f"{source.stem}.md" for source in sources}
        for extra in sorted(set(directory.glob("*.md")) - expected):
            print(f"expected a matching Codex profile for {str(extra)!r}, found none")
            has_differences = True

        for source in sources:
            destination = directory / f"{source.stem}.md"
            text = _profile(source, permissions=permissions)
            if arguments.is_check_only:
                if not destination.exists():
                    print(f"expected reviewer file {str(destination)!r}, found none")
                    has_differences = True
                elif destination.read_text(encoding="utf-8") != text:
                    print(
                        f"expected {str(destination)!r} to match {str(source)!r}, "
                        "found different content"
                    )
                    has_differences = True
            else:
                directory.mkdir(parents=True, exist_ok=True)
                destination.write_text(text, encoding="utf-8")
    return int(has_differences)


def _profile(source: Path, *, permissions: str) -> str:
    fields = tomllib.loads(source.read_text(encoding="utf-8"))
    name = fields.get("name")
    if name != source.stem or not re.fullmatch(r"[a-z]+(-[a-z]+)*", source.stem):
        raise ValueError(
            f"{str(source)!r}: expected a `kebab-case` `name` matching "
            f"{source.stem!r}, got {name!r}"
        )
    description = fields.get("description")
    if (
        not isinstance(description, str)
        or not description.strip()
        or not description.isprintable()
    ):
        raise ValueError(
            f"{str(source)!r}: expected a nonempty one-line `description`, "
            f"got {description!r}"
        )
    # YAML escapes a single quote inside a single-quoted string by doubling it.
    quoted_description = "'" + description.replace("'", "''") + "'"
    instructions = fields.get("developer_instructions")
    if not isinstance(instructions, str) or not instructions.strip():
        raise ValueError(
            f"{str(source)!r}: expected nonempty `developer_instructions`, "
            f"got {instructions!r}"
        )
    return (
        f"---\nname: {name}\ndescription: {quoted_description}\n{permissions}\n---\n\n"
        f"{instructions.strip()}\n"
    )


if __name__ == "__main__":
    raise SystemExit(main())
