---
name: reproduce-results
description: >-
  Rerun a published or local analysis, compare a figure or statistic with a
  reference, or locate the first discrepancy in a reproduction attempt. Use for
  a specific result with a target. Exclude new analyses without a reference and
  task specification reviews alone.
---

# Reproduce results

## Define agreement before running

Identify the exact target, source version, panel or cell, units, precision, and
population. Distinguish a rerun of the original pipeline from an independent
implementation or a check on substitute data. State which one the materials
permit.

For a comparison of existing artifacts only, inspect the supplied evidence,
identify the first discrepancy, and report it. Skip the execution steps.
Describe any further run that would help without starting it.

Recover the expected value and comparison rule independently of the rerun. If
agreement depends on an unresolved tolerance, ask what difference would matter
and why before recommending a rule. For stochastic results, specify the
statistic, sampling unit, and expected variability. Keep the rule fixed through
the comparison. Treat a later revision as a separate check.

## Preserve the reference

Record data identifiers, code revision, environment, preprocessing, fitted
parameters, and random seeds. Preserve original inputs, outputs, and
checkpoints. Use a fresh output directory and check for hidden reuse of caches.
Inspect unfamiliar code and confirm the permitted resources before execution. If
required inputs are missing, state which parts remain possible.

## Compare in order

1. Check a small known case through the production path. Verify units, sample
   counts, exclusions, and indexing.
2. Run the requested comparison within the budget. Retain the command, settings,
   and output location. Compare numerical values before judging a rendered
   figure.
3. At the first disagreement, compare intermediate quantities up to that point.
   If the researcher authorized diagnostic runs, change one suspected cause at a
   time, preserving both outputs. Track any deviation from the reference
   protocol.
4. If a match requires fitting to the reported answer, label that run
   exploratory. Preserve the original discrepancy.

For example, if two curves differ at the first time point, compare the event
timestamp, the selected samples, and the baseline value before changing
smoothing parameters.

## Report the comparison

Give the expected and observed quantities, discrepancy, criterion, and verdict
for each target. Use "unverified" when a missing input or failed run prevents
comparison. Identify the earliest unexplained difference and the next check that
would isolate it. Explain the limits of a match, including any shared code or
data that could carry the same error.
