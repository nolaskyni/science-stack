# NeuroGym checks

Inspect the installed task, wrappers, and dataset code before applying these
checks. The examples refer to NeuroGym 2.3.1. Other versions or tasks can use
different generators.

## Seed the task

In the [trial environment][core], `reset(seed=...)` delegates seeding to
Gymnasium. Tasks can draw timing and noise from a separate `env.rng`. Call
`env.seed(seed)` before generating trials when that method controls the task
generator. Verify the first observations and labels across fresh instances.
Change the task seed as a control on a noisy task.

Inspect what reset does before counting the first trial step. A reset can
advance the clock, and a sampled observation can differ from the task's first
cue. Check the observation and time together.

## Check the first batch

The [dataset constructor][dataset] copies environments, calls `seed()`, and
fills a cache. Calling `dataset.seed(seed)` afterward changes future draws. The
first batch can still contain earlier draws.

When compatible with the protocol, build batches directly with `env.new_trial()`
from a seeded task. Preserve the intended handling of trial boundaries, padding,
and recurrent state. If the project requires `ngym.Dataset`, inspect how the
installed version fills and reads its cache. In 2.3.1, call `dataset.seed(seed)`
and then `dataset._cache()` before consuming the first batch. The latter is a
private method. Check that it exists and verify the resulting batches.

Test with two different previous seeds and the same final seed. Compare the
first inputs and targets immediately and again after a refill. A match after
refill alone misses stale initial data.

[core]: https://github.com/neurogym/neurogym/blob/v2.3.1/neurogym/core.py
[dataset]:
  https://github.com/neurogym/neurogym/blob/v2.3.1/neurogym/utils/data.py
