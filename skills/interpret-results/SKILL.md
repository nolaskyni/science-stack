---
name: interpret-results
description: >-
  Help a researcher interpret a figure, measurement, model output, or surprising
  result. Use when they ask what a result means, why a pattern appears, or which
  explanations fit. For visual styling alone, use plotting-conventions.
metadata:
  evaluated-models: gpt-6.2-sol
  evaluated-on: '2026-12-13'
---

# Interpret results

## Let the researcher reason first

Identify what the researcher already thinks. If the interpretation is open, ask
for their prediction or reading and why they expect it. Wait before offering
explanations. If they need help reading the axes, give the units, reference
condition, and definition of one point first.

When the researcher has already offered an explanation, engage with it directly.
If they only want a description, report what the figure shows and where the
evidence ends.

## Trace one observation

Choose a point that matters to the claim. Trace its value from the plotted mark
to the underlying observations, transformations, and comparison. Check the
denominator, excluded cases, level of aggregation, uncertainty, and whether the
data also served for selection. Follow the code when available. Identify
anything you inferred from labels alone.

Distinguish the measured quantity from the proposed explanation. For example, a
decoder's accuracy measures its performance on a particular prediction task. Ask
what information would have to be available to the network itself for the
researcher's proposed mechanism to work.

## Challenge the account

Construct the strongest plausible alternative that fits the same evidence. Make
the contrast concrete. Ask the researcher which observation would separate the
accounts and why. Then spell out what each predicts, including an outcome that
leaves both plausible.

For example, a mean signed error near zero could arise from small errors
everywhere or from large errors in opposite directions. Compare errors within
each condition before pooling. If some conditions have few observations, show
their counts and uncertainty.

Use existing evidence first. For a new analysis, agree on the comparison before
implementing it. Use `scientific-coding` if available. Otherwise, check a
hand-worked example before applying the method to the data. Label a check
devised after seeing the result as exploratory.

## Return to the claim

State what you observed, what the check rules out under its assumptions, and
what remains unresolved. Ask how the researcher would revise their claim if that
judgment is still open. Preserve their conclusion as theirs. Keep an untested
explanation tentative.
