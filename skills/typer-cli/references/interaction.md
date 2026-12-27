## Validation and Error Handling

### Custom Validation

```python
import typer
from typing import Optional

def validate_email(email: str) -> str:
    """Validate email format."""
    if "@" not in email or "." not in email:
        raise typer.BadParameter("Invalid email format")
    return email

def validate_port(port: int) -> int:
    """Validate port number."""
    if not (1 <= port <= 65535):
        raise typer.BadParameter("Port must be between 1 and 65535")
    return port

def command(
    email: str = typer.Option(
        ...,
        "--email",
        callback=validate_email,
        help="Email address",
    ),
    port: int = typer.Option(
        8080,
        "--port",
        callback=validate_port,
        help="Port number",
    ),
) -> None:
    """Command with validation."""
    typer.echo(f"Email: {email}")
    typer.echo(f"Port: {port}")
```

### Range Validation

```python
def command(
    workers: int = typer.Option(
        4,
        "--workers",
        min=1,
        max=32,
        help="Number of workers (1-32)",
    ),
    timeout: float = typer.Option(
        30.0,
        "--timeout",
        min=0.1,
        max=300.0,
        help="Timeout in seconds (0.1-300)",
    ),
) -> None:
    """Command with range validation."""
    pass
```

### Error Handling

```python
import typer
from pathlib import Path

def process_file(
    input_file: Path = typer.Argument(..., exists=True),
) -> None:
    """Process a file with error handling."""
    try:
        with open(input_file) as f:
            content = f.read()
            # Process content...

    except PermissionError:
        typer.secho(
            f"Error: Permission denied reading {input_file}",
            fg=typer.colors.RED,
            err=True,
        )
        raise typer.Exit(1)

    except Exception as e:
        typer.secho(
            f"Error: {e}",
            fg=typer.colors.RED,
            err=True,
        )
        raise typer.Exit(1)

    typer.secho("✓ Success", fg=typer.colors.GREEN)
```

## Interactive Prompts

```python
import typer
from typing import Optional

def setup() -> None:
    """Interactive setup wizard."""
    # Simple prompt
    name = typer.prompt("What's your name?")

    # Prompt with default
    email = typer.prompt("Email", default="user@example.com")

    # Hidden input (for passwords)
    password = typer.prompt("Password", hide_input=True)

    # Confirmation prompt
    confirm = typer.prompt(
        "Confirm password",
        hide_input=True,
        confirmation_prompt=True,
    )

    # Yes/no confirmation
    should_continue = typer.confirm("Do you want to continue?")
    if not should_continue:
        raise typer.Abort()

    # Optional prompt (can be empty)
    optional_value: Optional[str] = typer.prompt(
        "API key (optional)",
        default="",
        show_default=False,
    )

    typer.echo(f"Setup complete for {name}!")
```

## Progress Bars

```python
import typer
import time

def process() -> None:
    """Show progress bar."""
    items = range(100)

    with typer.progressbar(
        items,
        label="Processing items",
        show_eta=True,
        show_percent=True,
    ) as progress:
        for item in progress:
            # Process item...
            time.sleep(0.1)

    typer.echo("✓ Done")
```

## Subcommands (Command Groups)

```python
import typer

app = typer.Typer()

# Database subcommands
db_app = typer.Typer(help="Database management commands")
app.add_typer(db_app, name="db")

@db_app.command()
def migrate() -> None:
    """Run database migrations."""
    typer.echo("Running migrations...")

@db_app.command()
def seed() -> None:
    """Seed database with sample data."""
    typer.echo("Seeding database...")

@db_app.command()
def reset() -> None:
    """Reset database to initial state."""
    if typer.confirm("This will delete all data. Continue?"):
        typer.echo("Resetting database...")

# User subcommands
user_app = typer.Typer(help="User management commands")
app.add_typer(user_app, name="user")

@user_app.command()
def create(
    username: str = typer.Argument(...),
    email: str = typer.Option(..., "--email"),
) -> None:
    """Create a new user."""
    typer.echo(f"Creating user: {username}")

@user_app.command()
def delete(
    username: str = typer.Argument(...),
) -> None:
    """Delete a user."""
    typer.echo(f"Deleting user: {username}")

if __name__ == "__main__":
    app()
```

**Usage:**
```bash
python main.py db migrate
python main.py db seed
python main.py user create alice --email alice@example.com
```
