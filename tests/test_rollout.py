from promptreg.experiment import Experiment
from promptreg.registry import PromptRegistry
from promptreg.rollout import Decision, evaluate


def _exp(succ_a, n_a, succ_b, n_b):
    exp = Experiment("e", {"A": 0.5, "B": 0.5})
    exp.trials, exp.successes = {"A": n_a, "B": n_b}, {"A": succ_a, "B": succ_b}
    return exp


def test_promotes_clearly_better_candidate():
    assert evaluate(_exp(300, 1000, 600, 1000), "A", "B") is Decision.PROMOTE


def test_rolls_back_clearly_worse_candidate():
    assert evaluate(_exp(600, 1000, 300, 1000), "A", "B") is Decision.ROLLBACK


def test_inconclusive_below_min_samples():
    assert evaluate(_exp(5, 10, 9, 10), "A", "B", min_samples=200) is Decision.INCONCLUSIVE


def test_registry_versions_and_rollback():
    reg = PromptRegistry()
    reg.register("greeting", "v1 text")
    reg.register("greeting", "v2 text")
    assert reg.get("greeting").version == 2
    rolled = reg.rollback("greeting", 1)
    assert rolled.version == 3            # rollback is forward-only
    assert reg.get("greeting").template == "v1 text"
    assert len(reg.versions("greeting")) == 3
