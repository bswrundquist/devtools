## Installation

```bash
# Basic installation
pip install typer

# With rich output (recommended)
pip install "typer[all]"

# Or with uv
uv pip install "typer[all]"
```

## Basic CLI Structure

### Simple Command

```python
import typer
from typing import Optional

app = typer.Typer()

def main(
    name: str = typer.Argument(..., help="Name of the user"),
    age: int = typer.Option(25, "--age", "-a", help="Age of the user"),
    email: Optional[str] = typer.Option(None, help="Email address"),
) -> None:
    """
    Greet a user with their information.

    This is a simple example showing basic Typer usage.
    """
    typer.echo(f"Hello {name}!")
    typer.echo(f"Age: {age}")
    if email:
        typer.echo(f"Email: {email}")

if __name__ == "__main__":
    typer.run(main)
```

**Usage:**
```bash
python main.py Alice
python main.py Alice --age 30
python main.py Alice -a 30 --email alice@example.com
```

### Multiple Commands (Recommended Structure)

```python
import typer
from typing import Optional
from enum import Enum

app = typer.Typer(
    name="myapp",
    help="My awesome CLI application",
    add_completion=True,
)

@app.command()
def create(
    name: str = typer.Argument(..., help="Name of the resource"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose output"),
) -> None:
    """
    Create a new resource.
    """
    if verbose:
        typer.echo(f"Creating resource: {name}")
    typer.echo(f"✓ Created {name}")

@app.command()
def delete(
    name: str = typer.Argument(..., help="Name of the resource to delete"),
    force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation"),
) -> None:
    """
    Delete a resource.
    """
    if not force:
        confirm = typer.confirm(f"Are you sure you want to delete {name}?")
        if not confirm:
            typer.echo("Cancelled")
            raise typer.Abort()

    typer.echo(f"✓ Deleted {name}")

if __name__ == "__main__":
    app()
```

**Usage:**
```bash
python main.py create myresource
python main.py create myresource --verbose
python main.py delete myresource
python main.py delete myresource --force
```

## Type Hints - Use Everywhere

### Basic Types

```python
import typer
from typing import Optional, List
from pathlib import Path

def command(
    # Strings
    name: str = typer.Argument(...),
    description: Optional[str] = typer.Option(None),

    # Numbers
    count: int = typer.Option(10),
    ratio: float = typer.Option(0.5),

    # Booleans (flags)
    verbose: bool = typer.Option(False, "--verbose", "-v"),
    quiet: bool = typer.Option(False, "--quiet", "-q"),

    # Paths
    input_file: Path = typer.Argument(..., exists=True),
    output_dir: Path = typer.Option(Path("."), dir_okay=True),

    # Lists (multiple values)
    tags: List[str] = typer.Option([], "--tag", "-t"),
) -> None:
    """Example showing all basic types."""
    pass
```

### Path Validation

```python
from pathlib import Path
import typer

def process_file(
    input_file: Path = typer.Argument(
        ...,
        exists=True,           # Must exist
        file_okay=True,        # Must be a file
        dir_okay=False,        # Cannot be a directory
        readable=True,         # Must be readable
        resolve_path=True,     # Convert to absolute path
        help="Input file to process"
    ),
    output_dir: Path = typer.Option(
        Path("."),
        exists=True,
        dir_okay=True,
        file_okay=False,
        writable=True,
        help="Output directory"
    ),
) -> None:
    """
    Process a file and save results to directory.
    """
    typer.echo(f"Processing: {input_file}")
    typer.echo(f"Output to: {output_dir}")
```

## Enums - For Fixed Choices

**ALWAYS use Enums instead of strings for choices.**

```python
from enum import Enum
import typer

class Environment(str, Enum):
    """Deployment environment choices."""
    development = "development"
    staging = "staging"
    production = "production"

class LogLevel(str, Enum):
    """Logging level choices."""
    debug = "debug"
    info = "info"
    warning = "warning"
    error = "error"
    critical = "critical"

class OutputFormat(str, Enum):
    """Output format choices."""
    json = "json"
    yaml = "yaml"
    table = "table"
    csv = "csv"

app = typer.Typer()

@app.command()
def deploy(
    environment: Environment = typer.Option(
        Environment.development,
        "--env", "-e",
        help="Deployment environment",
        case_sensitive=False,
    ),
    log_level: LogLevel = typer.Option(
        LogLevel.info,
        "--log-level", "-l",
        help="Logging level",
    ),
    output_format: OutputFormat = typer.Option(
        OutputFormat.table,
        "--format", "-f",
        help="Output format",
    ),
) -> None:
    """
    Deploy application to specified environment.
    """
    typer.echo(f"Deploying to {environment.value}")
    typer.echo(f"Log level: {log_level.value}")
    typer.echo(f"Output format: {output_format.value}")

if __name__ == "__main__":
    app()
```

**Benefits of Enums:**
- Type-safe (IDE autocomplete)
- Automatic validation
- Clear error messages
- Documented choices in help text
- No typos possible
