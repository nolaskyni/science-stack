# /// script
# requires-python = "==3.13.*"
# dependencies = ["neurogym==2.3.1", "numpy==2.2.*", "torch==2.15.0"]
# ///
"""Check NeuroGym seeding and caching without training a network."""

import unittest
from typing import Protocol

import numpy as np
from neurogym.envs.native.perceptualdecisionmaking import PerceptualDecisionMaking
from neurogym.utils.data import Dataset


class _TrialTask(Protocol):
    @property
    def ob(self) -> object: ...

    def seed(self, seed: int) -> object: ...

    def reset(self, *, seed: int) -> object: ...

    def new_trial(self) -> object: ...


class TestTaskRandomness(unittest.TestCase):
    """Check how task seeds and cached trials affect repeatability."""

    def test_task_seed_controls_noisy_trials(self) -> None:
        original = _observations(task_seed=1, reset_seed=5)
        self.assertEqual(original, _observations(task_seed=1, reset_seed=6))
        self.assertNotEqual(original, _observations(task_seed=2, reset_seed=5))

    def test_reseeding_leaves_old_first_batch(self) -> None:
        first = _batches(previous_seed=23, seed=7, is_cache_refreshed=False)
        second = _batches(previous_seed=41, seed=7, is_cache_refreshed=False)
        self.assertNotEqual(first[0], second[0])
        self.assertEqual(first[-1], second[-1])

    def test_refresh_makes_all_batches_repeatable(self) -> None:
        first = _batches(previous_seed=23, seed=7, is_cache_refreshed=True)
        second = _batches(previous_seed=41, seed=7, is_cache_refreshed=True)
        self.assertEqual(first, second)
        self.assertNotEqual(
            first, _batches(previous_seed=23, seed=8, is_cache_refreshed=True)
        )


def _observations(*, task_seed: int, reset_seed: int) -> bytes:
    task: _TrialTask = PerceptualDecisionMaking(dt=100)
    task.seed(task_seed)
    task.reset(seed=reset_seed)
    task.new_trial()
    return np.asarray(task.ob).tobytes()


def _batches(
    *, previous_seed: int, seed: int, is_cache_refreshed: bool
) -> list[tuple[bytes, bytes]]:
    dataset = Dataset(
        PerceptualDecisionMaking(dt=100), batch_size=2, seq_len=16, cache_len=64
    )
    # Control the previous cache so the stale batch is reproducible.
    dataset.seed(previous_seed)
    dataset._cache()
    dataset.seed(seed)
    if is_cache_refreshed:
        dataset._cache()

    # The fifth batch triggers a refill in NeuroGym 2.3.1.
    batches = []
    for _ in range(5):
        inputs, targets = dataset()
        batches.append((np.asarray(inputs).tobytes(), np.asarray(targets).tobytes()))
    return batches


if __name__ == "__main__":
    unittest.main()
