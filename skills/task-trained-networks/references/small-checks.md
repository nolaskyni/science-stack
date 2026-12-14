# Small checks before training

Run the smallest case that exercises the actual implementation. Derive the
expected output independently. These examples use synthetic values. Keep the
study's parameters separate.

## Stop at the intended checkpoint

Feed the stopping function three validation scores of 0.78, 0.82, and 0.79. For
this example, require two consecutive scores of at least 0.80 and cap the run at
three evaluations. The function must stop at the cap with the criterion unmet.
Replace the third score with 0.81 and expect success at the third evaluation.

Give the final test scores a different ranking from the validation scores.
Change only the test scores. The selected checkpoint and stopping time must stay
the same. Also check that the training path never reads the reserved test set.
Invariance alone cannot show that.

## Check scoring and information access

For a two-choice task with a known decision rule, use one clear trial per choice
and one ambiguous trial. Write down the expected decisions from the inputs.
Change the scoring labels while holding inputs fixed. The observer's decisions
must stay fixed even if its accuracy changes. Check the scored response
immediately before and at the decision boundary.

## Detect shared timing and late responses

For a task that scores the best endpoint at the go cue, give two trials
identical endpoint scores. Let endpoint 2 lead at step 1 and endpoint 1 at
step 2. Keep wait highest before each cue to avoid a premature response. Set go
steps to 1 and 2 with correct endpoints 2 and 1. Expect both correct. Reusing
the first go step produces the wrong endpoint on the second trial.

In a separate trial, make the endpoint wrong at go and correct one step later.
Expect zero accuracy. Pairing it with the reverse error can hide a bug in the
average. Adapt the scoring time to the actual protocol.

## Separate accuracy from preference

Use 100 ambiguous trials with 50 labels of each type. A model always choosing
left and one always choosing right both score 50%. Their left-choice rates are
100% and 0%. Feed both records to the analysis. Check that the report preserves
the difference.

## Decide when training is necessary

A synthetic sequence checks the stopping code. It cannot establish whether the
network learns. A short repeat can expose an initial mismatch. It cannot
establish full-run repeatability. Use longer runs or multiple seeds only for a
specific unresolved question about learning, stability, or variation across
runs, within the protocol and approved budget.
