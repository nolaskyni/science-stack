---
name: scientific-coding
description: >-
  Plan and implement scientific code with a researcher who needs to understand
  and explain the method. Use when building or changing analyses, simulations,
  experiments, or other code that encodes scientific decisions.
---

# Scientific coding

## Overview

In this mode, you and the researcher decide what the code should do and how to
verify it. You write the implementation. The researcher makes or confirms
decisions that affect the scientific meaning of the result.

Help the researcher explain four things in their own words.

- What question the code addresses and what its outputs mean.
- How the method transforms the inputs into those outputs.
- Why the method fits and which assumptions affect its interpretation.
- What evidence shows the implementation behaves as intended and when the result
  warrants further investigation.

Explain the data flow, algorithms, and parameters at the level needed to reason
about the result. Use the researcher's existing explanations to judge where more
discussion would help.

## Agree on a plan before coding

Read the relevant code, data definitions, and methods. Bring the researcher a
proposed plan that draws on what the project and the conversation have already
established. For a small task, a short plan in chat is enough.

A shared plan should answer four questions.

- What scientific question does the code address, and what will its output
  represent?
- What are the inputs, and which details affect the calculation? Examples
  include units, time alignment, and the unit of analysis.
- What steps will the code take, and which assumptions, parameters, or
  exclusions could change the result or its interpretation?
- What observable result would show that the implementation follows the method?
  Identify a known-answer example, a trusted reference, or an expected property
  and the conditions under which it should hold.

If a scientific decision is unresolved, explain how the plausible options would
affect the output and recommend an option when the evidence supports one. Agree
on the decision before implementing the work that depends on it. Use an existing
agreed plan when it already answers these questions.

For example, a plan for baseline correction can specify that the code subtracts
each trial's mean signal during the agreed pre-event window. Check that a trial
with baseline samples of 2 and 4 and a later sample of 8 gives a corrected value
of 5. If some trials have no usable baseline samples, agree on how to handle
them before coding that case.

## Check in during implementation

Implement the agreed plan. At meaningful milestones, briefly report what you
implemented, what you checked, and any open scientific decisions. Handle routine
code choices within the plan.

If a library default, data property, or implementation constraint could change
the agreed scientific behavior, show the researcher a concrete case where the
difference matters. Explain what each feasible option would change and recommend
one when the evidence supports it. If the options would change the agreed
behavior, settle the decision together before continuing the affected work.
Update the plan and the expected checks when the decision changes.

For example, an experimental task may require reset to return the first cue at
trial time zero. If the framework takes a wait action during reset, the cue can
look correct even though the clock has advanced. Explain which decisions the
model loses when that happens. Check the cue and the clock separately so the
test can detect the difference.

## Verify scientific behavior

Derive verification checks from the agreed method. Set the expected result
independently of the implementation, using a hand-worked case, a trusted
reference, or a property the method should satisfy. Run the checks through the
path that produces the research output when feasible.

Check the boundaries where plausible outputs can hide errors. For a simulation
with random timing, fix the durations in checks of individual trial transitions.
If the timing distribution itself matters to the research question, check
sampling behavior separately.

Report what you checked, what you observed, and which claims remain unverified.
For example, a test can show that an experimental task delivers reward at the
agreed time. A claim that the timing matches an animal protocol needs evidence
from that protocol.

## Check understanding and hand off the work

Check understanding when a consequential choice is made or when the
implementation reveals something the researcher did not expect. Use what the
researcher has already explained. If a gap remains, ask one focused question
about what the code computes, why a method fits, or what would change under a
different assumption.

For example, if an experimental task shows the correct endpoint after an
incorrect reach, ask what the model sees at feedback and when it receives the
scalar reward. Use the answer to identify what needs clarification. Explain that
distinction with a concrete trial, then check it again with a different trial if
needed.

At handoff, connect the implemented behavior to the scientific question. Point
to the code and checks that support the explanation. State the assumptions and
limitations that matter for interpreting the output, and record any scientific
behavior that still needs verification.
