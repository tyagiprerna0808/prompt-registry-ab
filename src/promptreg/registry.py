"""Append-only prompt registry. Rollback re-registers an old template as the new head, so the
history stays a clean audit trail rather than a destructive revert."""

from __future__ import annotations

import time
from dataclasses import dataclass, field


@dataclass(frozen=True)
class PromptVersion:
    version: int
    template: str
    created_at: float


@dataclass
class PromptRegistry:
    _store: dict[str, list[PromptVersion]] = field(default_factory=dict)

    def register(self, name: str, template: str) -> PromptVersion:
        versions = self._store.setdefault(name, [])
        version = PromptVersion(len(versions) + 1, template, time.time())
        versions.append(version)
        return version

    def get(self, name: str, version: int | None = None) -> PromptVersion:
        versions = self._store[name]
        if version is None:
            return versions[-1]
        return next(v for v in versions if v.version == version)

    def rollback(self, name: str, to_version: int) -> PromptVersion:
        """Forward-fix: re-register the chosen version's template as a new latest version."""
        return self.register(name, self.get(name, to_version).template)

    def versions(self, name: str) -> list[PromptVersion]:
        return list(self._store.get(name, []))
