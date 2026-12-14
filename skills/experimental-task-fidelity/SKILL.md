---
name: experimental-task-fidelity
description: >-
  Compare a published experimental task or protocol with a library, simulation,
  or local implementation. Use to check specific timing, observations,
  responses, or scoring against a source. Exclude training alone and paper
  summaries.
---

# Experimental task fidelity

## Set the comparison boundary

Identify the paper version, supplement, reference code, and local revision. Pin
the actual configuration, including wrappers and overrides. Ask which departures
would affect the researcher's question if that judgment is open. Inspect the
evidence independently of the researcher's expectation.

## Compare behavior

Trace one complete trial and the boundary most likely to differ. Cover the
dimensions relevant to the request.

### Trial properties

- Map the stimuli, available information, cues, and their timing. Convert time
  steps to physical units and check rounding at transitions.
- Compare timing distributions, including truncation, endpoints, and
  dependencies between phases. Matching means alone leave distributional
  differences open.
- Compare allowed actions, early responses, omissions, reward, feedback, trial
  termination, and the initial state of the next trial.
- Follow generated observations through preprocessing to the inputs the model
  actually receives. Check any labels the training or scoring code can access.

Start with inspection. When execution is authorized and needed, fix the trial
inputs to check a boundary. Check distributional behavior separately with a
bounded sample. Report its limits. Keep comparison separate from edits or
training.

## Report each material difference

Give the source location, the local code or configuration, the evidence you
inspected, and one finding per dimension.

### Findings by dimension

| Finding               | Evidence                                                              |
| --------------------- | --------------------------------------------------------------------- |
| Match                 | The checked behaviors agree within the stated conditions.             |
| Documented adaptation | Project records explain an intentional departure.                     |
| Difference            | The behaviors differ and the available records leave the reason open. |
| Unresolved            | The source, code, or check needed for comparison is missing.          |

For example, if a paper specifies a shifted exponential delay and the code
samples uniformly, cite both definitions. If the paper omits the cutoff, leave
that detail unresolved. Ask how the difference affects the researcher's intended
comparison before proposing a change.
