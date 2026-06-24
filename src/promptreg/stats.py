"""Two-proportion z-test, implemented with the stdlib (no SciPy) via the error function."""

from __future__ import annotations

import math


def _normal_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def two_proportion_z(succ_a: int, n_a: int, succ_b: int, n_b: int) -> tuple[float, float]:
    """Return (z, two-sided p-value) for B's success rate vs A's. Positive z means B > A."""
    if n_a == 0 or n_b == 0:
        return 0.0, 1.0
    p_a, p_b = succ_a / n_a, succ_b / n_b
    pooled = (succ_a + succ_b) / (n_a + n_b)
    se = math.sqrt(pooled * (1.0 - pooled) * (1.0 / n_a + 1.0 / n_b))
    if se == 0.0:
        return 0.0, 1.0
    z = (p_b - p_a) / se
    return z, 2.0 * (1.0 - _normal_cdf(abs(z)))
