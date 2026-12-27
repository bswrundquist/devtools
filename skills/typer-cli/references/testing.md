## Best Practices

### 1. Always Use Type Hints

```python
# ✅ Good - Fully typed
def command(
    name: str = typer.Argument(...),
    count: int = typer.Option(10),
    verbose: bool = typer.Option(False),
) -> None:
    """Well-typed command."""
    pass

# ❌ Bad - No types
def command(name, count=10, verbose=False):
    """Untyped command."""
    pass
```

### 2. Use Enums for Choices

```python
from enum import Enum

# ✅ Good - Type-safe enum
class Format(str, Enum):
    json = "json"
    yaml = "yaml"

def export(format: Format = typer.Option(Format.json)) -> None:
    pass

# ❌ Bad - String choices
def export(format: str = typer.Option("json")) -> None:
    if format not in ["json", "yaml"]:  # Manual validation needed
        raise ValueError("Invalid format")
```

### 3. Support Environment Variables

```python
# ✅ Good - Env var support
def command(
    api_key: str = typer.Option(
        ...,
        "--api-key",
        envvar="API_KEY",
        help="API key (or set API_KEY env var)",
    ),
) -> None:
    pass

# ❌ Bad - No env var support
def command(
    api_key: str = typer.Option(..., "--api-key"),
) -> None:
    pass
```

### 4. Provide Rich Help Text

```python
# ✅ Good - Detailed help
@app.command()
def deploy(
    env: str = typer.Argument(..., help="Target environment (dev/staging/prod)"),
) -> None:
    """
    Deploy application to specified environment.

    This command builds and deploys your application. It will:
    - Run tests
    - Build Docker image
    - Push to registry
    - Deploy to Kubernetes

    Examples:
        $ myapp deploy staging
        $ myapp deploy prod --skip-tests
    """
    pass

# ❌ Bad - Minimal help
def deploy(env: str) -> None:
    """Deploy."""
    pass
```

### 5. Validate Input

```python
# ✅ Good - Validation
def command(
    port: int = typer.Option(
        8080,
        min=1,
        max=65535,
        help="Port number (1-65535)",
    ),
    workers: int = typer.Option(
        4,
        min=1,
        max=32,
        help="Number of workers (1-32)",
    ),
) -> None:
    pass

# ❌ Bad - No validation
def command(port: int = 8080, workers: int = 4) -> None:
    # Could receive invalid values
    pass
```

### 6. Use Rich Output

```python
from rich.console import Console
from rich.table import Table

console = Console()

# ✅ Good - Rich output
def list_users() -> None:
    table = Table(title="Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_row("1", "Alice")
    table.add_row("2", "Bob")
    console.print(table)

# ❌ Bad - Plain output
def list_users() -> None:
    print("ID | Name")
    print("1  | Alice")
    print("2  | Bob")
```

## Project Structure

```
myapp/
├── pyproject.toml
├── README.md
├── myapp/
│   ├── __init__.py
│   ├── __main__.py          # Entry point
│   ├── cli.py               # CLI definition
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── deploy.py        # Deploy command
│   │   ├── logs.py          # Logs command
│   │   └── config.py        # Config command
│   ├── models.py            # Enums and types
│   └── utils.py             # Helper functions
└── tests/
    └── test_cli.py
```

**myapp/__main__.py:**
```python
from myapp.cli import app

if __name__ == "__main__":
    app()
```

**myapp/cli.py:**
```python
import typer
from myapp.commands import deploy, logs, config

app = typer.Typer(name="myapp", help="MyApp CLI")

app.add_typer(deploy.app, name="deploy")
app.add_typer(logs.app, name="logs")
app.add_typer(config.app, name="config")
```

**myapp/models.py:**
```python
from enum import Enum

class Environment(str, Enum):
    dev = "dev"
    staging = "staging"
    prod = "prod"

class LogLevel(str, Enum):
    debug = "debug"
    info = "info"
    warning = "warning"
    error = "error"
```

## Testing

```python
from typer.testing import CliRunner
from myapp.cli import app

runner = CliRunner()

def test_deploy_command():
    result = runner.invoke(app, ["deploy", "--env", "staging"])
    assert result.exit_code == 0
    assert "staging" in result.stdout

def test_deploy_invalid_env():
    result = runner.invoke(app, ["deploy", "--env", "invalid"])
    assert result.exit_code != 0

def test_help():
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "MyApp CLI" in result.stdout
```

## Quick Reference

```python
import typer
from typing import Optional, List
from enum import Enum
from pathlib import Path

class Format(str, Enum):
    json = "json"
    yaml = "yaml"

app = typer.Typer()

@app.command()
def example(
    # Required argument
    name: str = typer.Argument(..., help="Name"),

    # Optional argument with default
    count: int = typer.Argument(10, help="Count"),

    # Option with short flag
    verbose: bool = typer.Option(False, "--verbose", "-v"),

    # Option with env var
    api_key: str = typer.Option(
        ...,
        "--api-key",
        envvar="API_KEY",
    ),

    # Enum choice
    format: Format = typer.Option(Format.json, "--format", "-f"),

    # Path with validation
    input_file: Path = typer.Option(
        ...,
        exists=True,
        file_okay=True,
        dir_okay=False,
    ),

    # List option
    tags: List[str] = typer.Option([], "--tag", "-t"),

    # Number with range
    workers: int = typer.Option(4, min=1, max=32),
) -> None:
    """Example command showing all common patterns."""
    pass

if __name__ == "__main__":
    app()
```
