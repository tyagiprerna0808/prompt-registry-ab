"""Traffic-splitting experiment with sticky assignment via consistent hashing.

The same unit (user/session id) always lands in the same variant, so a user sees one prompt
consistently and the split is stable across restarts.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field

_MAX = 0xFFFFFFFF


def _unit_fraction(salt: str, unit: str) -> float:
    digest = hashlib.sha256(f"{salt}:{unit}".encode()).hexdigest()
    return int(digest[:8], 16) / _MAX


@dataclass
class Experiment:
    name: str
    split: dict[str, float]  # variant -> traffic fraction (should sum to ~1.0)
    trials: dict[str, int] = field(default_factory=dict)
    successes: dict[str, int] = field(default_factory=dict)

    def assign(self, unit: str) -> str:
        x = _unit_fraction(self.name, unit)
        cumulative = 0.0
        for variant, fraction in self.split.items():
            cumulative += fraction
            if x < cumulative:
                return variant
        return next(reversed(self.split))  # rounding guard

    def record(self, variant: str, success: bool) -> None:
        self.trials[variant] = self.trials.get(variant, 0) + 1
        self.successes[variant] = self.successes.get(variant, 0) + int(success)

    def rate(self, variant: str) -> float:
        n = self.trials.get(variant, 0)
        return self.successes.get(variant, 0) / n if n else 0.0
