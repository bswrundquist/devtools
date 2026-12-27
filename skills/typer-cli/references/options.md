## Environment Variables

**Support environment variables for all configuration options.**

```python
import typer
from typing import Optional
from enum import Enum
from pathlib import Path

class Environment(str, Enum):
    dev = "dev"
    prod = "prod"

def main(
    # API credentials from env vars
    api_key: str = typer.Option(
        ...,
        "--api-key",
        envvar="API_KEY",  # Read from API_KEY env var
        help="API key (can be set via API_KEY env var)",
    ),
    api_secret: str = typer.Option(
        ...,
        "--api-secret",
        envvar="API_SECRET",
        help="API secret (can be set via API_SECRET env var)",
    ),

    # Configuration with env var fallback
    database_url: str = typer.Option(
        "sqlite:///app.db",
        "--database-url",
        envvar="DATABASE_URL",
        help="Database connection string",
    ),

    # Environment from env var
    environment: Environment = typer.Option(
        Environment.dev,
        "--env",
        envvar="APP_ENV",
        help="Application environment",
    ),

    # Paths from env vars
    config_file: Optional[Path] = typer.Option(
        None,
        "--config",
        envvar="CONFIG_FILE",
        exists=True,
        help="Configuration file path",
    ),

    # Boolean flags from env vars
    debug: bool = typer.Option(
        False,
        "--debug",
        envvar="DEBUG",
        help="Enable debug mode",
    ),

    # Numeric values from env vars
    timeout: int = typer.Option(
        30,
        "--timeout",
        envvar="REQUEST_TIMEOUT",
        help="Request timeout in seconds",
    ),

    # Lists from env vars (comma-separated)
    allowed_hosts: List[str] = typer.Option(
        [],
        "--allowed-host",
        envvar="ALLOWED_HOSTS",
        help="Allowed hosts (comma-separated in env var)",
    ),
) -> None:
    """
    Run application with configuration from CLI or environment variables.

    Environment variables take precedence over defaults but are overridden by CLI args.
    """
    typer.echo(f"Environment: {environment.value}")
    typer.echo(f"Database: {database_url}")
    typer.echo(f"Debug: {debug}")
    typer.echo(f"Timeout: {timeout}s")

if __name__ == "__main__":
    typer.run(main)
```

**Usage:**
```bash
# Using CLI arguments
python main.py --api-key abc123 --api-secret secret123

# Using environment variables
export API_KEY=abc123
export API_SECRET=secret123
export APP_ENV=prod
export DEBUG=true
python main.py

# Mix of both (CLI overrides env vars)
export API_KEY=abc123
python main.py --api-secret secret123 --env prod
```

### Environment Variable Naming Convention

```python
# Good naming conventions for env vars
# - UPPERCASE_WITH_UNDERSCORES
# - Prefix with app name for clarity

class Config:
    """Centralized configuration with env vars."""

    # Database
    DB_HOST: str = typer.Option(..., envvar="MYAPP_DB_HOST")
    DB_PORT: int = typer.Option(5432, envvar="MYAPP_DB_PORT")
    DB_NAME: str = typer.Option("myapp", envvar="MYAPP_DB_NAME")

    # API
    API_KEY: str = typer.Option(..., envvar="MYAPP_API_KEY")
    API_URL: str = typer.Option(..., envvar="MYAPP_API_URL")

    # Features
    ENABLE_CACHE: bool = typer.Option(True, envvar="MYAPP_ENABLE_CACHE")
    CACHE_TTL: int = typer.Option(3600, envvar="MYAPP_CACHE_TTL")
```

## Rich Help Text

### Command Documentation

```python
import typer
from typing import Optional

app = typer.Typer()

@app.command()
def process(
    input_file: str = typer.Argument(
        ...,
        help="Path to the input file to process",
        metavar="FILE",  # Shows as FILE in help instead of INPUT_FILE
    ),
    output_file: Optional[str] = typer.Option(
        None,
        "--output", "-o",
        help="Path to save processed output. Defaults to stdout if not provided.",
        metavar="FILE",
    ),
    workers: int = typer.Option(
        4,
        "--workers", "-w",
        help="Number of parallel workers to use. Higher values = faster processing.",
        min=1,
        max=32,
    ),
    verbose: bool = typer.Option(
        False,
        "--verbose", "-v",
        help="Enable verbose output with detailed progress information.",
    ),
) -> None:
    """
    Process input file and generate output.

    This command reads the input file, processes it using the specified number
    of workers, and writes the result to the output file (or stdout).

    Examples:

        # Process file with default settings
        $ myapp process input.txt

        # Process with custom output file
        $ myapp process input.txt --output result.txt

        # Use 8 workers for faster processing
        $ myapp process input.txt -w 8 -o result.txt
    """
    if verbose:
        typer.echo(f"Processing {input_file} with {workers} workers...")

    # Processing logic here
    typer.echo("✓ Done")

if __name__ == "__main__":
    app()
```

### Application-Level Help

```python
import typer

app = typer.Typer(
    name="myapp",
    help="MyApp - A powerful CLI tool for data processing",
    epilog="For more information, visit https://myapp.example.com/docs",
    add_completion=True,
)

# Commands go here...

if __name__ == "__main__":
    app()
```
