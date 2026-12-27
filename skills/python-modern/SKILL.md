---
name: python-modern
description: Improve Python code and typing within the supported versions, dependency manager and validation tools of the current project.
---

# Modern Python

Inspect `requires-python`, CI versions, lockfiles, existing annotations and lint configuration. Use features supported by the oldest supported interpreter. The examples below illustrate a possible Python 3.12+ setup. Keep an existing 3.10 or 3.11 project compatible unless an upgrade is requested.

## 3.12+ Syntax

PEP 695 type aliases and generics — no `TypeVar` boilerplate:

```python
from pathlib import Path
from typing import Self

type UserId = int
type JSON = dict[str, "JSON"] | list["JSON"] | str | int | float | bool | None

class Repository[T]:
    def __init__(self, items: list[T]) -> None:
        self._items = items

    def first(self) -> T | None:
        return self._items[0] if self._items else None

class Config:
    @classmethod
    def from_file(cls, path: Path) -> Self:  # Self, not "Config" — subclass-safe
        ...
```

Use `X | None`, never `Optional[X]`. Use builtin generics (`list[int]`, `dict[str, str]`), never `typing.List`.

## pathlib, not os.path

```python
from pathlib import Path

config = Path.home() / ".config" / "app" / "settings.toml"
config.parent.mkdir(parents=True, exist_ok=True)
text = config.read_text(encoding="utf-8")
sources = list(Path("src").rglob("*.py"))
```

## Dataclasses vs Pydantic

| Tool | When |
|------|------|
| `@dataclass(slots=True, frozen=True)` | Internal data from trusted code — fast, zero deps |
| Pydantic `BaseModel` | Boundary data: API payloads, config files, env vars — anything needing validation/serialization |

```python
from dataclasses import dataclass

@dataclass(slots=True, frozen=True)
class Point:
    x: float
    y: float
```

Don't validate trusted internal data with Pydantic; don't hand-parse untrusted data into dataclasses.

## Enums and match for sum types

```python
from enum import StrEnum, auto

class JobState(StrEnum):
    PENDING = auto()
    RUNNING = auto()
    DONE = auto()
    FAILED = auto()

def describe(*, state: JobState, exit_code: int | None) -> str:
    match state, exit_code:
        case JobState.DONE, 0:
            return "succeeded"
        case JobState.FAILED, int(code):
            return f"failed with exit code {code}"
        case _:
            return state.value
```

`match` earns its place for structural decomposition over sum types and tagged data. For flat value dispatch, a dict lookup or if/elif is clearer.

## Project layout

```
myproj/
├── pyproject.toml
├── uv.lock
├── .python-version
├── src/
│   └── myproj/
│       ├── __init__.py
│       └── py.typed
└── tests/
    └── test_core.py
```

`src/` layout forces tests to run against the installed package, not the checkout — import bugs surface immediately.

## pyproject.toml skeleton

```toml
[project]
name = "myproj"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = ["pytest>=8", "mypy>=1.13", "ruff>=0.8"]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.mypy]
strict = true
warn_unreachable = true

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "SIM", "PTH", "RUF"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

## Toolchain

```bash
uv init --lib myproj && cd myproj
uv add httpx
uv add --dev pytest mypy ruff
uv run ruff format . && uv run ruff check --fix .
uv run mypy src
uv run pytest -q
```

## Applying the examples

- Follow the configured formatter and type checker. Preserve public signatures and positional callers. Use keyword-only arguments when they improve clarity and are compatible with the surrounding API.
- On versions before 3.12, use compatible generic and type alias forms. Check runtime imports for newer standard-library features.
- Honor the lockfile, packaging layout and dependency manager. Treat introducing a new build system, dependency or minimum Python version as a separate decision.
- Run the project's relevant tests, lint and type checks. Where feasible, verify the oldest supported Python version.
