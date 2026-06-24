"""Turn experiment results into an action: promote the candidate, roll it back, or keep waiting."""

from __future__ import annotations

from enum import Enum

from promptreg.experiment import Experiment
from promptreg.stats import two_proportion_z


class Decision(Enum):
    PROMOTE = "promote"
    ROLLBACK = "rollback"
    INCONCLUSIVE = "inconclusive"


def evaluate(
    experiment: Experiment,
    baseline: str,
    candidate: str,
    *,
    min_samples: int = 200,
    alpha: float = 0.05,
) -> Decision:
    """Promote when the candidate is significantly better, roll back when significantly worse."""
    n_a = experiment.trials.get(baseline, 0)
    n_b = experiment.trials.get(candidate, 0)
    if n_a < min_samples or n_b < min_samples:
        return Decision.INCONCLUSIVE

    z, p = two_proportion_z(
        experiment.successes.get(baseline, 0), n_a,
        experiment.successes.get(candidate, 0), n_b,
    )
    if p >= alpha:
        return Decision.INCONCLUSIVE
    return Decision.PROMOTE if z > 0 else Decision.ROLLBACK
