# Coding Standards – Python

We write **clean, maintainable, testable Python code** that scales to production and survives AI-assisted refactoring.

## Core Principles

- **DRY** – Don't Repeat Yourself (within reason – small duplication is sometimes clearer than forced abstraction)
- **SRP** – Single Responsibility Principle (one class/function ≈ one clear purpose)
- **KISS** – Keep It Simple, Stupid (prefer boring & readable over clever)
- **TDD / Test-first mindset** – write tests before or immediately after the happy path (strong preference)
- **Fail fast, fail loudly** – validate inputs early, raise meaningful exceptions

Here is a concise, professional section you can add to **CODING_STANDARDS_AI.md** (e.g., under "Project Structure" or as a dedicated subsection after the folder layout description):

## Project Structure – Lightweight src Layout

We use the **src layout** for all non-trivial projects. This structure:

- Prevents accidental imports from the project root
- Ensures imports behave the same way during development, testing, CI, and after installation/publishing
- Makes editable installs (`uv pip install -e .`) clean and reliable
- Avoids subtle "works on my machine" bugs caused by sys.path shadowing

**Recommended minimal structure** (adjust package name as needed):

```
project-name/
├── src/
│   └── mypackage/              # ← actual import root: import mypackage.xxx
│       ├── __init__.py
│       ├── core.py
│       ├── api/
│       └── utils/
├── tests/
│   ├── test_core.py
│   ├── test_api/
│   └── conftest.py             # optional: shared fixtures
├── justfile                    # or Makefile
├── pyproject.toml              # ← single source of truth for config
├── README.md
├── .gitignore
└── .pre-commit-config.yaml
```

### Clean Imports in Tests (No Relative/Complicated Paths)

Test files **must** use clean, absolute-style imports:

```python
# tests/test_core.py  ← Good (no knowledge of folder structure required)
from mypackage.core import some_function

def test_some_function():
    assert some_function() == expected
```

**Never** do this:

```python
# Bad – fragile, breaks on refactor, knows too much about paths
from ..src.mypackage.core import some_function          # relative hell
from src.mypackage.core import some_function            # explicit src/
import sys; sys.path.append("src"); from mypackage...   # manual hacks
```

### How We Achieve Clean Imports (Configuration)

We configure **pytest** via `pyproject.toml` so that:

- `src/` is automatically added to `sys.path` during test runs
- Tests can import the package exactly as users / production code would
- No `__init__.py` tricks, no environment variables, no test-file hacks

**Optional enhancements** (add as your project grows):

### Workflow Reminder

- After cloning: `just dev-ready` (or manually: `uv sync && uv pip install -e .`)
- During development: edit files in `src/`, run `just test` or `just check`
- Tests always see the **installed** (editable) package → realistic, reproducible behavior

## Formatting & Linting

We use **one source of truth** for style:

Tool              | Purpose                            | Command                           | Config file
------------------|------------------------------------|-----------------------------------|-----------------
**ruff**          | lint + format + import sorting     | `ruff check --fix` <br>`ruff format` | `pyproject.toml`
**uv**            | fast dependency & virtualenv mgmt  | `uv sync` <br>`uv add ...`        | `pyproject.toml`


We enforce a single, unified configuration via **`pyproject.toml`**

→ **This file is the single source of truth** for Ruff, pytest, coverage, mypy, etc.

You can find the current configuration here: [`pyproject.toml`](../pyproject.toml)

We enable modern Ruff rules (UP, SIM, RUF, etc.) for cleanups & upgrades.

Use the provided **`Justfile`** recipes instead - they are the single source of truth.

AI agents & scripts must use just <recipe> (unless debugging the justfile itself).

## Testing Expectations

- Use **pytest** (no unittest unless legacy code)
- Aim for **>85% coverage** on business logic, **≥95%** on critical paths
- Write **unit** → **integration** → (optional) **end-to-end** tests
- Prefer **AAA** pattern: **Arrange – Act – Assert**
- Use **parametrized tests** liberally
- Name tests clearly: `test_<unit>_when_<condition>_then_<outcome>`
- We use --import-mode=importlib (configured in pyproject.toml) → isolated imports, no sys.path surprises.

```python
# Good
def test_calculate_price_when_discount_above_threshold_then_applies_extra_10_percent():
    ...
```

## Code Style Highlights (2025–2026 idioms)

- Use modern type hints everywhere (including `Self`, `TypeAlias`, `Literal`, `TypedDict`, `NotRequired`)
- Prefer `list[str]` over `List[str]`
- Use `match` / `case` statements when ≥ Python 3.10
- `if __name__ == "__main__":` → only for scripts & examples (not library code)
- Prefer context managers (`with`) over manual `.close()`
- Use `pathlib.Path` over `os.path` / string manipulation
- Avoid bare `except:` and broad `except Exception:`
- Prefer `dataclasses` or `pydantic` over handwritten `__init__` / `__repr__`
- Use **early returns** instead of deep nesting
- Prefer structural pattern matching (match / case)
- Use type narrowing helpers (assert isinstance(...), cast(...), Self)

## Git Commit Messages

Follow conventional commits (at minimum for features & fixes). Examples:

```
feat: add user email verification flow
fix(auth): prevent token leak in refresh endpoint
refactor: extract pricing rules to separate module
test: add parametrized cases for discount edge cases
chore(deps): bump ruff from 0.8.4 → 0.9.0
```

## Error Handling & Configuration Management

### When to Fail Fast vs When to Use Defaults

**FAIL FAST - When encountering missing or invalid critical data:**
- Missing required configuration files (no silent fallbacks)
- Invalid data formats or corrupted files
- Authentication failures, API key issues
- Required environment variables not set
- Missing exercise definitions in configuration

**USE DEFAULTS - For non-critical, universally appropriate settings:**
- UI preferences (colors, progress bar width, display formats)
- Optional feature toggles
- Performance tuning parameters
- Cache sizes, timeout values

**NEVER INVENT - For user-specific or domain-specific data:**
- Exercise programs, workout routines
- User preferences, personal settings
- Business logic parameters
- Domain-specific content

### Configuration Error Handling Guidelines

1. **Fail loudly at startup** - Don't allow silent configuration failures
2. **Provide actionable error messages** - Tell users exactly how to fix the issue
3. **Offer initialization commands** - Use `--init` flags to create starter configs
4. **Include setup guidance** - Reference documentation or provide examples

**Example error message pattern:**
```python
raise ValueError(
    "Configuration file not found at ~/.config/stretch/config.yaml. "
    "Create one manually or run 'stretch --init' to generate a sample configuration."
)
```

### Validation Principles

- **Validate early** - Fail during config loading, not during operation
- **Validate completely** - Check all required fields, not just first error
- **Provide context** - Include file paths and line numbers in error messages
- **Suggest next steps** - Guide users toward resolution

## Quick Checklist Before PR

- [ ] `uv sync --frozen` succeeds
- [ ] `ruff format . && ruff check --fix .`
- [ ] Tests pass (`pytest --cov`)
- [ ] No new `TODO`, `FIXME`, `XXX` comments without issue link
- [ ] Functions/classes have docstrings (Google or NumPy style)
- [ ] New public API has type hints + at least one happy-path test
- [ ] Configuration failures provide actionable error messages
- [ ] No silent fallbacks for missing critical data

## Overall philosophy for AI assistants:
- All tools read from pyproject.toml as single source of truth.
- Prefer just <recipe> commands — they are the canonical way to run quality steps.
