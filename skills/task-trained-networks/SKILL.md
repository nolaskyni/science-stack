---
name: task-trained-networks
description: >-
  Train, evaluate, or compare networks on cognitive and perceptual tasks such as
  perceptual decision making and delayed match to sample. Use for network
  activity, reproducibility, stopping rules, learning milestones, choice bias,
  ideal-observer comparisons, or task accuracy, with NeuroGym or a custom task.
  Exclude generic model training.
---

# Task-trained networks

Use the researcher's protocol, including deliberate limits on learning. A fixed
number of updates, prescribed schedule, or target below optimal performance can
be part of the experiment. Preserve it. Use the sections relevant to the
question. Preserve the compute budget. A review authorizes inspection of
existing evidence only. Use `scientific-coding` when available for method
choices and independent checks. Otherwise explain and confirm consequential
analysis choices and verify the agreed method against a known answer.

## Inspect the task before training

Trace a representative trial from reset through the last scored response. Check
time units, stimulus and context channels, information available at the
decision, valid actions, scoring mask, and feedback. Include a boundary case
such as an early response. Inspect the actual inputs for labels or cues that
would give away the answer.

For NeuroGym, read the [NeuroGym checks](references/neurogym.md) file. For a
comparison with a paper, use `experimental-task-fidelity` if available.
Otherwise, compare the relevant source passage with the implemented trial and
record discrepancies.

## Set the stopping rule and budget

Keep training, validation, and final test trials separate. Check which examples,
random streams, and fitted transformations each split uses. Keep related
observations together when the question requires generalization to independent
units. Use validation data to select checkpoints and settings. Reserve the final
test for reporting after selection.

Follow a fixed protocol as written. Only for adaptive stopping, settle the
validation statistic, uncertainty calculation, practical tolerance, evaluation
interval, required consecutive evaluations, checkpoint selection rule, and
maximum cost before training. Specify what happens if the criterion fails. Avoid
universal thresholds. If the budget runs out first, report "criterion not
reached" and the observed values. Don't extend the run or tune on final test
scores.

Use the [small checks](references/small-checks.md) file to exercise the stopping
and scoring code before spending the training budget. If the request is a
review, use the existing artifacts and identify missing evidence. A review alone
doesn't authorize training.

## When repeatability matters

Record the environment, versions, device, precision, seeds, trial generation,
and relevant deterministic settings. Seed each generator before its first use.
When the protocol calls for a repeat and the budget covers it, compare the first
inputs, labels, initial weights, updates, and saved weights between two fresh
runs with identical settings and separate output locations. Prevent reuse of
checkpoints or caches.

Aim for identical weights in the same environment unless the protocol specifies
otherwise. If the budget permits only a short check, compare two fresh runs over
the same initial steps and report the exact coverage. If a repeat is outside
scope, leave repeatability unverified.

If results differ, locate the first divergence. Check task sampling, worker
order, initialization, nondeterministic operations, and environment differences.
Preserve the failed comparison. Resolve any change to precision, hardware,
protocol, or numerical tolerance with the researcher before relying on it. See
[PyTorch reproducibility guidance][reproducibility].

## Compare like with like

For questions about optimality or a requested ideal observer comparison, derive
its decision from the information available to the network, the task
distribution, and the scoring rule. Use labels only to score the decisions.
Compare both on the same final trials, response windows, and denominators.
Include ties, omissions, and premature choices under the agreed rules. Report
counts, uncertainty, and accuracy overall and by relevant condition.

For example, with two equally likely alternatives, symmetric rewards, and
independent Gaussian samples of equal variance whose channel means swap between
alternatives, sum each channel over the same stimulus interval and choose the
larger sum for the higher-mean channel. If the assumptions fail, justify a
different observer or identify the comparison as a baseline. If no ideal
observer is known, say so.

## Check the outcome of interest

When the protocol defines learning milestones, report when each network first
met each one and whether it later fell below criterion or recovered. Keep
unreached milestones visible. A later recovery or a lower validation loss
doesn't move the first qualifying checkpoint.

When assessing stability, inspect accuracy and the outcome under study across
available validation checkpoints. For choice bias, check the proportion choosing
each option on ambiguous trials and the counts behind it. Stable accuracy alone
leaves bias stability open. Show whether estimates depend on checkpoint or seed.
Keep any extra training within the agreed design and budget. A reversal across
seeds limits a claim of consistent bias. It doesn't identify the cause.

Report relevant stopping, checkpoint, split, and repeatability evidence. State
which checks remain open. Distinguish variation across trials from variation
across trained networks. Leave the interpretation to the researcher.

[reproducibility]: https://docs.pytorch.org/docs/stable/notes/randomness.html
