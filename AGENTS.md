# Agent instructions

This repository packages Agent Skills for researchers as a plugin for Claude
Code, Codex, Cursor, and pi. These instructions are for agents changing the
repository. Instructions that agents need when using a skill belong in that
skill's directory.

## Before writing

Read the files you will change, the relevant plan in `plans/`, and related
skills. Check the working tree and preserve unrelated changes. Refer to existing
guidance instead of copying its rules into another file.

Follow the repository owner's `technical-writing-guidelines` for prose and
`coding-standards` for code, if they are installed.

## Layout

- `skills/<name>/SKILL.md`: one flat directory per skill.
- `agents/`, `profiles/`: reviewer profiles. Edit `profiles/codex/*.toml` and
  run `uv run scripts/sync_reviewers.py` to regenerate the others.
- `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`: plugin manifests.
- `evals/`: local checks and behavioral cases. See
  [evals/README.md](evals/README.md).
- `plans/`: local plans and evaluation records, ignored by git.

## Write skills

Follow the [Agent Skills specification](https://agentskills.io/specification).
The `name` matches the directory. The `description` says what the skill does and
when to use it, and names the requests that should use another skill instead.

Describe the outcome a skill must produce and how to recognize a good result.
Prescribe a procedure only when an evaluation shows agents fail without it.
Record that evidence by linking `plans/evals/` records in the skill's plan, not
in the distributed `SKILL.md`. Keeping the researcher responsible for decisions
that affect what a result means is part of the outcome, not a procedure to
remove.

Enforce checkable rules with scripts or tests, as `evals/test_package.py` and
`scripts/sync_reviewers.py --check` do. Keep prose for judgment.

When you add, remove, or rename a skill, update the README skill table and the
plugin manifests. `evals/test_package.py` checks that they agree.

## Verify changes

Run the local checks in [evals/README.md](evals/README.md) and the formatters
configured in the repository. Run
`uvx --from skills-ref agentskills validate <skill-directory>` for skills whose
frontmatter changed. If it is unavailable, report that it did not run.

When you add a skill or a target model changes, compare against a run with no
skill installed, not only against the previous version. Record the host, model,
and reasoning effort. If a skill or instruction does not beat no skill on a
target model, propose narrowing or removing it instead of keeping it.

## Track evaluated models

`evals/target-models.txt` lists the target models, one ID per line. Each
`SKILL.md` may set `metadata.evaluated-models` (space-separated IDs) and
`metadata.evaluated-on` (ISO date of the latest evaluation). List a model only
when an evaluation record compared the skill's current text against a run with
no skill installed on that model. `evaluated-on` is the date of the latest such
evaluation. An absent field is accurate; a guessed one is not.

`uv run scripts/check_evaluated_models.py` reports the gaps and exits with zero.
`--strict` exits with one if any exist.
