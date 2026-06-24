"""Simulate an A/B test between two prompt variants and print the rollout decision."""

from __future__ import annotations

import argparse
import random

from promptreg.experiment import Experiment
from promptreg.rollout import evaluate


def main() -> None:
    ap = argparse.ArgumentParser(description="Simulate a prompt A/B experiment.")
    ap.add_argument("--users", type=int, default=2000)
    ap.add_argument("--rate-a", type=float, default=0.50, help="true success rate of baseline")
    ap.add_argument("--rate-b", type=float, default=0.56, help="true success rate of candidate")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()
    random.seed(args.seed)

    exp = Experiment("checkout-prompt", {"A": 0.5, "B": 0.5})
    rates = {"A": args.rate_a, "B": args.rate_b}
    for user in range(args.users):
        variant = exp.assign(f"user-{user}")
        exp.record(variant, random.random() < rates[variant])

    print(f"A: {exp.rate('A'):.3f} (n={exp.trials.get('A', 0)})")
    print(f"B: {exp.rate('B'):.3f} (n={exp.trials.get('B', 0)})")
    print("decision:", evaluate(exp, "A", "B").value)


if __name__ == "__main__":
    main()
