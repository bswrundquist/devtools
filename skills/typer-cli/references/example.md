## Complete Example: Well-Typed CLI

```python
"""
MyApp CLI - A complete example showing best practices.
"""
import typer
from typing import Optional, List
from enum import Enum
from pathlib import Path
from rich.console import Console
from rich.table import Table

# Initialize console for rich output
console = Console()

# Define enums for choices
class Environment(str, Enum):
    """Deployment environment."""
    development = "development"
    staging = "staging"
    production = "production"

class LogLevel(str, Enum):
    """Logging verbosity level."""
    debug = "debug"
    info = "info"
    warning = "warning"
    error = "error"

class OutputFormat(str, Enum):
    """Output format for results."""
    json = "json"
    yaml = "yaml"
    table = "table"

# Create app
app = typer.Typer(
    name="myapp",
    help="MyApp - Professional CLI application",
    add_completion=True,
)

# Global options (can be used across commands)
state = {"verbose": False}

@app.callback()
def main(
    verbose: bool = typer.Option(
        False,
        "--verbose", "-v",
        envvar="MYAPP_VERBOSE",
        help="Enable verbose output",
    ),
) -> None:
    """
    MyApp CLI - Manage your application from the command line.

    Set global options here that apply to all commands.
    """
    state["verbose"] = verbose

@app.command()
def deploy(
    environment: Environment = typer.Option(
        Environment.development,
        "--env", "-e",
        envvar="MYAPP_ENV",
        help="Target environment for deployment",
        case_sensitive=False,
    ),
    config_file: Path = typer.Option(
        Path("config.yaml"),
        "--config", "-c",
        envvar="MYAPP_CONFIG",
        exists=True,
        file_okay=True,
        dir_okay=False,
        readable=True,
        help="Path to configuration file",
    ),
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        help="Simulate deployment without making changes",
    ),
    skip_tests: bool = typer.Option(
        False,
        "--skip-tests",
        help="Skip running tests before deployment",
    ),
    tags: List[str] = typer.Option(
        [],
        "--tag", "-t",
        help="Tags to apply to deployment (can be used multiple times)",
    ),
) -> None:
    """
    Deploy application to specified environment.

    This command deploys your application with the provided configuration.
    By default, tests are run before deployment.

    Examples:

        # Deploy to production
        $ myapp deploy --env production

        # Dry run to staging
        $ myapp deploy -e staging --dry-run

        # Deploy with tags
        $ myapp deploy -e prod -t v1.2.0 -t hotfix
    """
    if state["verbose"]:
        console.print(f"[bold blue]Deploying to {environment.value}[/bold blue]")
        console.print(f"Config: {config_file}")
        console.print(f"Dry run: {dry_run}")
        console.print(f"Skip tests: {skip_tests}")
        if tags:
            console.print(f"Tags: {', '.join(tags)}")

    if dry_run:
        console.print("[yellow]DRY RUN - No changes will be made[/yellow]")

    # Deployment logic here...
    console.print(f"[green]✓ Successfully deployed to {environment.value}[/green]")

@app.command()
def status(
    environment: Environment = typer.Option(
        Environment.development,
        "--env", "-e",
        envvar="MYAPP_ENV",
        help="Environment to check status",
    ),
    output_format: OutputFormat = typer.Option(
        OutputFormat.table,
        "--format", "-f",
        help="Output format",
    ),
) -> None:
    """
    Check deployment status for an environment.

    Shows current deployment information including version, status, and uptime.
    """
    # Mock data
    status_data = {
        "version": "1.2.3",
        "status": "running",
        "uptime": "5d 3h 22m",
        "requests": "1,234,567",
    }

    if output_format == OutputFormat.table:
        table = Table(title=f"Status - {environment.value}")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        for key, value in status_data.items():
            table.add_row(key.title(), value)

        console.print(table)

    elif output_format == OutputFormat.json:
        import json
        console.print(json.dumps(status_data, indent=2))

    elif output_format == OutputFormat.yaml:
        console.print("version:", status_data["version"])
        console.print("status:", status_data["status"])
        # ... etc

@app.command()
def logs(
    environment: Environment = typer.Argument(
        ...,
        help="Environment to fetch logs from",
    ),
    lines: int = typer.Option(
        100,
        "--lines", "-n",
        envvar="MYAPP_LOG_LINES",
        help="Number of log lines to display",
        min=1,
        max=10000,
    ),
    follow: bool = typer.Option(
        False,
        "--follow", "-f",
        help="Follow log output (like tail -f)",
    ),
    level: LogLevel = typer.Option(
        LogLevel.info,
        "--level", "-l",
        help="Minimum log level to display",
    ),
) -> None:
    """
    Display application logs from specified environment.

    Examples:

        # Show last 100 lines from production
        $ myapp logs production

        # Follow logs in real-time
        $ myapp logs prod --follow

        # Show only errors
        $ myapp logs prod --level error -n 50
    """
    console.print(f"Fetching logs from {environment.value}...")
    console.print(f"Lines: {lines}, Level: {level.value}, Follow: {follow}")
    # Log fetching logic here...

@app.command()
def config(
    action: str = typer.Argument(
        ...,
        help="Action to perform: get, set, list",
    ),
    key: Optional[str] = typer.Argument(
        None,
        help="Configuration key",
    ),
    value: Optional[str] = typer.Argument(
        None,
        help="Configuration value (for 'set' action)",
    ),
    global_config: bool = typer.Option(
        False,
        "--global",
        help="Use global configuration instead of project config",
    ),
) -> None:
    """
    Manage application configuration.

    Examples:

        # List all config values
        $ myapp config list

        # Get a specific value
        $ myapp config get api.endpoint

        # Set a value
        $ myapp config set api.timeout 30

        # Set global value
        $ myapp config set api.key abc123 --global
    """
    if action == "list":
        console.print("[bold]Configuration:[/bold]")
        # List config logic...
    elif action == "get":
        if not key:
            console.print("[red]Error: key required for 'get' action[/red]")
            raise typer.Exit(1)
        console.print(f"{key}: <value>")
    elif action == "set":
        if not key or not value:
            console.print("[red]Error: key and value required for 'set' action[/red]")
            raise typer.Exit(1)
        scope = "global" if global_config else "project"
        console.print(f"[green]✓ Set {key}={value} ({scope})[/green]")

if __name__ == "__main__":
    app()
```
