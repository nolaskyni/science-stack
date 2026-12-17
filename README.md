# Science Stack

Science Stack is a collection of Agent Skills for researchers who want to
delegate implementation while developing their scientific judgment.

You decide what question to ask, what method fits, and what the result means.
The agent implements the agreed method and checks its work. Practice explaining
what a figure measures, why the method fits, and what would cast doubt on your
conclusion.

## Install Science Stack

Install Science Stack as a plugin to get the skills and the three reviewers. Use
one installation method for each agent, so that each skill loads from one place.

### Claude

To install the plugin in Claude Code, run the following command in a terminal:

```sh
claude plugin install science-stack --marketplace nolaskyni/science-stack
```

To install the plugin in the Claude desktop app, follow these steps:

1. In **Customize**, click the **Plugins** tab.
2. Click **Add**.
3. Select **Add marketplace**.
4. Select **Add from a repository**.
5. Enter `nolaskyni/science-stack`.
6. Install Science Stack from the marketplace.

### Codex and ChatGPT

To install the plugin in Codex, follow these steps:

1. Add the marketplace:

   ```sh
   codex plugin marketplace add nolaskyni/science-stack
   ```

2. Install the plugin:

   ```sh
   codex plugin add science-stack@science-stack
   ```

After you add the marketplace, the ChatGPT desktop app also lists it in its
plugin directory.

### Other agents

To install only the skills, run the following command:

```sh
npx skills add nolaskyni/science-stack
```

For Cursor, Pi, or a local checkout, follow the
[setup guide](docs/guide/setup.md) or give your agent the
[setup prompt](docs/guide/setup.md#ask-your-agent-to-set-up-science-stack).

## Get started

Start with [`science-mode`](skills/science-mode/SKILL.md) and the question you
want to answer. If you installed the plugin in Claude Code, invoke it as
`/science-stack:science-mode`. For a single well-defined task, use the relevant
skill directly.

```text
Use science-mode to help me plot how a network's memory of a target
drifts during a delay. I have the target and the change in remembered
direction for each trial. I haven't decided how to summarize the drift.
```

You reason first about hypotheses, study design, critical reading, and
interpretation. For an analysis choice, the agent can recommend a method and
show what it changes. You confirm decisions that affect what the result means.
Ask for practice when you want to try a step yourself.

Agree on a check whose answer you can predict independently of the code. The
agent implements the method, runs the check, and shows you what happened. When a
result surprises you, use the discrepancy to work out which assumption or step
to investigate.

If two targets have equal numbers of trials and their remembered directions
shift 10° clockwise and 10° counterclockwise respectively, the overall
directional bias is 0° and the average magnitude of drift within targets is 10°.
Decide which quantity answers your question, then ask the agent to check the
calculation. Work through both measures in the
[guide](docs/guide/README.md#challenge-the-measure).

## Available skills

| Skill                                                                      | When to use it                                                                   |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| [`science-mode`](skills/science-mode/SKILL.md)                             | Coordinate work across papers, study design, implementation, and interpretation. |
| [`critical-reading`](skills/critical-reading/SKILL.md)                     | Check whether a paper's methods, figures, and results support its conclusions.   |
| [`research-synthesis`](skills/research-synthesis/SKILL.md)                 | Compare evidence across studies.                                                 |
| [`claim-source-audit`](skills/claim-source-audit/SKILL.md)                 | Check claims in a draft against the cited sources.                               |
| [`experimental-design`](skills/experimental-design/SKILL.md)               | Identify predictions and controls that distinguish explanations.                 |
| [`experimental-task-fidelity`](skills/experimental-task-fidelity/SKILL.md) | Compare a task implementation with a published protocol.                         |
| [`scientific-coding`](skills/scientific-coding/SKILL.md)                   | Implement and verify a scientific method.                                        |
| [`task-trained-networks`](skills/task-trained-networks/SKILL.md)           | Train, evaluate, or compare networks on cognitive and perceptual tasks.          |
| [`plotting-conventions`](skills/plotting-conventions/SKILL.md)             | Make research figures and tables readable.                                       |
| [`reproduce-results`](skills/reproduce-results/SKILL.md)                   | Rerun an analysis and compare a specific result with a reference.                |
| [`interpret-results`](skills/interpret-results/SKILL.md)                   | Test your explanation against alternatives.                                      |

## Work through a project

The [guide](docs/guide/README.md) follows one project from a prediction to a
figure. Choose what to practice, record your decisions, and request an
independent review when you need one. The
[optional automations](automations/README.md) cover run monitoring, reproduction
checks, and literature searches.

## Contribute a skill

Start with a task you'd like to delegate and a judgment you want to keep
practicing. Show an example where an agent could produce a plausible result
while making that judgment for you. Describe what the agent can do on its own,
when it needs your reasoning, and how you can check its work.

Run the [local checks](evals/README.md) before spending model usage on a
behavioral comparison.

## AI usage

AI agents help draft and revise the skills, examples, and documentation in this
repository. They also write and run checks for the skills and reviewer profiles.

## License

The contents of this repository are available under the [MIT License](LICENSE).
