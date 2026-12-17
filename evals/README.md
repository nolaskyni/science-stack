# Evaluate Science Stack

Start with local checks. They use no model sessions. Run commands from the
repository root with [uv](https://docs.astral.sh/uv/). The first run can
download Python and dependencies.

## Check the package

Check the plugin metadata, catalog, relative links, and entry point.

```sh
uv run evals/test_package.py
```

Check whether all reviewer files match the Codex profiles.

```sh
uv run scripts/sync_reviewers.py --check
```

Report which target models each skill has been evaluated on. The report lists
gaps and exits with zero. Add `--strict` to fail on any gap. The
[target models](target-models.txt) and each skill's `evaluated-models` metadata
are inputs, and [the tests](test_evaluated_models.py) cover the check.

```sh
uv run scripts/check_evaluated_models.py
uv run evals/test_evaluated_models.py
```

Run the [Agent Skills validator][spec] for each skill. `uvx` runs it without an
installation.

```sh
(
  for directory in skills/*/; do
    uvx --from skills-ref agentskills validate "$directory" || exit 1
  done
)
```

## Check a training pitfall without training

The [NeuroGym tests](test_neurogym.py) use a noisy perceptual task. The optional
check loads PyTorch because NeuroGym imports it. It can require a large
download. It runs on the CPU and trains no networks.

```sh
uv run evals/test_neurogym.py -v
```

The tests check whether changing the task seed changes the observations, whether
reseeding leaves a stale first batch, and whether rebuilding the cache gives
matching inputs and targets through a refill. The script pins NeuroGym 2.3.1. To
check an upgrade, use a disposable copy with the proposed dependency versions.
Review any changed behavior before updating the skill.

These checks characterize the library. They can't establish whether an agent
follows the skill or whether a network learns.

## Evaluate agent behavior selectively

Use [the cases](cases.md) to choose one behavior that matters to a change.
Define what would count as a pass before you run the case and keep the grading
criteria outside the agent's workspace. Use repeated runs to assess whether an
improvement holds.

### Compare two versions

1. Set a usage limit and decide which versions to compare before starting.
   Record the host, model, reasoning effort, available tools, and skill
   versions.
2. In a clean workspace, supply only the case inputs and prompt. For discovery
   tests, omit skill names. Verify which skill the agent actually read. Run the
   original version first.
3. Repeat with the revised version under the same conditions. Grade the first
   response, subsequent actions, and artifacts against the same criteria. Keep
   timeouts and unavailable tools separate from failures.
4. When you add a skill or a target model changes, make one of the compared
   versions a run with no skill installed. Then update `evaluated-models` and
   `evaluated-on` in the skill's frontmatter, and the target list if needed.
5. Record the case, counts, cost, evidence, and unresolved risks. If you need a
   comparison across runs, use at least three fresh sessions per version and
   report the variation.

Keep the researcher in control of any trial that could spend compute or access
real data. Use
[small training checks](../skills/task-trained-networks/references/small-checks.md)
to isolate a suspected failure before considering longer runs.

[spec]: https://agentskills.io/specification#validation
