# Science Stack

Science Stack is a collection of Agent Skills for researchers who want to
delegate implementation and develop their own scientific judgment.

_You are the architect. The agent is the implementor._

You decide what question to ask, which assumptions you can defend, what evidence
would change your mind, and what the result means. The agent can write every
line of code. With the agent gone, you still need to be able to explain a figure
to a colleague, spot a result that looks wrong, and know what to check next.

## Get started

Use a local checkout of Science Stack. For help with missing skills or
reviewers, see [Verify discovery](docs/guide/setup.md#verify-discovery).

Follow the [setup guide](docs/guide/setup.md) for your agent. Start with
[`science-mode`](skills/science-mode/SKILL.md) and the question you want to
answer. You can also use any of the specialist skills directly.

```text
Use science-mode to help me plot how a network's memory of a target
drifts during a delay. I have the target and the change in remembered
direction for each trial. I haven't decided how to summarize the drift.
```

If a scientific choice is open, the agent asks for your reasoning first. It can
then challenge an assumption, work through a small example with you, or explain
a method you haven't used. You make the decision.

Agree on a check whose answer you can predict independently of the code. The
agent implements the method, runs the check, and shows you what happened. When a
result surprises you, use the discrepancy to work out which assumption or step
to investigate.

## Choose a measure of drift

Before you choose a measure, the agent might ask you to reason through two
targets.

> For one target, the remembered direction shifts 10° clockwise on every trial.
> For the other, it shifts 10° counterclockwise. With equal numbers of trials,
> what drift would you expect to report, and why?

To measure overall directional bias, average the signed shifts across trials.
The opposite shifts cancel, giving 0°. To measure the size of systematic drift
within targets, average the signed shifts for each target first, then average
the magnitudes of those means. You get 10°.

Both calculations can pass their tests. You decide which question the figure
needs to answer. The agent can then turn those trials into a test, run the
analysis, and label the figure so a reader can tell what a value of zero means.

## Available skills

| Skill                                                                      | When to use it                                                    |
| -------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| [`science-mode`](skills/science-mode/SKILL.md)                             | Coordinate a project across several stages.                       |
| [`critical-reading`](skills/critical-reading/SKILL.md)                     | Examine the argument in one paper.                                |
| [`research-synthesis`](skills/research-synthesis/SKILL.md)                 | Compare evidence across studies.                                  |
| [`claim-source-audit`](skills/claim-source-audit/SKILL.md)                 | Check a draft against its citations.                              |
| [`experimental-design`](skills/experimental-design/SKILL.md)               | Identify predictions and controls that distinguish explanations.  |
| [`experimental-task-fidelity`](skills/experimental-task-fidelity/SKILL.md) | Compare a task implementation with a published protocol.          |
| [`scientific-coding`](skills/scientific-coding/SKILL.md)                   | Implement and verify a scientific method.                         |
| [`task-trained-networks`](skills/task-trained-networks/SKILL.md)           | Check training, evaluation, and repeatability on cognitive tasks. |
| [`plotting-conventions`](skills/plotting-conventions/SKILL.md)             | Make research figures and tables readable.                        |
| [`reproduce-results`](skills/reproduce-results/SKILL.md)                   | Rerun an analysis and locate discrepancies.                       |
| [`interpret-results`](skills/interpret-results/SKILL.md)                   | Test your explanation against alternatives.                       |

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

## Ideas behind Science Stack

The story of Alice and Bob in [The machines are fine. I'm worried about
us.][machines] asks what two scientists learned from producing equally good
papers. Three essays in _The Transmitter_ explore how researchers can [protect
time for learning][learning], [take responsibility for the methods in generated
code][methods], and [give agents problems with answers they can check][checks].

[machines]: https://ergosphere.blog/posts/the-machines-are-fine/
[learning]:
  https://www.thetransmitter.org/artificial-intelligence/how-when-and-why-to-use-agentic-ai-in-our-neuroscience-labs/
[methods]:
  https://www.thetransmitter.org/craft-and-careers/should-neuroscientists-vibe-code/
[checks]:
  https://www.thetransmitter.org/neuroscientists-using-ai/how-to-collaborate-with-ai/
