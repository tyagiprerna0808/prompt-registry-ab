# prompt-registry-ab

Git-for-prompts plus the experiment layer most teams skip: **version** prompts, **split traffic**
across variants with sticky assignment, **test for statistical significance**, and **auto-promote or
roll back**. Editing a prompt string in production and hoping is not a deployment strategy — this is.

## Why it matters

Prompts are the highest-churn part of an LLM app and the least disciplined. Treating a prompt change
like a code change — versioned, A/B tested, promoted only on a significant win, rolled back on a
significant loss — is the operational maturity that separates senior LLM engineering from "edit and
pray." The significance test is real (two-proportion z-test), so "B is better" is a number, not a vibe.

## Design

| Piece | Approach |
|---|---|
| Registry | Append-only versions; rollback re-registers an old template as the new head (audit-safe) |
| Assignment | Consistent hashing on the unit id → sticky, restart-stable traffic split |
| Significance | Two-proportion z-test via the stdlib error function (no SciPy) |
| Rollout | Promote on significant win, roll back on significant loss, else wait for more data |

## Quickstart

```bash
uv sync --extra dev
uv run promptreg --users 2000 --rate-a 0.50 --rate-b 0.56     # simulate -> prints decision
```

```python
from promptreg import Experiment, evaluate, PromptRegistry

reg = PromptRegistry()
reg.register("checkout", "You are a helpful checkout assistant. ...")   # v1

exp = Experiment("checkout", {"A": 0.5, "B": 0.5})
for user in users:
    variant = exp.assign(user.id)          # sticky
    exp.record(variant, success=served_ok(variant, user))

evaluate(exp, baseline="A", candidate="B")  # Decision.PROMOTE / ROLLBACK / INCONCLUSIVE
```

## Develop

```bash
uv run pytest      # stats, sticky assignment, and rollout decisions - deterministic, no deps
uv run ruff check .
```

MIT licensed.
