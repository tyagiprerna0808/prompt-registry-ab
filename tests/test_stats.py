from promptreg.stats import two_proportion_z


def test_identical_rates_are_not_significant():
    _, p = two_proportion_z(500, 1000, 500, 1000)
    assert p > 0.05


def test_large_clear_difference_is_significant():
    z, p = two_proportion_z(300, 1000, 600, 1000)
    assert p < 0.001
    assert z > 0  # B clearly better


def test_zero_samples_is_safe():
    assert two_proportion_z(0, 0, 1, 10) == (0.0, 1.0)
