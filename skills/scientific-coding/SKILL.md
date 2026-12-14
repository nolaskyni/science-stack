---
name: scientific-coding
description:
  Implement and verify analyses, simulations, and experiments where code encodes
  a scientific method. Use for scientific behavior and consequential analysis
  choices. Skip routine tooling and project setup.
---

# Scientific coding

The researcher owns the scientific question, method, and interpretation. You
implement the agreed behavior and show how the evidence supports it. Respect
explicit delegation and compute limits.

## Decide what needs confirmation

Read the request, protocol, data definitions, and relevant code. Reuse settled
decisions. Handle routine implementation choices yourself. Proceed directly when
the method and expected result are clear.

For an unresolved analysis choice, explain what each option measures and
recommend one when the evidence supports it. Wait for confirmation before
implementing a choice that changes the scientific meaning. Continue independent
work. Typical examples include the unit of analysis, time alignment, weighting,
missing values, and exclusions.

For hypotheses, experimental design, critical reading, or interpretation, start
from the researcher's reasoning. Ask for it before offering your own if they
haven't given it. When the researcher asks to practice a step, let them try it
first. Reserve quizzes and explain-back questions for requested practice.

## Verify the method

Save an automated check through the same path that produces the research output.
Derive the expected value from the protocol, a hand calculation, a trusted
reference, or a property with stated assumptions.

For per-trial baseline subtraction, samples 2 and 4 give a baseline of 3. A
later sample of 8 must become 5. Include a second trial with a different
baseline so that pooling trials would fail. Confirm how to handle missing
baseline samples if the protocol leaves that consequential choice open.

Run the check and show the same assertion failing for the intended reason on the
original bug or a plausible fault in a disposable copy, then passing on the
final code. Run relevant existing tests. Never weaken an assertion to fit the
implementation.

Probe a boundary where a plausible result could hide a mistake. For example,
reset can return the correct cue after advancing the clock. Test both the cue
and the trial time. Fix durations to check transitions and test the sampling
distribution separately when it matters.

## Explain the evidence

Connect inputs, transformation, and output to the question. State important
assumptions, what ran, the observed failure and pass, and what remains
unverified. Correct reward timing in a test establishes behavior for that case.
Agreement with an animal protocol also needs evidence from the protocol.

Use existing scientific records for consequential decisions. Create a plan only
when requested or for multi-session work.
