from promptreg.experiment import Experiment


def test_assignment_is_sticky():
    exp = Experiment("e", {"A": 0.5, "B": 0.5})
    assert exp.assign("user-42") == exp.assign("user-42")  # same unit, same variant


def test_split_is_roughly_respected():
    exp = Experiment("e", {"A": 0.5, "B": 0.5})
    counts = {"A": 0, "B": 0}
    for i in range(4000):
        counts[exp.assign(f"u{i}")] += 1
    assert abs(counts["A"] - counts["B"]) < 400  # within ~10% of even


def test_record_and_rate():
    exp = Experiment("e", {"A": 1.0})
    exp.record("A", True)
    exp.record("A", False)
    exp.record("A", True)
    assert exp.trials["A"] == 3
    assert exp.rate("A") == 2 / 3
