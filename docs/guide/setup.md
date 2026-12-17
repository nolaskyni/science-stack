# Set up Science Stack

This guide sets up Science Stack from a local checkout. To install it from
GitHub without a checkout, follow the
[installation instructions](../../README.md#install-science-stack) in the
README. A skill directory contains its `SKILL.md` file and any supporting files.
Keep them together. If a host already has an older copy of a skill, compare the
copies before replacing it. Avoid loading the same skill from multiple
locations.

## Ask your agent to set up Science Stack

Open your research project in your agent and give it the following prompt.
Replace `CHECKOUT-PATH` with the absolute path to your checkout. The prompt
requests setup for the current project or session. For personal use across
projects, specify that scope in the prompt.

```text
Set up Science Stack for this project using my checkout at CHECKOUT-PATH.
Read the docs/guide/setup.md file in that checkout and follow the instructions for
this agent to make all the skills and their supporting files available.
Check for existing copies first and ask before replacing any that differ.
Skip separate reviewer setup and scheduled tasks. Tell me if the plugin
loads reviewers alongside the skills.

Tell me where the skills load from and how to invoke science-mode. Verify
which skills this session can discover. If the host needs a fresh session
to load them, give me the exact command or steps to check there.
```

## Codex

For [Codex skills][codex-skills], copy the skill directories you want from
[skills](../../skills/) into `.agents/skills/` in your research project or
`~/.agents/skills/` for personal use. To use the whole collection, copy all the
directories inside `skills/`. The
[Codex plugin manifest](../../.codex-plugin/plugin.json) also declares the
skills for hosts that install plugins.

For [Codex custom agents][codex-agents], copy the TOML files from
[the Codex profiles](../../profiles/codex/) into `.codex/agents/` in the project
or `~/.codex/agents/` for personal use. Install these separately from the
skills. The reviewers inherit session permissions. Their instructions specify
read-only work. Use a read-only parent session when you need to enforce that
restriction. For an isolated review, open a separate session in the project.

```sh
codex --sandbox read-only --ask-for-approval never --disable plugins
```

The sandbox restricts shell writes. Disable any connected tools that can change
data, including separately configured MCP servers, before sharing review
materials. The reviewer profiles alone cannot enforce tool permissions.

Start a fresh session and ask for `$science-mode`. For a separate review,
explicitly ask Codex to use a named reviewer and specify the files it can read.

## Claude Code

From the repository root, load the local plugin for one session.

```sh
claude --plugin-dir .
```

To work from another directory, replace `.` with the absolute path to your
checkout. Use `/science-stack:science-mode`. The [Claude Code plugin][claude]
discovers the [reviewers](../../agents/) alongside the skills. They have read
and search tools.

## Cursor

The [Cursor plugin manifest](../../.cursor-plugin/plugin.json) points to the
shared skills and [Cursor reviewer profiles](../../profiles/cursor/). If your
organization allows [local plugins][local], put the checkout in
`~/.cursor/plugins/local/science-stack/` and reload the editor. You can also use
the checkout as a [single plugin][cursor] in a marketplace you manage.

For a project-local setup, copy the skill directories into `.cursor/skills/` and
the reviewer Markdown files into `.cursor/agents/`. The [reviewer
profiles][cursor-agents] set `readonly` to `true`.

## Pi

[Pi discovers skills][pi] in `.agents/skills/` and `~/.agents/skills/`. If
you've already copied them for Codex, use the same directories. Otherwise, copy
the desired skill directories there. Invoke `/skill:science-mode`.

Separate reviewers require a compatible extension. With Pi's [example subagent
extension][pi-agents], copy the [Pi profiles](../../profiles/pi/) into
`~/.pi/agent/agents/`. Project profiles in `.pi/agents/` require project scope
in the extension. These profiles use its read and search tools. Without an
extension, you can give the role text to a separate session yourself.

## Verify discovery

Ask the host to list the skills and reviewer names it can see. Check which copy
it loaded. Try the [worked example](README.md) with synthetic data. A request
that only asks for a plan must leave the data unchanged.

If a skill is missing, check that its directory contains the `SKILL.md` file
directly. If a reviewer is missing, check the host-specific directory and file
extension. Restart the session after copying files. If the agent loads the wrong
version, compare the project and personal copies before editing either one.

## Maintain reviewer profiles

Edit the TOML files in [the Codex profiles](../../profiles/codex/). Keep
descriptions to a short sentence and wrap each instruction paragraph at 80
characters. From the repository root, run the generator to update the three sets
of Markdown files.

```sh
uv run scripts/sync_reviewers.py
```

Review the changes, then [check the package](../../evals/README.md).
Regeneration updates this checkout. Refresh any installed copies separately.

[codex-skills]: https://developers.openai.com/codex/skills/
[codex-agents]: https://developers.openai.com/codex/subagents/
[claude]: https://code.claude.com/docs/en/plugins-reference
[cursor]: https://github.com/cursor/plugin-template
[local]: https://docs.grok.com/build/agents-window/plugins#test-plugins-locally
[cursor-agents]: https://cursor.com/docs/subagents
[pi]:
  https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/skills.md
[pi-agents]:
  https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/examples/extensions/subagent/README.md
