# Build an analysis

1. Use `scientific-coding` to connect each requested output to an input,
   transformation, and check. Reuse the protocol. Explain and confirm any
   unresolved choice that changes the meaning.
2. For networks trained on cognitive tasks, use `task-trained-networks`. Check
   the data split, seed handling, scoring time, and stopping rule with small
   cases before a long run.
3. Implement the smallest complete path from input to output. Compare its result
   with an independent expectation. Include a case that would expose the most
   plausible error.
4. For figures and tables, use `plotting-conventions`. Show the units,
   denominator, and meaning of any uncertainty interval. Trace one plotted value
   back to its inputs.
5. Report the result and check separately. When the researcher wants to
   interpret the result, use `interpret-results`.

A request to change a font or file format needs only the relevant presentation
step.
