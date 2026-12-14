# Work through a research question

Follow the [setup guide](setup.md) for your host. This example uses synthetic
changes in remembered direction during a delay. You can work through it without
training a model.

## Choose what to practice

In `science-mode`, decide what you want to practice and what you want to
delegate. Use a [learning profile](../../skills/science-mode/profiles/) or state
your preference in the request.

### Learning profiles

| Profile     | Use it when                                                                     |
| ----------- | ------------------------------------------------------------------------------- |
| Practice    | You want the first attempt at a specific skill.                                 |
| Collaborate | You want to direct the method and delegate implementation. This is the default. |
| Delegate    | You want the agent to carry out a bounded task with a settled method.           |

In Collaborate, the agent can recommend an analysis method and explain its
consequences. You confirm choices that change the meaning of the result. Use
Practice to work through those choices yourself first.

You can record your choice in the
[learning goals template](../../templates/learning-goals.md).

```text
Use science-mode with the practice profile. I'm studying whether remembered
target directions drift during a delay. I want to choose the measure myself.
Help me check my reasoning before you write the analysis.
```

## Predict an outcome

Consider these signed changes in degrees. Positive values mean clockwise. The
shifts are small enough to ignore wrapping in this example.

### Signed changes in degrees

| Target | Trial 1 | Trial 2 |
| ------ | ------: | ------: |
| A      |       8 |      12 |
| B      |     −12 |      −8 |

Before reading further, decide what a drift of zero would mean in your study.
Work out a value by hand. Record your prediction and an alternative in the
[research notebook](../../templates/research-notebook.md).

## Challenge the measure

Averaging all four shifts gives 0°. Averaging within each target gives 10° and
−10°. The mean of their magnitudes is 10°. The first calculation measures
directional bias across trials. The second summary measures the size of
consistent shifts within targets.

Try a different case. Give each target one shift of 10° and one of −10°. The
mean magnitude of the two target means is 0°. The mean absolute shift across
trials is 10°. This case catches an implementation that takes the absolute value
too early.

## Delegate the calculation

After choosing the second summary, you might give the agent this request.

```text
Use the collaborate profile. I care about systematic drift within targets
because opposite biases can cancel. Give each target equal weight. Take
the absolute value after averaging shifts within each target. Use these
synthetic trial shifts in degrees.

Case 1 has A (8, 12) and B (−12, −8).
Case 2 has A (10, −10) and B (10, −10).

Check both examples and show the intermediate means. Plot the signed
target means alongside the summary.
```

Inspect the intermediate values and the two expected answers. For real angles
near the wrap boundary, settle how to compute angular differences before using
this example on your data. Keep a
[decision record](../../templates/decision-record.md) with the reason for the
choice.

## Review the evidence

For an independent review, choose one role and give it a focused question. Each
review consumes model usage. The profiles work from the materials you supply.

### Reviewer roles

| Reviewer                | Example request                                                                                  |
| ----------------------- | ------------------------------------------------------------------------------------------------ |
| `methods-reviewer`      | Compare the stated weighting rule with the code. What changes if one target has more trials?     |
| `reproduction-reviewer` | Compare the saved results with my two hand calculations. Where do they first differ?             |
| `evidence-reviewer`     | Check whether the sentence about drift in my draft follows from the supplied figure and caption. |

For a rerun, use the [reproduction record](../../templates/reproduction.md). If
a claim remains open, explain what you think the result means before asking
`interpret-results` to challenge your explanation. Try predicting a third case
without the agent.
