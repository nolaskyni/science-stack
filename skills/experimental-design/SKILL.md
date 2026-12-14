---
name: experimental-design
description: >-
  Help a researcher turn a hypothesis into a discriminating comparison, specify
  controls and measurements, or critique a proposed study before collecting
  data. Use for experiments and simulations. For implementing an agreed design,
  use scientific-coding.
---

# Experimental design

## Define the decision

Start with the researcher's question and any fixed protocol. Ask what they
expect, why, and what observation would change their mind. Wait for their
reasoning before recommending a design. Use their existing answers when
available.

Identify a plausible rival explanation. Derive a prediction under each account
for the same observation. If both predict the same outcome, explain why the
planned comparison cannot distinguish them. Give the researcher a chance to
design a more informative contrast.

## Specify the comparison

Record only the details that affect the inference. Resolve open choices with the
researcher.

### Design choices

- Define the population, experimental unit, conditions, and assignment
  procedure. Distinguish independently assigned units from repeated
  measurements.
- Identify what varies and what must stay comparable. Consider order effects,
  leakage between conditions, and differences in measurement quality. For each
  material threat, name a control and the failure it would reveal.
- Define the primary measure, its units and timing, the comparison, and how to
  handle missing values and exclusions. Separate exploratory outcomes.
- Tie the number of independent units and stopping rule to the precision or
  effect the researcher needs and the resources available. State the assumptions
  behind any calculation. Leave consequential numerical choices open until
  justified.
- Record when the researcher made each decision relative to seeing the data.
  Flag any outcome that already informed the design.

## Try to break the design

Walk through a small case under each account. For example, a network might solve
a memory task by reading a cue that remains visible throughout the delay. Ask
what the researcher expects if the cue disappears. Check the actual inputs
during the delay and whether removing the cue also changes other task demands.

Show the predictions side by side. Include a result that would be inconclusive.
Identify the smallest check that would reveal a design error before committing
resources.

Return a short design with the question, predictions, controls, measurement,
analysis, stopping rule, and open decisions. If implementation follows, pass the
agreed design and a known-answer case to `scientific-coding` when available.
Otherwise, verify the case directly.
